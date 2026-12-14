# Counting and Basic Frequency Problems: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 2** · **Level 1**
> **Prerequisites:** [Number and Digit Manipulation](../03-digit-manipulation/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Turn any "how many?" question into three decisions: what to look at, which items count, and where the tally lives.
- Count items that satisfy a rule in a range of numbers, a string and an array, with the correct end points.
- Tally several categories in one pass with a fixed set of counters, and check that they add up.
- Use an array of counters where the slot is the item (digits, dice faces, letters, score buckets), and find the most common, least common and number of different items.
- Count pairs, triples and combinations with nested loops, and count by formula when a loop would be too slow.
- Test a counting function on an empty input, a one-item input and a tiny input counted by hand.

## The concept in brief

A counting problem asks "how many?". The answer is the size of the group of items that pass a rule. You keep a counter that starts at `0` and goes up by exactly one for every item that passes.

| Situation | Tool | Example |
|---|---|---|
| One rule | one counter | how many scores are at least 50 |
| A few exclusive categories | several counters in an `if / else if / else` chain | how many cars, bikes and trucks |
| A small known set of items | an array of counters, slot = item | how many times each digit appears |
| Pairs of items | nested loops, inner loop from `first + 1` | how many pairs add up to 10 |
| Independent choices | one nested loop per choice | how many outfits |
| Arithmetic gives it away | a formula | multiples of 7 up to a million |

## Syntax and important rules

There is no new syntax. Reuse the templates from the lesson.

1. Start every counter at `0`, **outside** the loop. A value that belongs to one item (such as one number's digit sum) is created **inside** the loop, so it starts fresh each trip.
2. Use `<=` when the end point is included. A range from `a` to `b` has `b - a + 1` whole numbers.
3. Use `else if` for exclusive categories, and one combined `||` test for "this or that".
4. A slot number must be a whole number from `0` to `length - 1`. Convert first (`face - 1`, `alphabet.indexOf(letter)`), and check for `-1`.
5. State the tie rule for "most" and "least" (`>` keeps the earlier slot).
6. Compare letters in one case with `toLowerCase()` when the problem says case does not matter.
7. Frequency tables built from objects or maps are the topic of Phase 3. Here use named counters or an array of counters of fixed size.
8. Every function in this file must return `0` (or an array of zeros) for an empty input, unless the problem says otherwise.

## Worked examples

### Worked Example 1: Count Long Words

**Restate the task.** Given an array of words and a minimum length, count how many words have at least that many letters.

**Inputs and outputs.** `words` (array of strings), `minLength` (number). Returns a number.

**By hand.** `['sun', 'planet', 'moon', 'galaxy']` with `minLength` 5: `sun` has 3 letters, `planet` has 6, `moon` has 4, `galaxy` has 6. Two words qualify, so the answer is 2.

**Pseudocode.**

```text
count = 0
for each word: if the word's length is at least minLength, count = count + 1
return count
```

**Code, with a test and its verified output.**

```js
function countLongWords(words, minLength) {
  let count = 0;
  for (let index = 0; index < words.length; index += 1) {
    if (words[index].length >= minLength) {
      count += 1;
    }
  }
  return count;
}

console.log(countLongWords(['sun', 'planet', 'moon', 'galaxy'], 5));
console.log(countLongWords(['a', 'bb'], 3));
console.log(countLongWords([], 1));
```

```output
2
0
0
```

**Why it works.** The universe is the words, the rule is `length >= minLength`, and the counter starts at `0`, so an empty list gives `0` with no extra code. Time O(n) for `n` words, auxiliary space O(1).

### Worked Example 2: Count Numbers With Digit Sum Seven

**Restate the task.** Count the whole numbers from 1 to `limit` whose digits add up to exactly 7.

**By hand.** Up to 30 the numbers are 7 (digit sum 7), 16 (1 + 6) and 25 (2 + 5), so the answer is 3.

**Thinking.** There are two jobs. The **outer** job counts numbers, so its counter lives outside everything. The **inner** job finds one number's digit sum with `% 10` and `Math.floor(n / 10)` (the digit-extraction loop from the previous topic). The digit sum belongs to one number only, so it is created **inside** the outer loop and starts at `0` for every number. Putting it outside would carry one number's digits into the next.

**Pseudocode.**

```text
count = 0
for each number from 1 to limit:
    digitSum = 0, remaining = number
    while remaining > 0: add its last digit to digitSum, drop its last digit
    if digitSum is 7: count = count + 1
```

**Code, with a test and its verified output.**

```js
function countDigitSumSeven(limit) {
  let count = 0;
  for (let number = 1; number <= limit; number += 1) {
    let remaining = number;
    let digitSum = 0; // fresh for every number
    while (remaining > 0) {
      digitSum += remaining % 10;
      remaining = Math.floor(remaining / 10);
    }
    if (digitSum === 7) {
      count += 1;
    }
  }
  return count;
}

console.log(countDigitSumSeven(30));
console.log(countDigitSumSeven(100));
console.log(countDigitSumSeven(6));
```

```output
3
8
0
```

**Why it works.** For `limit = 30` the inner loop gives digit sums 1, 2, 3, and so on, and only 7, 16 and 25 reach 7. Up to 100 the hits are 7, 16, 25, 34, 43, 52, 61, 70, which is 8. With `limit = 6` no number reaches 7, so the counter keeps its starting `0`. Time is O(n log n) for `n = limit`, because each number has about log₁₀ n digits. Auxiliary space is O(1).

## How to use this file

1. Pick the next problem in order. Each one adds a small idea to the ones before it.
2. Read the statement twice. Say the universe, the rule and the starting value of the counter in your own words.
3. Try before you peek. Open the hints one at a time: Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea (never the finished code).
4. Count the `Example` input by hand, then dry run your code on paper with a table.
5. Write your code in a separate file (for example `problem-07.js`), call your function on the examples, and tick the practice boxes.
6. Only then read the solution and compare approaches, complexity and edge cases.
7. From Problem 31 on, expect a straightforward loop first and a faster idea second. Both versions are tested.

Difficulty bands: 1 to 20 are **Beginner** (1 to 10 use one idea directly, 11 to 20 are variations and small reasoning steps), 21 to 30 are **Basic**, 31 to 40 are **Intermediate**, and 41 to 50 are **Medium**. When a function returns several counts they come back in an array in the order the problem lists them.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Count Multiples in a Range | Beginner | Looping over a range with a remainder test |
| 2 | Count One Letter | Beginner | Scanning a string and counting matches |
| 3 | Count the Vowels | Beginner | Membership test with several allowed values |
| 4 | Count Passing Scores | Beginner | Counting array items against a threshold |
| 5 | Count the Divisors | Beginner | Divisibility test over 1 to n |
| 6 | Count Words With Single Spaces | Beginner | Counting separators plus one, and the empty case |
| 7 | Count a Value in an Array | Beginner | Strict equality on mixed values |
| 8 | Count the Consonants | Beginner | Letter test combined with "not a vowel" |
| 9 | Count Multiples of Three or Five | Beginner | One combined `||` test, so nothing counts twice |
| 10 | Count Negative, Zero and Positive | Beginner | A fixed set of three counters |
| 11 | Rock Paper Scissors Tally | Beginner | Counters driven by comparing two arrays |
| 12 | Count Grade Bands | Beginner | Else-if bands feeding five counters |
| 13 | Fix the Range Counter | Beginner | Finding an off-by-one in a range count |
| 14 | Count Differing Positions | Beginner | Comparing two strings position by position |
| 15 | Count Days Above Average | Beginner | Two passes: compute a value, then count against it |
| 16 | Count a Word in a Sentence | Beginner | Counting whole words, not pieces of words |
| 17 | Count Character Types | Beginner | Four counters from character ranges |
| 18 | Count the Steps to Zero | Beginner | Counting loop trips until a condition |
| 19 | Count Overlapping Substrings | Beginner | Counting starting positions with `slice` |
| 20 | Count Leap Years | Beginner | A compound rule inside a range count |
| 21 | Count Words With Messy Spacing | Basic | Counting the beginnings of words |
| 22 | Most Common Vowel | Basic | Five counters, a most-common scan and a tie rule |
| 23 | Rarest Vowel That Appears | Basic | Least common among the items that occurred |
| 24 | Count Handshakes Between Teams | Basic | Counting pairs with a rule |
| 25 | Fix the Double-Counted Pairs | Basic | Repairing a pair loop that counts twice |
| 26 | Count Outfits Without a Clash | Basic | Combinations of two lists with a restriction |
| 27 | Count Dice Ways | Basic | Counting ordered combinations and out-of-range targets |
| 28 | Most Common Digit | Basic | An array of ten counters filled by digit extraction |
| 29 | Count Score Buckets | Basic | Computing a slot with `Math.floor` and ignoring invalid values |
| 30 | Count Different Letters | Basic | An array of 26 counters and `indexOf` |
| 31 | Count Multiples Without a Loop | Intermediate | Replacing a loop with floor arithmetic |
| 32 | Count Multiples of Three, Five or Seven | Intermediate | Loop first, then counting each overlap once by formula |
| 33 | Count Different Values | Intermediate | Counting an item only the first time it appears |
| 34 | Count the Loop Trips | Intermediate | Predicting and counting nested-loop work |
| 35 | Count A-Then-B Pairs | Intermediate | From a pairs loop to one pass with a running counter |
| 36 | Count Peaks | Intermediate | Comparing each item with both neighbours at the edges |
| 37 | Count Numbers With Exactly K Divisors | Intermediate | A divisor counter reset for every number |
| 38 | Count Inversions | Intermediate | Counting out-of-order pairs |
| 39 | Count Lattice Points in a Circle | Intermediate | Counting in a two-dimensional range |
| 40 | Count Numbers With All Different Digits | Intermediate | Ten digit counters reset for every number |
| 41 | Count Subarrays With a Given Sum | Medium | Counting stretches with a running sum |
| 42 | Count Triangles From Sticks | Medium | Counting triples with a three-part rule |
| 43 | Count Pythagorean Triples | Medium | Three loops, then two loops and a check |
| 44 | Count Rectangles in a Grid | Medium | Counting by size and number of positions |
| 45 | Count Palindromic Substrings | Medium | Counting every stretch of a string that reads the same both ways |
| 46 | Count Trailing Zeros of a Factorial | Medium | Counting factors of five without the factorial |
| 47 | Count Ways to Make Change | Medium | Combinations where the last choice is forced |
| 48 | Count Equal Pairs by Sorting | Medium | Counting pairs from the lengths of runs |
| 49 | Count Pairs Divisible by K | Medium | Remainder counters in an array of size k |
| 50 | Build a Text Report | Medium | Words, vowels, letters and the most common letter in one program |

## Problems

### Problem 01: Count Multiples in a Range

- **Difficulty:** Beginner
- **Concepts:** `for` loop over a range, `%`, counter
- **Problem description:** Seats in a hall are numbered from `low` to `high`, and every seat whose number is a multiple of `step` is a window seat. A **multiple** of `step` is a number that divides by `step` with remainder `0`. Write `countMultiplesInRange(low, high, step)` that returns how many window seats there are. Both `low` and `high` are real seats.
- **Input:** `low` and `high`, whole numbers with `low <= high`; `step`, a whole number of at least 1.
- **Output:** A whole number: how many numbers from `low` to `high` (both included) are multiples of `step`.
- **Constraints:** `1 <= low <= high <= 10000`, `1 <= step <= 10000`.
- **Example:**

  ```text
  Input:  countMultiplesInRange(1, 10, 3)
  Output: 3
  Input:  countMultiplesInRange(7, 9, 5)
  Output: 0
  Input:  countMultiplesInRange(5, 5, 5)
  Output: 1
  ```

- **Explanation:** From 1 to 10 the multiples of 3 are 3, 6 and 9, so the answer is 3. From 7 to 9 there is no multiple of 5. When `low` and `high` are both 5, the range holds one number, and 5 is a multiple of 5.
- **Hints:**
  - **Hint 1:** What are you looking at (the universe), and which of them count (the rule)?
  - **Hint 2:** Loop a variable from `low` up to `high`. `number % step === 0` is true exactly when `step` divides `number` evenly.
  - **Hint 3:** Start a counter at 0. For each number from `low` to `high`, both included, add 1 when `step` divides the number evenly. Return the counter after the loop.
- **Starter code:**

  ```js
  function countMultiplesInRange(low, high, step) {
    // TODO: count the numbers from low to high (both included) that step divides evenly
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Count One Letter

- **Difficulty:** Beginner
- **Concepts:** string indexing, `===` on characters, counter
- **Problem description:** A teacher wants to know how many times a certain letter appears in a sentence. Write `countLetterInText(text, letter)` that returns how many characters of `text` are exactly equal to `letter`. Capital and small letters are different characters here, so `'B'` does not match `'b'`.
- **Input:** `text`, a string (possibly empty); `letter`, a string of exactly one character.
- **Output:** A whole number.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  countLetterInText('banana', 'a')
  Output: 3
  Input:  countLetterInText('Banana', 'b')
  Output: 0
  Input:  countLetterInText('', 'x')
  Output: 0
  ```

- **Explanation:** `'banana'` has `a` at three positions. In `'Banana'` the first letter is a capital `B`, which is a different character from `'b'`, and no other `b` exists. An empty text has nothing to look at.
- **Hints:**
  - **Hint 1:** The universe is every position of the text. The rule is "this character equals `letter`".
  - **Hint 2:** A loop from `0` to `text.length - 1` reads one character at a time with `text[index]`.
  - **Hint 3:** Start a counter at 0. Look at each character of the text in turn and add 1 when it equals `letter`. Return the counter.
- **Starter code:**

  ```js
  function countLetterInText(text, letter) {
    // TODO: walk along the text and count the characters equal to letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Count the Vowels

- **Difficulty:** Beginner
- **Concepts:** membership test with `includes`, `toLowerCase`, counter
- **Problem description:** The vowels are `a`, `e`, `i`, `o` and `u`, in small or capital form. Write `countVowels(text)` that returns how many characters of `text` are vowels. Spaces, digits, punctuation and the letter `y` are not vowels in this problem.
- **Input:** `text`, a string (possibly empty).
- **Output:** A whole number.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  countVowels('Education')
  Output: 5
  Input:  countVowels('rhythm')
  Output: 0
  Input:  countVowels('AEIOU aeiou')
  Output: 10
  ```

- **Explanation:** `'Education'` contains `E`, `u`, `a`, `i`, `o`: five vowels, including a capital. `'rhythm'` has only consonants and `y`. The third text holds five capital and five small vowels, and the space does not count.
- **Hints:**
  - **Hint 1:** You could write five comparisons joined with `||`, or ask whether the letter appears inside a string that lists all vowels.
  - **Hint 2:** `'aeiou'.includes(letter)` is `true` when `letter` is one of those five characters. Convert each character to lower case first so that `'E'` becomes `'e'`.
  - **Hint 3:** Start a counter at 0. Convert each character to lower case, and add 1 when the string of vowels contains it. Return the counter.
- **Starter code:**

  ```js
  function countVowels(text) {
    // TODO: count the characters that are a, e, i, o or u in either case
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count Passing Scores

- **Difficulty:** Beginner
- **Concepts:** looping over an array, comparison, counter
- **Problem description:** A class sat a test. Write `countPassingScores(scores, passMark)` that returns how many scores in the array are **at least** `passMark`. A score exactly equal to the pass mark passes.
- **Input:** `scores`, an array of whole numbers; `passMark`, a whole number.
- **Output:** A whole number.
- **Constraints:** `0 <= scores.length <= 1000`; every score and the pass mark are between 0 and 100.
- **Example:**

  ```text
  Input:  countPassingScores([40, 55, 70, 55], 55)
  Output: 3
  Input:  countPassingScores([10, 20], 50)
  Output: 0
  Input:  countPassingScores([], 50)
  Output: 0
  ```

- **Explanation:** In the first call the scores 55, 70 and 55 are at least 55, and 40 is not. In the second call nobody reaches 50. An empty array has no scores to count.
- **Hints:**
  - **Hint 1:** Which comparison operator means "at least"?
  - **Hint 2:** Visit each score with `scores[index]` and compare it with `passMark`.
  - **Hint 3:** Start a counter at 0. Look at each score in turn and add 1 when it is at least `passMark`. Return the counter.
- **Starter code:**

  ```js
  function countPassingScores(scores, passMark) {
    // TODO: count the scores that are at least passMark
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Count the Divisors

- **Difficulty:** Beginner
- **Concepts:** divisibility, `%`, counting over `1` to `n`
- **Problem description:** A **divisor** of `n` is a whole number that divides `n` with remainder `0`. The number 12 has divisors 1, 2, 3, 4, 6 and 12. Write `countDivisorsOf(n)` that returns how many divisors `n` has. Both 1 and `n` itself count.
- **Input:** `n`, a whole number of at least 1.
- **Output:** A whole number: the number of divisors of `n`.
- **Constraints:** `1 <= n <= 100000`.
- **Example:**

  ```text
  Input:  countDivisorsOf(12)
  Output: 6
  Input:  countDivisorsOf(13)
  Output: 2
  Input:  countDivisorsOf(1)
  Output: 1
  ```

- **Explanation:** 12 is divisible by 1, 2, 3, 4, 6 and 12. The number 13 is divisible only by 1 and 13. The number 1 has a single divisor, itself.
- **Hints:**
  - **Hint 1:** Which numbers could possibly be divisors of `n`? Which test decides each one?
  - **Hint 2:** Try every candidate from 1 up to `n`. Candidate `d` divides `n` when `n % d === 0`.
  - **Hint 3:** Start a counter at 0. Try each candidate from 1 up to `n`, both included, and add 1 when `n` divides evenly by the candidate. Return the counter.
- **Starter code:**

  ```js
  function countDivisorsOf(n) {
    // TODO: count the candidates from 1 to n that divide n evenly
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Count Words With Single Spaces

- **Difficulty:** Beginner
- **Concepts:** counting separators, a special case for the empty string
- **Problem description:** A chat app shows a word count under short messages. The messages are tidy: words are separated by **exactly one space**, and there is no space at the start or the end. Write `countSimpleWords(sentence)` that returns the number of words. An empty message has 0 words. (Messy spacing is handled later, in Problem 21.)
- **Input:** `sentence`, a string that follows the tidy rule above.
- **Output:** A whole number.
- **Constraints:** `0 <= sentence.length <= 10000`; no leading space, no trailing space, no double spaces.
- **Example:**

  ```text
  Input:  countSimpleWords('the quick brown fox')
  Output: 4
  Input:  countSimpleWords('hello')
  Output: 1
  Input:  countSimpleWords('')
  Output: 0
  ```

- **Explanation:** The first sentence has three spaces and four words: with one space between neighbours, words are always one more than spaces. `'hello'` has no space but one word. An empty string has no words at all, which breaks the "one more than spaces" rule and needs its own answer.
- **Hints:**
  - **Hint 1:** How many gaps are there between 4 words? What does that tell you about the number of spaces?
  - **Hint 2:** Count the space characters with a loop, then adjust. Decide what the empty string should return before you do the adjustment.
  - **Hint 3:** If the sentence is empty, return 0. Otherwise count the space characters and return that count plus 1.
- **Starter code:**

  ```js
  function countSimpleWords(sentence) {
    // TODO: return 0 for an empty sentence, otherwise the number of spaces plus 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Count a Value in an Array

- **Difficulty:** Beginner
- **Concepts:** strict equality `===`, arrays of mixed values
- **Problem description:** Write `countValueInArray(items, target)` that returns how many elements of `items` are **strictly equal** to `target`. Strict equality compares the value and the type, so the number `1` and the text `'1'` are different. The array may contain numbers and strings.
- **Input:** `items`, an array of numbers and strings (possibly empty); `target`, a number or a string.
- **Output:** A whole number.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  countValueInArray([1, '1', 1, 2], 1)
  Output: 2
  Input:  countValueInArray(['a', 'b', 'a'], 'a')
  Output: 2
  Input:  countValueInArray([], 5)
  Output: 0
  ```

- **Explanation:** In the first array only the two number `1` values match the number `1`. The text `'1'` is a different type, so it does not. In the second array `'a'` appears twice. An empty array contains nothing.
- **Hints:**
  - **Hint 1:** This is the same shape as counting a letter in a string, but the universe is an array.
  - **Hint 2:** Read each element with `items[index]` and compare it with `target` using `===`, not `==`.
  - **Hint 3:** Start a counter at 0. Compare each element with `target` using strict equality and add 1 on a match. Return the counter.
- **Starter code:**

  ```js
  function countValueInArray(items, target) {
    // TODO: count the elements strictly equal to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Count the Consonants

- **Difficulty:** Beginner
- **Concepts:** testing "is this a letter", combining two conditions with `&&`
- **Problem description:** A **consonant** is a letter of the English alphabet that is not a vowel (`a`, `e`, `i`, `o`, `u`). Write `countConsonants(text)` that returns how many consonants `text` contains, in either case. Spaces, digits and punctuation are not letters, so they do not count. The letter `y` counts as a consonant here.
- **Input:** `text`, a string of ordinary English letters, digits, spaces and punctuation.
- **Output:** A whole number.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  countConsonants('Hello, World!')
  Output: 7
  Input:  countConsonants('AEIOU')
  Output: 0
  Input:  countConsonants('123 !?')
  Output: 0
  ```

- **Explanation:** In `'Hello, World!'` the consonants are `H`, `l`, `l`, `W`, `r`, `l`, `d`: seven. The comma, space and exclamation mark are not letters. `'AEIOU'` has only vowels and `'123 !?'` has no letters.
- **Hints:**
  - **Hint 1:** Not being a vowel is not enough: a space is not a vowel either. Two things must both be true.
  - **Hint 2:** After `toLowerCase()`, a character is a letter when it is at least `'a'` and at most `'z'` (strings of one character compare in alphabetical order).
  - **Hint 3:** Count a character only when it is a letter **and** not one of the five vowels. Lower-case it first, and both tests become short.
- **Starter code:**

  ```js
  function countConsonants(text) {
    // TODO: count the letters that are not vowels, ignoring case
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Count Multiples of Three or Five

- **Difficulty:** Beginner
- **Concepts:** `||`, counting each item at most once
- **Problem description:** A gift shop gives a sticker to every customer whose number is a multiple of 3 **or** a multiple of 5 (or both). Customers are numbered from 1 to `limit`. Write `countThreeOrFive(limit)` that returns how many stickers are needed. A customer who qualifies twice still gets only one sticker.
- **Input:** `limit`, a whole number of at least 0.
- **Output:** A whole number.
- **Constraints:** `0 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  countThreeOrFive(15)
  Output: 7
  Input:  countThreeOrFive(2)
  Output: 0
  Input:  countThreeOrFive(0)
  Output: 0
  ```

- **Explanation:** Up to 15 the qualifying customers are 3, 5, 6, 9, 10, 12 and 15, which is seven. Customer 15 is a multiple of both 3 and 5 but counts once. With `limit` 2 or 0 nobody qualifies.
- **Hints:**
  - **Hint 1:** Look at customer 15. How do you make sure it is counted once, not twice?
  - **Hint 2:** Ask one question per number, joining the two remainder tests with `||`, instead of two separate `if` statements.
  - **Hint 3:** Start a counter at 0. For each number from 1 to `limit`, ask one question: divisible by 3 or divisible by 5? Add 1 when the answer is yes.
- **Starter code:**

  ```js
  function countThreeOrFive(limit) {
    // TODO: count the numbers from 1 to limit divisible by 3 or by 5, each number once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Count Negative, Zero and Positive

- **Difficulty:** Beginner
- **Concepts:** a fixed set of three counters, `if / else if / else`, returning several counts
- **Problem description:** A bank statement lists amounts: negative amounts are payments out, zeros are empty lines, positive amounts are payments in. Write `countSigns(numbers)` that returns an array of three counts in this order: `[negatives, zeros, positives]`. Count all three in **one pass** with three counters.
- **Input:** `numbers`, an array of whole numbers (possibly empty).
- **Output:** An array of three whole numbers `[negatives, zeros, positives]`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  countSigns([3, -1, 0, 8, -5, 0, 2])
  Output: [2, 2, 3]
  Input:  countSigns([])
  Output: [0, 0, 0]
  Input:  countSigns([-4])
  Output: [1, 0, 0]
  ```

- **Explanation:** In the first array `-1` and `-5` are negative, the two `0` values are zeros, and `3`, `8` and `2` are positive. An empty array leaves every counter at its starting value.
- **Hints:**
  - **Hint 1:** Each number belongs to exactly one of the three groups.
  - **Hint 2:** Make three variables, each starting at `0`. An `if / else if / else` chain adds 1 to exactly one of them per number.
  - **Hint 3:** Make three counters at 0. For each value, add 1 to the negatives if it is below 0, else to the zeros if it equals 0, else to the positives. Return the three counters in an array.
- **Starter code:**

  ```js
  function countSigns(numbers) {
    // TODO: return [negatives, zeros, positives]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Rock Paper Scissors Tally

- **Difficulty:** Beginner
- **Concepts:** three counters, comparing two arrays by position, `if / else if / else`
- **Problem description:** Two players play several rounds of rock, paper, scissors. Moves are written `'R'` (rock), `'P'` (paper) and `'S'` (scissors). Rock beats scissors, scissors beat paper, paper beats rock, and the same move twice is a tie. Write `tallyRounds(firstMoves, secondMoves)` that returns `[firstWins, secondWins, ties]`. Round `i` uses `firstMoves[i]` and `secondMoves[i]`.
- **Input:** `firstMoves` and `secondMoves`, arrays of the same length containing only `'R'`, `'P'` and `'S'`.
- **Output:** An array of three whole numbers.
- **Constraints:** `0 <= firstMoves.length <= 1000`.
- **Example:**

  ```text
  Input:  tallyRounds(['R', 'P', 'S'], ['S', 'P', 'R'])
  Output: [1, 1, 1]
  Input:  tallyRounds(['R', 'R'], ['S', 'S'])
  Output: [2, 0, 0]
  Input:  tallyRounds([], [])
  Output: [0, 0, 0]
  ```

- **Explanation:** In the first call, round 0 is rock against scissors, so the first player wins. Round 1 is paper against paper, a tie. Round 2 is scissors against rock, so the second player wins. Each outcome adds one to exactly one counter.
- **Hints:**
  - **Hint 1:** Each round has three possible outcomes, and each needs its own counter.
  - **Hint 2:** Check for a tie first (`first === second`). Then decide whether the first move beats the second; if not, the second player must have won.
  - **Hint 3:** The first move wins in exactly three cases: rock against scissors, scissors against paper, paper against rock. Join them with `||` and use the result in the `else if`.
- **Starter code:**

  ```js
  function tallyRounds(firstMoves, secondMoves) {
    // TODO: return [firstWins, secondWins, ties]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Count Grade Bands

- **Difficulty:** Beginner
- **Concepts:** `else if` bands, five counters, returning several counts
- **Problem description:** A school gives letter grades: 90 to 100 is `A`, 80 to 89 is `B`, 70 to 79 is `C`, 60 to 69 is `D`, and below 60 is `F`. Write `countGradeBands(scores)` that returns how many scores fall in each band as `[a, b, c, d, f]`. Count all five in one pass.
- **Input:** `scores`, an array of whole numbers from 0 to 100.
- **Output:** An array of five whole numbers in the order `[a, b, c, d, f]`.
- **Constraints:** `0 <= scores.length <= 1000`.
- **Example:**

  ```text
  Input:  countGradeBands([95, 82, 70, 59, 100, 60])
  Output: [2, 1, 1, 1, 1]
  Input:  countGradeBands([90, 89])
  Output: [1, 1, 0, 0, 0]
  Input:  countGradeBands([])
  Output: [0, 0, 0, 0, 0]
  ```

- **Explanation:** In the first call 95 and 100 are `A`, 82 is `B`, 70 is `C`, 60 is `D`, and 59 is `F`. In the second call 90 is exactly the lowest `A`, and 89 is the highest `B`.
- **Hints:**
  - **Hint 1:** Each score belongs to exactly one band, so the counters should add up to the number of scores.
  - **Hint 2:** Test from the top: if the score is at least 90 it is an `A`; otherwise, if it is at least 80 it is a `B`; and so on.
  - **Hint 3:** An `if / else if` chain with `>= 90`, `>= 80`, `>= 70`, `>= 60` and a final `else` for `F`. Because a score that failed the first test is below 90, each later test needs only its lower limit.
- **Starter code:**

  ```js
  function countGradeBands(scores) {
    // TODO: return [a, b, c, d, f]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Range Counter

- **Difficulty:** Beginner
- **Concepts:** off-by-one errors, inclusive end points, debugging by testing small inputs
- **Problem description:** A colleague wrote `countIntegersBetween(start, end)` to count the whole numbers from `start` to `end`, **both included**. It gives `4` for `(5, 9)` instead of `5`, and `0` for `(3, 3)` instead of `1`. Find the bug, fix it, and explain in a comment why it happened. When `start` is bigger than `end` the answer must still be `0`.
- **Input:** `start` and `end`, whole numbers.
- **Output:** A whole number: how many whole numbers `n` satisfy `start <= n <= end`.
- **Constraints:** `-1000 <= start, end <= 1000`.
- **Example:**

  ```text
  Input:  countIntegersBetween(5, 9)
  Output: 5
  Input:  countIntegersBetween(3, 3)
  Output: 1
  Input:  countIntegersBetween(9, 5)
  Output: 0
  ```

- **Explanation:** The numbers 5, 6, 7, 8 and 9 make five. A range with the same start and end holds one number. A range that runs backwards holds none.
- **Hints:**
  - **Hint 1:** Run the broken code by hand on `(3, 3)`. How many times does the loop body run?
  - **Hint 2:** Which number is never visited by the loop as written?
  - **Hint 3:** The loop condition stops one number too early. Change the comparison so that `end` itself is visited.
- **Starter code:**

  ```js
  function countIntegersBetween(start, end) {
    // TODO: fix the bug in this loop
    let count = 0;
    for (let number = start; number < end; number += 1) {
      count += 1;
    }
    return count;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Count Differing Positions

- **Difficulty:** Beginner
- **Concepts:** reading two strings at the same index, `!==`, counter
- **Problem description:** The **Hamming distance** between two words of the same length is the number of positions where their letters differ. It is used to measure how far a typed word is from the correct word. Write `countDifferingPositions(first, second)` that returns this count.
- **Input:** `first` and `second`, strings of equal length (possibly empty).
- **Output:** A whole number.
- **Constraints:** `0 <= first.length === second.length <= 10000`.
- **Example:**

  ```text
  Input:  countDifferingPositions('karolin', 'kathrin')
  Output: 3
  Input:  countDifferingPositions('abc', 'abc')
  Output: 0
  Input:  countDifferingPositions('', '')
  Output: 0
  ```

- **Explanation:** Comparing `karolin` with `kathrin` position by position: `k` and `a` match, then `r` against `t`, `o` against `h` and `l` against `r` differ, and `i` and `n` match. That is three differences. Identical words and two empty words have none.
- **Hints:**
  - **Hint 1:** Both strings have the same length, so one index can walk along both at the same time.
  - **Hint 2:** At each index compare `first[index]` with `second[index]`.
  - **Hint 3:** Start a counter at 0. For each position, add 1 when the character in the first string differs from the character at the same position in the second string.
- **Starter code:**

  ```js
  function countDifferingPositions(first, second) {
    // TODO: count the positions where the two strings have different characters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Count Days Above Average

- **Difficulty:** Beginner
- **Concepts:** two passes over an array, average, counting against a computed value
- **Problem description:** A weather station recorded one temperature per day. Write `countAboveAverage(numbers)` that returns how many values are **strictly greater** than the average of all the values. The average (the sum divided by how many values there are) is only known after a first pass, so you need a second pass to count. For an empty array return `0`.
- **Input:** `numbers`, an array of whole numbers (possibly empty).
- **Output:** A whole number.
- **Constraints:** `0 <= numbers.length <= 1000`; values are between -1000 and 1000.
- **Example:**

  ```text
  Input:  countAboveAverage([1, 2, 3, 4, 10])
  Output: 1
  Input:  countAboveAverage([5, 5, 5])
  Output: 0
  Input:  countAboveAverage([])
  Output: 0
  ```

- **Explanation:** The sum of `[1, 2, 3, 4, 10]` is 20 and the average is 4. Only 10 is greater than 4. In `[5, 5, 5]` every value equals the average, and equal is not greater.
- **Hints:**
  - **Hint 1:** You cannot decide whether a value is above the average until you know the average. What must you do first?
  - **Hint 2:** First loop: add up every value. Then divide by the length. Second loop: count the values greater than that average.
  - **Hint 3:** Return `0` if the array is empty, because dividing by a length of 0 gives `NaN`. Then `sum / numbers.length` is the average, and `count` goes up when `numbers[index] > average`.
- **Starter code:**

  ```js
  function countAboveAverage(numbers) {
    // TODO: first compute the average, then count the values above it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Count a Word in a Sentence

- **Difficulty:** Beginner
- **Concepts:** `split(' ')`, counting whole words, difference between a word and a piece of a word
- **Problem description:** A writer wants to know how often a certain word appears in a sentence. Write `countWordInSentence(sentence, word)` that returns how many words of the sentence are exactly equal to `word`. Matching is case-sensitive, and a word that merely **contains** `word` does not count: in `'theme of the day'` the word `'the'` appears once, not twice.
- **Input:** `sentence`, a string whose words are separated by single spaces (possibly empty); `word`, a non-empty string without spaces.
- **Output:** A whole number.
- **Constraints:** `0 <= sentence.length <= 10000`.
- **Example:**

  ```text
  Input:  countWordInSentence('the cat and the hat', 'the')
  Output: 2
  Input:  countWordInSentence('theme of the day', 'the')
  Output: 1
  Input:  countWordInSentence('', 'a')
  Output: 0
  ```

- **Explanation:** The first sentence has `the` as its first and fourth word. In the second, `theme` starts with the letters `the` but is a different word. An empty sentence splits into a single empty piece, which is not equal to `'a'`.
- **Hints:**
  - **Hint 1:** Counting the letters `t`, `h`, `e` in a row would also count `theme`. Think in words, not in letters.
  - **Hint 2:** `sentence.split(' ')` returns an array holding each word. Then it is the same loop as counting a value in an array.
  - **Hint 3:** Split the sentence at its spaces to get an array of words, then count the words equal to `word`, as in Problem 07.
- **Starter code:**

  ```js
  function countWordInSentence(sentence, word) {
    // TODO: split the sentence into words and count the ones equal to word
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Count Character Types

- **Difficulty:** Beginner
- **Concepts:** four counters, character ranges with `>=` and `<=`, `else if` chain
- **Problem description:** A password checker wants to know what kinds of characters a text contains. Write `countCharacterTypes(text)` that returns `[lowercase, uppercase, digits, others]`, where `lowercase` counts the letters `a` to `z`, `uppercase` counts `A` to `Z`, `digits` counts `0` to `9`, and `others` counts everything else (spaces, punctuation and so on). Every character belongs to exactly one group.
- **Input:** `text`, a string of ordinary keyboard characters (possibly empty).
- **Output:** An array of four whole numbers in the order given.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  countCharacterTypes('Hi 5!')
  Output: [1, 1, 1, 2]
  Input:  countCharacterTypes('abcXYZ789')
  Output: [3, 3, 3, 0]
  Input:  countCharacterTypes('')
  Output: [0, 0, 0, 0]
  ```

- **Explanation:** In `'Hi 5!'` the `i` is lower case, the `H` is upper case, the `5` is a digit, and the space and the `!` are others. The four counters add up to the length of the text.
- **Hints:**
  - **Hint 1:** The four groups do not overlap, so an `if / else if / else` chain fits.
  - **Hint 2:** A single character is a lower-case letter when `ch >= 'a' && ch <= 'z'`. Digits and capitals follow the same pattern with their own limits.
  - **Hint 3:** Test lower case, then upper case, then digit; the final `else` is "others". Check at the end that the four counters add up to `text.length`.
- **Starter code:**

  ```js
  function countCharacterTypes(text) {
    // TODO: return [lowercase, uppercase, digits, others]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Count the Steps to Zero

- **Difficulty:** Beginner
- **Concepts:** counting loop trips, `while`, even and odd numbers
- **Problem description:** Start with a whole number `n`. In each **step**, if the number is even, divide it by 2; if it is odd, subtract 1. Keep going until the number is 0. Write `countStepsToZero(n)` that returns how many steps it takes. Here the thing being counted is the number of times the loop runs.
- **Input:** `n`, a whole number of at least 0.
- **Output:** A whole number: the number of steps.
- **Constraints:** `0 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  countStepsToZero(14)
  Output: 6
  Input:  countStepsToZero(8)
  Output: 4
  Input:  countStepsToZero(0)
  Output: 0
  ```

- **Explanation:** For 14: `14 → 7` (halve), `7 → 6` (subtract 1), `6 → 3`, `3 → 2`, `2 → 1`, `1 → 0`. That is six steps. For 8: `8 → 4 → 2 → 1 → 0`, four steps. The number 0 is already finished, so it takes no steps. Try to predict the answer for 7 before you code, then check it against your function.
- **Hints:**
  - **Hint 1:** You do not know in advance how many steps there will be, so a `while` loop fits better than a `for` loop.
  - **Hint 2:** The loop runs while the number is above 0. Each trip changes the number in one of two ways and adds one to the counter.
  - **Hint 3:** Start `steps` at 0. While the number is above 0: halve it if it is even, otherwise subtract 1, and then add 1 to `steps`. Return `steps`.
- **Starter code:**

  ```js
  function countStepsToZero(n) {
    // TODO: halve when even, subtract one when odd, and count the steps until 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Count Overlapping Substrings

- **Difficulty:** Beginner
- **Concepts:** `slice`, comparing strings, counting starting positions
- **Problem description:** Write `countOverlapping(text, piece)` that returns how many times `piece` occurs inside `text`, where occurrences are allowed to **overlap**. In `'aaaa'` the piece `'aa'` starts at positions 0, 1 and 2, so it occurs three times. Count the starting positions where the piece fits.
- **Input:** `text`, a string (possibly empty); `piece`, a non-empty string.
- **Output:** A whole number.
- **Constraints:** `0 <= text.length <= 10000`; `1 <= piece.length <= 100`.
- **Example:**

  ```text
  Input:  countOverlapping('aaaa', 'aa')
  Output: 3
  Input:  countOverlapping('banana', 'ana')
  Output: 2
  Input:  countOverlapping('abc', 'abcd')
  Output: 0
  ```

- **Explanation:** In `'banana'` the piece `ana` starts at index 1 and at index 3, and the two occurrences share the middle `a`. A piece longer than the text cannot fit anywhere.
- **Hints:**
  - **Hint 1:** The universe is the possible starting positions. What is the last position where a piece of length `k` can still start?
  - **Hint 2:** `text.slice(start, start + piece.length)` cuts out the stretch of text that begins at `start` and is as long as the piece. Compare it with `piece`.
  - **Hint 3:** Loop `start` from `0` to `text.length - piece.length` inclusive. If that last value is negative the loop does not run, and the answer is 0.
- **Starter code:**

  ```js
  function countOverlapping(text, piece) {
    // TODO: count the start positions where piece matches the text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Count Leap Years

- **Difficulty:** Beginner
- **Concepts:** compound condition with `&&` and `||`, counting over a range
- **Problem description:** A year is a **leap year** if it is divisible by 4, except that years divisible by 100 are not leap years, unless they are also divisible by 400. So 1996 and 2000 are leap years, but 1900 and 2023 are not. Write `countLeapYears(firstYear, lastYear)` that returns how many leap years there are from `firstYear` to `lastYear`, both included.
- **Input:** `firstYear` and `lastYear`, whole numbers with `1 <= firstYear <= lastYear`.
- **Output:** A whole number.
- **Constraints:** `lastYear <= 10000`.
- **Example:**

  ```text
  Input:  countLeapYears(1896, 1904)
  Output: 2
  Input:  countLeapYears(1900, 1900)
  Output: 0
  Input:  countLeapYears(2000, 2000)
  Output: 1
  ```

- **Explanation:** Between 1896 and 1904 the leap years are 1896 and 1904. The year 1900 is divisible by 4 and by 100 but not by 400, so it is not a leap year. The year 2000 is divisible by 400, so it is.
- **Hints:**
  - **Hint 1:** Write the leap-year rule as one yes-or-no question before looping.
  - **Hint 2:** The rule has two ways to be true: "divisible by 4 and not by 100", or "divisible by 400".
  - **Hint 3:** A year is a leap year when it is divisible by 4 and not by 100, or when it is divisible by 400. Count the years in the range for which that is true.
- **Starter code:**

  ```js
  function countLeapYears(firstYear, lastYear) {
    // TODO: count the leap years from firstYear to lastYear, both included
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Count Words With Messy Spacing

- **Difficulty:** Basic
- **Concepts:** counting the beginnings of groups, previous character
- **Problem description:** Real text has extra spaces: at the start, at the end, and several in a row. Write `countWordsMessy(text)` that returns the number of words, where a **word** is a stretch of one or more non-space characters. Do not count spaces. Count where a word **begins**: a character that is not a space, and either sits at index 0 or has a space directly before it.
- **Input:** `text`, a string that may contain any number of spaces anywhere (possibly empty or only spaces).
- **Output:** A whole number.
- **Constraints:** `0 <= text.length <= 10000`; the only separator is the space character.
- **Example:**

  ```text
  Input:  countWordsMessy('  hi  there ')
  Output: 2
  Input:  countWordsMessy('one')
  Output: 1
  Input:  countWordsMessy('   ')
  Output: 0
  ```

- **Explanation:** In `'  hi  there '` the word `hi` begins at index 2 (after a space) and `there` begins at index 6 (after a space). Counting spaces would give a wrong number here. A text of only spaces has no character that begins a word.
- **Hints:**
  - **Hint 1:** Each word has exactly one first character. If you count first characters, extra spaces cannot upset the answer.
  - **Hint 2:** A character is a first character when it is not `' '` and the character before it is `' '`. Index 0 has no character before it, so it needs a special check.
  - **Hint 3:** A character begins a word when it is not a space and either it is the first character or the character before it is a space. Add 1 for each such character.
- **Starter code:**

  ```js
  function countWordsMessy(text) {
    // TODO: count the characters that begin a word
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Most Common Vowel

- **Difficulty:** Basic
- **Concepts:** one counter per vowel, most-common scan, tie rule
- **Problem description:** Write `mostCommonVowel(text)` that returns the vowel (`'a'`, `'e'`, `'i'`, `'o'` or `'u'`) that appears most often in `text`, ignoring case. If two or more vowels tie, return the one that comes **first in the order a, e, i, o, u**. If the text has no vowels, return the empty string `''`. Use five counters, one per vowel.
- **Input:** `text`, a string (possibly empty).
- **Output:** A one-letter lower-case string, or `''`.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  mostCommonVowel('banana')
  Output: 'a'
  Input:  mostCommonVowel('queueing')
  Output: 'e'
  Input:  mostCommonVowel('rhythm')
  Output: ''
  ```

- **Explanation:** `banana` has three `a` and no other vowel. In `queueing` the letters `u` and `e` both appear twice and `i` once. The tie is broken in favour of `e`, which comes before `u` in the order a, e, i, o, u. `rhythm` has no vowel.
- **Hints:**
  - **Hint 1:** First count each vowel; only then decide which count is the biggest.
  - **Hint 2:** Five variables, such as `countA` and `countE`, updated by an `if / else if` chain on the lower-case letter. Put the five counts in an array in the order a, e, i, o, u.
  - **Hint 3:** Start with the first vowel as the best, and replace it only when a later counter is **strictly** bigger (`>`), so that earlier vowels win ties. If the best count is still 0, return `''`.
- **Starter code:**

  ```js
  function mostCommonVowel(text) {
    // TODO: count a, e, i, o and u, then return the most common one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Rarest Vowel That Appears

- **Difficulty:** Basic
- **Concepts:** array of five counters, `indexOf` as a slot, least common among nonzero counts
- **Problem description:** Write `rarestVowelPresent(text)` that returns the vowel with the **smallest positive** count in `text`, ignoring case. Vowels that never appear are not candidates; otherwise a vowel with count 0 would always win. On a tie, return the vowel that comes first in `'aeiou'`. If the text has no vowels, return `''`. This time use an **array of five counters** and `'aeiou'.indexOf(letter)` to find the slot.
- **Input:** `text`, a string (possibly empty).
- **Output:** A one-letter lower-case string, or `''`.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  rarestVowelPresent('queueing')
  Output: 'i'
  Input:  rarestVowelPresent('banana')
  Output: 'a'
  Input:  rarestVowelPresent('sky')
  Output: ''
  ```

- **Explanation:** In `queueing` the counts are `e` 2, `u` 2 and `i` 1, and `a` and `o` are absent. Among the vowels that appear, `i` is rarest. In `banana` only `a` appears, so it is both the rarest and the most common. `sky` has no vowels.
- **Hints:**
  - **Hint 1:** If you started with the smallest count over all five slots, which vowel would always win?
  - **Hint 2:** `'aeiou'.indexOf(letter)` is the slot for a vowel, and `-1` for any other character. Only update the counter when the slot is not `-1`.
  - **Hint 3:** After counting, scan the slots. Skip slots whose count is 0. Remember the first nonzero slot as the best, and replace it only when a later count is strictly smaller.
- **Starter code:**

  ```js
  function rarestVowelPresent(text) {
    // TODO: use an array of five counters, then find the smallest positive count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Count Handshakes Between Teams

- **Difficulty:** Basic
- **Concepts:** counting pairs, inner loop from `first + 1`, a rule on each pair
- **Problem description:** At a conference everyone shakes hands with everyone else exactly once, except that two people from the **same team** do not shake hands because they already know each other. Write `countHandshakes(teams)` where `teams[i]` is the team name of person `i`, and return the number of handshakes. Use two loops: count each pair of people once.
- **Input:** `teams`, an array of strings (possibly empty).
- **Output:** A whole number.
- **Constraints:** `0 <= teams.length <= 500`.
- **Example:**

  ```text
  Input:  countHandshakes(['red', 'blue', 'red', 'green'])
  Output: 5
  Input:  countHandshakes(['a', 'a', 'a'])
  Output: 0
  Input:  countHandshakes(['a'])
  Output: 0
  ```

- **Explanation:** Four people make 6 pairs. The only pair from the same team is persons 0 and 2 (both `red`), so 5 handshakes remain. Three people from one team have no handshake at all. One person has nobody to shake hands with.
- **Hints:**
  - **Hint 1:** A handshake is a pair of two different people, and the pair (Ana, Ben) is the same as (Ben, Ana).
  - **Hint 2:** Let `first` run over every person and `second` run over the people **after** `first`.
  - **Hint 3:** Let `first` visit every person and `second` visit every person after `first`. Add 1 when their teams differ.
- **Starter code:**

  ```js
  function countHandshakes(teams) {
    // TODO: count the pairs of people who are on different teams
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Fix the Double-Counted Pairs

- **Difficulty:** Basic
- **Concepts:** pairs, debugging, why the inner loop starts at `first + 1`
- **Problem description:** `countPairsWithSum(numbers, target)` should return how many **pairs** of different positions hold two numbers that add up to `target`. Each pair counts once, so in `[1, 2, 3, 4]` with target 5 the pairs are (1, 4) and (2, 3). The starter code returns `4` for that input and `6` for `([2, 2, 2], 4)`, which is exactly twice the right answer. Fix it and say in a comment why it happened.
- **Input:** `numbers`, an array of whole numbers (possibly empty); `target`, a whole number.
- **Output:** A whole number.
- **Constraints:** `0 <= numbers.length <= 500`.
- **Example:**

  ```text
  Input:  countPairsWithSum([1, 2, 3, 4], 5)
  Output: 2
  Input:  countPairsWithSum([2, 2, 2], 4)
  Output: 3
  Input:  countPairsWithSum([1], 2)
  Output: 0
  ```

- **Explanation:** In `[2, 2, 2]` every pair of positions sums to 4, and there are three pairs: positions (0, 1), (0, 2) and (1, 2). A single number cannot pair with itself, so `[1]` has no pair even though `1 + 1` is 2.
- **Hints:**
  - **Hint 1:** The broken code visits the pair of positions (0, 3) and also the pair (3, 0). Are those two different pairs?
  - **Hint 2:** The inner loop starts at 0, so it looks back at positions the outer loop has already handled.
  - **Hint 3:** Start the inner loop one position after the outer one. Then no check that the two positions differ is needed.
- **Starter code:**

  ```js
  function countPairsWithSum(numbers, target) {
    // TODO: fix this function so that each pair is counted once
    let pairs = 0;
    for (let first = 0; first < numbers.length; first += 1) {
      for (let second = 0; second < numbers.length; second += 1) {
        if (first !== second && numbers[first] + numbers[second] === target) {
          pairs += 1;
        }
      }
    }
    return pairs;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Count Outfits Without a Clash

- **Difficulty:** Basic
- **Concepts:** nested loops over two lists, product rule, a restriction on each combination
- **Problem description:** A shop sells shirts and trousers, each described by a colour name. An outfit is one shirt together with one pair of trousers. An outfit **clashes** when the shirt and the trousers have exactly the same colour name. Write `countOutfits(shirts, trousers)` that returns how many different outfits do not clash. Two shirts of the same colour in the list are still two different shirts.
- **Input:** `shirts` and `trousers`, arrays of strings (possibly empty).
- **Output:** A whole number.
- **Constraints:** Each array has at most 300 items.
- **Example:**

  ```text
  Input:  countOutfits(['red', 'blue'], ['red', 'black', 'blue'])
  Output: 4
  Input:  countOutfits(['a', 'b', 'c'], ['x', 'y'])
  Output: 6
  Input:  countOutfits([], ['red'])
  Output: 0
  ```

- **Explanation:** Two shirts and three pairs of trousers make `2 * 3 = 6` outfits. Two of them clash (red with red, blue with blue), so four remain. With no shirts there are no outfits.
- **Hints:**
  - **Hint 1:** Without the clash rule, how many outfits are there? How would you count them with two loops?
  - **Hint 2:** The outer loop chooses a shirt and the inner loop chooses trousers. Both loops start at 0, because they walk through different lists.
  - **Hint 3:** Let an outer loop visit the shirts and an inner loop visit the trousers. Add 1 when the two colours differ.
- **Starter code:**

  ```js
  function countOutfits(shirts, trousers) {
    // TODO: count the shirt and trousers combinations whose colours are different
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Count Dice Ways

- **Difficulty:** Basic
- **Concepts:** nested loops for two choices, ordered outcomes, targets that cannot be reached
- **Problem description:** You roll two six-sided dice, a red one and a blue one. An outcome is the pair (red value, blue value), so (1, 3) and (3, 1) are **different** outcomes. Write `countDiceWays(target)` that returns how many of the 36 outcomes have a sum equal to `target`. A target that no outcome can reach gives 0.
- **Input:** `target`, a whole number (it may be outside the possible range of sums).
- **Output:** A whole number from 0 to 6.
- **Constraints:** `-100 <= target <= 100`.
- **Example:**

  ```text
  Input:  countDiceWays(7)
  Output: 6
  Input:  countDiceWays(2)
  Output: 1
  Input:  countDiceWays(13)
  Output: 0
  ```

- **Explanation:** A sum of 7 comes from (1, 6), (2, 5), (3, 4), (4, 3), (5, 2) and (6, 1), which is six outcomes. A sum of 2 needs (1, 1) only. A sum of 13 is above the largest possible sum, 12.
- **Hints:**
  - **Hint 1:** Each die can show 1 to 6, and the two dice are independent.
  - **Hint 2:** Loop the red die from 1 to 6, and inside it loop the blue die from 1 to 6. That visits all 36 outcomes.
  - **Hint 3:** Count the trips where the two dice add up to `target`. No special case is needed for impossible targets, because no trip will match.
- **Starter code:**

  ```js
  function countDiceWays(target) {
    // TODO: count the (red, blue) outcomes whose sum equals target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Most Common Digit

- **Difficulty:** Basic
- **Concepts:** an array of ten counters, digit extraction with `% 10`, `do...while`, tie rule
- **Problem description:** Write `mostCommonDigit(number)` that returns the digit (0 to 9) that appears most often in the whole number `number`. If two or more digits tie, return the **smallest** of them. Use an array of ten counters, one per digit, so the digit itself is the slot. The number 0 contains one digit, 0.
- **Input:** `number`, a whole number of at least 0.
- **Output:** A whole number from 0 to 9.
- **Constraints:** `0 <= number <= 1000000000`.
- **Example:**

  ```text
  Input:  mostCommonDigit(1223334)
  Output: 3
  Input:  mostCommonDigit(9090)
  Output: 0
  Input:  mostCommonDigit(0)
  Output: 0
  ```

- **Explanation:** In 1223334 the digit 3 appears three times, more than any other. In 9090 the digits 9 and 0 both appear twice, and the smaller one, 0, wins. The number 0 has one digit, so 0 is the most common.
- **Hints:**
  - **Hint 1:** Ten jars, one per digit. Take the digits off the number one at a time and drop a bean in the matching jar.
  - **Hint 2:** `number % 10` is the last digit and `Math.floor(number / 10)` drops it. A plain `while (remaining > 0)` would skip the number 0, so think about `do...while`, which runs its body once before testing.
  - **Hint 3:** After counting, scan slots 1 to 9 with `counts[slot] > counts[best]`. Strict `>` keeps the smaller digit on a tie.
- **Starter code:**

  ```js
  function mostCommonDigit(number) {
    // TODO: count each digit in an array of ten counters, then find the biggest counter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Count Score Buckets

- **Difficulty:** Basic
- **Concepts:** computing a slot with `Math.floor`, an array of ten counters, ignoring invalid values
- **Problem description:** A teacher groups test scores into ten **buckets** of width ten: slot 0 holds scores 0 to 9, slot 1 holds 10 to 19, and so on up to slot 9, which holds 90 to 100 (the score 100 joins the 90s). Write `countScoreBuckets(scores)` that returns an array of ten counters. Scores below 0 or above 100 are typing mistakes and must be ignored.
- **Input:** `scores`, an array of whole numbers (possibly empty, possibly with invalid values).
- **Output:** An array of ten whole numbers.
- **Constraints:** `0 <= scores.length <= 1000`.
- **Example:**

  ```text
  Input:  countScoreBuckets([5, 12, 19, 100, 95, 90, 150, -3])
  Output: [1, 2, 0, 0, 0, 0, 0, 0, 0, 3]
  Input:  countScoreBuckets([0, 9, 10])
  Output: [2, 1, 0, 0, 0, 0, 0, 0, 0, 0]
  Input:  countScoreBuckets([])
  Output: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  ```

- **Explanation:** In the first call 5 goes to slot 0, 12 and 19 go to slot 1, and 100, 95 and 90 go to slot 9. The values 150 and -3 are ignored. In the second call 0 and 9 share slot 0.
- **Hints:**
  - **Hint 1:** Which slot does 47 belong to? What arithmetic on 47 gives that slot number?
  - **Hint 2:** `Math.floor(score / 10)` gives the slot for 0 to 99. For 100 it would give 10, which is past the end of the array.
  - **Hint 3:** First check that the score is between 0 and 100. The slot is the score divided by 10 and rounded down, but never more than 9, so that 100 joins the 90s. Add 1 to that slot.
- **Starter code:**

  ```js
  function countScoreBuckets(scores) {
    // TODO: return an array of ten counters, one per bucket of width ten
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Count Different Letters

- **Difficulty:** Basic
- **Concepts:** an array of 26 counters, `indexOf` on the alphabet, counting nonzero slots
- **Problem description:** Write `countDifferentLetters(text)` that returns how many **different** letters of the English alphabet appear in `text`, ignoring case. `'Hello'` has four different letters (`h`, `e`, `l`, `o`), although it has five letters in total. Characters that are not letters are ignored. Use an array of 26 counters: slot 0 is `a`, slot 1 is `b`, and so on.
- **Input:** `text`, a string (possibly empty).
- **Output:** A whole number from 0 to 26.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  countDifferentLetters('Hello, World!')
  Output: 7
  Input:  countDifferentLetters('aAaA')
  Output: 1
  Input:  countDifferentLetters('1234 !?')
  Output: 0
  ```

- **Explanation:** `Hello, World!` uses the letters h, e, l, o, w, r and d: seven different letters. In `aAaA` every character is the letter `a`. A text without letters uses none.
- **Hints:**
  - **Hint 1:** You need to know which letters occurred at least once. A counter per letter can tell you.
  - **Hint 2:** `'abcdefghijklmnopqrstuvwxyz'.indexOf(letter)` is the slot for a lower-case letter, and `-1` if the character is not a letter. Build the 26 zeros with a loop and `push(0)`.
  - **Hint 3:** First pass: lower-case each character, find its slot, and if the slot is not `-1`, add 1 to that counter. Second pass: count the slots whose counter is above 0.
- **Starter code:**

  ```js
  function countDifferentLetters(text) {
    // TODO: use 26 counters, then count how many are above zero
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Count Multiples Without a Loop

- **Difficulty:** Intermediate
- **Concepts:** counting by arithmetic, `Math.floor`, multiples up to `n`, subtracting a prefix
- **Problem description:** Problem 01 counted the multiples of `step` between `low` and `high` with a loop. A loop makes one trip per number, which is far too slow when the range holds a trillion numbers. Write `countMultiplesBetween(low, high, step)` with **no loop**. Idea: the multiples of `step` from 1 to `n` number `Math.floor(n / step)`. The multiples between `low` and `high` are those up to `high` minus those that come before `low`.
- **Input:** `low` and `high`, whole numbers; `step`, a whole number.
- **Output:** A whole number: how many numbers from `low` to `high` (both included) are multiples of `step`.
- **Constraints:** `1 <= low <= high <= 1000000000000`, `1 <= step <= 1000000000000`.
- **Example:**

  ```text
  Input:  countMultiplesBetween(1, 10, 3)
  Output: 3
  Input:  countMultiplesBetween(7, 30, 4)
  Output: 6
  Input:  countMultiplesBetween(1, 1000000000, 7)
  Output: 142857142
  ```

- **Explanation:** Up to 30 there are `Math.floor(30 / 4) = 7` multiples of 4. Before 7 (that is, up to 6) there is `Math.floor(6 / 4) = 1`. The difference, 6, counts 8, 12, 16, 20, 24 and 28. The last example is answered instantly, where a loop of a billion trips would be slow.
- **Hints:**
  - **Hint 1:** First count the multiples of `step` from 1 up to some number `n`. Which operation tells you how many times `step` fits into `n`?
  - **Hint 2:** The count from 1 to `high` includes multiples that are smaller than `low`. Which number is the last one that is below `low`?
  - **Hint 3:** Count the multiples up to `high` by floor division, count the multiples up to `low - 1` the same way, and subtract. For `low = 1` the second count is 0.
- **Starter code:**

  ```js
  function countMultiplesBetween(low, high, step) {
    // TODO: no loop. Count the multiples up to high, then remove those below low
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Count Multiples of Three, Five or Seven

- **Difficulty:** Intermediate
- **Concepts:** counting with `||`, counting each overlap once by formula (inclusion and exclusion)
- **Problem description:** Write `countByThreeFiveSeven(limit)` that returns how many numbers from 1 to `limit` are divisible by 3, by 5, or by 7 (a number divisible by several of them counts once). First write the straightforward loop. Then, as a challenge, make it work for `limit` up to one trillion with arithmetic: add the multiples of 3, of 5 and of 7, then **subtract** the numbers you counted twice (multiples of 15, 21 and 35), then **add back** the numbers that were added three times and subtracted three times (multiples of 105).
- **Input:** `limit`, a whole number of at least 0.
- **Output:** A whole number.
- **Constraints:** `0 <= limit <= 100000` for the loop version. The challenge version must also work for `limit` up to `1000000000000`.
- **Example:**

  ```text
  Input:  countByThreeFiveSeven(15)
  Output: 9
  Input:  countByThreeFiveSeven(105)
  Output: 57
  Input:  countByThreeFiveSeven(2)
  Output: 0
  ```

- **Explanation:** Up to 15 the qualifying numbers are 3, 5, 6, 7, 9, 10, 12, 14 and 15, nine in total. Up to 105 the formula gives `35 + 21 + 15 - 7 - 5 - 3 + 1 = 57`.
- **Hints:**
  - **Hint 1:** Adding "multiples of 3" and "multiples of 5" counts 15 twice. How many such doubled numbers are there?
  - **Hint 2:** Multiples of both 3 and 5 are exactly the multiples of 15. Use `Math.floor(limit / 15)` to count them.
  - **Hint 3:** Seven pieces: add the multiples of 3, 5 and 7; subtract the multiples of 15, 21 and 35; add back the multiples of 105. Each piece is `limit` divided by the number, rounded down. Check the result against the loop for small limits.
- **Starter code:**

  ```js
  function countByThreeFiveSeven(limit) {
    // TODO: first a loop; then try the arithmetic version for huge limits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Count Different Values

- **Difficulty:** Intermediate
- **Concepts:** counting an item only the first time it appears, nested loop with an early check, flag created per item
- **Problem description:** The list `[4, 7, 4, 4, 9]` has five items but only three different values. Write `countDifferentValues(items)` that returns the number of different values, using **no objects, sets or sorting**. Count an item only if no earlier position in the list holds the same value, so every value is counted once, at its first appearance. Values are compared with `===`.
- **Input:** `items`, an array of numbers and strings (possibly empty).
- **Output:** A whole number.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  countDifferentValues([4, 7, 4, 4, 9])
  Output: 3
  Input:  countDifferentValues(['a', 'b', 'a', 'c'])
  Output: 3
  Input:  countDifferentValues([])
  Output: 0
  ```

- **Explanation:** In `[4, 7, 4, 4, 9]` the first 4 is new, 7 is new, the next two 4s have already appeared, and 9 is new. That is three first appearances.
- **Hints:**
  - **Hint 1:** For each item, ask a yes-or-no question: "have I seen this value earlier in the list?"
  - **Hint 2:** The question needs its own inner loop over the positions **before** the current one. The yes-or-no answer belongs to one item only, so create it inside the outer loop.
  - **Hint 3:** For each position, start with `seenBefore` set to false and look at all earlier positions, setting it to true if one holds the same value. Count the item when `seenBefore` is still false.
- **Starter code:**

  ```js
  function countDifferentValues(items) {
    // TODO: count each value once, at the first position where it appears
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Count the Loop Trips

- **Difficulty:** Intermediate
- **Concepts:** counting work, predicting before coding, three versions of a pair loop
- **Problem description:** Three loop pairs differ only in where the inner loop starts. In version A the inner index starts at `0`. In version B it starts at `first`. In version C it starts at `first + 1`. Every version runs `first` from 0 to `size - 1` and the inner index up to `size - 1`. **Before you code, predict** how many times the inner body runs for `size = 5` in each version. Then write `countLoopTrips(size)` that runs the three loop pairs and returns `[tripsA, tripsB, tripsC]`, and compare with your predictions.
- **Input:** `size`, a whole number of at least 0.
- **Output:** An array of three whole numbers.
- **Constraints:** `0 <= size <= 300`.
- **Example:**

  ```text
  Input:  countLoopTrips(5)
  Output: [25, 15, 10]
  Input:  countLoopTrips(1)
  Output: [1, 1, 0]
  Input:  countLoopTrips(0)
  Output: [0, 0, 0]
  ```

- **Explanation:** Version A makes `size` trips for every `first`, so `5 * 5 = 25`. Version B makes 5, 4, 3, 2 and 1 trips, so 15. Version C makes 4, 3, 2, 1 and 0 trips, so 10, which is the number of pairs `5 * 4 / 2`. With `size = 1` version C has no second position to pair with.
- **Hints:**
  - **Hint 1:** Count the inner trips for each value of `first` and add them up.
  - **Hint 2:** Use three separate loop pairs and three counters, so the versions cannot disturb each other.
  - **Hint 3:** The totals follow patterns: A is `size * size`, B is `size * (size + 1) / 2`, C is `size * (size - 1) / 2`. Check that your loop counts agree with these formulas for several sizes.
- **Starter code:**

  ```js
  function countLoopTrips(size) {
    // TODO: run the three loop pairs and return [tripsA, tripsB, tripsC]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Count A-Then-B Pairs

- **Difficulty:** Intermediate
- **Concepts:** pairs of positions, from a pairs loop to one pass with a running counter
- **Problem description:** Write `countOrderedPairs(text, firstLetter, secondLetter)` that returns how many pairs of positions `i < j` exist where `text[i]` equals `firstLetter` and `text[j]` equals `secondLetter`. In `'abab'` with `'a'` then `'b'` the pairs of positions are (0, 1), (0, 3) and (2, 3). The two letters may be the same letter. Write the straightforward pairs loop first. As a challenge, solve it in **one pass**: when you meet a `secondLetter`, every `firstLetter` seen so far forms a pair with it.
- **Input:** `text`, a string (possibly empty); `firstLetter` and `secondLetter`, one-character strings.
- **Output:** A whole number.
- **Constraints:** `0 <= text.length <= 2000` for the pairs loop. The challenge version must also handle 100,000 characters.
- **Example:**

  ```text
  Input:  countOrderedPairs('abab', 'a', 'b')
  Output: 3
  Input:  countOrderedPairs('aaa', 'a', 'a')
  Output: 3
  Input:  countOrderedPairs('ba', 'a', 'b')
  Output: 0
  ```

- **Explanation:** In `'abab'`, the first `a` pairs with both later `b` letters, and the second `a` pairs with the last `b`. In `'aaa'` with the same letter twice, the pairs of positions are (0, 1), (0, 2) and (1, 2). In `'ba'` no `a` comes before a `b`.
- **Hints:**
  - **Hint 1:** The straightforward way is the pairs loop from the lesson, with a rule that looks at both letters.
  - **Hint 2:** For the one-pass way, keep a counter `firstSeen` of how many `firstLetter` characters you have passed so far.
  - **Hint 3:** At each character: if it equals `secondLetter`, add `firstSeen` to the answer; **then**, if it equals `firstLetter`, add 1 to `firstSeen`. The order of the two checks matters when the letters are equal.
- **Starter code:**

  ```js
  function countOrderedPairs(text, firstLetter, secondLetter) {
    // TODO: count the position pairs i < j with text[i] = firstLetter and text[j] = secondLetter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Count Peaks

- **Difficulty:** Intermediate
- **Concepts:** comparing an item with both neighbours, loop bounds at the edges
- **Problem description:** A hiking trail is described by the height of the ground at evenly spaced points. A **peak** is a point that is **strictly higher than both** of its neighbours, the point before it and the point after it. The first and last points have only one neighbour, so they are never peaks, and a flat top (two equal highest points side by side) is not a peak. Write `countPeaks(heights)` that returns the number of peaks.
- **Input:** `heights`, an array of whole numbers (possibly empty).
- **Output:** A whole number.
- **Constraints:** `0 <= heights.length <= 10000`.
- **Example:**

  ```text
  Input:  countPeaks([1, 3, 2, 4, 1])
  Output: 2
  Input:  countPeaks([1, 2, 2, 1])
  Output: 0
  Input:  countPeaks([5])
  Output: 0
  ```

- **Explanation:** In `[1, 3, 2, 4, 1]` the 3 is higher than 1 and 2, and the 4 is higher than 2 and 1, so there are two peaks. In `[1, 2, 2, 1]` neither 2 is strictly higher than the other 2. A single point has no neighbours.
- **Hints:**
  - **Hint 1:** Which positions even have two neighbours?
  - **Hint 2:** Loop only over those positions, and compare `heights[index]` with `heights[index - 1]` and with `heights[index + 1]`.
  - **Hint 3:** Loop over the positions that have both neighbours, from index 1 to the second-to-last. Count a position when it is strictly greater than the one before it and the one after it.
- **Starter code:**

  ```js
  function countPeaks(heights) {
    // TODO: count the positions strictly higher than both neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Count Numbers With Exactly K Divisors

- **Difficulty:** Intermediate
- **Concepts:** a counter inside a counter, resetting an inner counter for every item
- **Problem description:** Problem 05 counted the divisors of one number. Now use that idea for every number from 1 to `limit`. Write `countNumbersWithKDivisors(limit, k)` that returns how many numbers in that range have **exactly** `k` divisors. For instance 6 has four divisors (1, 2, 3, 6), and 7 has two. Keep two counters: one for the divisors of the current number, and one for the numbers that qualify.
- **Input:** `limit`, a whole number of at least 1; `k`, a whole number of at least 1.
- **Output:** A whole number.
- **Constraints:** `1 <= limit <= 2000`, `1 <= k <= 100`.
- **Example:**

  ```text
  Input:  countNumbersWithKDivisors(12, 2)
  Output: 5
  Input:  countNumbersWithKDivisors(10, 4)
  Output: 3
  Input:  countNumbersWithKDivisors(1, 1)
  Output: 1
  ```

- **Explanation:** Up to 12 the numbers with exactly two divisors are 2, 3, 5, 7 and 11. Up to 10 the numbers with exactly four divisors are 6 (1, 2, 3, 6), 8 (1, 2, 4, 8) and 10 (1, 2, 5, 10). The number 1 has a single divisor, itself.
- **Hints:**
  - **Hint 1:** There are two questions: how many divisors does *this* number have, and how many numbers had exactly `k` of them.
  - **Hint 2:** The divisor counter belongs to one number only. Where must it be created, so that it starts at 0 for every number?
  - **Hint 3:** Outer loop over `number` from 1 to `limit`. Inside it, create `divisors = 0`, loop `candidate` from 1 to `number` counting those that divide `number`, then compare `divisors` with `k`.
- **Starter code:**

  ```js
  function countNumbersWithKDivisors(limit, k) {
    // TODO: for each number from 1 to limit, count its divisors, then compare with k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Count Inversions

- **Difficulty:** Intermediate
- **Concepts:** counting pairs that are out of order, pair loop with a comparison rule
- **Problem description:** An **inversion** is a pair of positions `i < j` where the earlier value is **larger** than the later value, so the pair is out of order. A sorted list (smallest to largest) has no inversions, and the more scrambled a list is, the more it has. Write `countInversions(numbers)` that returns the number of inversions. Equal values are not an inversion.
- **Input:** `numbers`, an array of whole numbers (possibly empty).
- **Output:** A whole number.
- **Constraints:** `0 <= numbers.length <= 2000`.
- **Example:**

  ```text
  Input:  countInversions([3, 1, 2])
  Output: 2
  Input:  countInversions([1, 2, 3])
  Output: 0
  Input:  countInversions([5, 4, 3, 2, 1])
  Output: 10
  ```

- **Explanation:** In `[3, 1, 2]` the pairs of positions are (3, 1), (3, 2) and (1, 2). The first two are out of order, so the answer is 2. A list sorted in reverse order has every pair out of order, which is `5 * 4 / 2 = 10` pairs for five numbers.
- **Hints:**
  - **Hint 1:** This is a pair-counting problem. What is the rule for one pair?
  - **Hint 2:** Use the pair loop with the inner loop starting at `first + 1`, so that the earlier position is always `first`.
  - **Hint 3:** Count the pair when the earlier value is strictly larger than the later one. Equal values are in order, so they do not count.
- **Starter code:**

  ```js
  function countInversions(numbers) {
    // TODO: count the pairs of positions first < second with numbers[first] > numbers[second]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Count Lattice Points in a Circle

- **Difficulty:** Intermediate
- **Concepts:** counting in a two-dimensional range, nested loops, a distance rule
- **Problem description:** Imagine graph paper with a grid point at every pair of whole numbers `(x, y)`. A circle of radius `r` is centred on the point `(0, 0)`. A grid point is inside the circle or on its edge when `x * x + y * y <= r * r`. Write `countLatticePoints(radius)` that returns how many grid points are inside or on the circle. The centre itself counts.
- **Input:** `radius`, a whole number of at least 0.
- **Output:** A whole number.
- **Constraints:** `0 <= radius <= 300`.
- **Example:**

  ```text
  Input:  countLatticePoints(0)
  Output: 1
  Input:  countLatticePoints(1)
  Output: 5
  Input:  countLatticePoints(2)
  Output: 13
  ```

- **Explanation:** With radius 0 only the centre qualifies. With radius 1 the points are `(0, 0)`, `(1, 0)`, `(-1, 0)`, `(0, 1)` and `(0, -1)`. The corner `(1, 1)` has `1 + 1 = 2`, which is more than `1 * 1`.
- **Hints:**
  - **Hint 1:** Any point inside the circle has `x` and `y` between `-radius` and `radius`. That square of candidates is the universe.
  - **Hint 2:** Two nested loops, each from `-radius` to `radius` inclusive, visit every candidate once.
  - **Hint 3:** Count the point when `x * x + y * y` is at most `radius * radius`. Comparing squares avoids square roots and stays exact for whole numbers.
- **Starter code:**

  ```js
  function countLatticePoints(radius) {
    // TODO: count the whole-number points (x, y) with x*x + y*y <= radius*radius
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Count Numbers With All Different Digits

- **Difficulty:** Intermediate
- **Concepts:** ten digit counters reset for every number, early stop, counting in a range
- **Problem description:** The number 2047 has four different digits. The number 2042 repeats the digit 2. Write `countNumbersWithDistinctDigits(low, high)` that returns how many numbers from `low` to `high` (both included) have **no repeated digit**. For each number use an array of ten counters, one per digit. The counters belong to one number only, so they start at zero for every number. As a small optimisation, stop examining a number as soon as one of its digits repeats.
- **Input:** `low` and `high`, whole numbers with `0 <= low <= high`.
- **Output:** A whole number.
- **Constraints:** `high <= 100000`.
- **Example:**

  ```text
  Input:  countNumbersWithDistinctDigits(1, 20)
  Output: 19
  Input:  countNumbersWithDistinctDigits(10, 100)
  Output: 81
  Input:  countNumbersWithDistinctDigits(11, 11)
  Output: 0
  ```

- **Explanation:** Between 1 and 20 only 11 repeats a digit, so 19 numbers qualify. From 10 to 99 there are 90 numbers, and the nine numbers 11, 22, ..., 99 repeat a digit, leaving 81. The number 100 repeats its zero, so it adds nothing.
- **Hints:**
  - **Hint 1:** Treat the work as two levels: an outer loop over the numbers and an inner loop over the digits of the current number.
  - **Hint 2:** Create the array of ten zeros inside the outer loop, so it is fresh for each number. When a digit's counter reaches 2, that number has a repeat.
  - **Hint 3:** Use `do...while` for the digits so that the number 0 still has one digit. Add the condition `!repeated` to the loop so it stops at the first repeat.
- **Starter code:**

  ```js
  function countNumbersWithDistinctDigits(low, high) {
    // TODO: for each number, use ten digit counters and check that none reaches 2
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Count Subarrays With a Given Sum

- **Difficulty:** Medium
- **Concepts:** counting stretches of neighbouring items, nested loops with a running sum, first optimisation
- **Problem description:** A **subarray** is a non-empty stretch of neighbouring elements, for example `[2, 3]` inside `[1, 2, 3, 4]`. Different positions give different subarrays even when the values look alike. Write `countSubarraysWithSum(numbers, target)` that returns how many subarrays have a sum equal to `target`. The numbers may be negative or zero. Start with three loops (choose the start, choose the end, add the stretch up). As a challenge, avoid re-adding: fix the start, extend the end one step at a time, and keep a running sum.
- **Input:** `numbers`, an array of whole numbers (possibly empty); `target`, a whole number.
- **Output:** A whole number.
- **Constraints:** `0 <= numbers.length <= 200` for the three-loop version. The challenge version must handle 3000 numbers.
- **Example:**

  ```text
  Input:  countSubarraysWithSum([1, 2, 3], 3)
  Output: 2
  Input:  countSubarraysWithSum([1, -1, 1, -1], 0)
  Output: 4
  Input:  countSubarraysWithSum([], 0)
  Output: 0
  ```

- **Explanation:** In `[1, 2, 3]` the subarrays that add up to 3 are `[1, 2]` and `[3]`. In `[1, -1, 1, -1]` the zero-sum subarrays are `[1, -1]` at positions 0 to 1, `[-1, 1]` at 1 to 2, `[1, -1]` at 2 to 3, and the whole array.
- **Hints:**
  - **Hint 1:** A subarray is decided by two positions: where it starts and where it ends, with `start <= end`.
  - **Hint 2:** Loop `start` over all positions and `end` from `start` to the last position. The sum of the stretch is `numbers[start] + ... + numbers[end]`.
  - **Hint 3:** For the faster version, make `sum` a variable that restarts at 0 for each `start` and gains `numbers[end]` each time `end` moves one step. Count whenever `sum === target`.
- **Starter code:**

  ```js
  function countSubarraysWithSum(numbers, target) {
    // TODO: count the stretches of neighbouring numbers whose sum equals target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Count Triangles From Sticks

- **Difficulty:** Medium
- **Concepts:** counting triples, three nested loops with distinct positions, a rule with three parts
- **Problem description:** Three sticks can form a triangle when each stick is **shorter than the other two sticks put together**: `a + b > c`, `a + c > b` and `b + c > a`. If one side exactly equals the other two together, the sticks lie flat and form no triangle. Write `countTriangles(sticks)` that returns how many different choices of three sticks (three different positions in the array) can form a triangle. Two sticks with the same length are still different sticks.
- **Input:** `sticks`, an array of positive whole numbers (possibly with fewer than three items).
- **Output:** A whole number.
- **Constraints:** `0 <= sticks.length <= 100`.
- **Example:**

  ```text
  Input:  countTriangles([2, 3, 4, 5])
  Output: 3
  Input:  countTriangles([1, 1, 2])
  Output: 0
  Input:  countTriangles([5, 5, 5, 5])
  Output: 4
  ```

- **Explanation:** For `[2, 3, 4, 5]` the choices (2, 3, 4), (2, 4, 5) and (3, 4, 5) work. The choice (2, 3, 5) has `2 + 3 = 5`, which is not greater than 5. Four equal sticks give four different choices of three sticks.
- **Hints:**
  - **Hint 1:** Choosing three different positions is a pair loop with one more level.
  - **Hint 2:** Let `first` run over all positions, `second` over the positions after `first`, and `third` over the positions after `second`. Every choice of three positions is then visited once.
  - **Hint 3:** Read the three lengths into `a`, `b` and `c`. Count the triple only if all three inequalities hold.
- **Starter code:**

  ```js
  function countTriangles(sticks) {
    // TODO: count the triples of positions whose lengths satisfy the triangle rule
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Count Pythagorean Triples

- **Difficulty:** Medium
- **Concepts:** counting triples with an equation, three loops, then two loops and a check
- **Problem description:** A **Pythagorean triple** is three whole numbers `a < b < c` with `a * a + b * b = c * c`, such as (3, 4, 5). Write `countPythagoreanTriples(limit)` that returns how many triples have all three numbers between 1 and `limit`. First write three nested loops. As a challenge, use only two loops: for each pair `(a, b)` compute `c` from the equation and test whether it is a whole number that is not above `limit`.
- **Input:** `limit`, a whole number of at least 0.
- **Output:** A whole number.
- **Constraints:** `0 <= limit <= 100` for three loops. The challenge version must handle `limit = 2000`.
- **Example:**

  ```text
  Input:  countPythagoreanTriples(13)
  Output: 3
  Input:  countPythagoreanTriples(5)
  Output: 1
  Input:  countPythagoreanTriples(4)
  Output: 0
  ```

- **Explanation:** Up to 13 the triples are (3, 4, 5), (6, 8, 10) and (5, 12, 13). Up to 5 only (3, 4, 5) fits. Up to 4 no triple fits, since the smallest triple needs a 5.
- **Hints:**
  - **Hint 1:** Choose `a`, then `b` greater than `a`, then `c` greater than `b`. Each loop starts one above the previous one, so each triple is visited once.
  - **Hint 2:** The test is `a * a + b * b === c * c`. Everything stays in whole numbers.
  - **Hint 3:** For the two-loop version, `Math.sqrt(a * a + b * b)` gives a candidate `c`. Round it with `Math.round`, then confirm that `c * c` really equals the sum and that `c <= limit`.
- **Starter code:**

  ```js
  function countPythagoreanTriples(limit) {
    // TODO: count the triples a < b < c <= limit with a*a + b*b === c*c
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Count Rectangles in a Grid

- **Difficulty:** Medium
- **Concepts:** counting by size and number of positions, product rule, nested loops over sizes
- **Problem description:** A grid has `rows` rows and `columns` columns of unit squares. A rectangle is any block of whole squares whose sides follow the grid lines, such as a single square, a 1-by-3 strip, or the whole grid. Squares are rectangles too. Write `countRectangles(rows, columns)` that returns how many different rectangles the grid contains. Count by **size**: for each possible height and width, count how many places that size fits in the grid, and add them up.
- **Input:** `rows` and `columns`, whole numbers of at least 0.
- **Output:** A whole number.
- **Constraints:** `0 <= rows, columns <= 100`.
- **Example:**

  ```text
  Input:  countRectangles(1, 1)
  Output: 1
  Input:  countRectangles(2, 2)
  Output: 9
  Input:  countRectangles(2, 3)
  Output: 18
  ```

- **Explanation:** A 2-by-2 grid holds four 1-by-1 squares, two 1-by-2 strips, two 2-by-1 strips and one 2-by-2 block, which is 9 rectangles. A grid with no rows has no rectangles.
- **Hints:**
  - **Hint 1:** A rectangle of height `h` can start in `rows - h + 1` different rows. Why is that?
  - **Hint 2:** Positions across and down are independent, so the number of places for a `h` by `w` rectangle is the **product** of the two counts.
  - **Hint 3:** Loop the height from 1 to `rows` and the width from 1 to `columns`. Each size adds (places down) times (places across) to the answer.
- **Starter code:**

  ```js
  function countRectangles(rows, columns) {
    // TODO: for every height and width, add the number of positions where that size fits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Count Palindromic Substrings

- **Difficulty:** Medium
- **Concepts:** counting stretches of a string, a helper check inside a pair loop, counting from the centre outwards
- **Problem description:** A **palindrome** reads the same forwards and backwards. A **substring** is a stretch of neighbouring characters. Write `countPalindromicSubstrings(text)` that returns how many substrings of `text` are palindromes. Count by **position**: the substring made of positions 0 to 0 and the one made of positions 1 to 1 are different, even if both are the letter `a`. A single character is a palindrome. Start by checking every stretch. As a challenge, grow palindromes outwards from each possible centre.
- **Input:** `text`, a string (possibly empty).
- **Output:** A whole number.
- **Constraints:** `0 <= text.length <= 100` for checking every stretch. The challenge version must handle 2000 characters.
- **Example:**

  ```text
  Input:  countPalindromicSubstrings('aaa')
  Output: 6
  Input:  countPalindromicSubstrings('abc')
  Output: 3
  Input:  countPalindromicSubstrings('abba')
  Output: 6
  ```

- **Explanation:** In `'aaa'` the palindromes are `a` three times (by position), `aa` twice and `aaa` once: six in total. In `'abc'` only the single letters count. In `'abba'` they are `a`, `b`, `b`, `a`, `bb` and `abba`.
- **Hints:**
  - **Hint 1:** A substring is decided by its start and end positions, as in Problem 41. What check decides whether it is a palindrome?
  - **Hint 2:** Compare the first and last characters, then the second and second-to-last, moving inwards until the two positions meet.
  - **Hint 3:** For the faster idea, every palindrome has a centre: a character (odd length) or the gap between two characters (even length). From each centre, widen one step at a time while the two end characters match, and count every step.
- **Starter code:**

  ```js
  function countPalindromicSubstrings(text) {
    // TODO: count the stretches of text that read the same in both directions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Count Trailing Zeros of a Factorial

- **Difficulty:** Medium
- **Concepts:** counting factors, counting without building the big number, summing floor divisions
- **Problem description:** The **factorial** `n!` is `1 * 2 * 3 * ... * n`. For example `5! = 120` ends in one zero and `10! = 3628800` ends in two zeros. Each trailing zero comes from a factor 10, which is `2 * 5`. The product always has more factors of 2 than of 5, so the number of trailing zeros equals the number of factors of 5 in `1 * 2 * ... * n`. The number 25 counts twice, because `25 = 5 * 5`. Write `countFactorialTrailingZeros(n)` that returns the number of trailing zeros of `n!` **without computing `n!`**, which would be far too large. First count the factors of 5 number by number. As a challenge, handle `n` up to a trillion.
- **Input:** `n`, a whole number of at least 0.
- **Output:** A whole number.
- **Constraints:** `0 <= n <= 100000` for the first version; the challenge version must handle `n` up to `1000000000000`.
- **Example:**

  ```text
  Input:  countFactorialTrailingZeros(5)
  Output: 1
  Input:  countFactorialTrailingZeros(25)
  Output: 6
  Input:  countFactorialTrailingZeros(4)
  Output: 0
  ```

- **Explanation:** Up to 25 the numbers 5, 10, 15 and 20 each hold one factor of 5 and 25 holds two, so `25!` ends in `4 + 2 = 6` zeros. Up to 4 there is no factor of 5.
- **Hints:**
  - **Hint 1:** How many times does 5 divide 25? How many times does it divide 10?
  - **Hint 2:** For each number from 1 to `n`, keep dividing a copy of it by 5 while the remainder is 0, and count the divisions.
  - **Hint 3:** For the challenge: `Math.floor(n / 5)` numbers hold at least one 5, `Math.floor(n / 25)` hold at least two, `Math.floor(n / 125)` hold at least three, and so on. Add the terms while the divisor does not exceed `n`.
- **Starter code:**

  ```js
  function countFactorialTrailingZeros(n) {
    // TODO: count the factors of 5 in 1 * 2 * ... * n, without computing n!
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Count Ways to Make Change

- **Difficulty:** Medium
- **Concepts:** combinations by nested loops, a last choice that is forced, avoiding double counting by order
- **Problem description:** A shop has unlimited coins worth 1, 2, 5 and 10. In how many different ways can `amount` be paid? Only **how many of each coin** matters, not the order: `2 + 2 + 1` and `1 + 2 + 2` are the same way. Write `countChangeWays(amount)` that returns the number of ways. Do not try to list the ways; count them with nested loops over how many 10-coins, 5-coins and 2-coins are used. Once those are chosen, the rest of the amount must be paid in 1-coins, so exactly one way remains for the 1-coins.
- **Input:** `amount`, a whole number of at least 0.
- **Output:** A whole number.
- **Constraints:** `0 <= amount <= 1000`.
- **Example:**

  ```text
  Input:  countChangeWays(5)
  Output: 4
  Input:  countChangeWays(10)
  Output: 11
  Input:  countChangeWays(0)
  Output: 1
  ```

- **Explanation:** The ways to pay 5 are: five 1-coins; two 2-coins and one 1-coin; one 2-coin and three 1-coins; one 5-coin. That is four ways. There is exactly one way to pay nothing: use no coins.
- **Hints:**
  - **Hint 1:** Decide how many 10-coins to use. For each such choice, decide how many 5-coins. Then decide how many 2-coins.
  - **Hint 2:** A choice is possible only while the total value of the chosen coins does not go above `amount`. Use that as the loop condition.
  - **Hint 3:** Each valid triple (number of 10s, 5s, 2s) is exactly one way, because the 1-coins fill the remainder. Add 1 to the counter in the innermost loop.
- **Starter code:**

  ```js
  function countChangeWays(amount) {
    // TODO: count the choices of tens, fives and twos whose value is at most amount
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Count Equal Pairs by Sorting

- **Difficulty:** Medium
- **Concepts:** counting equal pairs, sorting a copy, counting from the lengths of runs
- **Problem description:** Write `countEqualPairs(items)` that returns the number of pairs of positions `i < j` with `items[i] === items[j]`. In `[1, 2, 1, 1]` the three 1s form three pairs. First write the straightforward pairs loop. As a challenge, handle 100,000 numbers: sort a **copy** of the array so that equal values sit side by side, then walk along it. Each item that extends a run of equal values pairs with every earlier item of that run. The original array must not be changed.
- **Input:** `items`, an array of whole numbers (possibly empty).
- **Output:** A whole number.
- **Constraints:** `0 <= items.length <= 1000` for the pairs loop; the challenge version must handle 100000 items.
- **Example:**

  ```text
  Input:  countEqualPairs([1, 2, 1, 1])
  Output: 3
  Input:  countEqualPairs([3, 1, 3, 1])
  Output: 2
  Input:  countEqualPairs([1, 2, 3])
  Output: 0
  ```

- **Explanation:** In `[3, 1, 3, 1]` the two 3s form one pair and the two 1s form one pair. In `[1, 2, 1, 1]` the pairs of positions are (0, 2), (0, 3) and (2, 3). A run of `r` equal values makes `r * (r - 1) / 2` pairs.
- **Hints:**
  - **Hint 1:** The first idea is the pair loop from Problem 25, with the rule `items[first] === items[second]`.
  - **Hint 2:** After sorting, equal values form **runs**. Make the copy with `items.slice()` and sort it with `(a, b) => a - b`, because the default sort compares numbers as text.
  - **Hint 3:** Walk through the sorted copy with a `runLength` that restarts at 1 when the value changes and grows by 1 when it repeats. Each item adds `runLength - 1` pairs.
- **Starter code:**

  ```js
  function countEqualPairs(items) {
    // TODO: count the pairs of positions that hold equal values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Count Pairs Divisible by K

- **Difficulty:** Medium
- **Concepts:** remainder counters in an array of size `k`, pairing complementary remainders
- **Problem description:** Write `countPairsDivisibleBy(numbers, k)` that returns how many pairs of positions `i < j` have a **sum divisible by `k`**, meaning `(numbers[i] + numbers[j]) % k === 0`. First write the pairs loop. As a challenge, handle 100,000 numbers with an array of `k` counters, where slot `r` counts the numbers whose remainder after dividing by `k` is `r`. Two numbers add up to a multiple of `k` exactly when their remainders are `0` and `0`, or `r` and `k - r`.
- **Input:** `numbers`, an array of whole numbers of at least 0 (possibly empty); `k`, a whole number of at least 1.
- **Output:** A whole number.
- **Constraints:** `0 <= numbers.length <= 1000` for the pairs loop; the challenge version must handle 100000 numbers. `1 <= k <= 100`.
- **Example:**

  ```text
  Input:  countPairsDivisibleBy([1, 2, 3, 4, 5], 3)
  Output: 4
  Input:  countPairsDivisibleBy([5, 10, 15], 5)
  Output: 3
  Input:  countPairsDivisibleBy([1, 2], 5)
  Output: 0
  ```

- **Explanation:** In `[1, 2, 3, 4, 5]` with `k = 3` the sums 1+2, 1+5, 4+2 and 4+5 are 3, 6, 6 and 9, all divisible by 3. In `[5, 10, 15]` every number has remainder 0, and every pair of them has a sum divisible by 5.
- **Hints:**
  - **Hint 1:** The straightforward version is the pair loop with the rule `(numbers[first] + numbers[second]) % k === 0`.
  - **Hint 2:** Count how many numbers have each remainder. A remainder `r` pairs with remainder `k - r`, and the pairs between two different groups number `groupSize1 * groupSize2`.
  - **Hint 3:** Two groups pair **within** themselves when `r` is 0, or when `r * 2 === k`. A group of `c` numbers has `c * (c - 1) / 2` pairs inside it.
- **Starter code:**

  ```js
  function countPairsDivisibleBy(numbers, k) {
    // TODO: count the pairs whose sum is divisible by k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Build a Text Report

- **Difficulty:** Medium
- **Concepts:** words, vowels, consonants, a 26-slot counter array and a most-common scan in one pass
- **Problem description:** Write `makeTextReport(text)` that returns an object with five properties, computed in one loop over the text plus one scan of the counters. `words` is the number of words. `vowels` and `consonants` count the letters `a` to `z` in either case (the vowels are `a, e, i, o, u`). `differentLetters` is how many different letters appear. `mostCommonLetter` is the lower-case letter that appears most often (a tie goes to the alphabetically earlier letter), or `''` when the text has no letters. Characters that are not letters or spaces are ignored.
- **Input:** `text`, a string of ordinary English letters, digits, spaces and punctuation (possibly empty).
- **Output:** An object `{ words, vowels, consonants, differentLetters, mostCommonLetter }`.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  makeTextReport('Hello, World!')
  Output: { words: 2, vowels: 3, consonants: 7, differentLetters: 7, mostCommonLetter: 'l' }
  Input:  makeTextReport('  A  a  ')
  Output: { words: 2, vowels: 2, consonants: 0, differentLetters: 1, mostCommonLetter: 'a' }
  Input:  makeTextReport('')
  Output: { words: 0, vowels: 0, consonants: 0, differentLetters: 0, mostCommonLetter: '' }
  ```

- **Explanation:** `Hello, World!` has the letters h, e, l, l, o, w, o, r, l, d: three vowels (`e`, `o`, `o`), seven consonants, seven different letters, and `l` three times. The text `'  A  a  '` has two words, each a single vowel.
- **Hints:**
  - **Hint 1:** Break the report into small counts you already know: word beginnings (Problem 21), letter slots (Problem 30) and the most-common scan (Problem 28).
  - **Hint 2:** In one loop, update `words` for word beginnings, and for each letter update its slot counter, the total of letters, and the vowel total.
  - **Hint 3:** `consonants` is the number of letters minus the number of vowels. After the loop, scan the 26 counters: count the nonzero ones and track the slot with the strictly largest count.
- **Starter code:**

  ```js
  function makeTextReport(text) {
    // TODO: return { words, vowels, consonants, differentLetters, mostCommonLetter }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can say the universe, the rule and the starting value for any "how many" question.
- [ ] I can count in a range with the correct end points, and check the count with `b - a + 1` or `Math.floor(n / k)`.
- [ ] I can tally several categories in one pass and verify that the counters add up to the number of items.
- [ ] I can build an array of counters, turn an item into a slot, and find the most common, the least common and the number of different items.
- [ ] I can state and apply a tie rule.
- [ ] I can count pairs with the inner loop starting at `first + 1`, and say how many pairs `n` items have.
- [ ] I can count combinations with nested loops and explain the product rule.
- [ ] I can count words by counting beginnings, not spaces.
- [ ] I can write a counting loop first and then look for a formula or a single-pass version.
- [ ] I can test a counting function on an empty input, a one-item input and a tiny input counted by hand.

## Solutions and Explanations

### Solution 01: Count Multiples in a Range

```js
const assert = require('node:assert/strict');

function countMultiplesInRange(low, high, step) {
  let count = 0;
  for (let number = low; number <= high; number += 1) {
    if (number % step === 0) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countMultiplesInRange(1, 10, 3), 3);
assert.equal(countMultiplesInRange(7, 9, 5), 0);
assert.equal(countMultiplesInRange(5, 5, 5), 1);
assert.equal(countMultiplesInRange(10, 40, 10), 4); // additional test: both ends are multiples
console.log('Solution 01: all tests passed');
```

**Approach:** The universe is every number from `low` to `high`, the rule is "the remainder after dividing by `step` is 0", and the counter starts at 0. The loop uses `<=` so that `high` itself is tested. The counter goes up only when the rule says yes.

**Dry run:** Input `countMultiplesInRange(4, 10, 3)`.

| Step | number | number % 3 | counted? | count after |
|---|---|---|---|---|
| 1 | 4 | 1 | no | 0 |
| 2 | 5 | 2 | no | 0 |
| 3 | 6 | 0 | yes | 1 |
| 4 | 7 | 1 | no | 1 |
| 5 | 8 | 2 | no | 1 |
| 6 | 9 | 0 | yes | 2 |
| 7 | 10 | 1 | no | 2 |

**Time complexity:** O(n), where n is the number of values from `low` to `high` (`high - low + 1`). Each is tested once.

**Space complexity:** O(1) auxiliary. Only `count` and `number` are used.

**Edge cases:** `low === high` runs the loop exactly once. A range with no multiple leaves the counter at its starting 0. Both ends are included, so a multiple at either end counts.

**Additional test:** `countMultiplesInRange(10, 40, 10)` is `4` (10, 20, 30, 40), also asserted above.

### Solution 02: Count One Letter

```js
const assert = require('node:assert/strict');

function countLetterInText(text, letter) {
  let count = 0;
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === letter) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countLetterInText('banana', 'a'), 3);
assert.equal(countLetterInText('Banana', 'b'), 0);
assert.equal(countLetterInText('', 'x'), 0);
assert.equal(countLetterInText('Mississippi', 's'), 4); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** Walk along the string one position at a time. Compare the character at that position with `letter` using `===`, which treats `'B'` and `'b'` as different. Add one to the counter for each match.

**Dry run:** Input `countLetterInText('banana', 'a')`.

| index | text[index] | equals 'a'? | count after |
|---|---|---|---|
| 0 | b | no | 0 |
| 1 | a | yes | 1 |
| 2 | n | no | 1 |
| 3 | a | yes | 2 |
| 4 | n | no | 2 |
| 5 | a | yes | 3 |

**Time complexity:** O(n), where n is `text.length`. One comparison per character.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text never enters the loop, so the answer is 0. Case matters because `'B' === 'b'` is `false`.

**Additional test:** `countLetterInText('Mississippi', 's')` is `4` (also asserted above).

### Solution 03: Count the Vowels

```js
const assert = require('node:assert/strict');

function countVowels(text) {
  const vowels = 'aeiou';
  let count = 0;
  for (let index = 0; index < text.length; index += 1) {
    const letter = text[index].toLowerCase();
    if (vowels.includes(letter)) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countVowels('Education'), 5);
assert.equal(countVowels('rhythm'), 0);
assert.equal(countVowels('AEIOU aeiou'), 10);
assert.equal(countVowels(''), 0);
assert.equal(countVowels('Why? Yes!'), 1); // additional test: y is not a vowel, punctuation is ignored
console.log('Solution 03: all tests passed');
```

**Approach:** Convert each character to lower case first, so a capital vowel is treated like a small one. Then ask whether the string `'aeiou'` contains that character. One `includes` call replaces five `||` comparisons, and it is `false` for spaces, digits and punctuation.

**Dry run:** Input `countVowels('Oak Tree')`.

| index | text[index] | lower case | vowel? | count after |
|---|---|---|---|---|
| 0 | O | o | yes | 1 |
| 1 | a | a | yes | 2 |
| 2 | k | k | no | 2 |
| 3 | (space) | (space) | no | 2 |
| 4 | T | t | no | 2 |
| 5 | r | r | no | 2 |
| 6 | e | e | yes | 3 |
| 7 | e | e | yes | 4 |

**Time complexity:** O(n), where n is `text.length`. Each `includes` searches a string of 5 characters, which is a constant amount of work.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text gives 0. Capital vowels count because of `toLowerCase()`. The letter `y` and punctuation do not count.

**Additional test:** `countVowels('Why? Yes!')` is `1` (only the `e`), also asserted above.

### Solution 04: Count Passing Scores

```js
const assert = require('node:assert/strict');

function countPassingScores(scores, passMark) {
  let passing = 0;
  for (let index = 0; index < scores.length; index += 1) {
    if (scores[index] >= passMark) {
      passing += 1;
    }
  }
  return passing;
}

assert.equal(countPassingScores([40, 55, 70, 55], 55), 3);
assert.equal(countPassingScores([10, 20], 50), 0);
assert.equal(countPassingScores([], 50), 0);
assert.equal(countPassingScores([100, 100, 0], 0), 3); // additional test: a pass mark of 0 lets everyone pass
console.log('Solution 04: all tests passed');
```

**Approach:** The universe is the array, the rule is `score >= passMark`, and the counter starts at 0. `>=` makes a score equal to the pass mark count as passing.

**Dry run:** Input `countPassingScores([40, 55, 70, 55], 55)`.

| index | scores[index] | at least 55? | passing after |
|---|---|---|---|
| 0 | 40 | no | 0 |
| 1 | 55 | yes | 1 |
| 2 | 70 | yes | 2 |
| 3 | 55 | yes | 3 |

**Time complexity:** O(n), where n is `scores.length`.

**Space complexity:** O(1) auxiliary, because the counter is a single number however long the array is.

**Edge cases:** An empty array returns 0. A score exactly equal to the pass mark counts. A pass mark of 0 counts every score.

**Additional test:** `countPassingScores([100, 100, 0], 0)` is `3` (also asserted above).

### Solution 05: Count the Divisors

```js
const assert = require('node:assert/strict');

function countDivisorsOf(n) {
  let divisors = 0;
  for (let candidate = 1; candidate <= n; candidate += 1) {
    if (n % candidate === 0) {
      divisors += 1;
    }
  }
  return divisors;
}

assert.equal(countDivisorsOf(12), 6);
assert.equal(countDivisorsOf(13), 2);
assert.equal(countDivisorsOf(1), 1);
assert.equal(countDivisorsOf(36), 9); // additional test: a perfect square has an odd number of divisors
console.log('Solution 05: all tests passed');
```

**Approach:** Every divisor of `n` lies between 1 and `n`. Test each candidate with `n % candidate === 0` and count the ones that divide evenly. The loop ends at `n` inclusive, because `n` divides itself.

**Dry run:** Input `countDivisorsOf(6)`.

| candidate | 6 % candidate | divides? | divisors after |
|---|---|---|---|
| 1 | 0 | yes | 1 |
| 2 | 0 | yes | 2 |
| 3 | 0 | yes | 3 |
| 4 | 2 | no | 3 |
| 5 | 1 | no | 3 |
| 6 | 0 | yes | 4 |

**Time complexity:** O(n), one remainder test per candidate. Faster ways exist and are explored later, in the topic on factors.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` has one divisor (itself). A number whose only divisors are 1 and itself returns 2.

**Additional test:** `countDivisorsOf(36)` is `9` (1, 2, 3, 4, 6, 9, 12, 18, 36), also asserted above.

### Solution 06: Count Words With Single Spaces

```js
const assert = require('node:assert/strict');

function countSimpleWords(sentence) {
  if (sentence.length === 0) {
    return 0;
  }
  let spaces = 0;
  for (let index = 0; index < sentence.length; index += 1) {
    if (sentence[index] === ' ') {
      spaces += 1;
    }
  }
  return spaces + 1;
}

assert.equal(countSimpleWords('the quick brown fox'), 4);
assert.equal(countSimpleWords('hello'), 1);
assert.equal(countSimpleWords(''), 0);
assert.equal(countSimpleWords('a b'), 2); // additional test: the smallest sentence with a space
console.log('Solution 06: all tests passed');
```

**Approach:** In a tidy sentence every space sits between two words, so there is one more word than there are spaces. Count the spaces, add one, and handle the empty string first because it has no words even though it has no spaces. This shortcut only works under the tidy-spacing promise. Problem 21 shows what to do without it.

**Dry run:** Input `countSimpleWords('a bc d')`.

| index | sentence[index] | space? | spaces after |
|---|---|---|---|
| 0 | a | no | 0 |
| 1 | (space) | yes | 1 |
| 2 | b | no | 1 |
| 3 | c | no | 1 |
| 4 | (space) | yes | 2 |
| 5 | d | no | 2 |

The loop ends with `spaces = 2`, so the function returns `2 + 1 = 3`.

**Time complexity:** O(n), where n is `sentence.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty string returns 0 before the loop. A single word has no space and returns 1.

**Additional test:** `countSimpleWords('a b')` is `2` (also asserted above).

### Solution 07: Count a Value in an Array

```js
const assert = require('node:assert/strict');

function countValueInArray(items, target) {
  let count = 0;
  for (let index = 0; index < items.length; index += 1) {
    if (items[index] === target) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countValueInArray([1, '1', 1, 2], 1), 2);
assert.equal(countValueInArray(['a', 'b', 'a'], 'a'), 2);
assert.equal(countValueInArray([], 5), 0);
assert.equal(countValueInArray([0, '', false, 0], 0), 2); // additional test: look-alike values do not match
console.log('Solution 07: all tests passed');
```

**Approach:** The same loop as counting a letter in a string, with an array as the universe. `===` compares both type and value, so `'1'`, `0` and `''` do not match a number `1` unless they are the same type and value.

**Dry run:** Input `countValueInArray([1, '1', 1, 2], 1)`.

| index | items[index] | `=== 1`? | count after |
|---|---|---|---|
| 0 | 1 | yes | 1 |
| 1 | '1' (text) | no, different type | 1 |
| 2 | 1 | yes | 2 |
| 3 | 2 | no | 2 |

**Time complexity:** O(n), where n is `items.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0. Values that look alike but have different types (`0`, `''` and `false`) are not equal to each other under `===`.

**Additional test:** `countValueInArray([0, '', false, 0], 0)` is `2` (also asserted above): only the two real zeros match.

### Solution 08: Count the Consonants

```js
const assert = require('node:assert/strict');

function countConsonants(text) {
  let count = 0;
  for (let index = 0; index < text.length; index += 1) {
    const letter = text[index].toLowerCase();
    const isLetter = letter >= 'a' && letter <= 'z';
    if (isLetter && !'aeiou'.includes(letter)) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countConsonants('Hello, World!'), 7);
assert.equal(countConsonants('AEIOU'), 0);
assert.equal(countConsonants('123 !?'), 0);
assert.equal(countConsonants(''), 0);
assert.equal(countConsonants('Rhythm & Blues 2'), 9); // additional test: y counts as a consonant
console.log('Solution 08: all tests passed');
```

**Approach:** A consonant must pass two tests: it is a letter, and it is not a vowel. After converting to lower case, a single character is a letter when it falls between `'a'` and `'z'` in alphabetical order. Without the letter test, spaces and digits would be counted because they are "not a vowel".

**Dry run:** Input `countConsonants('Hi, Bo!')`.

| index | letter (lower case) | is a letter? | vowel? | count after |
|---|---|---|---|---|
| 0 | h | yes | no | 1 |
| 1 | i | yes | yes | 1 |
| 2 | , | no | | 1 |
| 3 | (space) | no | | 1 |
| 4 | b | yes | no | 2 |
| 5 | o | yes | yes | 2 |
| 6 | ! | no | | 2 |

**Time complexity:** O(n), where n is `text.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text, only vowels, and text without letters all return 0. The input contains only ordinary English letters, so accented letters are not considered.

**Additional test:** `countConsonants('Rhythm & Blues 2')` is `9` (also asserted above): `R h y t h m` is six, and `B l s` is three.

### Solution 09: Count Multiples of Three or Five

```js
const assert = require('node:assert/strict');

function countThreeOrFive(limit) {
  let count = 0;
  for (let number = 1; number <= limit; number += 1) {
    if (number % 3 === 0 || number % 5 === 0) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countThreeOrFive(15), 7);
assert.equal(countThreeOrFive(2), 0);
assert.equal(countThreeOrFive(0), 0);
assert.equal(countThreeOrFive(30), 14); // additional test: 15 and 30 are each counted once
console.log('Solution 09: all tests passed');
```

**Approach:** Ask one question per number: "is it a multiple of 3 or a multiple of 5?". The `||` answers yes if either test is true, and the single `count += 1` runs at most once per number. Two separate `if` lines would count 15 twice.

**Dry run:** Input `countThreeOrFive(7)`.

| number | `% 3 === 0` | `% 5 === 0` | counted? | count after |
|---|---|---|---|---|
| 1 | no | no | no | 0 |
| 2 | no | no | no | 0 |
| 3 | yes | no | yes | 1 |
| 4 | no | no | no | 1 |
| 5 | no | yes | yes | 2 |
| 6 | yes | no | yes | 3 |
| 7 | no | no | no | 3 |

**Time complexity:** O(n), where n is `limit`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `limit` of 0, 1 or 2 returns 0. A number that is a multiple of both (15, 30) counts once. Problem 32 looks for a faster way to do this for very large limits.

**Additional test:** `countThreeOrFive(30)` is `14`: ten multiples of 3, six of 5, and two (15 and 30) in both, so `10 + 6 - 2 = 14`.

### Solution 10: Count Negative, Zero and Positive

```js
const assert = require('node:assert/strict');

function countSigns(numbers) {
  let negatives = 0;
  let zeros = 0;
  let positives = 0;

  for (let index = 0; index < numbers.length; index += 1) {
    const value = numbers[index];
    if (value < 0) {
      negatives += 1;
    } else if (value === 0) {
      zeros += 1;
    } else {
      positives += 1;
    }
  }
  return [negatives, zeros, positives];
}

assert.deepEqual(countSigns([3, -1, 0, 8, -5, 0, 2]), [2, 2, 3]);
assert.deepEqual(countSigns([]), [0, 0, 0]);
assert.deepEqual(countSigns([-4]), [1, 0, 0]);
assert.deepEqual(countSigns([0, 0, 0]), [0, 3, 0]); // additional test: all zeros
console.log('Solution 10: all tests passed');
```

**Approach:** Three clickers, one pass. The `if / else if / else` chain files every number under exactly one counter, so the three counters must add up to `numbers.length`. The function returns the counters together in an array because a function can return only one value.

**Dry run:** Input `countSigns([3, -1, 0, 8, -5])`.

| index | value | category | negatives | zeros | positives |
|---|---|---|---|---|---|
| start | | | 0 | 0 | 0 |
| 0 | 3 | positive | 0 | 0 | 1 |
| 1 | -1 | negative | 1 | 0 | 1 |
| 2 | 0 | zero | 1 | 1 | 1 |
| 3 | 8 | positive | 1 | 1 | 2 |
| 4 | -5 | negative | 2 | 1 | 2 |

The counters add up to 5, the number of values.

**Time complexity:** O(n), where n is `numbers.length`.

**Space complexity:** O(1) auxiliary: three counters, plus an output array that always has three items.

**Edge cases:** An empty array returns `[0, 0, 0]`. Zero belongs to neither the negatives nor the positives, which is why it needs its own branch.

**Additional test:** `countSigns([0, 0, 0])` is `[0, 3, 0]` (also asserted above).

### Solution 11: Rock Paper Scissors Tally

```js
const assert = require('node:assert/strict');

function tallyRounds(firstMoves, secondMoves) {
  let firstWins = 0;
  let secondWins = 0;
  let ties = 0;

  for (let round = 0; round < firstMoves.length; round += 1) {
    const first = firstMoves[round];
    const second = secondMoves[round];
    const firstBeatsSecond =
      (first === 'R' && second === 'S') ||
      (first === 'S' && second === 'P') ||
      (first === 'P' && second === 'R');

    if (first === second) {
      ties += 1;
    } else if (firstBeatsSecond) {
      firstWins += 1;
    } else {
      secondWins += 1;
    }
  }
  return [firstWins, secondWins, ties];
}

assert.deepEqual(tallyRounds(['R', 'P', 'S'], ['S', 'P', 'R']), [1, 1, 1]);
assert.deepEqual(tallyRounds(['R', 'R'], ['S', 'S']), [2, 0, 0]);
assert.deepEqual(tallyRounds([], []), [0, 0, 0]);
assert.deepEqual(tallyRounds(['P', 'S', 'R', 'R'], ['R', 'R', 'R', 'P']), [1, 2, 1]); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** Three counters, one pass, one outcome per round. A tie is checked first. If it is not a tie and the first move is one of the three winning combinations, the first player wins. Every other case must be a win for the second player, so the final `else` needs no test of its own.

**Dry run:** Input `tallyRounds(['R', 'P', 'S'], ['S', 'P', 'R'])`.

| round | first | second | outcome | firstWins | secondWins | ties |
|---|---|---|---|---|---|---|
| 0 | R | S | rock beats scissors | 1 | 0 | 0 |
| 1 | P | P | same move | 1 | 0 | 1 |
| 2 | S | R | rock beats scissors, so second wins | 1 | 1 | 1 |

The three counters add up to 3, the number of rounds.

**Time complexity:** O(n), where n is the number of rounds.

**Space complexity:** O(1) auxiliary: three counters, and an output array of three items.

**Edge cases:** Empty arrays give `[0, 0, 0]`. If every round is a tie, only the last counter grows.

**Additional test:** `['P','S','R','R']` against `['R','R','R','P']` gives `[1, 2, 1]` (also asserted above).

### Solution 12: Count Grade Bands

```js
const assert = require('node:assert/strict');

function countGradeBands(scores) {
  let a = 0;
  let b = 0;
  let c = 0;
  let d = 0;
  let f = 0;

  for (let index = 0; index < scores.length; index += 1) {
    const score = scores[index];
    if (score >= 90) {
      a += 1;
    } else if (score >= 80) {
      b += 1;
    } else if (score >= 70) {
      c += 1;
    } else if (score >= 60) {
      d += 1;
    } else {
      f += 1;
    }
  }
  return [a, b, c, d, f];
}

assert.deepEqual(countGradeBands([95, 82, 70, 59, 100, 60]), [2, 1, 1, 1, 1]);
assert.deepEqual(countGradeBands([90, 89]), [1, 1, 0, 0, 0]);
assert.deepEqual(countGradeBands([]), [0, 0, 0, 0, 0]);
assert.deepEqual(countGradeBands([0, 59, 60]), [0, 0, 0, 1, 2]); // additional test: edges of the lowest bands
console.log('Solution 12: all tests passed');
```

**Approach:** Test from the highest band downward. A score that fails `>= 90` is already known to be below 90, so the next test only needs its own lower limit. Because the chain stops at the first true test, each score is counted in exactly one band.

**Dry run:** Input `countGradeBands([95, 82, 70, 59, 100, 60])`.

| score | band | a | b | c | d | f |
|---|---|---|---|---|---|---|
| 95 | A | 1 | 0 | 0 | 0 | 0 |
| 82 | B | 1 | 1 | 0 | 0 | 0 |
| 70 | C | 1 | 1 | 1 | 0 | 0 |
| 59 | F | 1 | 1 | 1 | 0 | 1 |
| 100 | A | 2 | 1 | 1 | 0 | 1 |
| 60 | D | 2 | 1 | 1 | 1 | 1 |

The counters add up to 6, the number of scores.

**Time complexity:** O(n), where n is `scores.length`. At most four comparisons per score.

**Space complexity:** O(1) auxiliary: five counters.

**Edge cases:** An empty array gives five zeros. The scores 90, 80, 70 and 60 belong to the **higher** band because the tests use `>=`. A score of 0 is an `F`.

**Additional test:** `countGradeBands([0, 59, 60])` is `[0, 0, 0, 1, 2]` (also asserted above).

### Solution 13: Fix the Range Counter

```js
const assert = require('node:assert/strict');

function countIntegersBetween(start, end) {
  // The loop must visit `end` too, so the condition is <=, not <.
  let count = 0;
  for (let number = start; number <= end; number += 1) {
    count += 1;
  }
  return count;
}

assert.equal(countIntegersBetween(5, 9), 5);
assert.equal(countIntegersBetween(3, 3), 1);
assert.equal(countIntegersBetween(9, 5), 0);
assert.equal(countIntegersBetween(-2, 2), 5); // additional test: a range that crosses zero
console.log('Solution 13: all tests passed');
```

**Approach:** The broken loop used `number < end`, which stops before `end` and therefore visits `end - start` numbers instead of `end - start + 1`. This is the fence-post error: counting the gaps between posts instead of the posts. Changing `<` to `<=` makes the loop visit both end points. When `start` is bigger than `end` the condition is false at once and the counter stays `0`.

**Dry run:** Input `countIntegersBetween(5, 9)`.

| number | `number <= 9`? | count after |
|---|---|---|
| 5 | yes | 1 |
| 6 | yes | 2 |
| 7 | yes | 3 |
| 8 | yes | 4 |
| 9 | yes | 5 |
| 10 | no, the loop stops | 5 |

The buggy version stopped after 8 with a count of 4.

**Time complexity:** O(n), where n is the count of numbers in the range. (The formula `end - start + 1`, with `0` when it is negative, gives the same answer in O(1).)

**Space complexity:** O(1) auxiliary.

**Edge cases:** `start === end` counts 1. A backwards range counts 0. Negative numbers work because `+= 1` moves upward from any start.

**Additional test:** `countIntegersBetween(-2, 2)` is `5` (-2, -1, 0, 1, 2), also asserted above.

### Solution 14: Count Differing Positions

```js
const assert = require('node:assert/strict');

function countDifferingPositions(first, second) {
  let differences = 0;
  for (let index = 0; index < first.length; index += 1) {
    if (first[index] !== second[index]) {
      differences += 1;
    }
  }
  return differences;
}

assert.equal(countDifferingPositions('karolin', 'kathrin'), 3);
assert.equal(countDifferingPositions('abc', 'abc'), 0);
assert.equal(countDifferingPositions('', ''), 0);
assert.equal(countDifferingPositions('aaa', 'bbb'), 3); // additional test: every position differs
console.log('Solution 14: all tests passed');
```

**Approach:** The strings have equal length, so one index can read the same position in both. Every position where the two characters are different adds one to the counter.

**Dry run:** Input `countDifferingPositions('karolin', 'kathrin')`.

| index | first[index] | second[index] | differ? | differences after |
|---|---|---|---|---|
| 0 | k | k | no | 0 |
| 1 | a | a | no | 0 |
| 2 | r | t | yes | 1 |
| 3 | o | h | yes | 2 |
| 4 | l | r | yes | 3 |
| 5 | i | i | no | 3 |
| 6 | n | n | no | 3 |

**Time complexity:** O(n), where n is the common length of the strings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two empty strings return 0. Identical strings return 0, and strings with no letter in common return their length. The problem promises equal lengths; with unequal lengths the loop would compare against `undefined` for the missing characters.

**Additional test:** `countDifferingPositions('aaa', 'bbb')` is `3` (also asserted above).

### Solution 15: Count Days Above Average

```js
const assert = require('node:assert/strict');

function countAboveAverage(numbers) {
  if (numbers.length === 0) {
    return 0;
  }

  let sum = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    sum += numbers[index];
  }
  const average = sum / numbers.length;

  let aboveCount = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    if (numbers[index] > average) {
      aboveCount += 1;
    }
  }
  return aboveCount;
}

assert.equal(countAboveAverage([1, 2, 3, 4, 10]), 1);
assert.equal(countAboveAverage([5, 5, 5]), 0);
assert.equal(countAboveAverage([]), 0);
assert.equal(countAboveAverage([-2, -1, 0, 9]), 1); // additional test: negative numbers, average 1.5
console.log('Solution 15: all tests passed');
```

**Approach:** The rule "above the average" needs a value that is only known after looking at everything, so two passes are needed. Pass one adds the values and finds the average. Pass two counts the values strictly above it. An empty array is handled first, because dividing by a length of 0 would produce `NaN`.

**Dry run:** Input `countAboveAverage([1, 2, 3, 4, 10])`. Pass one gives `sum = 20` and `average = 4`. Pass two:

| index | numbers[index] | greater than 4? | aboveCount after |
|---|---|---|---|
| 0 | 1 | no | 0 |
| 1 | 2 | no | 0 |
| 2 | 3 | no | 0 |
| 3 | 4 | no | 0 |
| 4 | 10 | yes | 1 |

**Time complexity:** O(n), two passes over n values is still O(n).

**Space complexity:** O(1) auxiliary: `sum`, `average` and `aboveCount`.

**Edge cases:** An empty array returns 0. When all values are equal, none is above the average. The average may be a decimal (1.5 in the extra test), and comparing with it still works.

**Additional test:** `countAboveAverage([-2, -1, 0, 9])` is `1` (also asserted above): the average is 1.5 and only 9 is above it.

### Solution 16: Count a Word in a Sentence

```js
const assert = require('node:assert/strict');

function countWordInSentence(sentence, word) {
  const words = sentence.split(' ');
  let count = 0;
  for (let index = 0; index < words.length; index += 1) {
    if (words[index] === word) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countWordInSentence('the cat and the hat', 'the'), 2);
assert.equal(countWordInSentence('theme of the day', 'the'), 1);
assert.equal(countWordInSentence('', 'a'), 0);
assert.equal(countWordInSentence('Go go GO', 'go'), 1); // additional test: matching is case-sensitive
console.log('Solution 16: all tests passed');
```

**Approach:** `split(' ')` cuts the sentence at every space and returns an array of the words. Comparing each whole word with `===` means `theme` can never match `the`, which a letter-by-letter search would get wrong. After the split this is the same loop as counting a value in an array.

**Dry run:** Input `countWordInSentence('the cat and the hat', 'the')`.

| index | words[index] | equals 'the'? | count after |
|---|---|---|---|
| 0 | the | yes | 1 |
| 1 | cat | no | 1 |
| 2 | and | no | 1 |
| 3 | the | yes | 2 |
| 4 | hat | no | 2 |

**Time complexity:** O(n), where n is `sentence.length`: the split reads every character once, and the loop makes one comparison per word.

**Space complexity:** O(n) auxiliary, for the array of words. Counting the words one by one with a scanning loop would use O(1), but the array version is easier to read.

**Edge cases:** The empty string splits into `['']`, a single empty word, which does not equal a non-empty `word`. Case matters, so `'Go'` and `'GO'` do not match `'go'`.

**Additional test:** `countWordInSentence('Go go GO', 'go')` is `1` (also asserted above).

### Solution 17: Count Character Types

```js
const assert = require('node:assert/strict');

function countCharacterTypes(text) {
  let lowercase = 0;
  let uppercase = 0;
  let digits = 0;
  let others = 0;

  for (let index = 0; index < text.length; index += 1) {
    const character = text[index];
    if (character >= 'a' && character <= 'z') {
      lowercase += 1;
    } else if (character >= 'A' && character <= 'Z') {
      uppercase += 1;
    } else if (character >= '0' && character <= '9') {
      digits += 1;
    } else {
      others += 1;
    }
  }
  return [lowercase, uppercase, digits, others];
}

assert.deepEqual(countCharacterTypes('Hi 5!'), [1, 1, 1, 2]);
assert.deepEqual(countCharacterTypes('abcXYZ789'), [3, 3, 3, 0]);
assert.deepEqual(countCharacterTypes(''), [0, 0, 0, 0]);
assert.deepEqual(countCharacterTypes('Hello, World 2024!'), [8, 2, 4, 4]); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** One character at a time, four mutually exclusive groups, and a final `else` that catches everything left. One-character strings compare in alphabetical order, so `character >= 'a' && character <= 'z'` is true exactly for the small letters. The counters must add up to `text.length`, which is a quick self-check.

**Dry run:** Input `countCharacterTypes('Hi 5!')`.

| index | character | group | lowercase | uppercase | digits | others |
|---|---|---|---|---|---|---|
| 0 | H | upper | 0 | 1 | 0 | 0 |
| 1 | i | lower | 1 | 1 | 0 | 0 |
| 2 | (space) | other | 1 | 1 | 0 | 1 |
| 3 | 5 | digit | 1 | 1 | 1 | 1 |
| 4 | ! | other | 1 | 1 | 1 | 2 |

**Time complexity:** O(n), where n is `text.length`.

**Space complexity:** O(1) auxiliary: four counters.

**Edge cases:** An empty text gives four zeros. The `else` branch receives spaces, punctuation and any other symbol, so no character is lost.

**Additional test:** `countCharacterTypes('Hello, World 2024!')` is `[8, 2, 4, 4]` (also asserted above): 8 lower-case letters, 2 capitals, 4 digits, and a comma, two spaces and an exclamation mark.

### Solution 18: Count the Steps to Zero

```js
const assert = require('node:assert/strict');

function countStepsToZero(n) {
  let remaining = n;
  let steps = 0;
  while (remaining > 0) {
    if (remaining % 2 === 0) {
      remaining = remaining / 2;
    } else {
      remaining = remaining - 1;
    }
    steps += 1;
  }
  return steps;
}

assert.equal(countStepsToZero(14), 6);
assert.equal(countStepsToZero(8), 4);
assert.equal(countStepsToZero(0), 0);
assert.equal(countStepsToZero(7), 5); // additional test: 7 -> 6 -> 3 -> 2 -> 1 -> 0
console.log('Solution 18: all tests passed');
```

**Approach:** The thing counted is loop trips, so the counter goes up once per trip, after the number has been changed. A `while` loop is the natural choice because the number of trips depends on the data. A copy named `remaining` is changed instead of the parameter, which keeps the original `n` available for debugging.

**Dry run:** Input `countStepsToZero(14)`.

| step | remaining before | even? | remaining after | steps |
|---|---|---|---|---|
| 1 | 14 | yes | 7 | 1 |
| 2 | 7 | no | 6 | 2 |
| 3 | 6 | yes | 3 | 3 |
| 4 | 3 | no | 2 | 4 |
| 5 | 2 | yes | 1 | 5 |
| 6 | 1 | no | 0 | 6 |

**Time complexity:** O(log n). An even step halves the number, and an odd step is always followed by an even number, so the value roughly halves every two steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` never enters the loop and returns 0. `n = 1` takes one step (`1 → 0`).

**Additional test:** `countStepsToZero(7)` is `5` (also asserted above).

### Solution 19: Count Overlapping Substrings

```js
const assert = require('node:assert/strict');

function countOverlapping(text, piece) {
  let count = 0;
  const lastStart = text.length - piece.length;
  for (let start = 0; start <= lastStart; start += 1) {
    if (text.slice(start, start + piece.length) === piece) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countOverlapping('aaaa', 'aa'), 3);
assert.equal(countOverlapping('banana', 'ana'), 2);
assert.equal(countOverlapping('abc', 'abcd'), 0);
assert.equal(countOverlapping('aaaaa', 'aaa'), 3); // additional test: heavy overlap
console.log('Solution 19: all tests passed');
```

**Approach:** The universe is every position where the piece could start. The last possible start is `text.length - piece.length`, because the piece needs `piece.length` characters from there. At each start, `slice` cuts out exactly that many characters, and comparing with `piece` decides whether this start counts. Moving one position at a time (not one piece-length) is what allows overlaps.

**Dry run:** Input `countOverlapping('banana', 'ana')`. Here `lastStart = 6 - 3 = 3`.

| start | slice(start, start + 3) | equals 'ana'? | count after |
|---|---|---|---|
| 0 | ban | no | 0 |
| 1 | ana | yes | 1 |
| 2 | nan | no | 1 |
| 3 | ana | yes | 2 |

**Time complexity:** O(n * k), where n is `text.length` and k is `piece.length`: about n starts, and each comparison reads up to k characters.

**Space complexity:** O(k) auxiliary for the slice that is created at each start (O(1) if k is treated as a small constant).

**Edge cases:** A piece longer than the text makes `lastStart` negative, so the loop never runs and the answer is 0. A piece the same length as the text can match only at position 0.

**Additional test:** `countOverlapping('aaaaa', 'aaa')` is `3` (starts 0, 1 and 2), also asserted above.

### Solution 20: Count Leap Years

```js
const assert = require('node:assert/strict');

function countLeapYears(firstYear, lastYear) {
  let leapYears = 0;
  for (let year = firstYear; year <= lastYear; year += 1) {
    const divisibleByFour = year % 4 === 0;
    const divisibleByHundred = year % 100 === 0;
    const divisibleByFourHundred = year % 400 === 0;
    if ((divisibleByFour && !divisibleByHundred) || divisibleByFourHundred) {
      leapYears += 1;
    }
  }
  return leapYears;
}

assert.equal(countLeapYears(1896, 1904), 2);
assert.equal(countLeapYears(1900, 1900), 0);
assert.equal(countLeapYears(2000, 2000), 1);
assert.equal(countLeapYears(2001, 2024), 6); // additional test: 2004, 2008, 2012, 2016, 2020, 2024
console.log('Solution 20: all tests passed');
```

**Approach:** Name the three divisibility facts, then combine them in the order of the rule: leap when "divisible by 4 and not by 100", or when divisible by 400. Years such as 1900 pass the first part but fail the second, and are saved or rejected by the 400 test. The counter goes up once per qualifying year.

**Dry run:** Input `countLeapYears(1899, 1904)`.

| year | by 4? | by 100? | by 400? | leap? | leapYears after |
|---|---|---|---|---|---|
| 1899 | no | no | no | no | 0 |
| 1900 | yes | yes | no | no | 0 |
| 1901 | no | no | no | no | 0 |
| 1902 | no | no | no | no | 0 |
| 1903 | no | no | no | no | 0 |
| 1904 | yes | no | no | yes | 1 |

**Time complexity:** O(n), where n is `lastYear - firstYear + 1`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-year range runs the loop once. Century years (1900, 2100) are the trap: they are not leap years unless divisible by 400 (2000 is).

**Additional test:** `countLeapYears(2001, 2024)` is `6` (also asserted above).

### Solution 21: Count Words With Messy Spacing

```js
const assert = require('node:assert/strict');

function countWordsMessy(text) {
  let words = 0;
  for (let index = 0; index < text.length; index += 1) {
    const isNotSpace = text[index] !== ' ';
    const followsSpaceOrStart = index === 0 || text[index - 1] === ' ';
    if (isNotSpace && followsSpaceOrStart) {
      words += 1;
    }
  }
  return words;
}

assert.equal(countWordsMessy('  hi  there '), 2);
assert.equal(countWordsMessy('one'), 1);
assert.equal(countWordsMessy('   '), 0);
assert.equal(countWordsMessy(''), 0);
assert.equal(countWordsMessy('a   b   c'), 3); // additional test: wide gaps
console.log('Solution 21: all tests passed');
```

**Approach:** Every word has exactly one first character, and spaces around it make no difference to that. A character begins a word when it is not a space and it either sits at index 0 or has a space just before it. The `||` is evaluated left to right and stops at `index === 0`, so `text[index - 1]` is never read at index 0 (where it would be `text[-1]`).

**Dry run:** Input `countWordsMessy(' a  bc')`.

| index | character | before it | begins a word? | words after |
|---|---|---|---|---|
| 0 | (space) | (none) | no, it is a space | 0 |
| 1 | a | space | yes | 1 |
| 2 | (space) | a | no | 1 |
| 3 | (space) | (space) | no | 1 |
| 4 | b | space | yes | 2 |
| 5 | c | b | no | 2 |

**Time complexity:** O(n), where n is `text.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text and a text of only spaces both return 0. A text with a single word and no spaces returns 1. Leading, trailing and repeated spaces change nothing.

**Additional test:** `countWordsMessy('a   b   c')` is `3` (also asserted above).

### Solution 22: Most Common Vowel

```js
const assert = require('node:assert/strict');

function mostCommonVowel(text) {
  let countA = 0;
  let countE = 0;
  let countI = 0;
  let countO = 0;
  let countU = 0;

  for (let index = 0; index < text.length; index += 1) {
    const letter = text[index].toLowerCase();
    if (letter === 'a') {
      countA += 1;
    } else if (letter === 'e') {
      countE += 1;
    } else if (letter === 'i') {
      countI += 1;
    } else if (letter === 'o') {
      countO += 1;
    } else if (letter === 'u') {
      countU += 1;
    }
  }

  const vowels = 'aeiou';
  const counts = [countA, countE, countI, countO, countU];
  let bestIndex = 0;
  for (let slot = 1; slot < counts.length; slot += 1) {
    if (counts[slot] > counts[bestIndex]) {
      bestIndex = slot; // strict ">" keeps the earlier vowel on a tie
    }
  }
  if (counts[bestIndex] === 0) {
    return '';
  }
  return vowels[bestIndex];
}

assert.equal(mostCommonVowel('banana'), 'a');
assert.equal(mostCommonVowel('queueing'), 'e');
assert.equal(mostCommonVowel('rhythm'), '');
assert.equal(mostCommonVowel(''), '');
assert.equal(mostCommonVowel('AaEeEe'), 'e'); // additional test: capitals count, e has 4 and a has 2
console.log('Solution 22: all tests passed');
```

**Approach:** One pass fills five counters, and there is deliberately no `else` at the end of the chain, because consonants belong to no counter. A second small loop is the "most common" scan from the lesson. Strict `>` means a later vowel needs a bigger count to win, so ties stay with the earlier vowel. If even the best count is 0, the text has no vowels and the answer is the empty string.

**Dry run:** Input `mostCommonVowel('queueing')`. Only vowels change the counters, so non-vowel rows are skipped.

| letter | countA | countE | countI | countO | countU |
|---|---|---|---|---|---|
| u | 0 | 0 | 0 | 0 | 1 |
| e | 0 | 1 | 0 | 0 | 1 |
| u | 0 | 1 | 0 | 0 | 2 |
| e | 0 | 2 | 0 | 0 | 2 |
| i | 0 | 2 | 1 | 0 | 2 |

The scan starts with `bestIndex = 0` (count 0). Slot 1 (`e`, count 2) beats it, so `bestIndex = 1`. Slots 2 and 3 are smaller. Slot 4 (`u`, count 2) is equal, not bigger, so `e` stays. The answer is `'e'`.

**Time complexity:** O(n), where n is `text.length`. The scan runs over 5 counters.

**Space complexity:** O(1) auxiliary: five counters and a 5-slot array.

**Edge cases:** No vowels returns `''`. Capital vowels are counted because of `toLowerCase()`. The tie rule is decided by `>` versus `>=`.

**Additional test:** `mostCommonVowel('AaEeEe')` is `'e'` (also asserted above).

### Solution 23: Rarest Vowel That Appears

```js
const assert = require('node:assert/strict');

function rarestVowelPresent(text) {
  const vowels = 'aeiou';
  const counts = [0, 0, 0, 0, 0];

  for (let index = 0; index < text.length; index += 1) {
    const slot = vowels.indexOf(text[index].toLowerCase());
    if (slot !== -1) {
      counts[slot] += 1;
    }
  }

  let bestSlot = -1; // -1 means "no vowel found yet"
  for (let slot = 0; slot < counts.length; slot += 1) {
    if (counts[slot] > 0 && (bestSlot === -1 || counts[slot] < counts[bestSlot])) {
      bestSlot = slot;
    }
  }
  if (bestSlot === -1) {
    return '';
  }
  return vowels[bestSlot];
}

assert.equal(rarestVowelPresent('queueing'), 'i');
assert.equal(rarestVowelPresent('banana'), 'a');
assert.equal(rarestVowelPresent('sky'), '');
assert.equal(rarestVowelPresent('aaabbe'), 'e');
assert.equal(rarestVowelPresent('Eeaaoo'), 'a'); // additional test: a three-way tie goes to the earliest vowel
console.log('Solution 23: all tests passed');
```

**Approach:** `vowels.indexOf(letter)` turns a letter into a slot, or `-1` for anything that is not a vowel, so the counters are updated only for real vowels. In the scan, a slot with count 0 is skipped, because a vowel that never appeared is not a candidate. The first nonzero slot becomes the best, and a later slot replaces it only when its count is strictly smaller, so ties keep the earlier vowel.

**Dry run:** Input `rarestVowelPresent('queueing')`. After the counting pass `counts = [0, 2, 1, 0, 2]` (a, e, i, o, u).

| slot | vowel | count | candidate? | bestSlot after |
|---|---|---|---|---|
| 0 | a | 0 | no, count is 0 | -1 |
| 1 | e | 2 | yes, nothing found yet | 1 |
| 2 | i | 1 | yes, 1 < 2 | 2 |
| 3 | o | 0 | no | 2 |
| 4 | u | 2 | yes, but 2 < 1 is false | 2 |

The answer is `vowels[2]`, which is `'i'`.

**Time complexity:** O(n), where n is `text.length`; the scan is over 5 slots.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No vowels leaves `bestSlot` at `-1` and returns `''`. A text with one kind of vowel returns that vowel. Consonants give `indexOf` the value `-1` and are skipped.

**Additional test:** `rarestVowelPresent('Eeaaoo')` is `'a'` (also asserted above): `e`, `a` and `o` all appear twice, and `a` comes first.

### Solution 24: Count Handshakes Between Teams

```js
const assert = require('node:assert/strict');

function countHandshakes(teams) {
  let handshakes = 0;
  for (let first = 0; first < teams.length; first += 1) {
    for (let second = first + 1; second < teams.length; second += 1) {
      if (teams[first] !== teams[second]) {
        handshakes += 1;
      }
    }
  }
  return handshakes;
}

assert.equal(countHandshakes(['red', 'blue', 'red', 'green']), 5);
assert.equal(countHandshakes(['a', 'a', 'a']), 0);
assert.equal(countHandshakes(['a']), 0);
assert.equal(countHandshakes([]), 0);
assert.equal(countHandshakes(['a', 'b', 'c', 'd', 'e']), 10); // additional test: all different, 5 * 4 / 2 pairs
console.log('Solution 24: all tests passed');
```

**Approach:** The universe is the set of pairs of people. Starting the inner loop at `first + 1` visits each pair once and never pairs a person with themselves. The rule is "different teams". When all teams differ, every pair counts, so the result is `n * (n - 1) / 2`.

**Dry run:** Input `countHandshakes(['red', 'blue', 'red', 'green'])`.

| first | second | teams | different? | handshakes after |
|---|---|---|---|---|
| 0 | 1 | red, blue | yes | 1 |
| 0 | 2 | red, red | no | 1 |
| 0 | 3 | red, green | yes | 2 |
| 1 | 2 | blue, red | yes | 3 |
| 1 | 3 | blue, green | yes | 4 |
| 2 | 3 | red, green | yes | 5 |

**Time complexity:** O(n²), where n is `teams.length`: there are `n * (n - 1) / 2` pairs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero or one person gives 0. A group from a single team gives 0.

**Additional test:** Five people on five different teams gives `10`, which equals `5 * 4 / 2` (also asserted above).

### Solution 25: Fix the Double-Counted Pairs

```js
const assert = require('node:assert/strict');

function countPairsWithSum(numbers, target) {
  // Bug in the starter: the inner loop began at 0, so the pair of positions
  // (0, 3) was also visited as (3, 0), and every pair was counted twice.
  let pairs = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if (numbers[first] + numbers[second] === target) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countPairsWithSum([1, 2, 3, 4], 5), 2);
assert.equal(countPairsWithSum([2, 2, 2], 4), 3);
assert.equal(countPairsWithSum([1], 2), 0);
assert.equal(countPairsWithSum([], 5), 0);
assert.equal(countPairsWithSum([0, 0, 0, 0], 0), 6); // additional test: 4 * 3 / 2 pairs
console.log('Solution 25: all tests passed');
```

**Approach:** In the starter, `second` ran from 0, so for every pair of positions both orders were visited, and the answer doubled. Starting `second` at `first + 1` visits each pair of positions in one order only and also removes the need for the `first !== second` check, because `second` is always larger than `first`.

**Dry run:** Input `countPairsWithSum([1, 2, 3, 4], 5)`.

| first | second | numbers | sum | equals 5? | pairs after |
|---|---|---|---|---|---|
| 0 | 1 | 1, 2 | 3 | no | 0 |
| 0 | 2 | 1, 3 | 4 | no | 0 |
| 0 | 3 | 1, 4 | 5 | yes | 1 |
| 1 | 2 | 2, 3 | 5 | yes | 2 |
| 1 | 3 | 2, 4 | 6 | no | 2 |
| 2 | 3 | 3, 4 | 7 | no | 2 |

**Time complexity:** O(n²), where n is `numbers.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty or one-element array has no pairs. Equal values at different positions are different pairs, so `[2, 2, 2]` has three.

**Additional test:** `countPairsWithSum([0, 0, 0, 0], 0)` is `6` (also asserted above), which equals `4 * 3 / 2`.

### Solution 26: Count Outfits Without a Clash

```js
const assert = require('node:assert/strict');

function countOutfits(shirts, trousers) {
  let outfits = 0;
  for (let shirt = 0; shirt < shirts.length; shirt += 1) {
    for (let pair = 0; pair < trousers.length; pair += 1) {
      if (shirts[shirt] !== trousers[pair]) {
        outfits += 1;
      }
    }
  }
  return outfits;
}

assert.equal(countOutfits(['red', 'blue'], ['red', 'black', 'blue']), 4);
assert.equal(countOutfits(['a', 'b', 'c'], ['x', 'y']), 6);
assert.equal(countOutfits([], ['red']), 0);
assert.equal(countOutfits(['red', 'red'], ['red']), 0); // additional test: two identical shirts, both clash
assert.equal(countOutfits(['red', 'red'], ['blue']), 2); // two shirts are two outfits even if the colours match
console.log('Solution 26: all tests passed');
```

**Approach:** Independent choices multiply, so one loop per choice visits every shirt and trousers combination. Both loops start at 0 because they walk through two different lists, unlike the pair loop of Problem 24 where both loops walk through the same list. The counter goes up only when the colours differ.

**Dry run:** Input `countOutfits(['red', 'blue'], ['red', 'black', 'blue'])`.

| shirt | pair | colours | clash? | outfits after |
|---|---|---|---|---|
| 0 | 0 | red, red | yes | 0 |
| 0 | 1 | red, black | no | 1 |
| 0 | 2 | red, blue | no | 2 |
| 1 | 0 | blue, red | no | 3 |
| 1 | 1 | blue, black | no | 4 |
| 1 | 2 | blue, blue | yes | 4 |

**Time complexity:** O(s * t), where s is the number of shirts and t the number of trousers (six trips here).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Either list empty gives 0, because the inner loop or the outer loop never runs. Repeated colours inside a list are separate items.

**Additional test:** `countOutfits(['red', 'red'], ['blue'])` is `2` (also asserted above).

### Solution 27: Count Dice Ways

```js
const assert = require('node:assert/strict');

function countDiceWays(target) {
  let ways = 0;
  for (let red = 1; red <= 6; red += 1) {
    for (let blue = 1; blue <= 6; blue += 1) {
      if (red + blue === target) {
        ways += 1;
      }
    }
  }
  return ways;
}

assert.equal(countDiceWays(7), 6);
assert.equal(countDiceWays(2), 1);
assert.equal(countDiceWays(13), 0);
assert.equal(countDiceWays(1), 0);
assert.equal(countDiceWays(8), 5); // additional test: (2,6) (3,5) (4,4) (5,3) (6,2)
console.log('Solution 27: all tests passed');
```

**Approach:** Two independent dice give `6 * 6 = 36` outcomes, and the nested loops visit every one of them. The counter goes up when the sum matches. An impossible target (1, 13, negative numbers) matches no trip and returns 0 without any special case.

**Dry run:** Input `countDiceWays(4)`. The inner loop runs six trips for every value of `red`, so the table summarises each inner loop.

| red | blue that matches | matching trips | ways after |
|---|---|---|---|
| 1 | 3 | 1 | 1 |
| 2 | 2 | 1 | 2 |
| 3 | 1 | 1 | 3 |
| 4 | none, it would need 0 | 0 | 3 |
| 5 | none | 0 | 3 |
| 6 | none | 0 | 3 |

**Time complexity:** O(1). The loops always make 36 trips, whatever the target is.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Targets below 2 or above 12 return 0. The target 7 has the most ways, 6.

**Additional test:** `countDiceWays(8)` is `5` (also asserted above).

### Solution 28: Most Common Digit

```js
const assert = require('node:assert/strict');

function mostCommonDigit(number) {
  const counts = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0];

  let remaining = number;
  do {
    const digit = remaining % 10;
    counts[digit] += 1;
    remaining = Math.floor(remaining / 10);
  } while (remaining > 0);

  let bestDigit = 0;
  for (let digit = 1; digit < counts.length; digit += 1) {
    if (counts[digit] > counts[bestDigit]) {
      bestDigit = digit; // strict ">" keeps the smaller digit on a tie
    }
  }
  return bestDigit;
}

assert.equal(mostCommonDigit(1223334), 3);
assert.equal(mostCommonDigit(9090), 0);
assert.equal(mostCommonDigit(0), 0);
assert.equal(mostCommonDigit(1000), 0); // additional test: the digit 0 appears three times
assert.equal(mostCommonDigit(5), 5);
console.log('Solution 28: all tests passed');
```

**Approach:** Ten counters, one per digit, where the digit is the slot, so no `if` per digit is needed. `% 10` takes the last digit and `Math.floor(remaining / 10)` removes it. A `do...while` loop runs its body once before testing, so the number 0 still contributes its single digit; a plain `while (remaining > 0)` would skip it. The scan then finds the largest counter, and strict `>` leaves the smaller digit in place on a tie.

**Dry run:** Input `mostCommonDigit(1223334)`. Only nonzero counters are shown.

| step | remaining before | digit | counters (digit: count) |
|---|---|---|---|
| 1 | 1223334 | 4 | 4: 1 |
| 2 | 122333 | 3 | 3: 1, 4: 1 |
| 3 | 12233 | 3 | 3: 2, 4: 1 |
| 4 | 1223 | 3 | 3: 3, 4: 1 |
| 5 | 122 | 2 | 2: 1, 3: 3, 4: 1 |
| 6 | 12 | 2 | 2: 2, 3: 3, 4: 1 |
| 7 | 1 | 1 | 1: 1, 2: 2, 3: 3, 4: 1 |

Then `remaining` becomes 0 and the loop ends. The scan keeps digit 3 (count 3) as the best.

**Time complexity:** O(d), where d is the number of digits of `number` (about log₁₀ of its value), plus a scan of 10 counters.

**Space complexity:** O(1) auxiliary: ten counters, which is a fixed size.

**Edge cases:** `number = 0` returns 0 thanks to `do...while`. A tie goes to the smaller digit. A single-digit number returns itself.

**Additional test:** `mostCommonDigit(1000)` is `0` (also asserted above).

### Solution 29: Count Score Buckets

```js
const assert = require('node:assert/strict');

function countScoreBuckets(scores) {
  const buckets = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  for (let index = 0; index < scores.length; index += 1) {
    const score = scores[index];
    if (score >= 0 && score <= 100) {
      const slot = Math.min(Math.floor(score / 10), 9); // 100 joins the 90s
      buckets[slot] += 1;
    }
  }
  return buckets;
}

assert.deepEqual(countScoreBuckets([5, 12, 19, 100, 95, 90, 150, -3]), [1, 2, 0, 0, 0, 0, 0, 0, 0, 3]);
assert.deepEqual(countScoreBuckets([0, 9, 10]), [2, 1, 0, 0, 0, 0, 0, 0, 0, 0]);
assert.deepEqual(countScoreBuckets([]), [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
assert.deepEqual(countScoreBuckets([99, 100, 89, 80]), [0, 0, 0, 0, 0, 0, 0, 0, 2, 2]); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** The slot is computed from the value: dividing by 10 and rounding down turns 47 into 4, 90 into 9 and 9 into 0. The one value that breaks the pattern is 100, which would give slot 10, so `Math.min(..., 9)` caps it. Invalid scores are filtered out before any slot is computed, so no counter outside the array can be touched.

**Dry run:** Input `countScoreBuckets([5, 100, 95, 150, -3])`. Only nonzero buckets are shown.

| score | valid? | slot | buckets (slot: count) |
|---|---|---|---|
| 5 | yes | 0 | 0: 1 |
| 100 | yes | min(10, 9) = 9 | 0: 1, 9: 1 |
| 95 | yes | 9 | 0: 1, 9: 2 |
| 150 | no, above 100 | (skipped) | 0: 1, 9: 2 |
| -3 | no, below 0 | (skipped) | 0: 1, 9: 2 |

**Time complexity:** O(n), where n is `scores.length`.

**Space complexity:** O(1) auxiliary: the bucket array always has ten slots, whatever n is.

**Edge cases:** The scores 0, 9, 10, 99 and 100 sit on bucket edges: 9 is in slot 0, 10 in slot 1, 99 and 100 both in slot 9. An empty array returns ten zeros.

**Additional test:** `countScoreBuckets([99, 100, 89, 80])` is `[0, 0, 0, 0, 0, 0, 0, 0, 2, 2]` (also asserted above).

### Solution 30: Count Different Letters

```js
const assert = require('node:assert/strict');

function countDifferentLetters(text) {
  const alphabet = 'abcdefghijklmnopqrstuvwxyz';
  const counts = [];
  for (let slot = 0; slot < 26; slot += 1) {
    counts.push(0);
  }

  for (let index = 0; index < text.length; index += 1) {
    const slot = alphabet.indexOf(text[index].toLowerCase());
    if (slot !== -1) {
      counts[slot] += 1;
    }
  }

  let different = 0;
  for (let slot = 0; slot < counts.length; slot += 1) {
    if (counts[slot] > 0) {
      different += 1;
    }
  }
  return different;
}

assert.equal(countDifferentLetters('Hello, World!'), 7);
assert.equal(countDifferentLetters('aAaA'), 1);
assert.equal(countDifferentLetters('1234 !?'), 0);
assert.equal(countDifferentLetters(''), 0);
assert.equal(countDifferentLetters('The quick brown fox jumps over the lazy dog'), 26); // additional test: every letter
console.log('Solution 30: all tests passed');
```

**Approach:** `alphabet.indexOf(letter)` turns a lower-case letter into its slot, and gives `-1` for spaces, digits and punctuation, which are skipped. Each letter adds a bean to its own jar. A second loop counts the jars that are not empty, which is the number of different letters. Counting nonzero jars gives the answer without ever comparing two letters with each other.

**Dry run:** Input `countDifferentLetters('Hi hi!')`. Only nonzero counters are shown (`h` is slot 7, `i` is slot 8).

| index | character | slot | counters (letter: count) |
|---|---|---|---|
| 0 | H | 7 | h: 1 |
| 1 | i | 8 | h: 1, i: 1 |
| 2 | (space) | -1, skipped | h: 1, i: 1 |
| 3 | h | 7 | h: 2, i: 1 |
| 4 | i | 8 | h: 2, i: 2 |
| 5 | ! | -1, skipped | h: 2, i: 2 |

The second loop finds two nonzero counters, so the answer is 2.

**Time complexity:** O(n + 26), which is O(n), where n is `text.length`.

**Space complexity:** O(1) auxiliary: 26 counters is a fixed size and does not grow with the text.

**Edge cases:** An empty text or a text without letters returns 0. Capital and small forms of a letter share one counter.

**Additional test:** The pangram `'The quick brown fox jumps over the lazy dog'` uses all 26 letters (also asserted above).

### Solution 31: Count Multiples Without a Loop

```js
const assert = require('node:assert/strict');

function countMultiplesBetween(low, high, step) {
  const upToHigh = Math.floor(high / step); // multiples of step in 1..high
  const belowLow = Math.floor((low - 1) / step); // multiples of step in 1..(low - 1)
  return upToHigh - belowLow;
}

// A slow loop used only to double-check the formula on small ranges.
function countMultiplesByLoop(low, high, step) {
  let count = 0;
  for (let number = low; number <= high; number += 1) {
    if (number % step === 0) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countMultiplesBetween(1, 10, 3), 3);
assert.equal(countMultiplesBetween(7, 30, 4), 6);
assert.equal(countMultiplesBetween(5, 5, 5), 1);
assert.equal(countMultiplesBetween(1, 1000000000, 7), 142857142);
assert.equal(countMultiplesBetween(1, 1000000000000, 7), 142857142857); // additional test: a huge range
for (let low = 1; low <= 30; low += 1) {
  for (let high = low; high <= 40; high += 1) {
    for (let step = 1; step <= 9; step += 1) {
      assert.equal(countMultiplesBetween(low, high, step), countMultiplesByLoop(low, high, step));
    }
  }
}
console.log('Solution 31: all tests passed');
```

**Approach:** Multiples of `step` arrive once every `step` numbers, so `Math.floor(n / step)` counts them from 1 to `n`. The range from `low` to `high` is "everything up to `high`" with "everything up to `low - 1`" taken away, which leaves exactly the multiples between them (both ends included). The last block of the test file compares the formula with the plain loop for a few thousand small ranges, which is the habit to copy whenever you replace a loop by a formula.

**Dry run:** Input `countMultiplesBetween(7, 30, 4)`.

| quantity | calculation | value |
|---|---|---|
| multiples of 4 up to 30 | `Math.floor(30 / 4)` | 7 (4, 8, 12, 16, 20, 24, 28) |
| multiples of 4 below 7 | `Math.floor(6 / 4)` | 1 (just 4) |
| multiples from 7 to 30 | 7 - 1 | 6 |

**Time complexity:** O(1). Two divisions and a subtraction, however large the range is.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With `low = 1` the second part is `Math.floor(0 / step) = 0`. With `low === high` the answer is 1 or 0. A step larger than `high` gives 0 because both parts are 0.

**Additional test:** `countMultiplesBetween(1, 1000000000000, 7)` is `142857142857` (also asserted above), instantly. A loop of that length would take far too long.

**Trade-offs:** The loop of Problem 01 follows the rule word for word, so it can be checked by reading, but it costs one trip per number. The formula costs nothing but needs an argument for why it is right. Use the loop to check the formula.

### Solution 32: Count Multiples of Three, Five or Seven

The straightforward loop first.

```js
const assert = require('node:assert/strict');

function countByThreeFiveSeven(limit) {
  let count = 0;
  for (let number = 1; number <= limit; number += 1) {
    if (number % 3 === 0 || number % 5 === 0 || number % 7 === 0) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countByThreeFiveSeven(15), 9);
assert.equal(countByThreeFiveSeven(105), 57);
assert.equal(countByThreeFiveSeven(2), 0);
assert.equal(countByThreeFiveSeven(0), 0);
assert.equal(countByThreeFiveSeven(100000), 54286); // additional test
console.log('Solution 32: all tests passed (loop)');
```

**Approach:** One combined test per number, so a number that is divisible by two or three of the divisors is still counted only once.

**Dry run:** Input `countByThreeFiveSeven(8)`.

| number | by 3? | by 5? | by 7? | counted? | count after |
|---|---|---|---|---|---|
| 1 | no | no | no | no | 0 |
| 2 | no | no | no | no | 0 |
| 3 | yes | no | no | yes | 1 |
| 4 | no | no | no | no | 1 |
| 5 | no | yes | no | yes | 2 |
| 6 | yes | no | no | yes | 3 |
| 7 | no | no | yes | yes | 4 |
| 8 | no | no | no | no | 4 |

**Time complexity:** O(n), where n is `limit`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `limit` of 0, 1 or 2 returns 0. A number such as 105 (divisible by all three) counts once.

**Additional test:** `countByThreeFiveSeven(100000)` is `54286` (also asserted above).

#### Improved approach: add, subtract the overlaps, add back

Let `d(k)` be `Math.floor(limit / k)`, the count of multiples of `k`. Adding `d(3) + d(5) + d(7)` counts a multiple of 15 twice, so `d(15)`, `d(21)` and `d(35)` are subtracted. A multiple of 105 was added three times and subtracted three times, so it is now counted zero times, and `d(105)` adds it back once.

```js
const assert = require('node:assert/strict');

function countByThreeFiveSeven(limit) {
  const multiplesOf = (divisor) => Math.floor(limit / divisor);
  return (
    multiplesOf(3) + multiplesOf(5) + multiplesOf(7)
    - multiplesOf(15) - multiplesOf(21) - multiplesOf(35)
    + multiplesOf(105)
  );
}

function countByLoop(limit) {
  let count = 0;
  for (let number = 1; number <= limit; number += 1) {
    if (number % 3 === 0 || number % 5 === 0 || number % 7 === 0) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countByThreeFiveSeven(15), 9);
assert.equal(countByThreeFiveSeven(105), 57);
assert.equal(countByThreeFiveSeven(2), 0);
assert.equal(countByThreeFiveSeven(1000000000000), 542857142857);
for (let limit = 0; limit <= 500; limit += 1) {
  assert.equal(countByThreeFiveSeven(limit), countByLoop(limit));
}
console.log('Solution 32: all tests passed (formula)');
```

**Dry run of the improved approach:** Input `countByThreeFiveSeven(105)`.

| term | calculation | value |
|---|---|---|
| multiples of 3, 5, 7 | 35 + 21 + 15 | 71 |
| minus multiples of 15, 21, 35 | 7 + 5 + 3 | 15 |
| plus multiples of 105 | 1 | 1 |
| total | 71 - 15 + 1 | 57 |

**Trade-offs:** The formula runs in O(1) and handles a limit of a trillion, but the argument for the correction terms needs care. The loop is O(n) and can be checked by reading it, so it makes a good test oracle: the extra `for` loop compares the two for every limit from 0 to 500.

### Solution 33: Count Different Values

```js
const assert = require('node:assert/strict');

function countDifferentValues(items) {
  let different = 0;
  for (let index = 0; index < items.length; index += 1) {
    let seenBefore = false; // belongs to this one item, so it is created inside the loop
    for (let earlier = 0; earlier < index; earlier += 1) {
      if (items[earlier] === items[index]) {
        seenBefore = true;
      }
    }
    if (!seenBefore) {
      different += 1;
    }
  }
  return different;
}

assert.equal(countDifferentValues([4, 7, 4, 4, 9]), 3);
assert.equal(countDifferentValues(['a', 'b', 'a', 'c']), 3);
assert.equal(countDifferentValues([]), 0);
assert.equal(countDifferentValues([1, '1']), 2); // additional test: a number and a text are different values
assert.equal(countDifferentValues([5]), 1);
console.log('Solution 33: all tests passed');
```

**Approach:** Count each value at the position of its first appearance. For the item at `index`, the inner loop looks only at the positions before it. If none of them holds the same value, this is the first appearance and the item is counted. The flag `seenBefore` answers a question about one item only, so it is created inside the outer loop and starts fresh as `false` every time.

**Dry run:** Input `countDifferentValues([4, 7, 4, 4, 9])`.

| index | items[index] | an earlier position holds it? | different after |
|---|---|---|---|
| 0 | 4 | no earlier positions | 1 |
| 1 | 7 | no (earlier: 4) | 2 |
| 2 | 4 | yes, position 0 | 2 |
| 3 | 4 | yes, position 0 | 2 |
| 4 | 9 | no (earlier: 4, 7, 4, 4) | 3 |

**Time complexity:** O(n²), where n is `items.length`: item `index` is compared with up to `index` earlier items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0. All-equal items return 1. `1` and `'1'` are different under `===`. The lookup tables of the frequency-counters topic (Phase 3) answer this question in O(n).

**Additional test:** `countDifferentValues([1, '1'])` is `2` (also asserted above).

### Solution 34: Count the Loop Trips

```js
const assert = require('node:assert/strict');

function countLoopTrips(size) {
  let tripsA = 0;
  for (let first = 0; first < size; first += 1) {
    for (let second = 0; second < size; second += 1) {
      tripsA += 1;
    }
  }

  let tripsB = 0;
  for (let first = 0; first < size; first += 1) {
    for (let second = first; second < size; second += 1) {
      tripsB += 1;
    }
  }

  let tripsC = 0;
  for (let first = 0; first < size; first += 1) {
    for (let second = first + 1; second < size; second += 1) {
      tripsC += 1;
    }
  }
  return [tripsA, tripsB, tripsC];
}

assert.deepEqual(countLoopTrips(5), [25, 15, 10]);
assert.deepEqual(countLoopTrips(1), [1, 1, 0]);
assert.deepEqual(countLoopTrips(0), [0, 0, 0]);
for (let size = 0; size <= 20; size += 1) { // additional test: the formulas hold for every size
  assert.deepEqual(countLoopTrips(size), [size * size, (size * size + size) / 2, (size * size - size) / 2]);
}
console.log('Solution 34: all tests passed');
```

**Approach:** The thing counted is how many times the innermost line runs, so each loop pair gets its own counter and its own loop variables. The totals match what you get by counting row by row: A gives `size` trips for every `first`; B gives `size`, `size - 1`, ..., 1; C gives `size - 1`, `size - 2`, ..., 0. Only C visits each pair of different positions once, so only C counts pairs.

**Dry run:** Input `countLoopTrips(3)`. The columns show the inner trips for each value of `first`.

| first | A: inner from 0 | B: inner from `first` | C: inner from `first + 1` |
|---|---|---|---|
| 0 | 3 | 3 | 2 |
| 1 | 3 | 2 | 1 |
| 2 | 3 | 1 | 0 |
| total | 9 | 6 | 3 |

**Time complexity:** O(size²), because version A alone makes `size * size` trips.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `size = 0` skips every loop. `size = 1` gives `[1, 1, 0]`: one element has one self-pair and no pairs of different positions.

**Additional test:** The `for` loop in the code checks the three formulas for every size from 0 to 20.

### Solution 35: Count A-Then-B Pairs

The straightforward pairs loop first.

```js
const assert = require('node:assert/strict');

function countOrderedPairs(text, firstLetter, secondLetter) {
  let pairs = 0;
  for (let first = 0; first < text.length; first += 1) {
    for (let second = first + 1; second < text.length; second += 1) {
      if (text[first] === firstLetter && text[second] === secondLetter) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countOrderedPairs('abab', 'a', 'b'), 3);
assert.equal(countOrderedPairs('aaa', 'a', 'a'), 3);
assert.equal(countOrderedPairs('ba', 'a', 'b'), 0);
assert.equal(countOrderedPairs('', 'a', 'b'), 0);
assert.equal(countOrderedPairs('aabbab', 'a', 'b'), 7); // additional test
console.log('Solution 35: all tests passed (pairs loop)');
```

**Approach:** Visit every pair of positions with `first < second` and count the pairs where the letters are the requested ones, in the requested order.

**Dry run:** Input `countOrderedPairs('abab', 'a', 'b')`.

| first | second | letters | a then b? | pairs after |
|---|---|---|---|---|
| 0 | 1 | a, b | yes | 1 |
| 0 | 2 | a, a | no | 1 |
| 0 | 3 | a, b | yes | 2 |
| 1 | 2 | b, a | no | 2 |
| 1 | 3 | b, b | no | 2 |
| 2 | 3 | a, b | yes | 3 |

**Time complexity:** O(n²), where n is `text.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text returns 0. A `b` before every `a` gives 0.

**Additional test:** `countOrderedPairs('aabbab', 'a', 'b')` is `7` (also asserted above).

#### Improved approach: one pass with a running counter

Every pair is decided by its **second** position. When the loop reaches a `secondLetter`, the number of pairs it completes equals the number of `firstLetter` characters seen before it, so a running counter replaces the inner loop.

```js
const assert = require('node:assert/strict');

function countOrderedPairs(text, firstLetter, secondLetter) {
  let firstSeen = 0;
  let pairs = 0;
  for (let index = 0; index < text.length; index += 1) {
    const character = text[index];
    if (character === secondLetter) {
      pairs += firstSeen; // check this first, so a character never pairs with itself
    }
    if (character === firstLetter) {
      firstSeen += 1;
    }
  }
  return pairs;
}

assert.equal(countOrderedPairs('abab', 'a', 'b'), 3);
assert.equal(countOrderedPairs('aaa', 'a', 'a'), 3);
assert.equal(countOrderedPairs('ba', 'a', 'b'), 0);
assert.equal(countOrderedPairs('', 'a', 'b'), 0);
assert.equal(countOrderedPairs('aabbab', 'a', 'b'), 7);
assert.equal(countOrderedPairs('a'.repeat(50000) + 'b'.repeat(50000), 'a', 'b'), 2500000000);
console.log('Solution 35: all tests passed (one pass)');
```

**Dry run of the improved approach:** Input `'abab'`.

| index | character | action | firstSeen | pairs |
|---|---|---|---|---|
| 0 | a | first letter, so `firstSeen` goes up | 1 | 0 |
| 1 | b | second letter: add `firstSeen` (1) | 1 | 1 |
| 2 | a | first letter | 2 | 1 |
| 3 | b | second letter: add `firstSeen` (2) | 2 | 3 |

**Trade-offs:** The pairs loop is simple and works for any rule, but makes about `n * n / 2` checks: five billion for 100,000 characters. The one-pass version makes `n` checks and keeps one extra number. It works because the rule for a pair splits into "how many firsts are available" and "is this a second", which is not true of every pair rule. In the equal-letters case the order of the two `if` statements matters: swapping them would let a character pair with itself.

### Solution 36: Count Peaks

```js
const assert = require('node:assert/strict');

function countPeaks(heights) {
  let peaks = 0;
  for (let index = 1; index < heights.length - 1; index += 1) {
    const higherThanBefore = heights[index] > heights[index - 1];
    const higherThanAfter = heights[index] > heights[index + 1];
    if (higherThanBefore && higherThanAfter) {
      peaks += 1;
    }
  }
  return peaks;
}

assert.equal(countPeaks([1, 3, 2, 4, 1]), 2);
assert.equal(countPeaks([1, 2, 2, 1]), 0);
assert.equal(countPeaks([5]), 0);
assert.equal(countPeaks([]), 0);
assert.equal(countPeaks([1, 5, 1, 5, 1, 5, 1]), 3); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** Only positions that have both a previous and a next neighbour can be peaks, which are the positions from 1 to `length - 2`. Looping over exactly those positions means `heights[index - 1]` and `heights[index + 1]` always exist. A position is counted when both comparisons are strict. With fewer than three points the loop does not run at all.

**Dry run:** Input `countPeaks([1, 3, 2, 4, 1])`.

| index | before | value | after | higher than both? | peaks after |
|---|---|---|---|---|---|
| 1 | 1 | 3 | 2 | yes | 1 |
| 2 | 3 | 2 | 4 | no | 1 |
| 3 | 2 | 4 | 1 | yes | 2 |

**Time complexity:** O(n), where n is `heights.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For lengths 0, 1 and 2 the loop condition `index < length - 1` is false from the start. A flat top such as `[1, 2, 2, 1]` is not a peak because neither 2 is strictly higher.

**Additional test:** `countPeaks([1, 5, 1, 5, 1, 5, 1])` is `3` (also asserted above).

### Solution 37: Count Numbers With Exactly K Divisors

```js
const assert = require('node:assert/strict');

function countNumbersWithKDivisors(limit, k) {
  let matching = 0;
  for (let number = 1; number <= limit; number += 1) {
    let divisors = 0; // belongs to this number only, so it starts at 0 each time
    for (let candidate = 1; candidate <= number; candidate += 1) {
      if (number % candidate === 0) {
        divisors += 1;
      }
    }
    if (divisors === k) {
      matching += 1;
    }
  }
  return matching;
}

assert.equal(countNumbersWithKDivisors(12, 2), 5);
assert.equal(countNumbersWithKDivisors(10, 4), 3);
assert.equal(countNumbersWithKDivisors(1, 1), 1);
assert.equal(countNumbersWithKDivisors(20, 3), 2); // additional test: 4 and 9
assert.equal(countNumbersWithKDivisors(30, 6), 4); // 12, 18, 20 and 28
console.log('Solution 37: all tests passed');
```

**Approach:** Two counters at two levels. The inner counter `divisors` answers a question about a single number, so it is created inside the outer loop and starts at 0 for every number. If it were declared above the outer loop, the divisors of 2 would still be in it when 3 is examined. The outer counter `matching` answers the question about the whole range, so it lives outside everything.

**Dry run:** Input `countNumbersWithKDivisors(6, 2)`.

| number | divisors found | divisors | equals 2? | matching after |
|---|---|---|---|---|
| 1 | 1 | 1 | no | 0 |
| 2 | 1, 2 | 2 | yes | 1 |
| 3 | 1, 3 | 2 | yes | 2 |
| 4 | 1, 2, 4 | 3 | no | 2 |
| 5 | 1, 5 | 2 | yes | 3 |
| 6 | 1, 2, 3, 6 | 4 | no | 3 |

**Time complexity:** O(n²), where n is `limit`: number `m` takes `m` trips, so about `n * n / 2` in total.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `k = 1` is satisfied only by the number 1. A `k` that no number reaches returns 0. The divisor counter must be reset for each number, which is the bug this problem is built to catch.

**Additional test:** `countNumbersWithKDivisors(20, 3)` is `2` (the numbers 4 and 9), also asserted above.

### Solution 38: Count Inversions

```js
const assert = require('node:assert/strict');

function countInversions(numbers) {
  let inversions = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if (numbers[first] > numbers[second]) {
        inversions += 1;
      }
    }
  }
  return inversions;
}

assert.equal(countInversions([3, 1, 2]), 2);
assert.equal(countInversions([1, 2, 3]), 0);
assert.equal(countInversions([5, 4, 3, 2, 1]), 10);
assert.equal(countInversions([]), 0);
assert.equal(countInversions([2, 2, 1]), 2); // additional test: equal values are not an inversion
console.log('Solution 38: all tests passed');
```

**Approach:** An inversion is a property of a pair of positions, so use the pair loop. The inner loop begins at `first + 1`, which guarantees that `first` is the earlier position, and the rule `numbers[first] > numbers[second]` says the earlier value is the larger one. Strict `>` leaves equal values alone.

**Dry run:** Input `countInversions([3, 1, 2])`.

| first | second | values | out of order? | inversions after |
|---|---|---|---|---|
| 0 | 1 | 3, 1 | yes | 1 |
| 0 | 2 | 3, 2 | yes | 2 |
| 1 | 2 | 1, 2 | no | 2 |

**Time complexity:** O(n²), where n is `numbers.length`. A faster O(n log n) method exists, and it is based on merge sort, in a later topic.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Sorted lists give 0, reverse-sorted lists give the maximum `n * (n - 1) / 2`. An empty or one-element list gives 0.

**Additional test:** `countInversions([2, 2, 1])` is `2` (also asserted above): the two pairs of each 2 with the 1.

### Solution 39: Count Lattice Points in a Circle

```js
const assert = require('node:assert/strict');

function countLatticePoints(radius) {
  let points = 0;
  for (let x = -radius; x <= radius; x += 1) {
    for (let y = -radius; y <= radius; y += 1) {
      if (x * x + y * y <= radius * radius) {
        points += 1;
      }
    }
  }
  return points;
}

assert.equal(countLatticePoints(0), 1);
assert.equal(countLatticePoints(1), 5);
assert.equal(countLatticePoints(2), 13);
assert.equal(countLatticePoints(5), 81); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** Every point inside the circle also lies in the square whose sides run from `-radius` to `radius`, so the square is the universe. Two nested loops visit each whole-number point of that square once, and the distance rule `x * x + y * y <= radius * radius` decides whether it counts. Comparing squares avoids square roots and keeps everything in whole numbers.

**Dry run:** Input `countLatticePoints(1)`. The inner loop runs three trips for each `x`, so the table summarises it.

| x | y values that pass (`x*x + y*y <= 1`) | points added | points after |
|---|---|---|---|
| -1 | 0 | 1 | 1 |
| 0 | -1, 0, 1 | 3 | 4 |
| 1 | 0 | 1 | 5 |

**Time complexity:** O(r²), where r is `radius`: the loops make `(2r + 1)²` trips.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Radius 0 visits only `(0, 0)`, which qualifies. Points exactly on the edge (`x*x + y*y === radius*radius`) are included because of `<=`.

**Additional test:** `countLatticePoints(5)` is `81` (also asserted above).

### Solution 40: Count Numbers With All Different Digits

```js
const assert = require('node:assert/strict');

function countNumbersWithDistinctDigits(low, high) {
  let qualifying = 0;
  for (let number = low; number <= high; number += 1) {
    const digitCounts = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]; // fresh for every number
    let repeated = false;
    let remaining = number;
    do {
      const digit = remaining % 10;
      digitCounts[digit] += 1;
      if (digitCounts[digit] > 1) {
        repeated = true;
      }
      remaining = Math.floor(remaining / 10);
    } while (remaining > 0 && !repeated);

    if (!repeated) {
      qualifying += 1;
    }
  }
  return qualifying;
}

assert.equal(countNumbersWithDistinctDigits(1, 20), 19);
assert.equal(countNumbersWithDistinctDigits(10, 100), 81);
assert.equal(countNumbersWithDistinctDigits(11, 11), 0);
assert.equal(countNumbersWithDistinctDigits(0, 0), 1);
assert.equal(countNumbersWithDistinctDigits(100, 999), 648); // additional test: 9 * 9 * 8
console.log('Solution 40: all tests passed');
```

**Approach:** The outer loop counts the numbers that qualify. For each number, ten digit counters are created fresh and filled by taking digits off the right with `% 10`. As soon as a counter reaches 2, the number has a repeated digit and the digit loop stops early, because no later digit can undo it. The `do...while` form ensures the number 0 is examined once.

**Dry run:** Input `countNumbersWithDistinctDigits(10, 13)`.

| number | digits taken (right to left) | repeat found? | qualifying after |
|---|---|---|---|
| 10 | 0, 1 | no | 1 |
| 11 | 1, 1 (the second 1 repeats, so stop) | yes | 1 |
| 12 | 2, 1 | no | 2 |
| 13 | 3, 1 | no | 3 |

**Time complexity:** O(n * d), where n is the number of values in the range and d is the number of digits of the largest one (at most 6 here), because each number takes at most d digit steps plus the creation of a 10-slot array.

**Space complexity:** O(1) auxiliary: the ten counters are a fixed size and are replaced for each number.

**Edge cases:** The number 0 has one digit and qualifies. Three-digit numbers with distinct digits number `9 * 9 * 8 = 648`: nine choices for the first digit (not 0), nine for the second (not the first), eight for the third.

**Additional test:** `countNumbersWithDistinctDigits(100, 999)` is `648` (also asserted above).

### Solution 41: Count Subarrays With a Given Sum

The straightforward version first: choose a start, choose an end, add the stretch up.

```js
const assert = require('node:assert/strict');

function countSubarraysWithSum(numbers, target) {
  let count = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    for (let end = start; end < numbers.length; end += 1) {
      let sum = 0;
      for (let index = start; index <= end; index += 1) {
        sum += numbers[index];
      }
      if (sum === target) {
        count += 1;
      }
    }
  }
  return count;
}

assert.equal(countSubarraysWithSum([1, 2, 3], 3), 2);
assert.equal(countSubarraysWithSum([1, -1, 1, -1], 0), 4);
assert.equal(countSubarraysWithSum([], 0), 0);
assert.equal(countSubarraysWithSum([5], 5), 1);
assert.equal(countSubarraysWithSum([0, 0, 0], 0), 6); // additional test: 3 + 2 + 1 subarrays
console.log('Solution 41: all tests passed (three loops)');
```

**Approach:** Every subarray is decided by its start and end positions, with `start <= end`. For each choice the innermost loop adds the stretch up from scratch, and the counter goes up when the sum equals `target`. The `sum` is created inside the `end` loop so each stretch starts at 0.

**Dry run:** Input `countSubarraysWithSum([1, 2, 3], 3)`.

| start | end | stretch | sum | equals 3? | count after |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | no | 0 |
| 0 | 1 | 1, 2 | 3 | yes | 1 |
| 0 | 2 | 1, 2, 3 | 6 | no | 1 |
| 1 | 1 | 2 | 2 | no | 1 |
| 1 | 2 | 2, 3 | 5 | no | 1 |
| 2 | 2 | 3 | 3 | yes | 2 |

**Time complexity:** O(n³), where n is `numbers.length`: about `n * n / 2` stretches, each added up in up to n steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array has no subarrays. Zeros and negative numbers are allowed, so a sum can rise and fall; that is why the sum is recomputed or kept as a running total, and not compared with a limit that ends the search early.

**Additional test:** `countSubarraysWithSum([0, 0, 0], 0)` is `6` (also asserted above).

#### Improved approach: a running sum

When `end` moves one step to the right, the new stretch is the old stretch plus one element. There is no need to add everything again.

```js
const assert = require('node:assert/strict');

function countSubarraysWithSum(numbers, target) {
  let count = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    let sum = 0; // the sum of numbers[start..end], rebuilt for each start
    for (let end = start; end < numbers.length; end += 1) {
      sum += numbers[end];
      if (sum === target) {
        count += 1;
      }
    }
  }
  return count;
}

assert.equal(countSubarraysWithSum([1, 2, 3], 3), 2);
assert.equal(countSubarraysWithSum([1, -1, 1, -1], 0), 4);
assert.equal(countSubarraysWithSum([], 0), 0);
assert.equal(countSubarraysWithSum([0, 0, 0], 0), 6);
const long = [];
for (let index = 0; index < 3000; index += 1) {
  long.push((index % 7) - 3);
}
assert.equal(countSubarraysWithSum(long, 0), 1193051);
console.log('Solution 41: all tests passed (running sum)');
```

**Dry run of the improved approach:** Input `countSubarraysWithSum([1, 2, 3], 3)`.

| start | end | sum after adding `numbers[end]` | equals 3? | count after |
|---|---|---|---|---|
| 0 | 0 | 1 | no | 0 |
| 0 | 1 | 3 | yes | 1 |
| 0 | 2 | 6 | no | 1 |
| 1 | 1 | 2 | no | 1 |
| 1 | 2 | 5 | no | 1 |
| 2 | 2 | 3 | yes | 2 |

**Trade-offs:** The running sum cuts the time from O(n³) to O(n²) and uses no more memory, because each step adds one number instead of a whole stretch. It is the "first optimisation" for this problem. Later topics show a method that takes O(n) for the same question, using stored running totals.

### Solution 42: Count Triangles From Sticks

```js
const assert = require('node:assert/strict');

function countTriangles(sticks) {
  let triangles = 0;
  for (let first = 0; first < sticks.length; first += 1) {
    for (let second = first + 1; second < sticks.length; second += 1) {
      for (let third = second + 1; third < sticks.length; third += 1) {
        const a = sticks[first];
        const b = sticks[second];
        const c = sticks[third];
        if (a + b > c && a + c > b && b + c > a) {
          triangles += 1;
        }
      }
    }
  }
  return triangles;
}

assert.equal(countTriangles([2, 3, 4, 5]), 3);
assert.equal(countTriangles([1, 1, 2]), 0);
assert.equal(countTriangles([5, 5, 5, 5]), 4);
assert.equal(countTriangles([1, 2]), 0);
assert.equal(countTriangles([3, 4, 5]), 1); // additional test: exactly three sticks that work
console.log('Solution 42: all tests passed');
```

**Approach:** Three loops, each starting after the previous one, visit every choice of three different positions exactly once, in the same way the pair loop visits every pair once. The rule has three parts, and the triple is counted only if all three hold. Reading the lengths into `a`, `b` and `c` keeps the condition short.

**Dry run:** Input `countTriangles([2, 3, 4, 5])`.

| triple | a + b > c | a + c > b | b + c > a | triangle? | triangles after |
|---|---|---|---|---|---|
| 2, 3, 4 | 5 > 4 yes | 6 > 3 yes | 7 > 2 yes | yes | 1 |
| 2, 3, 5 | 5 > 5 no | | | no | 1 |
| 2, 4, 5 | 6 > 5 yes | 7 > 4 yes | 9 > 2 yes | yes | 2 |
| 3, 4, 5 | 7 > 5 yes | 8 > 4 yes | 9 > 3 yes | yes | 3 |

**Time complexity:** O(n³), where n is `sticks.length`: there are `n * (n - 1) * (n - 2) / 6` triples.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than three sticks give 0 because the innermost loop never runs. A flat triple such as (1, 1, 2) fails because it needs a strict `>`. Equal lengths are allowed.

**Additional test:** `countTriangles([3, 4, 5])` is `1` (also asserted above).

### Solution 43: Count Pythagorean Triples

Three loops first.

```js
const assert = require('node:assert/strict');

function countPythagoreanTriples(limit) {
  let triples = 0;
  for (let a = 1; a <= limit; a += 1) {
    for (let b = a + 1; b <= limit; b += 1) {
      for (let c = b + 1; c <= limit; c += 1) {
        if (a * a + b * b === c * c) {
          triples += 1;
        }
      }
    }
  }
  return triples;
}

assert.equal(countPythagoreanTriples(13), 3);
assert.equal(countPythagoreanTriples(5), 1);
assert.equal(countPythagoreanTriples(4), 0);
assert.equal(countPythagoreanTriples(0), 0);
assert.equal(countPythagoreanTriples(100), 52); // additional test
console.log('Solution 43: all tests passed (three loops)');
```

**Approach:** Choose `a`, then a larger `b`, then a larger `c`, all up to `limit`. The equation `a * a + b * b === c * c` involves only whole numbers, so the comparison is exact.

**Dry run:** Input `countPythagoreanTriples(6)`. The triple loops make 20 trips, so the table lists only the trips that match the equation (`a * a + b * b === c * c`) and summarises the rest.

| a | b | c | a*a + b*b | c*c | triples after |
|---|---|---|---|---|---|
| 3 | 4 | 5 | 25 | 25 | 1 |
| (all 19 other trips) | | | different from c*c | | 1 |

**Time complexity:** O(n³), where n is `limit`: about `n³ / 6` trips.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A limit below 5 has no triple. Multiples of a triple, such as (6, 8, 10), are counted as separate triples.

**Additional test:** `countPythagoreanTriples(100)` is `52` (also asserted above).

#### Improved approach: two loops and a check

For a given `a` and `b`, the equation fixes `c`: it must be the square root of `a * a + b * b`. So only `c` values that really are whole numbers need checking, and the innermost loop disappears.

```js
const assert = require('node:assert/strict');

function countPythagoreanTriples(limit) {
  let triples = 0;
  for (let a = 1; a <= limit; a += 1) {
    for (let b = a + 1; b <= limit; b += 1) {
      const sumOfSquares = a * a + b * b;
      const c = Math.round(Math.sqrt(sumOfSquares));
      if (c <= limit && c * c === sumOfSquares) {
        triples += 1;
      }
    }
  }
  return triples;
}

assert.equal(countPythagoreanTriples(13), 3);
assert.equal(countPythagoreanTriples(5), 1);
assert.equal(countPythagoreanTriples(4), 0);
assert.equal(countPythagoreanTriples(100), 52);
assert.equal(countPythagoreanTriples(2000), 1981);
console.log('Solution 43: all tests passed (two loops)');
```

**Dry run of the improved approach:** Input `countPythagoreanTriples(6)`, trips with `a = 3`.

| a | b | a*a + b*b | rounded square root | whole number? | triples after |
|---|---|---|---|---|---|
| 3 | 4 | 25 | 5 | yes, and 5 <= 6 | 1 |
| 3 | 5 | 34 | 6 | no, 36 is not 34 | 1 |
| 3 | 6 | 45 | 7 | no, and 7 > 6 | 1 |

**Trade-offs:** Two loops cost O(n²) instead of O(n³), which makes a limit of 2000 take a fraction of a second, where three loops would need over a billion trips. The price is a rounded square root and one extra check (`c * c === sumOfSquares`), which guards against numbers that only look whole after rounding.

### Solution 44: Count Rectangles in a Grid

```js
const assert = require('node:assert/strict');

function countRectangles(rows, columns) {
  let rectangles = 0;
  for (let height = 1; height <= rows; height += 1) {
    for (let width = 1; width <= columns; width += 1) {
      const placesDown = rows - height + 1;
      const placesAcross = columns - width + 1;
      rectangles += placesDown * placesAcross;
    }
  }
  return rectangles;
}

assert.equal(countRectangles(1, 1), 1);
assert.equal(countRectangles(2, 2), 9);
assert.equal(countRectangles(2, 3), 18);
assert.equal(countRectangles(0, 5), 0);
assert.equal(countRectangles(10, 10), (55 * 55)); // additional test: (10 * 11 / 2) squared
console.log('Solution 44: all tests passed');
```

**Approach:** Group the rectangles by size. A rectangle that is `height` squares tall fits in `rows - height + 1` different vertical positions (the fence-post rule again), and in the same way a width fits in `columns - width + 1` positions across. Positions down and across are independent, so they multiply. Adding the products over every size gives the total. Here the counter goes up by a whole product, not by 1, because one trip accounts for many rectangles of the same size.

**Dry run:** Input `countRectangles(2, 3)`.

| height | width | places down | places across | added | rectangles after |
|---|---|---|---|---|---|
| 1 | 1 | 2 | 3 | 6 | 6 |
| 1 | 2 | 2 | 2 | 4 | 10 |
| 1 | 3 | 2 | 1 | 2 | 12 |
| 2 | 1 | 1 | 3 | 3 | 15 |
| 2 | 2 | 1 | 2 | 2 | 17 |
| 2 | 3 | 1 | 1 | 1 | 18 |

**Time complexity:** O(rows * columns): one trip per size.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A grid with 0 rows or 0 columns never enters the loops and returns 0. A single row of `n` squares has `n * (n + 1) / 2` rectangles.

**Additional test:** `countRectangles(10, 10)` is `3025`, which is `55 * 55`, because `1 + 2 + ... + 10 = 55` (also asserted above).

### Solution 45: Count Palindromic Substrings

Checking every stretch first.

```js
const assert = require('node:assert/strict');

function countPalindromicSubstrings(text) {
  let palindromes = 0;
  for (let start = 0; start < text.length; start += 1) {
    for (let end = start; end < text.length; end += 1) {
      let left = start;
      let right = end;
      let isPalindrome = true;
      while (left < right) {
        if (text[left] !== text[right]) {
          isPalindrome = false;
          break;
        }
        left += 1;
        right -= 1;
      }
      if (isPalindrome) {
        palindromes += 1;
      }
    }
  }
  return palindromes;
}

assert.equal(countPalindromicSubstrings('aaa'), 6);
assert.equal(countPalindromicSubstrings('abc'), 3);
assert.equal(countPalindromicSubstrings('abba'), 6);
assert.equal(countPalindromicSubstrings(''), 0);
assert.equal(countPalindromicSubstrings('abcba'), 7); // additional test
console.log('Solution 45: all tests passed (every stretch)');
```

**Approach:** Every stretch is decided by `start` and `end`. For each, two index variables compare the outer characters and move inwards. `isPalindrome` belongs to one stretch, so it is created inside the loop and starts as `true`. The first mismatch sets it to `false`. A single character never enters the `while` loop, so it counts as a palindrome.

**Dry run:** Input `countPalindromicSubstrings('aba')`.

| start | end | stretch | palindrome? | palindromes after |
|---|---|---|---|---|
| 0 | 0 | a | yes | 1 |
| 0 | 1 | ab | no, a and b differ | 1 |
| 0 | 2 | aba | yes | 2 |
| 1 | 1 | b | yes | 3 |
| 1 | 2 | ba | no | 3 |
| 2 | 2 | a | yes | 4 |

**Time complexity:** O(n³), where n is `text.length`: about `n * n / 2` stretches, each checked in up to `n / 2` steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty text returns 0. A text of identical letters is the most work: every stretch is a palindrome.

**Additional test:** `countPalindromicSubstrings('abcba')` is `7` (the five letters, `bcb` and `abcba`), also asserted above.

#### Improved approach: grow outwards from each centre

A palindrome mirrors around its centre. For a text of length `n` there are `2 * n - 1` centres: each character, and each gap between two neighbouring characters. From a centre, widen the stretch one step on each side for as long as the two end characters match, and count every step that works.

```js
const assert = require('node:assert/strict');

function countPalindromicSubstrings(text) {
  let palindromes = 0;
  for (let centre = 0; centre < 2 * text.length - 1; centre += 1) {
    let left = Math.floor(centre / 2);
    let right = left + (centre % 2); // an even centre is the gap between left and left + 1
    while (left >= 0 && right < text.length && text[left] === text[right]) {
      palindromes += 1;
      left -= 1;
      right += 1;
    }
  }
  return palindromes;
}

assert.equal(countPalindromicSubstrings('aaa'), 6);
assert.equal(countPalindromicSubstrings('abc'), 3);
assert.equal(countPalindromicSubstrings('abba'), 6);
assert.equal(countPalindromicSubstrings(''), 0);
assert.equal(countPalindromicSubstrings('a'.repeat(2000)), 2001000);
console.log('Solution 45: all tests passed (centres)');
```

**Dry run of the improved approach:** Input `'abba'`. There are 7 centres.

| centre | left, right at the start | widening steps that match | palindromes after |
|---|---|---|---|
| 0 | 0, 0 | a | 1 |
| 1 | 0, 1 | none (a and b differ) | 1 |
| 2 | 1, 1 | b | 2 |
| 3 | 1, 2 | bb, then abba | 4 |
| 4 | 2, 2 | b | 5 |
| 5 | 2, 3 | none | 5 |
| 6 | 3, 3 | a | 6 |

**Trade-offs:** The centre method does work only for palindromes that exist, so it takes O(n²) in the worst case (all letters equal) and much less on ordinary text, against O(n³) for checking every stretch. Both use O(1) extra space. The extra idea needed is that a palindrome stays a palindrome when you remove its outer pair, which is why one step of widening can reuse the work of the previous step.

### Solution 46: Count Trailing Zeros of a Factorial

Counting the factors of 5 number by number first.

```js
const assert = require('node:assert/strict');

function countFactorialTrailingZeros(n) {
  let fives = 0;
  for (let number = 1; number <= n; number += 1) {
    let remaining = number;
    while (remaining % 5 === 0) {
      fives += 1;
      remaining = remaining / 5;
    }
  }
  return fives;
}

assert.equal(countFactorialTrailingZeros(5), 1);
assert.equal(countFactorialTrailingZeros(25), 6);
assert.equal(countFactorialTrailingZeros(4), 0);
assert.equal(countFactorialTrailingZeros(0), 0);
assert.equal(countFactorialTrailingZeros(100), 24); // additional test
console.log('Solution 46: all tests passed (factor by factor)');
```

**Approach:** Each trailing zero needs one factor 10 = 2 * 5, and factors of 2 are always more plentiful than factors of 5, so the factors of 5 decide the answer. For every number from 1 to `n`, a copy is divided by 5 as long as the remainder is 0, and each division counts one factor of 5. The number 25 is divided twice (25, then 5), which is why it counts for two. Because the loop only counts factors, the huge number `n!` is never built.

**Dry run:** Input `countFactorialTrailingZeros(25)`. Numbers that are not multiples of 5 add nothing, so only the multiples of 5 are listed.

| number | divisions by 5 | fives after |
|---|---|---|
| 5 | 1 (5 becomes 1) | 1 |
| 10 | 1 (10 becomes 2) | 2 |
| 15 | 1 | 3 |
| 20 | 1 | 4 |
| 25 | 2 (25 becomes 5, then 1) | 6 |

**Time complexity:** O(n): each number takes one remainder test, plus a few more for multiples of 5. The extra divisions are few, because the average number of factors of 5 per number is below 1/4.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` and `n = 1` give 0 (and `0! = 1! = 1` has no trailing zero). The results jump at 5, 10, 15, 20 and 25.

**Additional test:** `countFactorialTrailingZeros(100)` is `24` (also asserted above).

#### Improved approach: count by powers of five

Among the numbers 1 to `n`, `Math.floor(n / 5)` are multiples of 5 (each holds at least one factor of 5). Of those, `Math.floor(n / 25)` are also multiples of 25 and hold a second factor. `Math.floor(n / 125)` hold a third, and so on. Adding the layers counts every factor exactly once.

```js
const assert = require('node:assert/strict');

function countFactorialTrailingZeros(n) {
  let fives = 0;
  let powerOfFive = 5;
  while (powerOfFive <= n) {
    fives += Math.floor(n / powerOfFive);
    powerOfFive *= 5;
  }
  return fives;
}

function countByFactors(n) {
  let fives = 0;
  for (let number = 1; number <= n; number += 1) {
    let remaining = number;
    while (remaining % 5 === 0) {
      fives += 1;
      remaining = remaining / 5;
    }
  }
  return fives;
}

assert.equal(countFactorialTrailingZeros(5), 1);
assert.equal(countFactorialTrailingZeros(25), 6);
assert.equal(countFactorialTrailingZeros(100), 24);
assert.equal(countFactorialTrailingZeros(1000000000000), 249999999997);
for (let n = 0; n <= 2000; n += 1) {
  assert.equal(countFactorialTrailingZeros(n), countByFactors(n));
}
console.log('Solution 46: all tests passed (powers of five)');
```

**Dry run of the improved approach:** Input `countFactorialTrailingZeros(100)`.

| powerOfFive | `Math.floor(100 / powerOfFive)` | fives after |
|---|---|---|
| 5 | 20 | 20 |
| 25 | 4 | 24 |
| 125 | not used, because 125 is above 100 | 24 |

**Trade-offs:** The first version does about `n` steps, so a trillion would take hours. The second does about `log₅ n` steps (17 for a trillion), so it answers instantly. The reasoning is harder, which is why the test loop compares the two methods for every `n` up to 2000.

### Solution 47: Count Ways to Make Change

```js
const assert = require('node:assert/strict');

function countChangeWays(amount) {
  let ways = 0;
  for (let tens = 0; tens * 10 <= amount; tens += 1) {
    for (let fives = 0; tens * 10 + fives * 5 <= amount; fives += 1) {
      for (let twos = 0; tens * 10 + fives * 5 + twos * 2 <= amount; twos += 1) {
        // The rest of the amount is paid in 1-coins, which is exactly one way.
        ways += 1;
      }
    }
  }
  return ways;
}

assert.equal(countChangeWays(5), 4);
assert.equal(countChangeWays(10), 11);
assert.equal(countChangeWays(0), 1);
assert.equal(countChangeWays(1), 1);
assert.equal(countChangeWays(100), 2156); // additional test
console.log('Solution 47: all tests passed');
```

**Approach:** A way is decided by how many of each coin are used, so the nested loops choose the number of 10s, then 5s, then 2s. Each loop runs while the value chosen so far still fits in `amount`. The 1-coins are not a free choice: they must make up whatever is left, which is a single possibility, so each valid (tens, fives, twos) triple adds exactly 1. Because the coin types are always chosen in the same order, `2 + 1 + 2` and `2 + 2 + 1` are never counted separately.

**Dry run:** Input `countChangeWays(5)`. For each (tens, fives) the innermost loop tries twos = 0, 1, 2, ... while the total stays at most 5.

| tens | fives | values of twos that fit | ways added | ways after |
|---|---|---|---|---|
| 0 | 0 | 0, 1, 2 (values 0, 2, 4) | 3 | 3 |
| 0 | 1 | 0 (value 5; one more 2 would give 7) | 1 | 4 |

With `tens = 1` the value 10 is above 5, so the outer loop stops after `tens = 0`. The four ways are five 1-coins; two 2-coins and a 1-coin; one 2-coin and three 1-coins; one 5-coin.

**Time complexity:** O(a³) in the worst case, where a is `amount`, but with a small constant: the loops make roughly `a³ / 600` trips. For `a = 1000` that is a few million.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `amount = 0` gives 1 (no coins). `amount = 1` gives 1 (one 1-coin). Amounts that are not multiples of anything still work, because the 1-coins absorb the remainder.

**Additional test:** `countChangeWays(100)` is `2156` (also asserted above).

### Solution 48: Count Equal Pairs by Sorting

The straightforward pairs loop first.

```js
const assert = require('node:assert/strict');

function countEqualPairs(items) {
  let pairs = 0;
  for (let first = 0; first < items.length; first += 1) {
    for (let second = first + 1; second < items.length; second += 1) {
      if (items[first] === items[second]) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countEqualPairs([1, 2, 1, 1]), 3);
assert.equal(countEqualPairs([3, 1, 3, 1]), 2);
assert.equal(countEqualPairs([1, 2, 3]), 0);
assert.equal(countEqualPairs([]), 0);
assert.equal(countEqualPairs([7, 7, 7, 7]), 6); // additional test: 4 * 3 / 2
console.log('Solution 48: all tests passed (pairs loop)');
```

**Approach:** The same pair loop as before, with the rule "the two values are equal".

**Dry run:** Input `countEqualPairs([1, 2, 1, 1])`.

| first | second | values | equal? | pairs after |
|---|---|---|---|---|
| 0 | 1 | 1, 2 | no | 0 |
| 0 | 2 | 1, 1 | yes | 1 |
| 0 | 3 | 1, 1 | yes | 2 |
| 1 | 2 | 2, 1 | no | 2 |
| 1 | 3 | 2, 1 | no | 2 |
| 2 | 3 | 1, 1 | yes | 3 |

**Time complexity:** O(n²), where n is `items.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty or one-item array gives 0. When all items are equal, every pair counts: `n * (n - 1) / 2`.

**Additional test:** `countEqualPairs([7, 7, 7, 7])` is `6` (also asserted above).

#### Improved approach: sort a copy and count along the runs

After sorting, equal values sit next to each other in **runs**. Walk through the sorted copy. An item that continues a run of length `r` (counting itself) is equal to the `r - 1` items before it in the run, so it forms `r - 1` new pairs. A run of length `r` adds `0 + 1 + ... + (r - 1) = r * (r - 1) / 2` pairs in total.

```js
const assert = require('node:assert/strict');

function countEqualPairs(items) {
  const sorted = items.slice().sort((a, b) => a - b); // a copy, so the input is not changed
  let pairs = 0;
  let runLength = 0;
  for (let index = 0; index < sorted.length; index += 1) {
    if (index > 0 && sorted[index] === sorted[index - 1]) {
      runLength += 1;
    } else {
      runLength = 1;
    }
    pairs += runLength - 1;
  }
  return pairs;
}

const original = [3, 1, 3, 1];
assert.equal(countEqualPairs(original), 2);
assert.deepEqual(original, [3, 1, 3, 1]); // the input is untouched
assert.equal(countEqualPairs([1, 2, 1, 1]), 3);
assert.equal(countEqualPairs([1, 2, 3]), 0);
assert.equal(countEqualPairs([]), 0);
assert.equal(countEqualPairs([7, 7, 7, 7]), 6);

const many = [];
for (let index = 0; index < 100000; index += 1) {
  many.push(index % 1000);
}
assert.equal(countEqualPairs(many), 4950000); // 1000 values, each in a run of 100: 1000 * (100 * 99 / 2)
console.log('Solution 48: all tests passed (sorted runs)');
```

**Dry run of the improved approach:** Input `[1, 2, 1, 1]`, which sorts to `[1, 1, 1, 2]`.

| index | sorted[index] | same as the item before? | runLength | pairs after |
|---|---|---|---|---|
| 0 | 1 | no (first item) | 1 | 0 |
| 1 | 1 | yes | 2 | 1 |
| 2 | 1 | yes | 3 | 3 |
| 3 | 2 | no | 1 | 3 |

**Trade-offs:** Sorting costs O(n log n) time and O(n) extra space for the copy, against O(n²) time and O(1) space for the pairs loop. For 100,000 items that is about 1.7 million steps against five billion. The numeric comparator `(a, b) => a - b` is needed because the default sort orders numbers as text (10 would come before 9). The frequency-counters topic in Phase 3 reaches O(n) using a lookup table.

### Solution 49: Count Pairs Divisible by K

The straightforward pairs loop first.

```js
const assert = require('node:assert/strict');

function countPairsDivisibleBy(numbers, k) {
  let pairs = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if ((numbers[first] + numbers[second]) % k === 0) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countPairsDivisibleBy([1, 2, 3, 4, 5], 3), 4);
assert.equal(countPairsDivisibleBy([5, 10, 15], 5), 3);
assert.equal(countPairsDivisibleBy([1, 2], 5), 0);
assert.equal(countPairsDivisibleBy([], 3), 0);
assert.equal(countPairsDivisibleBy([2, 2, 2], 2), 3); // additional test: k = 2, every sum is even
console.log('Solution 49: all tests passed (pairs loop)');
```

**Approach:** The pair loop with the rule "the sum leaves remainder 0 when divided by `k`".

**Dry run:** Input `countPairsDivisibleBy([1, 2, 3, 4, 5], 3)`. There are 10 pairs. The table lists the pairs in loop order.

| first | second | sum | divisible by 3? | pairs after |
|---|---|---|---|---|
| 0 | 1 | 3 | yes | 1 |
| 0 | 4 | 6 | yes | 2 |
| 1 | 3 | 6 | yes | 3 |
| 3 | 4 | 9 | yes | 4 |
| (the other 6 pairs) | | 4, 5, 5, 7, 7, 8 | no | 4 |

**Time complexity:** O(n²), where n is `numbers.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives 0. `k = 1` makes every sum divisible, so all `n * (n - 1) / 2` pairs count.

**Additional test:** `countPairsDivisibleBy([2, 2, 2], 2)` is `3` (also asserted above).

#### Improved approach: count the remainders

Only the remainder of each number matters: `(a + b) % k` is 0 exactly when the remainders of `a` and `b` add up to 0 or to `k`. So one pass counts how many numbers have each remainder into an array of `k` counters, and the pairs follow from the counters.

```js
const assert = require('node:assert/strict');

function pairsAmong(count) {
  return (count * count - count) / 2; // count * (count - 1) / 2, written to avoid a negative zero
}

function countPairsDivisibleBy(numbers, k) {
  const remainderCounts = [];
  for (let remainder = 0; remainder < k; remainder += 1) {
    remainderCounts.push(0);
  }
  for (let index = 0; index < numbers.length; index += 1) {
    remainderCounts[numbers[index] % k] += 1;
  }

  let pairs = pairsAmong(remainderCounts[0]); // remainder 0 pairs with remainder 0
  for (let remainder = 1; remainder * 2 < k; remainder += 1) {
    pairs += remainderCounts[remainder] * remainderCounts[k - remainder];
  }
  if (k % 2 === 0) {
    pairs += pairsAmong(remainderCounts[k / 2]); // the middle remainder pairs with itself
  }
  return pairs;
}

function bruteForce(numbers, k) {
  let pairs = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if ((numbers[first] + numbers[second]) % k === 0) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countPairsDivisibleBy([1, 2, 3, 4, 5], 3), 4);
assert.equal(countPairsDivisibleBy([5, 10, 15], 5), 3);
assert.equal(countPairsDivisibleBy([1, 2], 5), 0);
assert.equal(countPairsDivisibleBy([], 3), 0);
for (let k = 1; k <= 9; k += 1) {
  const sample = [3, 3, 3, 6, 9, 7, 14, 21, 1, 13, 0, 4, 8, 12];
  assert.equal(countPairsDivisibleBy(sample, k), bruteForce(sample, k));
}
const many = [];
for (let index = 0; index < 100000; index += 1) {
  many.push(index);
}
assert.equal(countPairsDivisibleBy(many, 2), 2 * pairsAmong(50000)); // both parities: 50000 evens and 50000 odds
console.log('Solution 49: all tests passed (remainder counters)');
```

**Dry run of the improved approach:** Input `countPairsDivisibleBy([1, 2, 3, 4, 5], 3)`. The remainders are 1, 2, 0, 1, 2, so `remainderCounts` is `[1, 2, 2]`.

| step | calculation | pairs after |
|---|---|---|
| remainder 0 with itself | `pairsAmong(1)` = 0 | 0 |
| remainder 1 with remainder 2 | `2 * 2` = 4 | 4 |
| `k` is odd, so there is no middle remainder | | 4 |

**Trade-offs:** The pairs loop takes O(n²) time and O(1) space. The counting version takes O(n + k) time and O(k) extra space (`k` is at most 100 here, so the counter array is tiny). It needs the observation that only remainders matter, and care with the two special remainders (0, and `k / 2` when `k` is even) that pair with themselves.

### Solution 50: Build a Text Report

```js
const assert = require('node:assert/strict');

function makeTextReport(text) {
  const alphabet = 'abcdefghijklmnopqrstuvwxyz';
  const vowelLetters = 'aeiou';
  const counts = [];
  for (let slot = 0; slot < 26; slot += 1) {
    counts.push(0);
  }

  let words = 0;
  let letters = 0;
  let vowels = 0;
  for (let index = 0; index < text.length; index += 1) {
    const character = text[index];
    if (character !== ' ' && (index === 0 || text[index - 1] === ' ')) {
      words += 1;
    }
    const lower = character.toLowerCase();
    const slot = alphabet.indexOf(lower);
    if (slot !== -1) {
      counts[slot] += 1;
      letters += 1;
      if (vowelLetters.includes(lower)) {
        vowels += 1;
      }
    }
  }

  let differentLetters = 0;
  let bestSlot = 0;
  for (let slot = 0; slot < counts.length; slot += 1) {
    if (counts[slot] > 0) {
      differentLetters += 1;
    }
    if (counts[slot] > counts[bestSlot]) {
      bestSlot = slot; // strict ">" keeps the alphabetically earlier letter on a tie
    }
  }

  let mostCommonLetter = '';
  if (letters > 0) {
    mostCommonLetter = alphabet[bestSlot];
  }
  return {
    words: words,
    vowels: vowels,
    consonants: letters - vowels,
    differentLetters: differentLetters,
    mostCommonLetter: mostCommonLetter,
  };
}

assert.deepEqual(makeTextReport('Hello, World!'), {
  words: 2, vowels: 3, consonants: 7, differentLetters: 7, mostCommonLetter: 'l',
});
assert.deepEqual(makeTextReport('  A  a  '), {
  words: 2, vowels: 2, consonants: 0, differentLetters: 1, mostCommonLetter: 'a',
});
assert.deepEqual(makeTextReport(''), {
  words: 0, vowels: 0, consonants: 0, differentLetters: 0, mostCommonLetter: '',
});
assert.deepEqual(makeTextReport('123 456'), { // additional test: words without letters
  words: 2, vowels: 0, consonants: 0, differentLetters: 0, mostCommonLetter: '',
});
console.log('Solution 50: all tests passed');
```

**Approach:** One loop collects four things at once: word beginnings (the rule from Problem 21), and for each letter its slot counter, the running total of letters, and the vowel total. The consonants need no counter of their own, because every letter that is not a vowel is a consonant. A second, short loop scans the 26 counters: it counts the nonzero ones (different letters) and remembers the slot with the strictly largest count. The empty string is returned when the text holds no letters, because with all counters at 0 the scan would otherwise report `'a'`.

**Dry run:** Input `'Hi, hi!'`.

| index | character | begins a word? | letter slot | words | letters | vowels |
|---|---|---|---|---|---|---|
| 0 | H | yes | 7 (h) | 1 | 1 | 0 |
| 1 | i | no | 8 (i) | 1 | 2 | 1 |
| 2 | , | no | none | 1 | 2 | 1 |
| 3 | (space) | no | none | 1 | 2 | 1 |
| 4 | h | yes | 7 (h) | 2 | 3 | 1 |
| 5 | i | no | 8 (i) | 2 | 4 | 2 |
| 6 | ! | no | none | 2 | 4 | 2 |

The counters are `h: 2` and `i: 2`. The scan finds two different letters, and slot 7 (`h`) keeps the title on the tie. The report is `{ words: 2, vowels: 2, consonants: 2, differentLetters: 2, mostCommonLetter: 'h' }`.

**Time complexity:** O(n + 26), which is O(n), where n is `text.length`.

**Space complexity:** O(1) auxiliary: 26 counters and a handful of numbers, whatever the length of the text. The returned object has five properties.

**Edge cases:** An empty text, or a text with only digits and punctuation, has no letters and returns `''` for the most common letter. Capitals and small letters share a counter. Spaces never count as letters.

**Additional test:** `makeTextReport('123 456')` has two words and no letters (also asserted above).
