# Sorting Basics with sort() and Comparators: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [Searching and Filtering Arrays](../02-searching-and-filtering/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Explain why `sort()` with no argument compares **text**, and write a **comparator** for numbers, words, object fields and computed values.
- Read a comparator's result correctly: negative means `a` first, positive means `b` first, zero means a tie.
- Remember that `sort` **changes the array and returns that same array**, and sort a copy with `slice()` when the original order matters.
- Use **stability** to predict the order of ties and to sort in two passes.
- Combine keys in one comparator: a second key that is looked at only when the first one ties.
- Sort the characters of a string, and check whether an array is sorted with one pass over neighbours.
- Answer questions from a sorted copy: smallest and largest, median, duplicates, k-th smallest, closest values.
- Decide whether a problem needs a sort at all, and state its cost: sorting n items is O(n log n).

## The concept in brief

`sort` rearranges an array in place and hands back that same array. Without a comparator it compares items as text, so `10` comes before `9` and capital letters come before lowercase ones. A comparator `(a, b) => ...` returns a number whose **sign** decides the order: negative puts `a` first, positive puts `b` first, zero is a tie that keeps the original order (sorting is stable). The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
items.sort();                          default: compare as text (fine for lowercase words)
items.sort((a, b) => a - b);           numbers, smallest first      (b - a for biggest first)
items.sort((a, b) => a.localeCompare(b));   words, dictionary order (swap a and b to reverse)
items.slice().sort(...);               sort a COPY, the original keeps its order
```

| Comparator for | Write |
|---|---|
| a number field | `(a, b) => a.price - b.price` |
| a text field | `(a, b) => a.name.localeCompare(b.name)` |
| two keys | `if (a.x !== b.x) { return a.x - b.x; }` then `return a.y.localeCompare(b.y);` |

**Reminders.** The comparator must return a **number**, never `true` or `false`, and never nothing (a `{ }` body needs `return`). `a - b` is for numbers only. A string has no `sort`; use `word.split('').sort().join('')`. **Cost note:** sorting n items takes O(n log n) time. The engine's sort may use up to O(n) scratch memory, so each solution counts that, plus the copy we make.

**Checking your work.** Put this line at the top of your file and write one check per example in the problem:

```js
const assert = require('node:assert/strict');
```

```js
assert.deepEqual(sortedCopy([3, 1, 2]), [1, 2, 3]);
assert.equal(median([4, 1, 3, 2]), 2.5);
```

Use `assert.equal` for single values and `assert.deepEqual` for arrays and objects. When a problem says the input must stay unchanged, keep the array in a variable and check it after the call.

## Worked examples

### Worked Example 1: Coldest Day

**Restate the task.** Write `coldestDay` so that it returns the name of the day with the lowest temperature. If two days tie, return the one listed first. The input list must not change.

**Inputs and output.** `readings`: a non-empty array of objects such as `{ day: 'Mon', temp: 4 }`. Output: the `day` text of the coldest reading.

**Solve it by hand first.** Temperatures `4, -2, 0, -2` on Mon, Tue, Wed, Thu. The lowest is -2, which Tue and Thu share. Tue comes first in the list, so the answer is `'Tue'`. A sort puts the coldest reading at index 0; because the sort is stable, Tue stays ahead of Thu.

**Plan in pseudocode.**

```text
copy = a copy of readings
sort copy by temp, smallest first
return the day of copy[0]
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function coldestDay(readings) {
  const sorted = readings.slice().sort((a, b) => a.temp - b.temp);
  return sorted[0].day;
}

const week = [
  { day: 'Mon', temp: 4 },
  { day: 'Tue', temp: -2 },
  { day: 'Wed', temp: 0 },
  { day: 'Thu', temp: -2 },
];
assert.equal(coldestDay(week), 'Tue'); // Tue and Thu tie, Tue was listed first
assert.equal(coldestDay([{ day: 'Sun', temp: 9 }]), 'Sun');
assert.equal(week[0].day, 'Mon'); // the original list is untouched
console.log('coldestDay works');
```

```output
coldestDay works
```

**Trace of the first call.**

| Step | What happens | `sorted` (days with temps) |
|---|---|---|
| 1 | `slice()` copies the list | Mon 4, Tue -2, Wed 0, Thu -2 |
| 2 | `a.temp - b.temp` is negative when `a` is colder, so colder goes first; Tue and Thu give 0 and keep their order | Tue -2, Thu -2, Wed 0, Mon 4 |
| 3 | `sorted[0].day` | `'Tue'` |

**Why this shape?** The comparator names the field, the copy protects the caller's list, and stability settles the tie without extra code. (A single scan for the minimum would be faster, but sorting is the tool this topic practises.)

### Worked Example 2: Merge Two Lists in Order

**Restate the task.** Write `mergeSorted` so that it returns one new array holding every number from both input arrays, smallest first.

**Inputs and output.** `first`, `second`: arrays of numbers (possibly empty). Output: a new array with all `first.length + second.length` numbers in ascending order. Neither input changes.

**Solve it by hand first.** `[1, 4, 9]` and `[2, 3, 10]` give `[1, 2, 3, 4, 9, 10]`. The common trap is the default sort, which would give `[1, 10, 2, 3, 4, 9]`. Joining the two lists first with `concat` builds a new array, so sorting it cannot damage either input.

**Plan in pseudocode.**

```text
joined = first joined with second (a new array)
sort joined with the numeric comparator
return joined
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function mergeSorted(first, second) {
  return first.concat(second).sort((a, b) => a - b);
}

const left = [1, 4, 9];
assert.deepEqual(mergeSorted(left, [2, 3, 10]), [1, 2, 3, 4, 9, 10]);
assert.deepEqual(left, [1, 4, 9]); // inputs unchanged
assert.deepEqual(mergeSorted([], [5]), [5]);
assert.deepEqual(mergeSorted([2, 2], [2]), [2, 2, 2]);
console.log('mergeSorted works');
```

```output
mergeSorted works
```

**Trace of the first call.**

| Step | What happens | Value |
|---|---|---|
| 1 | `first.concat(second)` | `[1, 4, 9, 2, 3, 10]` (a new array) |
| 2 | `sort((a, b) => a - b)` rearranges that new array | `[1, 2, 3, 4, 9, 10]` |
| 3 | `return` hands it back | the same new array |

**Testing habit to copy.** Check the result **and** check that the inputs are unchanged. Phase 6 shows how to merge two already sorted lists faster than sorting everything again.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C4, C5 and G.
2. **Do the problems in order.** Problems 01 to 10 each use one idea. Later problems combine them.
3. **For every problem:**
   - Read the description and examples. Work an example out **by hand**, writing the array after each step.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one check for each example.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. The third hint gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the solution and compare. Read its trace table.
4. **Tick the Practice status boxes** as you go.
5. **Say what changes.** Each description says whether the function changes the array it was given or returns a new one. Problems 01 to 04 change the input on purpose.
6. **Allowed tools.** Use the built-in `sort` with comparators, plus loops, `slice`, `concat`, `map`, `filter`, `indexOf` and the other array and string methods from earlier lessons. Do not write your own sorting algorithm: that is Phase 6. `reduce`, spread (`...`) and `toSorted` are left out of the solutions.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Alphabetize in Place | Beginner | default `sort()` on lowercase words changes the array |
| 2 | Smallest First | Beginner | `(a, b) => a - b`, and `sort` returns the same array |
| 3 | Biggest First | Beginner | swapping `a` and `b` reverses the order |
| 4 | Fix the Scoreboard | Beginner | the default order is text order for numbers |
| 5 | Sorted Copy | Beginner | `slice().sort(...)` keeps the original |
| 6 | Dictionary Order | Beginner | `localeCompare` for words |
| 7 | Shortest Word First | Beginner | comparing by `length`, ties keep their order |
| 8 | Sort the Letters | Beginner | `split`, `sort`, `join` on a string |
| 9 | Cheapest First | Beginner | comparing by a number field of objects |
| 10 | Lowest and Highest | Beginner | the two ends of a sorted copy |
| 11 | Capitals First | Beginner | predicting the default order of mixed case |
| 12 | Ignore the Case | Beginner | lowercasing inside the comparator |
| 13 | Z to A | Beginner | reversing `localeCompare` |
| 14 | Numbers Written as Text | Beginner | converting inside the comparator |
| 15 | Products by Name | Beginner | comparing by a text field of objects |
| 16 | Top Three Scores | Beginner | biggest first, then `slice(0, 3)` |
| 17 | Is It Sorted | Beginner | checking neighbouring pairs |
| 18 | Same Letters | Beginner | equal sorted letters |
| 19 | Kth Smallest | Beginner | position `k - 1` of a sorted copy |
| 20 | The Boolean Comparator | Beginner | fixing a comparator that returns `true` or `false` |
| 21 | Median | Basic | middle of a sorted copy, odd and even lengths |
| 22 | Rank the Books | Basic | two keys: rating, then title |
| 23 | Length Then Alphabet | Basic | two keys with `localeCompare` |
| 24 | Two Passes, Two Keys | Basic | using stability to sort twice |
| 25 | Has Duplicates | Basic | equal values become neighbours |
| 26 | Unscored Players Last | Basic | special values inside a comparator |
| 27 | Birthdays in Order | Basic | a computed numeric key from text |
| 28 | Order by Last Letter | Basic | a derived key and stable ties |
| 29 | Even Before Odd | Basic | grouping rule first, value second |
| 30 | Natural File Order | Basic | `localeCompare` with `numeric: true` |
| 31 | Smallest Gap | Intermediate | the smallest difference is between neighbours |
| 32 | Closest to Target | Intermediate | sorting by distance, tie-break by value |
| 33 | Rank the Scores | Intermediate | ranks from a sorted copy and `indexOf` |
| 34 | Third Largest Distinct | Intermediate | skipping equal neighbours |
| 35 | Unique and Sorted | Intermediate | sort, then keep one of each value |
| 36 | Leaderboard | Intermediate | three keys in one comparator |
| 37 | Sort by Average | Intermediate | compute each key once, not inside the comparator |
| 38 | Surname First | Intermediate | `split`, two keys, and formatting |
| 39 | Which Direction | Intermediate | one pass that classifies an array |
| 40 | Sort the Points | Intermediate | sorting arrays of arrays by two positions |
| 41 | How Many Out of Place | Medium | comparing an array with its sorted copy |
| 42 | Largest Number From Pieces | Medium | a comparator built from joined text |
| 43 | Sort by Digit Sum | Medium | a computed key from digit arithmetic |
| 44 | Alien Dictionary Order | Medium | a custom alphabet and a sortedness check |
| 45 | Sort by Set Bits | Medium | counting binary ones as a sort key |
| 46 | Longest Consecutive Run | Medium | sort, skip equals, count runs |
| 47 | Shortest Stretch to Sort | Medium | first and last mismatch with the sorted copy |
| 48 | Was the Sort Stable | Medium | verifying stability from original positions |
| 49 | Page Ranges | Medium | sorting, then compressing runs into text |
| 50 | Department Report | Medium | three keys plus formatted output |

## Problems

### Problem 01: Alphabetize in Place

- **Difficulty:** Beginner
- **Concepts:** `sort()` with no argument, changing an array in place
- **Problem description:** A librarian keeps a list of lowercase book words in an array. Fill in `alphabetizeInPlace` so that the array it receives ends up in alphabetical order. The function **changes the array it was given** and returns nothing. For plain lowercase words the default `sort()` already compares letter by letter, so it needs no comparator.
- **Input:** `words`, an array of strings (possibly empty).
- **Output:** nothing is returned. The array passed in has been rearranged.
- **Constraints:** every word uses only the letters `a` to `z` (no capitals, digits or spaces).
- **Example:**

  ```text
  Input:  const words = ['pear', 'apple', 'fig'];
          alphabetizeInPlace(words);
  Output: words is now ['apple', 'fig', 'pear']
  Input:  const none = [];
          alphabetizeInPlace(none);
  Output: none is still []
  ```

- **Explanation:** The first letters are `p`, `a`, `f`, and in the alphabet `a` comes before `f`, which comes before `p`. When two words start with the same letters, the shorter word comes first (`kit` before `kite`).
- **Hints:**
  - **Hint 1:** Arrays have a method that rearranges the array it is called on.
  - **Hint 2:** The method is `sort`. For lowercase words you can call it with no arguments.
  - **Hint 3:** One line: `words.sort();`. Nothing needs to be returned.
- **Starter code:**

  ```js
  function alphabetizeInPlace(words) {
    // TODO: put the words in alphabetical order, changing the array itself
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Smallest First

- **Difficulty:** Beginner
- **Concepts:** comparator `(a, b) => a - b`, `sort` returns the same array
- **Problem description:** Fill in `smallestFirst` so that it sorts an array of numbers from smallest to largest. It **changes the array it was given** and also returns that same array. The default `sort()` would put `10` before `9`, so you need a comparator that returns a negative number when `a` is smaller than `b`.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** the same array, now sorted smallest first.
- **Constraints:** every element is a finite number; negatives and duplicates are allowed.
- **Example:**

  ```text
  Input:  const scores = [30, 5, 12];
          const result = smallestFirst(scores);
  Output: result is [5, 12, 30]; scores is also [5, 12, 30]
  Input:  smallestFirst([10, 9, 100, 1])
  Output: [1, 9, 10, 100]
  ```

- **Explanation:** `5 - 12` is negative, so 5 goes first. `result` and `scores` are two names for one array, because `sort` hands back the array it rearranged.
- **Hints:**
  - **Hint 1:** What does the default `sort()` do with `[10, 9, 100, 1]`? Try it.
  - **Hint 2:** `sort` accepts a function of two items that returns a negative, zero or positive number.
  - **Hint 3:** `numbers.sort((a, b) => a - b)` already returns the sorted array, so return it.
- **Starter code:**

  ```js
  function smallestFirst(numbers) {
    // TODO: sort numbers smallest first and return the same array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Biggest First

- **Difficulty:** Beginner
- **Concepts:** descending order, swapping `a` and `b`
- **Problem description:** A high-score table shows the biggest score on top. Fill in `biggestFirst` so that it sorts an array of numbers from largest to smallest. Like Problem 02 it **changes the array it was given** and returns that same array.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** the same array, sorted biggest first.
- **Constraints:** every element is a finite number; negatives and duplicates are allowed.
- **Example:**

  ```text
  Input:  biggestFirst([3, -1, 3, 10])
  Output: [10, 3, 3, -1]
  Input:  biggestFirst([7])
  Output: [7]
  ```

- **Explanation:** Biggest first means the pair `(a, b)` must give a negative number when `a` is the bigger one. `b - a` does that: for `a = 10`, `b = 3` it is `3 - 10 = -7`. The two 3s tie and stay together.
- **Hints:**
  - **Hint 1:** Start from the comparator for smallest first.
  - **Hint 2:** To reverse an ordering, swap the roles of `a` and `b`.
  - **Hint 3:** The comparator is `(a, b) => b - a`.
- **Starter code:**

  ```js
  function biggestFirst(numbers) {
    // TODO: sort numbers biggest first and return the same array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Fix the Scoreboard

- **Difficulty:** Beginner
- **Concepts:** the default order is text order, finding a sorting bug
- **Problem description:** A scoreboard function should return the scores from lowest to highest, but for `[95, 100, 8, 70]` it returns `[100, 70, 8, 95]`. Find the bug and fix it so the scores come out in numeric order. The function may change the array it was given, and it must return the sorted array.
- **Input:** `scores`, an array of whole numbers (possibly empty).
- **Output:** the array in numeric order, smallest first.
- **Constraints:** every score is a whole number between 0 and 1000.
- **Example:**

  ```text
  Input:  sortScoresAscending([95, 100, 8, 70])
  Output: [8, 70, 95, 100]
  Input:  sortScoresAscending([5, 50, 500, 55])
  Output: [5, 50, 55, 500]
  ```

- **Explanation:** The broken version compares text: `'100'` starts with `1`, so it beats `'70'`, `'8'` and `'95'`. Comparing numbers puts 8 before 70 before 95 before 100.
- **Hints:**
  - **Hint 1:** Write each score as text and compare the first characters. Does that match the wrong output?
  - **Hint 2:** `sort()` with no argument always compares text.
  - **Hint 3:** Pass a comparator that subtracts the two scores.
- **Starter code:**

  ```js
  function sortScoresAscending(scores) {
    // TODO: this version compares scores as text; fix it
    return scores.sort();
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Sorted Copy

- **Difficulty:** Beginner
- **Concepts:** `slice()` before `sort`, not changing the input
- **Problem description:** A report needs the numbers in ascending order, but other code still relies on the original order. Fill in `sortedCopy` so that it returns a **new** array sorted smallest first and leaves the input array exactly as it was.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** a new array with the same numbers, sorted ascending.
- **Constraints:** every element is a finite number.
- **Example:**

  ```text
  Input:  const scores = [3, 1, 2];
          sortedCopy(scores)
  Output: [1, 2, 3]   (and scores is still [3, 1, 2])
  Input:  sortedCopy([])
  Output: []
  ```

- **Explanation:** `sort` rearranges the array it is called on, so we call it on a copy. The copy and the original are two separate arrays, and only the copy is rearranged.
- **Hints:**
  - **Hint 1:** Which array method builds a copy without changing the original?
  - **Hint 2:** `numbers.slice()` with no arguments returns a full copy.
  - **Hint 3:** Chain the two: copy first, then sort the copy, then return it.
- **Starter code:**

  ```js
  function sortedCopy(numbers) {
    // TODO: return a new array sorted ascending; do not change numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Dictionary Order

- **Difficulty:** Beginner
- **Concepts:** `localeCompare`, sorting words that mix capitals and lowercase
- **Problem description:** A contact list holds first names, some written with a capital letter and some without. Fill in `dictionaryOrder` so that it returns a **new** array of the names in dictionary order (A to Z, as in a phone book), leaving the input unchanged. The default `sort()` would put every capitalised name before every lowercase one, so use `localeCompare`.
- **Input:** `names`, an array of strings made of letters (possibly empty).
- **Output:** a new array with the same names in dictionary order.
- **Constraints:** no two names are equal when capitals are ignored (so there are no ties to settle).
- **Example:**

  ```text
  Input:  dictionaryOrder(['lena', 'Omar', 'Ana'])
  Output: ['Ana', 'lena', 'Omar']
  Input:  dictionaryOrder(['Zed'])
  Output: ['Zed']
  ```

- **Explanation:** In dictionary order `Ana`, `lena`, `Omar` follow the alphabet `a`, `l`, `o`, whatever the capitals. The default sort would give `['Ana', 'Omar', 'lena']`, because `O` has a smaller character code than `l`.
- **Hints:**
  - **Hint 1:** Sort a copy, since the input must stay unchanged.
  - **Hint 2:** `first.localeCompare(second)` returns a number that is negative when `first` comes before `second`.
  - **Hint 3:** The comparator is `(a, b) => a.localeCompare(b)`.
- **Starter code:**

  ```js
  function dictionaryOrder(names) {
    // TODO: return a new array of the names in dictionary order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Shortest Word First

- **Difficulty:** Beginner
- **Concepts:** comparing by `length`, stability for ties
- **Problem description:** A word game lists the shortest words first. Fill in `shortestFirst` so that it returns a **new** array of the words ordered by their number of characters, smallest first. Words with the same length must keep the order they had in the input. Leave the input unchanged.
- **Input:** `words`, an array of strings (possibly empty).
- **Output:** a new array of the same words, ordered by length.
- **Constraints:** words may repeat and may be empty strings.
- **Example:**

  ```text
  Input:  shortestFirst(['pear', 'fig', 'banana', 'kiwi'])
  Output: ['fig', 'pear', 'kiwi', 'banana']
  Input:  shortestFirst(['bb', 'a', 'cc', 'd'])
  Output: ['a', 'd', 'bb', 'cc']
  ```

- **Explanation:** `fig` has 3 letters, `pear` and `kiwi` have 4, `banana` has 6. `pear` and `kiwi` tie, and `pear` was first in the input, so it stays first. Sorting is stable, so you need no extra code for that.
- **Hints:**
  - **Hint 1:** The comparator receives two words. What number tells which one is shorter?
  - **Hint 2:** Subtract the lengths: negative when `a` is shorter.
  - **Hint 3:** `words.slice().sort((a, b) => a.length - b.length)`.
- **Starter code:**

  ```js
  function shortestFirst(words) {
    // TODO: return a new array ordered by word length, shortest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Sort the Letters

- **Difficulty:** Beginner
- **Concepts:** `split('')`, `sort()`, `join('')`
- **Problem description:** Fill in `sortLettersOfWord` so that it returns the letters of a word rearranged into alphabetical order, as one string. A string has no `sort` method, so the word has to go through an array: split it into single letters, sort the array, and glue the letters back together.
- **Input:** `word`, a string of lowercase letters (possibly empty).
- **Output:** a string with the same letters in alphabetical order.
- **Constraints:** only the letters `a` to `z`.
- **Example:**

  ```text
  Input:  sortLettersOfWord('banana')
  Output: 'aaabnn'
  Input:  sortLettersOfWord('')
  Output: ''
  ```

- **Explanation:** `'banana'` has three `a`, one `b` and two `n`. Sorted, the letters are `a a a b n n`, and `join('')` glues them with nothing in between.
- **Hints:**
  - **Hint 1:** Turn the string into an array of one-letter strings first.
  - **Hint 2:** `word.split('')` does that; `array.join('')` turns an array back into a string.
  - **Hint 3:** `word.split('').sort().join('')`: lowercase letters need no comparator.
- **Starter code:**

  ```js
  function sortLettersOfWord(word) {
    // TODO: return the letters of word in alphabetical order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Cheapest First

- **Difficulty:** Beginner
- **Concepts:** sorting objects by a number field
- **Problem description:** A shop shows its products from the cheapest to the most expensive. Fill in `cheapestFirst` so that it returns a **new** array holding the same product objects ordered by `price`, smallest first. Do not change the input array. Products with equal prices keep their input order.
- **Input:** `products`, an array of objects such as `{ name: 'pen', price: 3 }` (possibly empty).
- **Output:** a new array of the same objects, cheapest first.
- **Constraints:** every `price` is a non-negative number.
- **Example:**

  ```text
  Input:  cheapestFirst([{ name: 'pen', price: 3 }, { name: 'book', price: 12 }, { name: 'gum', price: 1 }])
  Output: [{ name: 'gum', price: 1 }, { name: 'pen', price: 3 }, { name: 'book', price: 12 }]
  Input:  cheapestFirst([])
  Output: []
  ```

- **Explanation:** The comparator looks inside each object: `a.price - b.price` is negative when `a` is cheaper. The objects themselves are not copied, only the array that holds them.
- **Hints:**
  - **Hint 1:** The two items the comparator receives are whole objects, not numbers.
  - **Hint 2:** Compare the `price` field of each.
  - **Hint 3:** `products.slice().sort((a, b) => a.price - b.price)`.
- **Starter code:**

  ```js
  function cheapestFirst(products) {
    // TODO: return a new array of the products ordered by price, cheapest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Lowest and Highest

- **Difficulty:** Beginner
- **Concepts:** the two ends of a sorted copy
- **Problem description:** Fill in `lowestAndHighest` so that it returns an array of two numbers: the smallest value and the largest value in `numbers`. Use a sorted copy and read its two ends. The input must stay unchanged. (A single loop would also find them; here you practise reading the ends of a sorted list.)
- **Input:** `numbers`, a non-empty array of numbers.
- **Output:** `[lowest, highest]`.
- **Constraints:** `numbers` has at least one element.
- **Example:**

  ```text
  Input:  lowestAndHighest([7, 2, 9, 4])
  Output: [2, 9]
  Input:  lowestAndHighest([5])
  Output: [5, 5]
  ```

- **Explanation:** Sorted ascending, `[7, 2, 9, 4]` is `[2, 4, 7, 9]`. The first element is the lowest, and the element at index `length - 1` is the highest. With one element both are the same value.
- **Hints:**
  - **Hint 1:** Sort a copy with the numeric comparator.
  - **Hint 2:** The lowest is at index 0. Where is the last index?
  - **Hint 3:** Store the sorted copy in a variable, then return `[sorted[0], sorted[sorted.length - 1]]`.
- **Starter code:**

  ```js
  function lowestAndHighest(numbers) {
    // TODO: return [lowest, highest] using a sorted copy
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Capitals First

- **Difficulty:** Beginner
- **Concepts:** the default order uses character codes, predicting before running
- **Problem description:** Fill in `defaultOrder` so that it returns a **new** array of the words sorted with the built-in default rule (call `sort()` with no comparator). Before you run anything, **predict** the answer for each example: in the table of character codes, do capital letters come before or after lowercase ones? Then run your function and compare it with your prediction.
- **Input:** `words`, an array of strings made of letters (possibly empty).
- **Output:** a new array in default order. The input is unchanged.
- **Constraints:** letters only, with any mix of capitals and lowercase.
- **Example:**

  ```text
  Input:  defaultOrder(['banana', 'Cherry', 'apple'])
  Output: ['Cherry', 'apple', 'banana']
  Input:  defaultOrder(['b', 'A', 'a', 'B'])
  Output: ['A', 'B', 'a', 'b']
  ```

- **Explanation:** Capital letters have codes 65 to 90 and lowercase letters 97 to 122, so every capital sorts before every lowercase letter. `Cherry` starts with `C` (67), which is smaller than `a` (97), so it comes first even though `c` is late in the alphabet.
- **Hints:**
  - **Hint 1:** Compare only the first characters of the words, as codes.
  - **Hint 2:** The default `sort()` needs no argument, but you still must not change the input.
  - **Hint 3:** `words.slice().sort()`.
- **Starter code:**

  ```js
  function defaultOrder(words) {
    // TODO: return a new array sorted with the default rule (no comparator)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Ignore the Case

- **Difficulty:** Beginner
- **Concepts:** lowercasing inside a comparator, ties and stability
- **Problem description:** Fill in `sortIgnoringCase` so that it returns a **new** array of the words in alphabetical order, treating `Apple` and `apple` as the same word for ordering purposes. The words themselves must keep their original capitals. When two words are equal ignoring capitals, keep their input order. Leave the input unchanged.
- **Input:** `words`, an array of strings made of letters (possibly empty).
- **Output:** a new array of the same words, in case-insensitive alphabetical order.
- **Constraints:** letters only.
- **Example:**

  ```text
  Input:  sortIgnoringCase(['banana', 'Apple', 'cherry', 'apple'])
  Output: ['Apple', 'apple', 'banana', 'cherry']
  Input:  sortIgnoringCase(['b', 'A', 'c'])
  Output: ['A', 'b', 'c']
  ```

- **Explanation:** Ignoring capitals, `Apple` and `apple` are the same, so they tie and keep their input order (`Apple` was first). Then come `banana` and `cherry`. Plain `localeCompare` would not tie them: it puts `apple` before `Apple`.
- **Hints:**
  - **Hint 1:** Inside the comparator, make both words the same case before comparing.
  - **Hint 2:** `toLowerCase()` returns a lowercase copy of a string; it does not change the original word.
  - **Hint 3:** `(a, b) => a.toLowerCase().localeCompare(b.toLowerCase())` on a copy.
- **Starter code:**

  ```js
  function sortIgnoringCase(words) {
    // TODO: return a new array in case-insensitive alphabetical order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Z to A

- **Difficulty:** Beginner
- **Concepts:** reversing a comparator by swapping `a` and `b`
- **Problem description:** A name picker shows names in reverse dictionary order, from the end of the alphabet to the start. Fill in `reverseDictionary` so that it returns a **new** array of the names ordered Z to A, ignoring whether a name starts with a capital. Leave the input unchanged.
- **Input:** `names`, an array of strings made of letters (possibly empty).
- **Output:** a new array with the same names in reverse dictionary order.
- **Constraints:** no two names are equal when capitals are ignored.
- **Example:**

  ```text
  Input:  reverseDictionary(['Ana', 'lena', 'Omar'])
  Output: ['Omar', 'lena', 'Ana']
  Input:  reverseDictionary(['b', 'a'])
  Output: ['b', 'a']
  ```

- **Explanation:** Dictionary order is `Ana`, `lena`, `Omar`; reversed, it is `Omar`, `lena`, `Ana`. Reversing the comparator is better than reversing the sorted array afterwards because the comparator alone states the order you want.
- **Hints:**
  - **Hint 1:** Start from the comparator of Problem 06.
  - **Hint 2:** To flip any comparator, swap `a` and `b` inside it.
  - **Hint 3:** `(a, b) => b.localeCompare(a)`.
- **Starter code:**

  ```js
  function reverseDictionary(names) {
    // TODO: return a new array of the names in reverse dictionary order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Numbers Written as Text

- **Difficulty:** Beginner
- **Concepts:** converting with `Number(...)` inside a comparator
- **Problem description:** Numbers that arrive from a text file or a form are strings such as `'10'` and `'9'`. Fill in `sortNumberTexts` so that it returns a **new** array of the same strings ordered by their **numeric value**, smallest first. The strings must stay strings. The default sort would put `'10'` before `'9'`.
- **Input:** `texts`, an array of strings that each hold a whole number, possibly negative (possibly an empty array).
- **Output:** a new array of the same strings in numeric order.
- **Constraints:** every string is valid, such as `'42'` or `'-7'`, with no spaces.
- **Example:**

  ```text
  Input:  sortNumberTexts(['10', '9', '100', '1'])
  Output: ['1', '9', '10', '100']
  Input:  sortNumberTexts(['-5', '3', '-20'])
  Output: ['-20', '-5', '3']
  ```

- **Explanation:** The values are 1, 9, 10, 100 in the first example. As text, `'10'` would come before `'9'` because `'1'` is smaller than `'9'`. `-20` is smaller than `-5`, which is smaller than 3.
- **Hints:**
  - **Hint 1:** What does the comparator need to compare: the text or the number the text stands for?
  - **Hint 2:** `Number('10')` is the number 10.
  - **Hint 3:** `(a, b) => Number(a) - Number(b)` on a copy.
- **Starter code:**

  ```js
  function sortNumberTexts(texts) {
    // TODO: return a new array of the strings ordered by numeric value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Products by Name

- **Difficulty:** Beginner
- **Concepts:** sorting objects by a text field with `localeCompare`
- **Problem description:** An online shop lists products alphabetically. Fill in `productsByName` so that it returns a **new** array holding the same product objects ordered by their `name`, A to Z in dictionary order. Leave the input array unchanged.
- **Input:** `products`, an array of objects such as `{ name: 'Pen', price: 3 }` (possibly empty).
- **Output:** a new array of the same objects, ordered by name.
- **Constraints:** `name` is a string of letters; no two names are equal when capitals are ignored.
- **Example:**

  ```text
  Input:  productsByName([{ name: 'Pen', price: 3 }, { name: 'apple', price: 1 }, { name: 'Book', price: 12 }])
  Output: [{ name: 'apple', price: 1 }, { name: 'Book', price: 12 }, { name: 'Pen', price: 3 }]
  Input:  productsByName([])
  Output: []
  ```

- **Explanation:** In dictionary order `apple` comes before `Book`, which comes before `Pen`. The default sort cannot do this job at all: it would turn every object into the same text and change nothing.
- **Hints:**
  - **Hint 1:** The comparator gets two whole product objects. Which field do you compare?
  - **Hint 2:** Use `localeCompare` on the two `name` values.
  - **Hint 3:** `(a, b) => a.name.localeCompare(b.name)` on a copy.
- **Starter code:**

  ```js
  function productsByName(products) {
    // TODO: return a new array of the products ordered by name, A to Z
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Top Three Scores

- **Difficulty:** Beginner
- **Concepts:** descending sort of a copy, `slice(0, 3)`
- **Problem description:** A game shows its podium: the three highest scores, best first. Fill in `topThreeScores` so that it returns a new array with the three biggest numbers in `scores`, biggest first. If there are fewer than three scores, return all of them, still biggest first. A repeated score counts each time it appears. Leave the input unchanged.
- **Input:** `scores`, an array of numbers (possibly empty).
- **Output:** a new array of at most three numbers, in descending order.
- **Constraints:** every score is a finite number.
- **Example:**

  ```text
  Input:  topThreeScores([40, 95, 70, 85, 60])
  Output: [95, 85, 70]
  Input:  topThreeScores([10, 20])
  Output: [20, 10]
  ```

- **Explanation:** Sorted biggest first, the first list is `[95, 85, 70, 60, 40]`; its first three elements are the podium. With only two scores, `slice(0, 3)` stops at the end of the array instead of failing.
- **Hints:**
  - **Hint 1:** Sort a copy, biggest first.
  - **Hint 2:** `slice(start, end)` returns a new array and stops before `end`.
  - **Hint 3:** Chain `slice()`, `sort(...)` and `slice(0, 3)`.
- **Starter code:**

  ```js
  function topThreeScores(scores) {
    // TODO: return the three biggest scores, biggest first, as a new array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Is It Sorted

- **Difficulty:** Beginner
- **Concepts:** checking neighbouring pairs, empty and one-element arrays
- **Problem description:** Fill in `isSortedUp` so that it answers `true` when the numbers are in ascending order (each number is at least as big as the one before it), and `false` otherwise. Do not sort: walk through the array once and compare each element with the previous one, stopping as soon as a pair is out of order. Equal neighbours are allowed.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** `true` or `false`.
- **Constraints:** every element is a finite number. The array must not be changed.
- **Example:**

  ```text
  Input:  isSortedUp([1, 2, 2, 5])
  Output: true
  Input:  isSortedUp([1, 3, 2])
  Output: false
  ```

- **Explanation:** In `[1, 3, 2]` the pair `3, 2` is out of order, so the answer is `false`. In `[1, 2, 2, 5]` no pair goes down (`2, 2` is fine). An empty array and a one-element array have no pairs, so they count as sorted.
- **Hints:**
  - **Hint 1:** A list is sorted when no neighbouring pair goes downwards.
  - **Hint 2:** Start the loop at index 1 so that `index - 1` always exists.
  - **Hint 3:** Inside the loop, return `false` as soon as the previous element is bigger than the current one; return `true` after the loop.
- **Starter code:**

  ```js
  function isSortedUp(numbers) {
    // TODO: return true when numbers are in ascending order, false otherwise
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Same Letters

- **Difficulty:** Beginner
- **Concepts:** sorted letters as a fingerprint, ignoring capitals
- **Problem description:** Two words are **anagrams** when one can be rearranged into the other, such as `listen` and `silent`. Fill in `haveSameLetters` so that it returns `true` when the two words contain exactly the same letters the same number of times, ignoring capitals, and `false` otherwise. Hint: if you sort the letters of two anagrams, you get the same string.
- **Input:** `first` and `second`, strings of letters (possibly empty).
- **Output:** `true` or `false`.
- **Constraints:** letters only, no spaces.
- **Example:**

  ```text
  Input:  haveSameLetters('listen', 'silent')
  Output: true
  Input:  haveSameLetters('cat', 'car')
  Output: false
  ```

- **Explanation:** Sorted, `listen` and `silent` both become `eilnst`. `cat` becomes `act` and `car` becomes `acr`, which differ. Different lengths can never match.
- **Hints:**
  - **Hint 1:** Reuse the split, sort, join idea from Problem 08.
  - **Hint 2:** Lowercase each word first so that `Listen` and `silent` match.
  - **Hint 3:** Build the sorted-letters string for each word and compare the two strings with `===`.
- **Starter code:**

  ```js
  function haveSameLetters(first, second) {
    // TODO: return true when both words have the same letters (ignoring capitals)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Kth Smallest

- **Difficulty:** Beginner
- **Concepts:** position `k - 1` in a sorted copy
- **Problem description:** Fill in `kthSmallest` so that it returns the k-th smallest number in an array, where `k = 1` means the smallest, `k = 2` the second smallest, and so on. A repeated value counts once for each time it appears. Leave the input unchanged.
- **Input:** `numbers`, a non-empty array of numbers; `k`, a whole number.
- **Output:** the k-th smallest number.
- **Constraints:** `1 <= k <= numbers.length`.
- **Example:**

  ```text
  Input:  kthSmallest([7, 2, 9, 4], 2)
  Output: 4
  Input:  kthSmallest([5, 5, 1], 2)
  Output: 5
  ```

- **Explanation:** Sorted, `[7, 2, 9, 4]` is `[2, 4, 7, 9]`, and the second smallest is 4. In `[1, 5, 5]` the second smallest is the first 5, because duplicates are counted separately.
- **Hints:**
  - **Hint 1:** In a sorted list, the smallest is at index 0.
  - **Hint 2:** Counting from 1, the k-th element is at index `k - 1`.
  - **Hint 3:** Sort a copy with the numeric comparator, then return `sorted[k - 1]`.
- **Starter code:**

  ```js
  function kthSmallest(numbers, k) {
    // TODO: return the k-th smallest number (k counts from 1)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: The Boolean Comparator

- **Difficulty:** Beginner
- **Concepts:** a comparator must return a number, fixing a broken comparator
- **Problem description:** The function below should return the numbers biggest first, but its comparator returns `true` or `false` instead of a number. `true` counts as 1 and `false` as 0, so the comparator can never say "a goes first". In Node, `[10, 40, 20, 30]` comes back unchanged (other engines may behave differently, which is part of the danger). Fix the comparator. The function must return a new array and leave the input unchanged.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** a new array, biggest first.
- **Constraints:** every element is a finite number.
- **Example:**

  ```text
  Input:  fixedBiggestFirst([3, 1, 2])
  Output: [3, 2, 1]
  Input:  fixedBiggestFirst([10, 40, 20, 30])
  Output: [40, 30, 20, 10]
  ```

- **Explanation:** For the pair `(3, 1)` the broken comparator computes `3 < 1`, which is `false`, so it answers 0: a tie. It should answer a negative number, because 3 must go first. `1 - 3` is `-2`.
- **Hints:**
  - **Hint 1:** What are the only values `a < b` can produce?
  - **Hint 2:** A comparator should return a negative, zero or positive **number**.
  - **Hint 3:** For biggest first, return `b - a`.
- **Starter code:**

  ```js
  function fixedBiggestFirst(numbers) {
    // TODO: this comparator returns true or false; make it return a number
    return numbers.slice().sort((a, b) => a < b);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Median

- **Difficulty:** Basic
- **Concepts:** median, middle of a sorted copy, odd and even lengths
- **Problem description:** The **median** of some numbers is the one in the middle once they are sorted. When the count is even there are two middle numbers, and the median is their average. Fill in `medianOf` so that it returns the median. Sort a copy, and do not change the input. A median is useful because a few huge values do not drag it around the way they drag the average.
- **Input:** `numbers`, a non-empty array of numbers.
- **Output:** the median, as a number.
- **Constraints:** `numbers` has at least one element.
- **Example:**

  ```text
  Input:  medianOf([5, 3, 1])
  Output: 3
  Input:  medianOf([4, 1, 3, 2])
  Output: 2.5
  ```

- **Explanation:** Sorted, `[5, 3, 1]` is `[1, 3, 5]`, and the middle one is 3. Sorted, `[4, 1, 3, 2]` is `[1, 2, 3, 4]`; the two middle numbers are 2 and 3, and their average is 2.5.
- **Hints:**
  - **Hint 1:** Sort a copy with the numeric comparator first.
  - **Hint 2:** For an odd length such as 5, the middle index is 2, which is `Math.floor(5 / 2)`. For an even length such as 4, use the indexes just before and at `length / 2`.
  - **Hint 3:** `length % 2 === 1` tells you the length is odd.
- **Starter code:**

  ```js
  function medianOf(numbers) {
    // TODO: return the median of the numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Rank the Books

- **Difficulty:** Basic
- **Concepts:** two keys, a tie-break that runs only when the first key ties
- **Problem description:** A reading club ranks books by rating, highest first. Books with the same rating are listed alphabetically by title. Fill in `rankBooks` so that it returns an array of the **titles** in that order. Leave the input unchanged.
- **Input:** `books`, an array of objects such as `{ title: 'Dune', rating: 5 }` (possibly empty).
- **Output:** a new array of title strings.
- **Constraints:** titles are unique strings of letters; ratings are numbers.
- **Example:**

  ```text
  Input:  rankBooks([{ title: 'Dune', rating: 5 }, { title: 'Emma', rating: 4 }, { title: 'Beloved', rating: 5 }])
  Output: ['Beloved', 'Dune', 'Emma']
  Input:  rankBooks([{ title: 'B', rating: 3 }, { title: 'A', rating: 3 }])
  Output: ['A', 'B']
  ```

- **Explanation:** `Dune` and `Beloved` both have rating 5, so they tie on the first key and the title decides: `Beloved` before `Dune`. `Emma` has the lower rating and comes last.
- **Hints:**
  - **Hint 1:** Decide the first key and the second key, and in which direction each one runs.
  - **Hint 2:** If the ratings differ, return `b.rating - a.rating`; otherwise fall through to the second rule.
  - **Hint 3:** Second rule: `a.title.localeCompare(b.title)`. After sorting, `map` each book to its title.
- **Starter code:**

  ```js
  function rankBooks(books) {
    // TODO: return the titles, highest rating first, ties A to Z
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Length Then Alphabet

- **Difficulty:** Basic
- **Concepts:** the `||` shortcut for a tie-break, `0` counts as false
- **Problem description:** Fill in `byLengthThenAlphabet` so that it returns a **new** array of words ordered by length (shortest first), and alphabetically among words of the same length. Write the comparator as **one expression** with `||`: `||` keeps the first value when it counts as true and moves to the second when the first is `0` (a tie), which is exactly when the second rule should run.
- **Input:** `words`, an array of lowercase strings (possibly empty).
- **Output:** a new array of the same words.
- **Constraints:** letters `a` to `z` only. Repeated words are allowed.
- **Example:**

  ```text
  Input:  byLengthThenAlphabet(['pear', 'fig', 'apple', 'kiwi', 'date'])
  Output: ['fig', 'date', 'kiwi', 'pear', 'apple']
  Input:  byLengthThenAlphabet(['b', 'a', 'cc', 'ab'])
  Output: ['a', 'b', 'ab', 'cc']
  ```

- **Explanation:** `fig` has 3 letters. The 4-letter words `pear`, `kiwi`, `date` are put in alphabetical order: `date`, `kiwi`, `pear`. `apple` has 5 letters and goes last.
- **Hints:**
  - **Hint 1:** First rule: the difference of the two lengths.
  - **Hint 2:** When that difference is `0`, the first rule says "tie", and `0 || something` gives `something`.
  - **Hint 3:** Put the length rule on the left of `||` and the alphabetical rule on the right, and sort a copy.
- **Starter code:**

  ```js
  function byLengthThenAlphabet(words) {
    // TODO: return a new array ordered by length, then alphabetically
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Two Passes, Two Keys

- **Difficulty:** Basic
- **Concepts:** stability, sorting twice (least important key first)
- **Problem description:** Group a delivery list by city (A to Z), with the names inside each city in A to Z order. Fill in `sortCityThenName` so that it returns a **new** array of the same person objects in that order, using **two separate sort calls** and no tie-break inside either comparator. Because `sort` is stable, sort by the less important key (name) first, then by the more important key (city). Leave the input unchanged.
- **Input:** `people`, an array of objects such as `{ name: 'Zoe', city: 'Oslo' }` (possibly empty).
- **Output:** a new array ordered by city, then by name.
- **Constraints:** `name` and `city` are strings of letters; capitals are written the same way throughout.
- **Example:**

  ```text
  Input:  sortCityThenName([{ name: 'Zoe', city: 'Oslo' }, { name: 'Ann', city: 'Rome' }, { name: 'Bob', city: 'Oslo' }, { name: 'Cy', city: 'Rome' }])
  Output: [{ name: 'Bob', city: 'Oslo' }, { name: 'Zoe', city: 'Oslo' }, { name: 'Ann', city: 'Rome' }, { name: 'Cy', city: 'Rome' }]
  Input:  sortCityThenName([])
  Output: []
  ```

- **Explanation:** After the name pass the order is Ann, Bob, Cy, Zoe. The city pass sees Bob and Zoe as tied (both Oslo) and keeps their order; the same holds for Ann and Cy in Rome.
- **Hints:**
  - **Hint 1:** Which key should be sorted last: the most important one or the least important one?
  - **Hint 2:** Copy the array once, then call `sort` on the copy twice.
  - **Hint 3:** First `copy.sort(...)` by name, then `copy.sort(...)` by city, both with `localeCompare`; return `copy`.
- **Starter code:**

  ```js
  function sortCityThenName(people) {
    // TODO: copy, sort by name, then sort by city, and return the copy
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Has Duplicates

- **Difficulty:** Basic
- **Concepts:** equal values become neighbours after sorting
- **Problem description:** Fill in `containsDuplicate` so that it returns `true` when some number appears at least twice in the array, and `false` when every number is different. Use a sorted copy: after sorting, equal numbers stand next to each other, so you only need to compare neighbours. Leave the input unchanged.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** `true` or `false`.
- **Constraints:** every element is a finite number.
- **Example:**

  ```text
  Input:  containsDuplicate([3, 1, 4, 1])
  Output: true
  Input:  containsDuplicate([8, 2, 5])
  Output: false
  ```

- **Explanation:** Sorted, `[3, 1, 4, 1]` is `[1, 1, 3, 4]`, and the first two neighbours are equal. In `[2, 5, 8]` every neighbour pair differs.
- **Hints:**
  - **Hint 1:** Where would two equal values be after sorting?
  - **Hint 2:** Loop from index 1 and compare `sorted[index - 1]` with `sorted[index]`.
  - **Hint 3:** Return `true` at the first equal pair; return `false` after the loop.
- **Starter code:**

  ```js
  function containsDuplicate(numbers) {
    // TODO: return true when some number appears at least twice
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Unscored Players Last

- **Difficulty:** Basic
- **Concepts:** special values inside a comparator, `null`
- **Problem description:** A player who has not played yet has `score: null`. Fill in `scoredFirst` so that it returns the **names** ordered with the highest score first and every unscored player at the very end, in their input order. A player with a real score of `0` has played, so that player comes before the unscored ones. Leave the input unchanged. Beware: in a subtraction `null` counts as 0, so a plain `b.score - a.score` would mix unscored players with real zeros.
- **Input:** `players`, an array of objects such as `{ name: 'Ben', score: 70 }` where `score` is a number or `null` (possibly an empty array).
- **Output:** a new array of names.
- **Constraints:** scores may be negative or zero, and are never `undefined`.
- **Example:**

  ```text
  Input:  scoredFirst([{ name: 'Ann', score: null }, { name: 'Ben', score: 70 }, { name: 'Cy', score: 90 }, { name: 'Di', score: null }])
  Output: ['Cy', 'Ben', 'Ann', 'Di']
  Input:  scoredFirst([{ name: 'A', score: null }, { name: 'B', score: 0 }, { name: 'C', score: 5 }])
  Output: ['C', 'B', 'A']
  ```

- **Explanation:** `Cy` (90) and `Ben` (70) are ordered by score; the unscored `Ann` and `Di` go last in input order. In the second example `B` has a real 0 and beats the unscored `A`.
- **Hints:**
  - **Hint 1:** The comparator has four cases: both unscored, only `a`, only `b`, neither.
  - **Hint 2:** Return a positive number when only `a` is unscored (it goes after `b`), a negative number when only `b` is, and 0 when both are.
  - **Hint 3:** In the last case return `b.score - a.score`. Finish with `map` to get the names.
- **Starter code:**

  ```js
  function scoredFirst(players) {
    // TODO: return names, highest score first, unscored (null) players last
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Birthdays in Order

- **Difficulty:** Basic
- **Concepts:** a numeric key computed from text
- **Problem description:** Birthdays are written as `'DD/MM/YYYY'` text, such as `'15/03/1990'`. Sorting this text does not give calendar order, because the day comes first. Fill in `sortBirthdays` so that it returns a **new** array of the same strings with the **earliest date first**. Turn each date into one number that grows with the calendar, such as `year * 10000 + month * 100 + day`, and compare those numbers.
- **Input:** `dates`, an array of valid date strings in `DD/MM/YYYY` form with two-digit day and month and a four-digit year (possibly empty).
- **Output:** a new array of the same strings, earliest first.
- **Constraints:** every string is a real date. Equal dates may repeat.
- **Example:**

  ```text
  Input:  sortBirthdays(['15/03/1990', '02/12/1985', '28/02/1990'])
  Output: ['02/12/1985', '28/02/1990', '15/03/1990']
  Input:  sortBirthdays(['01/01/2000'])
  Output: ['01/01/2000']
  ```

- **Explanation:** The three dates become `19900315`, `19851202` and `19900228`. In that numeric order they are 1985, then 28 February 1990, then 15 March 1990. As plain text, `'15/03/1990'` would wrongly come before `'28/02/1990'`.
- **Hints:**
  - **Hint 1:** `'15/03/1990'.split('/')` gives `['15', '03', '1990']`.
  - **Hint 2:** Write a small helper that returns the number for one date text, using `Number(...)`; the year matters most, then the month, then the day.
  - **Hint 3:** The comparator is `(a, b) => dateKey(a) - dateKey(b)`.
- **Starter code:**

  ```js
  function sortBirthdays(dates) {
    // TODO: return a new array of the date strings, earliest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Order by Last Letter

- **Difficulty:** Basic
- **Concepts:** a derived sort key, stable ties
- **Problem description:** A rhyming game groups words by how they end. Fill in `byLastLetter` so that it returns a **new** array of the words ordered alphabetically by their **last letter**. Words with the same last letter keep their input order. Leave the input unchanged.
- **Input:** `words`, an array of non-empty lowercase strings (possibly an empty array).
- **Output:** a new array of the same words.
- **Constraints:** letters `a` to `z` only; every word has at least one letter.
- **Example:**

  ```text
  Input:  byLastLetter(['bat', 'cab', 'tea', 'kid'])
  Output: ['tea', 'cab', 'kid', 'bat']
  Input:  byLastLetter(['dog', 'cat', 'pig'])
  Output: ['dog', 'pig', 'cat']
  ```

- **Explanation:** The last letters of the first example are `t`, `b`, `a`, `d`, so the order is `tea` (a), `cab` (b), `kid` (d), `bat` (t). In the second example `dog` and `pig` both end in `g` and keep their input order, and `cat` ends in `t`.
- **Hints:**
  - **Hint 1:** The key for a word is a single character. Which index holds it?
  - **Hint 2:** The last index is `word.length - 1`.
  - **Hint 3:** Compare `a[a.length - 1]` with `b[b.length - 1]` using `localeCompare`.
- **Starter code:**

  ```js
  function byLastLetter(words) {
    // TODO: return a new array ordered by each word's last letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Even Before Odd

- **Difficulty:** Basic
- **Concepts:** a grouping rule first, then a value rule; remainder of negative numbers
- **Problem description:** Fill in `evensThenOdds` so that it returns a **new** array in which every even number comes before every odd number, and each group is in ascending order. Beware of negative numbers: in JavaScript `-3 % 2` is `-1`, not `1`, so test for even with `% 2 === 0` and never with `% 2 === 1`. Leave the input unchanged.
- **Input:** `numbers`, an array of whole numbers (possibly empty).
- **Output:** a new array: evens ascending, then odds ascending.
- **Constraints:** negative numbers and zero are allowed.
- **Example:**

  ```text
  Input:  evensThenOdds([5, 2, 8, 1, 4, 3])
  Output: [2, 4, 8, 1, 3, 5]
  Input:  evensThenOdds([-3, -2, 0, 7])
  Output: [-2, 0, -3, 7]
  ```

- **Explanation:** In the first example the evens are 2, 4, 8 and the odds are 1, 3, 5. In the second, `-2` and `0` are even and `-3` and `7` are odd; inside each group the numbers are ascending.
- **Hints:**
  - **Hint 1:** The first rule asks "which group is each number in?". Only when both are in the same group does the value matter.
  - **Hint 2:** If `a` is even and `b` is odd, `a` goes first (return a negative number); if `a` is odd and `b` is even, return a positive number.
  - **Hint 3:** Same group: return `a - b`.
- **Starter code:**

  ```js
  function evensThenOdds(numbers) {
    // TODO: return a new array with evens first, then odds, each ascending
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Natural File Order

- **Difficulty:** Basic
- **Concepts:** `localeCompare` with the `numeric` option
- **Problem description:** A file explorer shows `file2` before `file10`, because a person reads the digits as a number. The default text order gets this wrong (`'file10'` comes before `'file2'`). Fill in `naturalFileOrder` so that it returns a **new** array of the names in this natural order. `localeCompare` can do it when given a third argument, an options object: `a.localeCompare(b, undefined, { numeric: true })` (the `undefined` means "use the default language"). Leave the input unchanged.
- **Input:** `names`, an array of strings made of lowercase letters and digits (possibly empty).
- **Output:** a new array in natural order.
- **Constraints:** names contain no spaces or punctuation, and no two names are equal.
- **Example:**

  ```text
  Input:  naturalFileOrder(['file10', 'file2', 'file1'])
  Output: ['file1', 'file2', 'file10']
  Input:  naturalFileOrder(['b2', 'a10', 'a2'])
  Output: ['a2', 'a10', 'b2']
  ```

- **Explanation:** With `numeric: true` the digit runs are compared as numbers: 1, then 2, then 10. In the second example the letter decides first (`a` before `b`), and then `2` comes before `10`.
- **Hints:**
  - **Hint 1:** Try the default `sort()` on the first example and see what is wrong.
  - **Hint 2:** `localeCompare` takes the other string, a language (or `undefined`), and an options object.
  - **Hint 3:** `(a, b) => a.localeCompare(b, undefined, { numeric: true })` on a copy.
- **Starter code:**

  ```js
  function naturalFileOrder(names) {
    // TODO: return a new array of the names in natural order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Smallest Gap

- **Difficulty:** Intermediate
- **Concepts:** closest values are neighbours after sorting, comparing a sort with checking every pair
- **Problem description:** Fill in `smallestGap` so that it returns the smallest difference between any two numbers in the array (two different positions; equal values give 0). Checking every pair takes about n × n comparisons. After sorting, the two closest values are always neighbours, so only the n - 1 neighbouring pairs need a look. Leave the input unchanged.
- **Input:** `numbers`, an array of at least two numbers.
- **Output:** the smallest gap, a number that is 0 or more.
- **Constraints:** `numbers.length >= 2`; every element is a finite number.
- **Example:**

  ```text
  Input:  smallestGap([9, 1, 5, 12])
  Output: 3
  Input:  smallestGap([4, 4])
  Output: 0
  ```

- **Explanation:** Sorted, `[9, 1, 5, 12]` is `[1, 5, 9, 12]`; the neighbour gaps are 4, 4 and 3, so the answer is 3 (between 9 and 12). A value lying between two others is closer to each of them than they are to each other, so neighbours are enough.
- **Hints:**
  - **Hint 1:** Sort a copy first. Which pairs can still hold the smallest gap?
  - **Hint 2:** After sorting, `sorted[index] - sorted[index - 1]` is never negative.
  - **Hint 3:** Start with the first gap as the best so far, then loop from index 2 and keep the smaller gap.
- **Starter code:**

  ```js
  function smallestGap(numbers) {
    // TODO: return the smallest difference between any two numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Closest to Target

- **Difficulty:** Intermediate
- **Concepts:** sorting by a computed distance, tie-break by value
- **Problem description:** Fill in `closestToTarget` so that it returns the number in the array that is closest to `target`. If two numbers are equally close, return the **smaller** one. Build a comparator whose first rule is the distance to the target (`Math.abs(a - target)`) and whose second rule is the value, then take the first element of the sorted copy. Leave the input unchanged.
- **Input:** `numbers`, a non-empty array of numbers; `target`, a number.
- **Output:** the element of `numbers` closest to `target`.
- **Constraints:** `numbers` has at least one element.
- **Example:**

  ```text
  Input:  closestToTarget([1, 5, 9], 6)
  Output: 5
  Input:  closestToTarget([2, 8], 5)
  Output: 2
  ```

- **Explanation:** For target 6 the distances are 5, 1 and 3, so 5 is closest. For target 5 both 2 and 8 are 3 away, a tie, so the smaller value 2 wins.
- **Hints:**
  - **Hint 1:** The distance from `a` to the target is `Math.abs(a - target)`.
  - **Hint 2:** Compare the distances first; when they are equal (the difference is 0), compare the values.
  - **Hint 3:** Put the distance rule on the left of `||` and `a - b` on the right, sort a copy, and return the element at index 0.
- **Starter code:**

  ```js
  function closestToTarget(numbers, target) {
    // TODO: return the number closest to target (the smaller one on a tie)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Rank the Scores

- **Difficulty:** Intermediate
- **Concepts:** ranks from sorted order, equal scores share a rank, finding the first position
- **Problem description:** Fill in `ranksOf` so that it returns each score's rank, in the **original order** of the scores. Rank 1 is the highest score. Equal scores share the same rank, and the next rank is skipped (scores 80, 80, 70 have ranks 1, 1, 3). In other words, the rank of a score is 1 plus the number of scores strictly higher than it. Leave the input unchanged.
- **Input:** `scores`, an array of numbers (possibly empty).
- **Output:** a new array of ranks, one per score, in the same order as `scores`.
- **Constraints:** every score is a finite number.
- **Example:**

  ```text
  Input:  ranksOf([50, 80, 70, 80])
  Output: [4, 1, 3, 1]
  Input:  ranksOf([10])
  Output: [1]
  ```

- **Explanation:** Sorted from the top, the scores are `[80, 80, 70, 50]`. The first 80 sits at index 0, so its rank is 1; 70 sits at index 2, so its rank is 3; 50 sits at index 3, so its rank is 4. `indexOf` returns the **first** position of a value, which is why both 80s get rank 1.
- **Hints:**
  - **Hint 1:** Make a copy sorted biggest first.
  - **Hint 2:** The first position of a score in that copy, plus 1, is its rank.
  - **Hint 3:** For each original score, find where it first appears in the sorted copy with `indexOf`, add 1, and let `map` build the result.
- **Starter code:**

  ```js
  function ranksOf(scores) {
    // TODO: return the rank of every score, in the original order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Third Largest Distinct

- **Difficulty:** Intermediate
- **Concepts:** skipping equal neighbours after a descending sort
- **Problem description:** Fill in `thirdLargest` so that it returns the third largest **distinct** value in the array (repeated values count once). If the array has fewer than three distinct values, return the largest value instead. Sort a copy biggest first, then collect the distinct values by comparing each element with the one before it. Leave the input unchanged.
- **Input:** `numbers`, a non-empty array of numbers.
- **Output:** the third largest distinct number, or the largest number when fewer than three distinct values exist.
- **Constraints:** `numbers` has at least one element.
- **Example:**

  ```text
  Input:  thirdLargest([5, 2, 9, 9, 7])
  Output: 5
  Input:  thirdLargest([4, 4, 1])
  Output: 4
  ```

- **Explanation:** Sorted biggest first, the first array is `[9, 9, 7, 5, 2]`. The distinct values are 9, 7, 5, 2, and the third one is 5. The second array has only two distinct values (4 and 1), so the answer is the largest, 4.
- **Hints:**
  - **Hint 1:** After sorting, equal numbers are neighbours, so a number is new when it differs from the previous one.
  - **Hint 2:** Build a second array `distinct` with `push`, adding a number only when it is new.
  - **Hint 3:** If `distinct.length >= 3` return `distinct[2]`, otherwise return `distinct[0]`.
- **Starter code:**

  ```js
  function thirdLargest(numbers) {
    // TODO: return the third largest distinct number (or the largest if fewer than 3)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Unique and Sorted

- **Difficulty:** Intermediate
- **Concepts:** sorting makes de-duplication a single pass
- **Problem description:** Fill in `uniqueSorted` so that it returns a **new** array holding each distinct number once, in ascending order. Sort a copy, then walk through it and keep a number only when it differs from the last number you kept. Leave the input unchanged.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** a new array without repeats, ascending.
- **Constraints:** every element is a finite number.
- **Example:**

  ```text
  Input:  uniqueSorted([3, 1, 3, 2, 1])
  Output: [1, 2, 3]
  Input:  uniqueSorted([])
  Output: []
  ```

- **Explanation:** Sorted, `[3, 1, 3, 2, 1]` is `[1, 1, 2, 3, 3]`. Keeping only numbers that differ from the last kept number leaves `[1, 2, 3]`. Without sorting, repeats could be far apart and a single pass would not find them.
- **Hints:**
  - **Hint 1:** In a sorted array, repeats sit side by side.
  - **Hint 2:** Keep a result array; the last element of the result is `result[result.length - 1]`.
  - **Hint 3:** Push a number when the result is empty or the number differs from the last element of the result.
- **Starter code:**

  ```js
  function uniqueSorted(numbers) {
    // TODO: return the distinct numbers in ascending order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Leaderboard

- **Difficulty:** Intermediate
- **Concepts:** three keys in one comparator
- **Problem description:** A league table orders players by points (highest first). Players with equal points are ordered by wins (most wins first). Players still tied are ordered by name, A to Z. Fill in `leaderboardOrder` so that it returns the **names** in table order. Leave the input unchanged. Each rule must run only when every rule before it is a tie.
- **Input:** `players`, an array of objects such as `{ name: 'Ana', points: 10, wins: 2 }` (possibly empty).
- **Output:** a new array of names, best player first.
- **Constraints:** points and wins are non-negative numbers; names are strings of letters.
- **Example:**

  ```text
  Input:  leaderboardOrder([{ name: 'Ana', points: 10, wins: 2 }, { name: 'Ben', points: 10, wins: 3 }, { name: 'Cy', points: 12, wins: 0 }, { name: 'Dee', points: 10, wins: 3 }])
  Output: ['Cy', 'Ben', 'Dee', 'Ana']
  Input:  leaderboardOrder([{ name: 'Zed', points: 5, wins: 1 }, { name: 'Amy', points: 5, wins: 1 }])
  Output: ['Amy', 'Zed']
  ```

- **Explanation:** `Cy` has the most points. `Ana`, `Ben` and `Dee` tie on 10 points, so wins decide: `Ben` and `Dee` (3) beat `Ana` (2). `Ben` and `Dee` still tie, so the name decides.
- **Hints:**
  - **Hint 1:** Write the three rules in the order of importance, each with its direction.
  - **Hint 2:** For each of the first two rules, return the difference when it is not 0; otherwise fall through to the next rule.
  - **Hint 3:** The last rule is `a.name.localeCompare(b.name)`. Use `map` to get the names at the end.
- **Starter code:**

  ```js
  function leaderboardOrder(players) {
    // TODO: return names ordered by points, then wins, then name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Sort by Average

- **Difficulty:** Intermediate
- **Concepts:** computing each sort key once instead of inside the comparator
- **Problem description:** Each student has a list of grades. Fill in `byAverageGrade` so that it returns the **names** ordered by average grade, highest first, with ties ordered by name A to Z. A student with no grades has an average of 0. A comparator is called many times for the same student, and each average needs a loop over the grades, so calculate each average **only once**: first build a list of `{ name, average }` records, then sort those. Leave the input unchanged.
- **Input:** `students`, an array of objects such as `{ name: 'Ana', grades: [90, 80] }` (possibly empty).
- **Output:** a new array of names.
- **Constraints:** grades are numbers from 0 to 100; names are strings of letters.
- **Example:**

  ```text
  Input:  byAverageGrade([{ name: 'Ana', grades: [90, 80] }, { name: 'Ben', grades: [100] }, { name: 'Cy', grades: [70, 95, 90] }])
  Output: ['Ben', 'Ana', 'Cy']
  Input:  byAverageGrade([{ name: 'Zed', grades: [] }, { name: 'Amy', grades: [10] }])
  Output: ['Amy', 'Zed']
  ```

- **Explanation:** The averages are 85 (Ana), 100 (Ben) and 85 (Cy, since 255 / 3 = 85). Ben is first; Ana and Cy tie, so the name puts Ana first. No grades means an average of 0, which ranks below Amy's 10.
- **Hints:**
  - **Hint 1:** Write a helper `averageOf(grades)` that handles an empty list.
  - **Hint 2:** Use `map` on the students to build `{ name, average }` records before sorting anything.
  - **Hint 3:** Sort the records by `b.average - a.average`, then by name, and finish with another `map` to the names.
- **Starter code:**

  ```js
  function byAverageGrade(students) {
    // TODO: return the names ordered by average grade, highest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Surname First

- **Difficulty:** Intermediate
- **Concepts:** `split`, sorting by two parts of a string, formatting the result
- **Problem description:** A phone book lists people as `Surname, First`, ordered by surname and then by first name. Fill in `surnameFirst` so that it takes full names written as `'First Last'` and returns the phone-book entries in order. Leave the input unchanged.
- **Input:** `fullNames`, an array of strings made of exactly two words separated by one space (possibly an empty array).
- **Output:** a new array of strings in the form `'Last, First'`, ordered by last name, then by first name, both A to Z.
- **Constraints:** each word is made of letters; no name is repeated exactly.
- **Example:**

  ```text
  Input:  surnameFirst(['Maya Patel', 'Omar Khan', 'Ana Patel'])
  Output: ['Khan, Omar', 'Patel, Ana', 'Patel, Maya']
  Input:  surnameFirst([])
  Output: []
  ```

- **Explanation:** `Khan` comes before `Patel`. Two people are named `Patel`, so the first names decide: `Ana` before `Maya`. Each entry is then written with the surname first, a comma and a space.
- **Hints:**
  - **Hint 1:** `'Maya Patel'.split(' ')` gives `['Maya', 'Patel']`.
  - **Hint 2:** Turn each full name into an object with a `first` and a `last` field, sort those, then format.
  - **Hint 3:** Compare `a.last` first and fall through to `a.first`; format with `person.last + ', ' + person.first`.
- **Starter code:**

  ```js
  function surnameFirst(fullNames) {
    // TODO: return 'Last, First' entries ordered by last name, then first name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Which Direction

- **Difficulty:** Intermediate
- **Concepts:** classifying an array in one pass, flags
- **Problem description:** Fill in `sortDirection` so that it reports how an array is ordered, with one pass over neighbouring pairs and no sorting. Return `'ascending'` if the numbers never go down and go up at least once, `'descending'` if they never go up and go down at least once, `'constant'` if all numbers are equal (this includes empty and one-element arrays), and `'unsorted'` if they go both up and down.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** one of the four strings above.
- **Constraints:** every element is a finite number. The array must not be changed.
- **Example:**

  ```text
  Input:  sortDirection([1, 2, 2, 5])
  Output: 'ascending'
  Input:  sortDirection([9, 4, 4])
  Output: 'descending'
  Input:  sortDirection([3, 3, 3])
  Output: 'constant'
  Input:  sortDirection([1, 3, 2])
  Output: 'unsorted'
  ```

- **Explanation:** `[1, 2, 2, 5]` never goes down (the equal pair does not count) and goes up, so it is ascending. `[1, 3, 2]` goes up and then down, so it is neither. Equal neighbours say nothing about direction.
- **Hints:**
  - **Hint 1:** Keep two yes-or-no variables: "has it gone up?" and "has it gone down?".
  - **Hint 2:** Compare each element with the previous one and switch on the matching flag.
  - **Hint 3:** After the loop, both flags on means `'unsorted'`; one flag decides ascending or descending; none means `'constant'`.
- **Starter code:**

  ```js
  function sortDirection(numbers) {
    // TODO: return 'ascending', 'descending', 'constant' or 'unsorted'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Sort the Points

- **Difficulty:** Intermediate
- **Concepts:** sorting arrays of arrays, two keys by position
- **Problem description:** Points on a map are stored as two-number arrays `[x, y]`. Fill in `sortPoints` so that it returns a **new** array of the same points ordered by `x` (smallest first) and, for equal `x`, by `y` (smallest first). The comparator receives two small arrays, so read their parts by index: `a[0]` and `a[1]`. Leave the input array and the points inside it unchanged.
- **Input:** `points`, an array of `[x, y]` arrays of numbers (possibly empty).
- **Output:** a new array of the same points in order.
- **Constraints:** coordinates are finite numbers, negative ones included.
- **Example:**

  ```text
  Input:  sortPoints([[3, 1], [1, 9], [3, 0], [1, 2]])
  Output: [[1, 2], [1, 9], [3, 0], [3, 1]]
  Input:  sortPoints([[2, 2]])
  Output: [[2, 2]]
  ```

- **Explanation:** The points with `x = 1` come first, ordered by `y` (2 then 9), then the points with `x = 3`, ordered by `y` (0 then 1).
- **Hints:**
  - **Hint 1:** In the comparator, `a` and `b` are arrays such as `[3, 1]`.
  - **Hint 2:** The first rule is `a[0] - b[0]`; the second rule only runs when the first is 0.
  - **Hint 3:** Put the x rule on the left of `||` and the y rule on the right, and sort a copy of the outer array.
- **Starter code:**

  ```js
  function sortPoints(points) {
    // TODO: return a new array of the points ordered by x, then by y
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: How Many Out of Place

- **Difficulty:** Medium
- **Concepts:** comparing an array with its sorted copy, keeping the original to compare against
- **Problem description:** Students should stand in a photo line in order of height, shortest first. Fill in `countOutOfPlace` so that it returns how many positions hold a different height from the correctly sorted line. Sort a **copy**: if you sort the input itself you have nothing left to compare against.
- **Input:** `heights`, an array of numbers (possibly empty).
- **Output:** the number of positions where `heights` and its sorted version differ.
- **Constraints:** every height is a finite number. The input must stay unchanged.
- **Example:**

  ```text
  Input:  countOutOfPlace([1, 1, 4, 2, 1, 3])
  Output: 3
  Input:  countOutOfPlace([1, 2, 3])
  Output: 0
  ```

- **Explanation:** The sorted line is `[1, 1, 1, 2, 3, 4]`. Against `[1, 1, 4, 2, 1, 3]`, positions 2 (4 against 1), 4 (1 against 3) and 5 (3 against 4) differ, so the answer is 3.
- **Hints:**
  - **Hint 1:** You need two arrays at the same time: the original and a sorted one.
  - **Hint 2:** Loop over the indexes and compare `heights[index]` with `sorted[index]`.
  - **Hint 3:** Count with a counter that grows by 1 for every difference.
- **Starter code:**

  ```js
  function countOutOfPlace(heights) {
    // TODO: return how many positions differ from the sorted order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Largest Number From Pieces

- **Difficulty:** Medium
- **Concepts:** a comparator built from joined text, why subtraction is not enough
- **Problem description:** Arrange some non-negative whole numbers so that the number formed by writing them side by side is as large as possible, and return it as a **string**. For `3` and `30`, writing `3` then `30` gives `330` and `30` then `3` gives `303`, so `3` goes first. Fill in `largestNumber` using a comparator that, for two pieces `a` and `b` (as text), puts `a` first when `a + b` beats `b + a`. If every piece is zero, return `'0'`. Leave the input unchanged.
- **Input:** `numbers`, a non-empty array of non-negative whole numbers.
- **Output:** the largest possible concatenation, as a string.
- **Constraints:** `numbers.length >= 1`; each number is at most 1,000,000.
- **Example:**

  ```text
  Input:  largestNumber([3, 30, 34, 5, 9])
  Output: '9534330'
  Input:  largestNumber([0, 0])
  Output: '0'
  ```

- **Explanation:** The best order is `9`, `5`, `34`, `3`, `30`: `343` beats `334`, so `34` goes before `3`, and `330` beats `303`, so `3` goes before `30`. Two zeros would give `'00'`, so the answer is `'0'`.
- **Hints:**
  - **Hint 1:** Turn each number into a string with `String(number)` first.
  - **Hint 2:** For strings `a` and `b`, build `a + b` and `b + a`. Two strings of equal length compare correctly with `>` and `<`, and these two always have equal length.
  - **Hint 3:** Return -1 when `a + b` is bigger (a first), 1 when it is smaller, 0 when equal. After sorting and joining, check for a leading `'0'`.
- **Starter code:**

  ```js
  function largestNumber(numbers) {
    // TODO: return the largest number formed by joining the pieces, as a string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Sort by Digit Sum

- **Difficulty:** Medium
- **Concepts:** a computed key from digit arithmetic, tie-break by value
- **Problem description:** Fill in `byDigitSum` so that it returns a **new** array of non-negative whole numbers ordered by the **sum of their digits** (`23` has digit sum `2 + 3 = 5`), smallest sum first, with ties ordered by value. Write a helper `digitSum` that loops, using `% 10` (the last digit) and `Math.floor(n / 10)` (everything but the last digit). Leave the input unchanged.
- **Input:** `numbers`, an array of non-negative whole numbers (possibly empty).
- **Output:** a new array ordered by digit sum, then by value.
- **Constraints:** each number is at most 1,000,000,000.
- **Example:**

  ```text
  Input:  byDigitSum([19, 100, 23, 5, 14])
  Output: [100, 5, 14, 23, 19]
  Input:  byDigitSum([11, 2, 20])
  Output: [2, 11, 20]
  ```

- **Explanation:** The digit sums are 10 (19), 1 (100), 5 (23), 5 (5), 5 (14). The smallest sum is 1, then the three numbers with sum 5 in value order (5, 14, 23), then 10. In the second example all three sums equal 2, so the values decide.
- **Hints:**
  - **Hint 1:** Write and test `digitSum(23)` before you sort anything.
  - **Hint 2:** Add `n % 10` to a total, then replace `n` by `Math.floor(n / 10)`, until `n` is 0.
  - **Hint 3:** Put the digit-sum rule on the left of `||` and the value rule on the right.
- **Starter code:**

  ```js
  function byDigitSum(numbers) {
    // TODO: return a new array ordered by digit sum, then by value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Alien Dictionary Order

- **Difficulty:** Medium
- **Concepts:** a custom alphabet, checking sortedness with a comparison function
- **Problem description:** On a faraway planet the 26 letters come in a different order, given as the string `order`. Dictionary order uses that alphabet: compare two words letter by letter, and at the first difference the letter that comes earlier in `order` wins; if one word is the start of the other, the shorter word comes first. Fill in `isAlienSorted` so that it returns `true` when `words` is already in alien dictionary order, and `false` otherwise. Compare each word with the next one, using a helper that returns a negative, zero or positive number, like a comparator.
- **Input:** `words`, an array of lowercase strings; `order`, a string in which each lowercase letter appears exactly once.
- **Output:** `true` or `false`.
- **Constraints:** every letter in `words` appears in `order`. The words must not be changed.
- **Example:**

  ```text
  Input:  isAlienSorted(['hello', 'leetcode'], 'hlabcdefgijkmnopqrstuvwxyz')
  Output: true
  Input:  isAlienSorted(['word', 'world', 'row'], 'worldabcefghijkmnpqstuvxyz')
  Output: false
  ```

- **Explanation:** In the first alphabet `h` comes before `l`, so `hello` comes before `leetcode`. In the second, `word` and `world` first differ at `d` against `l`; `l` comes first in that alphabet, so `world` should come before `word`.
- **Hints:**
  - **Hint 1:** The position of a letter in `order` is its rank: `order.indexOf(letter)`.
  - **Hint 2:** For two words, find the first index where their letters differ and return the difference of the ranks. If there is none, compare the lengths.
  - **Hint 3:** Loop over neighbouring words and return `false` when the helper returns a number above 0.
- **Starter code:**

  ```js
  function isAlienSorted(words, order) {
    // TODO: return true when the words are in order under the given alphabet
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Sort by Set Bits

- **Difficulty:** Medium
- **Concepts:** counting binary ones as a sort key
- **Problem description:** Computers store numbers in binary (base 2). For example 5 is `101`, which has two 1s (called **set bits**). Fill in `bySetBits` so that it returns a **new** array of non-negative whole numbers ordered by their number of set bits, fewest first, with ties ordered by value. Write a helper `countOnes` with a loop: `n % 2` is the last binary digit, and `Math.floor(n / 2)` removes it. Leave the input unchanged.
- **Input:** `numbers`, an array of non-negative whole numbers (possibly empty).
- **Output:** a new array ordered by set bits, then by value.
- **Constraints:** each number is at most 1,000,000.
- **Example:**

  ```text
  Input:  bySetBits([0, 1, 2, 3, 4, 5, 6, 7, 8])
  Output: [0, 1, 2, 4, 8, 3, 5, 6, 7]
  Input:  bySetBits([7, 8])
  Output: [8, 7]
  ```

- **Explanation:** The set-bit counts are 0 (for 0), 1 (for 1, 2, 4, 8), 2 (for 3, 5, 6) and 3 (for 7); inside a group the values ascend. In the second example 8 is `1000` (one set bit) and 7 is `111` (three).
- **Hints:**
  - **Hint 1:** Test `countOnes(5)` by hand: `5 % 2` is 1, then `Math.floor(5 / 2)` is 2, and so on.
  - **Hint 2:** Add `n % 2` to a counter and halve `n` until it reaches 0.
  - **Hint 3:** Put the set-bit rule on the left of `||` and the value rule on the right.
- **Starter code:**

  ```js
  function bySetBits(numbers) {
    // TODO: return a new array ordered by number of 1s in binary, then by value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Longest Consecutive Run

- **Difficulty:** Medium
- **Concepts:** sort, skip equal neighbours, count runs that grow by 1
- **Problem description:** Fill in `longestConsecutive` so that it returns the length of the longest run of **consecutive whole numbers** (each one more than the last, such as `1, 2, 3, 4`) that can be found among the values, in any order. Repeated values count once. Sort a copy and make one pass: a difference of 1 extends the current run, 0 changes nothing, and a bigger difference starts a new run. Leave the input unchanged.
- **Input:** `numbers`, an array of whole numbers (possibly empty).
- **Output:** the length of the longest consecutive run (0 for an empty array).
- **Constraints:** every element is a whole number; negative numbers are allowed.
- **Example:**

  ```text
  Input:  longestConsecutive([100, 4, 200, 1, 3, 2])
  Output: 4
  Input:  longestConsecutive([1, 2, 0, 1])
  Output: 3
  ```

- **Explanation:** In the first example `1, 2, 3, 4` is a run of 4; 100 and 200 are alone. In the second, the distinct values `0, 1, 2` form a run of 3, and the second `1` adds nothing.
- **Hints:**
  - **Hint 1:** Sort first. In sorted order a run is a stretch where each step is exactly +1 (or 0 for a repeat).
  - **Hint 2:** Keep two counters: the length of the current run and the best length so far.
  - **Hint 3:** For each neighbour difference: 1 means `current = current + 1`; more than 1 means `current = 1`; 0 means do nothing. Update the best after each step.
- **Starter code:**

  ```js
  function longestConsecutive(numbers) {
    // TODO: return the length of the longest run of consecutive whole numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Shortest Stretch to Sort

- **Difficulty:** Medium
- **Concepts:** first and last mismatch with the sorted copy
- **Problem description:** Fill in `shortestStretchToSort` so that it returns the length of the **shortest** stretch (block of neighbouring elements) that, if sorted on its own, makes the whole array sorted ascending (0 if the array is already sorted). Compare the array with a sorted copy: elements before the first mismatch and after the last mismatch are already where they belong. Leave the input unchanged.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** the length of the shortest stretch that must be sorted.
- **Constraints:** duplicates are allowed.
- **Example:**

  ```text
  Input:  shortestStretchToSort([2, 6, 4, 8, 10, 9, 15])
  Output: 5
  Input:  shortestStretchToSort([1, 2, 3, 4])
  Output: 0
  ```

- **Explanation:** The sorted copy is `[2, 4, 6, 8, 9, 10, 15]`. The first mismatch is at index 1 (6 against 4), the last at index 5 (9 against 10). The stretch from index 1 to 5 has length `5 - 1 + 1 = 5`: `6, 4, 8, 10, 9`. The 2 and the 15 are already right.
- **Hints:**
  - **Hint 1:** Sort a copy and find where it first differs from the original.
  - **Hint 2:** Do the same from the other end, to find the last difference.
  - **Hint 3:** The length is `last - first + 1`, and 0 when no position differs.
- **Starter code:**

  ```js
  function shortestStretchToSort(numbers) {
    // TODO: return the length of the shortest stretch whose sorting sorts everything
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Was the Sort Stable

- **Difficulty:** Medium
- **Concepts:** stability, using original positions to verify a result
- **Problem description:** A sort is **stable** when items with equal keys keep their original relative order. Fill in `isStableResult` so that it checks a claimed sort result. `original` is the array before sorting, and `result` holds the very same objects sorted ascending by the number stored under the field named `key`. Return `true` when equal-key objects appear in the same relative order as in `original`, and `false` otherwise. Equal-key objects are neighbours in `result`, so check neighbouring pairs, and use `original.indexOf(object)` for an object's original position (`indexOf` matches the same object, not a look-alike).
- **Input:** `original`, an array of objects; `result`, an array holding the same objects sorted ascending by `key`; `key`, a string naming a numeric field.
- **Output:** `true` or `false`.
- **Constraints:** every object appears exactly once in each array; `result` is correctly sorted by `key`. Neither array may be changed.
- **Example:**

  ```text
  Input:  const a = { id: 1, age: 30 };
          const b = { id: 2, age: 25 };
          const c = { id: 3, age: 30 };
          isStableResult([a, b, c], [b, a, c], 'age')
  Output: true
  Input:  isStableResult([a, b, c], [b, c, a], 'age')
  Output: false
  ```

- **Explanation:** In `original`, `a` comes before `c` (both age 30). The result `[b, a, c]` keeps that order, so it is stable. The result `[b, c, a]` swaps them, so it is not.
- **Hints:**
  - **Hint 1:** Two neighbours with equal keys are the only pairs whose order is in question.
  - **Hint 2:** For such a pair, look up both positions in `original` with `indexOf`.
  - **Hint 3:** If the earlier one in `result` has the larger original position, return `false`. Use `object[key]` to read the field named by `key`.
- **Starter code:**

  ```js
  function isStableResult(original, result, key) {
    // TODO: return true when equal-key objects keep their original order in result
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Page Ranges

- **Difficulty:** Medium
- **Concepts:** sorting, then compressing runs into text
- **Problem description:** A print dialog accepts pages in any order, with repeats, and shows them compactly: a run of consecutive pages becomes `first-last`, and a lone page is shown by itself. Fill in `pageRanges` so that it returns the compact text, ranges separated by a comma and a space. Sort a copy first, then walk through it extending the current range while the next page is the same or one more. Leave the input unchanged.
- **Input:** `pages`, an array of positive whole numbers (possibly empty).
- **Output:** a string such as `'1-3, 7, 9-10'`, or `''` for no pages.
- **Constraints:** repeated page numbers count once.
- **Example:**

  ```text
  Input:  pageRanges([10, 1, 3, 2, 9, 7])
  Output: '1-3, 7, 9-10'
  Input:  pageRanges([2, 2, 3])
  Output: '2-3'
  ```

- **Explanation:** Sorted, the first list is `[1, 2, 3, 7, 9, 10]`. Pages 1, 2, 3 form the range `1-3`; page 7 is alone; pages 9 and 10 form `9-10`. A range of two pages is still written with a dash.
- **Hints:**
  - **Hint 1:** Sort a copy, then handle one range at a time.
  - **Hint 2:** A range starts at the current page; keep taking the next page while it equals the last page taken or is exactly one more.
  - **Hint 3:** When a range ends, push `start` alone if `start === end`, otherwise `start + '-' + end`; finish with `join(', ')`.
- **Starter code:**

  ```js
  function pageRanges(pages) {
    // TODO: return the compact text for the pages, e.g. '1-3, 7, 9-10'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Department Report

- **Difficulty:** Medium
- **Concepts:** three keys plus formatted output, combining everything
- **Problem description:** A report lists employees grouped by department (A to Z). Inside a department the best-paid come first (highest salary first), and employees with the same salary are in name order (A to Z). Fill in `departmentReport` so that it returns the report lines as an array of strings in the form `'Dept: Name (salary)'`. Use a template literal or string joining for the text. Leave the input unchanged.
- **Input:** `employees`, an array of objects such as `{ name: 'Ana', dept: 'Sales', salary: 50 }` (possibly empty).
- **Output:** a new array of strings, one per employee, in report order.
- **Constraints:** names and departments are strings of letters (same capitalisation style); salaries are numbers.
- **Example:**

  ```text
  Input:  departmentReport([{ name: 'Ana', dept: 'Sales', salary: 50 }, { name: 'Ben', dept: 'Eng', salary: 70 }, { name: 'Cy', dept: 'Sales', salary: 60 }, { name: 'Dee', dept: 'Eng', salary: 70 }])
  Output: ['Eng: Ben (70)', 'Eng: Dee (70)', 'Sales: Cy (60)', 'Sales: Ana (50)']
  Input:  departmentReport([])
  Output: []
  ```

- **Explanation:** `Eng` comes before `Sales`. In `Eng`, Ben and Dee earn the same, so the name decides (Ben first). In `Sales`, Cy (60) is paid more than Ana (50), so Cy comes first.
- **Hints:**
  - **Hint 1:** List the three keys in order of importance: department, salary, name, and the direction of each.
  - **Hint 2:** A rule returns an answer only when its two values differ; otherwise the next rule decides.
  - **Hint 3:** After sorting a copy, use `map` with `` `${e.dept}: ${e.name} (${e.salary})` `` to build each line.
- **Starter code:**

  ```js
  function departmentReport(employees) {
    // TODO: return report lines ordered by department, salary (high first), name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can explain why `[10, 9, 100, 1].sort()` is wrong, and fix it with a comparator.
- [ ] I can write comparators for ascending and descending numbers, and for words with `localeCompare`.
- [ ] I know that `sort` changes the array and returns the same array, and I copy with `slice()` when the original matters.
- [ ] I can sort objects by one field, and by two or three keys with tie-breaks.
- [ ] I can use stability to predict ties and to sort in two passes.
- [ ] I can sort the characters of a string and use the result to compare words.
- [ ] I can check whether an array is sorted, in either direction, with one pass.
- [ ] I can get the median, duplicates, k-th smallest and smallest gap from a sorted copy.
- [ ] I can spot a broken comparator (boolean, missing `return`, `a - b` on text).
- [ ] I can say when one scan is enough and a sort is not needed.

## Solutions and Explanations

### Solution 01: Alphabetize in Place

```js
const assert = require('node:assert/strict');

function alphabetizeInPlace(words) {
  words.sort();
}

const words = ['pear', 'apple', 'fig'];
assert.equal(alphabetizeInPlace(words), undefined); // returns nothing
assert.deepEqual(words, ['apple', 'fig', 'pear']);

const none = [];
alphabetizeInPlace(none);
assert.deepEqual(none, []); // edge case: an empty array

const similar = ['kiwi', 'kite', 'kit'];
alphabetizeInPlace(similar);
assert.deepEqual(similar, ['kit', 'kite', 'kiwi']); // additional test: a prefix comes first
console.log('Solution 01: all tests passed');
```

**Approach:** `sort()` rearranges the array it is called on. With no comparator it compares text letter by letter, which is exactly dictionary order for lowercase words. The function does not return anything, because the change to the caller's array is the result.

**Dry run:** the call `alphabetizeInPlace(['pear', 'apple', 'fig'])`.

| Step | What happens | `words` |
|---|---|---|
| 1 | The call starts; `words` is the caller's array | `['pear', 'apple', 'fig']` |
| 2 | `words.sort()` compares first letters: `a` < `f` < `p` | `['apple', 'fig', 'pear']` |
| 3 | The function ends; the caller's variable shows the change | `['apple', 'fig', 'pear']` |

**Time complexity:** O(n log n), where n is the number of words (each comparison looks at a few letters).

**Space complexity:** O(1) auxiliary in our code, because the array is rearranged in place. The engine's sort may use up to O(n) scratch memory.

**Edge cases:** An empty or one-word array is unchanged. A word that is the start of another (`kit`, `kite`) comes first. Capital letters are excluded by the constraints because they would sort before lowercase (Problem 11).

**Additional test:** `['kiwi', 'kite', 'kit']` becomes `['kit', 'kite', 'kiwi']` (also asserted in the code above).

### Solution 02: Smallest First

```js
const assert = require('node:assert/strict');

function smallestFirst(numbers) {
  return numbers.sort((a, b) => a - b);
}

const scores = [30, 5, 12];
const result = smallestFirst(scores);
assert.deepEqual(result, [5, 12, 30]);
assert.equal(result, scores); // the very same array, not a copy
assert.deepEqual(smallestFirst([10, 9, 100, 1]), [1, 9, 10, 100]); // the default sort would fail here
assert.deepEqual(smallestFirst([]), []); // edge case: nothing to sort
assert.deepEqual(smallestFirst([-2, -10, 0]), [-10, -2, 0]); // additional test: negatives
console.log('Solution 02: all tests passed');
```

**Approach:** The comparator `(a, b) => a - b` returns a negative number whenever `a` is smaller, so smaller numbers go first. `sort` rearranges the array and returns that same array, so we can return the call directly.

**Dry run:** the comparator on three pairs from `[30, 5, 12]`.

| Pair `(a, b)` | `a - b` | Verdict |
|---|---|---|
| `(5, 30)` | -25 | 5 goes first |
| `(12, 5)` | 7 | 5 goes first |
| `(12, 30)` | -18 | 12 goes first |

Together these give `[5, 12, 30]`. (The order in which `sort` asks about pairs is up to the engine, but every answer is the one in the table.)

**Time complexity:** O(n log n), where n is the number of elements.

**Space complexity:** O(1) auxiliary in our code (in place); the engine's sort may use up to O(n) scratch memory.

**Edge cases:** An empty array comes back empty. Duplicates give 0 and stay together. Negative numbers work because subtraction still has the right sign.

**Additional test:** `[-2, -10, 0]` becomes `[-10, -2, 0]` (also asserted in the code above).

### Solution 03: Biggest First

```js
const assert = require('node:assert/strict');

function biggestFirst(numbers) {
  return numbers.sort((a, b) => b - a);
}

assert.deepEqual(biggestFirst([3, -1, 3, 10]), [10, 3, 3, -1]);
assert.deepEqual(biggestFirst([7]), [7]);
const scores = [1, 100, 10];
assert.equal(biggestFirst(scores), scores); // the same array comes back
assert.deepEqual(scores, [100, 10, 1]); // additional test: caller's array changed
assert.deepEqual(biggestFirst([]), []); // edge case
console.log('Solution 03: all tests passed');
```

**Approach:** Descending order is ascending order with the roles swapped. `b - a` is negative when `a` is the bigger number, so the bigger number goes first.

**Dry run:** the comparator `(a, b) => b - a` on pairs from `[3, -1, 3, 10]`.

| Pair `(a, b)` | `b - a` | Verdict |
|---|---|---|
| `(10, 3)` | -7 | 10 goes first |
| `(-1, 3)` | 4 | 3 goes first |
| `(3, 3)` | 0 | tie, order kept |

The finished array is `[10, 3, 3, -1]`.

**Time complexity:** O(n log n), where n is the number of elements.

**Space complexity:** O(1) auxiliary in our code (in place); the engine's sort may use up to O(n) scratch memory.

**Edge cases:** A one-element or empty array is returned as it is. Equal numbers tie.

**Additional test:** `[1, 100, 10]` becomes `[100, 10, 1]`, and the caller's variable changes too (also asserted in the code above).

### Solution 04: Fix the Scoreboard

```js
const assert = require('node:assert/strict');

function sortScoresAscending(scores) {
  return scores.sort((a, b) => a - b);
}

assert.deepEqual(sortScoresAscending([95, 100, 8, 70]), [8, 70, 95, 100]);
assert.deepEqual(sortScoresAscending([5, 50, 500, 55]), [5, 50, 55, 500]);
assert.deepEqual(sortScoresAscending([]), []); // edge case
assert.deepEqual(sortScoresAscending([9, 9, 10]), [9, 9, 10]); // additional test: duplicates
console.log('Solution 04: all tests passed');
```

**Approach:** The bug is the missing comparator. Without one, `sort` turns the numbers into text, so `'100'` (first character `1`) comes before `'70'`, `'8'` and `'95'`. Adding `(a, b) => a - b` makes the comparison numeric.

**Dry run:** the broken and fixed comparisons of `100` and `70`.

| Version | What is compared | Result | Verdict |
|---|---|---|---|
| broken | `'100'` against `'70'`, first characters `1` and `7` | `1` has the smaller code | 100 first (wrong) |
| fixed | `100 - 70` | 30, positive | 70 first (right) |

**Time complexity:** O(n log n), where n is the number of scores.

**Space complexity:** O(1) auxiliary in our code (in place); the engine's sort may use up to O(n) scratch memory.

**Edge cases:** The bug only shows when numbers have different digit counts, so tests need values such as `8` next to `100`. An empty array is fine.

**Additional test:** `[9, 9, 10]` stays `[9, 9, 10]` (also asserted in the code above). The default sort would give `[10, 9, 9]`.

### Solution 05: Sorted Copy

```js
const assert = require('node:assert/strict');

function sortedCopy(numbers) {
  return numbers.slice().sort((a, b) => a - b);
}

const scores = [3, 1, 2];
const result = sortedCopy(scores);
assert.deepEqual(result, [1, 2, 3]);
assert.deepEqual(scores, [3, 1, 2]); // the input is unchanged
assert.notEqual(result, scores); // a different array
assert.deepEqual(sortedCopy([]), []); // edge case
assert.deepEqual(sortedCopy([10, 9, 100]), [9, 10, 100]); // additional test: numeric order
console.log('Solution 05: all tests passed');
```

**Approach:** `slice()` with no arguments builds a full copy, and `sort` then rearranges that copy only. The original array keeps its order, and the function returns the sorted copy.

**Dry run:** the call `sortedCopy([3, 1, 2])`.

| Step | What happens | `numbers` | the copy |
|---|---|---|---|
| 1 | The call starts | `[3, 1, 2]` | (none) |
| 2 | `numbers.slice()` | `[3, 1, 2]` | `[3, 1, 2]` |
| 3 | `.sort((a, b) => a - b)` rearranges the copy | `[3, 1, 2]` | `[1, 2, 3]` |
| 4 | `return` hands the copy back | `[3, 1, 2]` | `[1, 2, 3]` |

**Time complexity:** O(n log n) for the sort, plus O(n) for the copy, where n is the number of elements.

**Space complexity:** O(n) auxiliary for the copy (and up to O(n) more for the engine's scratch space).

**Edge cases:** An empty array gives a new empty array. Sorting a copy is what makes it safe to call the function twice on the same input.

**Additional test:** `[10, 9, 100]` gives `[9, 10, 100]` (also asserted in the code above).

### Solution 06: Dictionary Order

```js
const assert = require('node:assert/strict');

function dictionaryOrder(names) {
  return names.slice().sort((a, b) => a.localeCompare(b));
}

const names = ['lena', 'Omar', 'Ana'];
assert.deepEqual(dictionaryOrder(names), ['Ana', 'lena', 'Omar']);
assert.deepEqual(names, ['lena', 'Omar', 'Ana']); // input unchanged
assert.deepEqual(dictionaryOrder(['Zed']), ['Zed']);
assert.deepEqual(dictionaryOrder([]), []); // edge case
assert.deepEqual(dictionaryOrder(['banana', 'Apple', 'cherry']), ['Apple', 'banana', 'cherry']); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** `a.localeCompare(b)` compares two strings the way a dictionary does and returns a negative, zero or positive number, exactly what a comparator needs. Capitals do not push a name to the front, unlike the default rule. The copy keeps the input unchanged.

**Dry run:** the comparator on pairs from `['lena', 'Omar', 'Ana']`.

| Pair `(a, b)` | `a.localeCompare(b)` | Verdict |
|---|---|---|
| `('lena', 'Omar')` | negative (`l` before `o`) | `lena` first |
| `('Omar', 'Ana')` | positive (`o` after `a`) | `Ana` first |
| `('lena', 'Ana')` | positive (`l` after `a`) | `Ana` first |

The result is `['Ana', 'lena', 'Omar']`.

**Time complexity:** O(n log n) comparisons for n names, each looking at a few characters (plus O(n) for the copy).

**Space complexity:** O(n) auxiliary for the copy, plus the engine's scratch space.

**Edge cases:** An empty array gives an empty array. The default sort is only right when every name has the same capitalisation style.

**Additional test:** `['banana', 'Apple', 'cherry']` gives `['Apple', 'banana', 'cherry']` (also asserted in the code above).

### Solution 07: Shortest Word First

```js
const assert = require('node:assert/strict');

function shortestFirst(words) {
  return words.slice().sort((a, b) => a.length - b.length);
}

assert.deepEqual(shortestFirst(['pear', 'fig', 'banana', 'kiwi']), ['fig', 'pear', 'kiwi', 'banana']);
assert.deepEqual(shortestFirst(['bb', 'a', 'cc', 'd']), ['a', 'd', 'bb', 'cc']);
assert.deepEqual(shortestFirst([]), []); // edge case
assert.deepEqual(shortestFirst(['', 'x', '']), ['', '', 'x']); // additional test: empty strings
console.log('Solution 07: all tests passed');
```

**Approach:** The number of characters is a number, so subtracting the two lengths gives a comparator that is negative when `a` is shorter. Words with equal length give 0, and because `sort` is stable they stay in their input order.

**Dry run:** `shortestFirst(['bb', 'a', 'cc', 'd'])`.

| Pair `(a, b)` | `a.length - b.length` | Verdict |
|---|---|---|
| `('bb', 'a')` | 1 | `a` goes first |
| `('a', 'd')` | 0 | tie, `a` stays before `d` |
| `('bb', 'cc')` | 0 | tie, `bb` stays before `cc` |
| `('cc', 'd')` | 1 | `d` goes first |

The result is `['a', 'd', 'bb', 'cc']`.

**Time complexity:** O(n log n) for n words (plus O(n) for the copy). Reading `length` takes constant time.

**Space complexity:** O(n) auxiliary for the copy, plus the engine's scratch space.

**Edge cases:** Empty strings have length 0 and go first. All words of one length come back in the input order.

**Additional test:** `['', 'x', '']` gives `['', '', 'x']` (also asserted in the code above).

### Solution 08: Sort the Letters

```js
const assert = require('node:assert/strict');

function sortLettersOfWord(word) {
  return word.split('').sort().join('');
}

assert.equal(sortLettersOfWord('banana'), 'aaabnn');
assert.equal(sortLettersOfWord(''), ''); // edge case: nothing to sort
assert.equal(sortLettersOfWord('a'), 'a');
assert.equal(sortLettersOfWord('dcba'), 'abcd'); // additional test: reversed alphabet
console.log('Solution 08: all tests passed');
```

**Approach:** A string cannot be rearranged, and it has no `sort`. `split('')` cuts it into an array of one-letter strings, `sort()` orders that array (the default text order is right for lowercase letters), and `join('')` glues the letters into a new string.

**Dry run:** `sortLettersOfWord('banana')`.

| Step | What happens | Value |
|---|---|---|
| 1 | `word.split('')` | `['b', 'a', 'n', 'a', 'n', 'a']` |
| 2 | `.sort()` | `['a', 'a', 'a', 'b', 'n', 'n']` |
| 3 | `.join('')` | `'aaabnn'` |

**Time complexity:** O(n log n), where n is the number of letters.

**Space complexity:** O(n) auxiliary for the array of letters (plus the engine's scratch space).

**Edge cases:** `''.split('')` is an empty array, which joins back to `''`. With capitals the default order would put them first, which the constraints exclude.

**Additional test:** `'dcba'` gives `'abcd'` (also asserted in the code above).

### Solution 09: Cheapest First

```js
const assert = require('node:assert/strict');

function cheapestFirst(products) {
  return products.slice().sort((a, b) => a.price - b.price);
}

const products = [
  { name: 'pen', price: 3 },
  { name: 'book', price: 12 },
  { name: 'gum', price: 1 },
];
const result = cheapestFirst(products);
assert.deepEqual(result, [
  { name: 'gum', price: 1 },
  { name: 'pen', price: 3 },
  { name: 'book', price: 12 },
]);
assert.equal(products[0].name, 'pen'); // the input order is unchanged
assert.deepEqual(cheapestFirst([]), []); // edge case
const tied = [{ name: 'a', price: 5 }, { name: 'b', price: 5 }];
assert.deepEqual(cheapestFirst(tied).map((item) => item.name), ['a', 'b']); // additional test: tie keeps order
console.log('Solution 09: all tests passed');
```

**Approach:** The comparator receives two product objects, so it reaches into each one for the field that matters. `a.price - b.price` is negative when `a` is cheaper. `slice()` copies only the array that holds the objects, so the input array keeps its order.

**Dry run:** the comparator on pairs of products.

| Pair `(a, b)` | `a.price - b.price` | Verdict |
|---|---|---|
| `(pen 3, book 12)` | -9 | pen first |
| `(book 12, gum 1)` | 11 | gum first |
| `(pen 3, gum 1)` | 2 | gum first |

The order is gum, pen, book.

**Time complexity:** O(n log n) for n products (plus O(n) for the copy).

**Space complexity:** O(n) auxiliary for the new array of references (the product objects are shared, not copied), plus the engine's scratch space.

**Edge cases:** An empty list gives an empty list. Equal prices tie and keep their input order.

**Additional test:** two products priced 5 stay in the order `a`, `b` (also asserted in the code above).

### Solution 10: Lowest and Highest

```js
const assert = require('node:assert/strict');

function lowestAndHighest(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  return [sorted[0], sorted[sorted.length - 1]];
}

const numbers = [7, 2, 9, 4];
assert.deepEqual(lowestAndHighest(numbers), [2, 9]);
assert.deepEqual(numbers, [7, 2, 9, 4]); // input unchanged
assert.deepEqual(lowestAndHighest([5]), [5, 5]);
assert.deepEqual(lowestAndHighest([-3, -10, 0]), [-10, 0]); // additional test: negatives
console.log('Solution 10: all tests passed');
```

**Approach:** After sorting ascending, the smallest value is at index 0 and the largest is at index `length - 1`. Sorting a copy leaves the input as it was.

**Dry run:** `lowestAndHighest([7, 2, 9, 4])`.

| Step | What happens | Value |
|---|---|---|
| 1 | `numbers.slice()` | `[7, 2, 9, 4]` (a copy) |
| 2 | `.sort((a, b) => a - b)` | `sorted` is `[2, 4, 7, 9]` |
| 3 | `sorted[0]` and `sorted[3]` (`length - 1`) | 2 and 9 |
| 4 | return | `[2, 9]` |

**Time complexity:** O(n log n) for the sort of n numbers. A single loop would find both values in O(n), so use a sort only when the order is needed anyway.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space).

**Edge cases:** One element is both the lowest and the highest. An empty array is excluded by the constraints (it would give `[undefined, undefined]`).

**Additional test:** `[-3, -10, 0]` gives `[-10, 0]` (also asserted in the code above).

### Solution 11: Capitals First

```js
const assert = require('node:assert/strict');

function defaultOrder(words) {
  return words.slice().sort();
}

const words = ['banana', 'Cherry', 'apple'];
assert.deepEqual(defaultOrder(words), ['Cherry', 'apple', 'banana']);
assert.deepEqual(words, ['banana', 'Cherry', 'apple']); // input unchanged
assert.deepEqual(defaultOrder(['b', 'A', 'a', 'B']), ['A', 'B', 'a', 'b']);
assert.deepEqual(defaultOrder([]), []); // edge case
assert.deepEqual(defaultOrder(['Zed', 'apple']), ['Zed', 'apple']); // additional test: Z still beats a
console.log('Solution 11: all tests passed');
```

**Approach:** With no comparator, `sort` compares the words as text, character by character, using character codes. All capitals (65 to 90) are smaller than all lowercase letters (97 to 122), so capitalised words come first. A copy keeps the input unchanged.

**Dry run:** `defaultOrder(['banana', 'Cherry', 'apple'])`, comparing first characters.

| Word | First character | Code | Rank |
|---|---|---|---|
| `Cherry` | `C` | 67 | first |
| `apple` | `a` | 97 | second |
| `banana` | `b` | 98 | third |

**Time complexity:** O(n log n) comparisons for n words.

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** An empty array stays empty. Words that start with the same letter are decided by the next differing character, and a word that is the start of another comes first.

**Additional test:** `['Zed', 'apple']` stays in that order, proving that even `Z` beats `a` (also asserted in the code above).

### Solution 12: Ignore the Case

```js
const assert = require('node:assert/strict');

function sortIgnoringCase(words) {
  return words.slice().sort((a, b) => a.toLowerCase().localeCompare(b.toLowerCase()));
}

assert.deepEqual(sortIgnoringCase(['banana', 'Apple', 'cherry', 'apple']), ['Apple', 'apple', 'banana', 'cherry']);
assert.deepEqual(sortIgnoringCase(['b', 'A', 'c']), ['A', 'b', 'c']);
assert.deepEqual(sortIgnoringCase([]), []); // edge case
assert.deepEqual(sortIgnoringCase(['Apple', 'apple']), ['Apple', 'apple']); // additional test: a tie keeps input order
assert.deepEqual(sortIgnoringCase(['apple', 'Apple']), ['apple', 'Apple']);
console.log('Solution 12: all tests passed');
```

**Approach:** Lowercasing both words inside the comparator makes `Apple` and `apple` identical for the comparison, so the comparator returns 0 for them, and the stable sort leaves them in input order. The words in the result keep their capitals, because `toLowerCase()` builds a new string and never changes the original.

**Dry run:** `sortIgnoringCase(['banana', 'Apple', 'cherry', 'apple'])`.

| Pair `(a, b)` | Lowercased pair | Result | Verdict |
|---|---|---|---|
| `('banana', 'Apple')` | `'banana'`, `'apple'` | positive | `Apple` first |
| `('Apple', 'apple')` | `'apple'`, `'apple'` | 0 | tie, input order kept |
| `('cherry', 'apple')` | `'cherry'`, `'apple'` | positive | `apple` first |

The result is `['Apple', 'apple', 'banana', 'cherry']`.

**Time complexity:** O(n log n) comparisons for n words; each comparison builds two lowercase strings of length up to L, so O(n L log n) overall.

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space; the temporary lowercase strings are discarded).

**Edge cases:** Plain `a.localeCompare(b)` would not tie `Apple` and `apple` (it puts the lowercase one first), so the second test would fail without `toLowerCase()`.

**Additional test:** `['Apple', 'apple']` and `['apple', 'Apple']` each keep their own input order (also asserted in the code above).

### Solution 13: Z to A

```js
const assert = require('node:assert/strict');

function reverseDictionary(names) {
  return names.slice().sort((a, b) => b.localeCompare(a));
}

const names = ['Ana', 'lena', 'Omar'];
assert.deepEqual(reverseDictionary(names), ['Omar', 'lena', 'Ana']);
assert.deepEqual(names, ['Ana', 'lena', 'Omar']); // input unchanged
assert.deepEqual(reverseDictionary(['b', 'a']), ['b', 'a']);
assert.deepEqual(reverseDictionary([]), []); // edge case
assert.deepEqual(reverseDictionary(['x', 'Y', 'z']), ['z', 'Y', 'x']); // additional test: mixed capitals
console.log('Solution 13: all tests passed');
```

**Approach:** `b.localeCompare(a)` is the dictionary comparator with its two sides swapped. It is negative exactly when `a` comes **after** `b` in the dictionary, so later names go first.

**Dry run:** `reverseDictionary(['Ana', 'lena', 'Omar'])`.

| Pair `(a, b)` | `b.localeCompare(a)` | Verdict |
|---|---|---|
| `('Ana', 'lena')` | `'lena'` against `'Ana'`: positive | `lena` goes first |
| `('lena', 'Omar')` | `'Omar'` against `'lena'`: positive | `Omar` goes first |
| `('Omar', 'lena')` | `'lena'` against `'Omar'`: negative | `Omar` goes first |

The result is `['Omar', 'lena', 'Ana']`.

**Time complexity:** O(n log n) for n names (plus O(n) for the copy).

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** An empty array stays empty. Mixed capitals do not matter because `localeCompare` orders by letter first.

**Additional test:** `['x', 'Y', 'z']` gives `['z', 'Y', 'x']` (also asserted in the code above).

### Solution 14: Numbers Written as Text

```js
const assert = require('node:assert/strict');

function sortNumberTexts(texts) {
  return texts.slice().sort((a, b) => Number(a) - Number(b));
}

assert.deepEqual(sortNumberTexts(['10', '9', '100', '1']), ['1', '9', '10', '100']);
assert.deepEqual(sortNumberTexts(['-5', '3', '-20']), ['-20', '-5', '3']);
assert.deepEqual(sortNumberTexts([]), []); // edge case
assert.deepEqual(sortNumberTexts(['007', '7', '08']), ['007', '7', '08']); // additional test: equal values tie
console.log('Solution 14: all tests passed');
```

**Approach:** `Number(text)` turns the text into the number it stands for, and subtracting two numbers gives the usual ascending comparator. The result still holds the original strings, because only the comparison uses numbers. (Subtracting the texts directly, `a - b`, would also work, because `-` converts its operands to numbers, but writing `Number(...)` shows the intent.)

**Dry run:** `sortNumberTexts(['10', '9', '100', '1'])`.

| Pair `(a, b)` | `Number(a) - Number(b)` | Verdict |
|---|---|---|
| `('10', '9')` | 1 | `'9'` first |
| `('100', '10')` | 90 | `'10'` first |
| `('1', '9')` | -8 | `'1'` first |

The result is `['1', '9', '10', '100']`.

**Time complexity:** O(n log n) comparisons for n strings (plus a conversion inside each comparison).

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** Negative numbers work. Strings with the same value, such as `'007'` and `'7'`, tie and keep their input order.

**Additional test:** `['007', '7', '08']` keeps its order, because 7, 7 and 8 are already in non-decreasing order (also asserted in the code above).

### Solution 15: Products by Name

```js
const assert = require('node:assert/strict');

function productsByName(products) {
  return products.slice().sort((a, b) => a.name.localeCompare(b.name));
}

const products = [
  { name: 'Pen', price: 3 },
  { name: 'apple', price: 1 },
  { name: 'Book', price: 12 },
];
assert.deepEqual(productsByName(products), [
  { name: 'apple', price: 1 },
  { name: 'Book', price: 12 },
  { name: 'Pen', price: 3 },
]);
assert.equal(products[0].name, 'Pen'); // input order unchanged
assert.deepEqual(productsByName([]), []); // edge case
const names = productsByName([{ name: 'kiwi' }, { name: 'Fig' }]).map((item) => item.name);
assert.deepEqual(names, ['Fig', 'kiwi']); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** The comparator receives two objects and compares the `name` text inside each with `localeCompare`. That returns a number whose sign gives the order. We sort a copy of the array, so the input order stays as it was; the objects themselves are shared, not duplicated.

**Dry run:** the comparator on pairs from the input.

| Pair `(a, b)` | `a.name.localeCompare(b.name)` | Verdict |
|---|---|---|
| `(Pen, apple)` | positive | `apple` first |
| `(apple, Book)` | negative | `apple` first |
| `(Book, Pen)` | negative | `Book` first |

The order is apple, Book, Pen.

**Time complexity:** O(n log n) for n products (plus O(n) for the copy).

**Space complexity:** O(n) auxiliary for the new array of references (plus the engine's scratch space).

**Edge cases:** An empty list stays empty. Capitals do not move a product to the front, because `localeCompare` orders by letter first.

**Additional test:** `Fig` before `kiwi` (also asserted in the code above).

### Solution 16: Top Three Scores

```js
const assert = require('node:assert/strict');

function topThreeScores(scores) {
  return scores.slice().sort((a, b) => b - a).slice(0, 3);
}

const scores = [40, 95, 70, 85, 60];
assert.deepEqual(topThreeScores(scores), [95, 85, 70]);
assert.deepEqual(scores, [40, 95, 70, 85, 60]); // input unchanged
assert.deepEqual(topThreeScores([10, 20]), [20, 10]);
assert.deepEqual(topThreeScores([]), []); // edge case
assert.deepEqual(topThreeScores([90, 90, 80, 70]), [90, 90, 80]); // additional test: repeats count each time
console.log('Solution 16: all tests passed');
```

**Approach:** Sort a copy biggest first, so the best scores are at the front, then take the first three with `slice(0, 3)`. `slice` stops at the end of the array when there are fewer than three, so short inputs need no special case.

**Dry run:** `topThreeScores([40, 95, 70, 85, 60])`.

| Step | What happens | Value |
|---|---|---|
| 1 | `scores.slice()` copies | `[40, 95, 70, 85, 60]` |
| 2 | `.sort((a, b) => b - a)` | `[95, 85, 70, 60, 40]` |
| 3 | `.slice(0, 3)` keeps indexes 0, 1, 2 | `[95, 85, 70]` |

**Time complexity:** O(n log n) for the sort of n scores. (Keeping only the best three while scanning would be O(n); sorting is simpler to write.)

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space), and O(1) for the three-element result.

**Edge cases:** Fewer than three scores returns them all. Duplicates are kept: two 90s fill two podium places.

**Additional test:** `[90, 90, 80, 70]` gives `[90, 90, 80]` (also asserted in the code above).

### Solution 17: Is It Sorted

```js
const assert = require('node:assert/strict');

function isSortedUp(numbers) {
  for (let index = 1; index < numbers.length; index++) {
    if (numbers[index - 1] > numbers[index]) {
      return false; // one pair going down is enough
    }
  }
  return true;
}

assert.equal(isSortedUp([1, 2, 2, 5]), true);
assert.equal(isSortedUp([1, 3, 2]), false);
assert.equal(isSortedUp([]), true); // edge case: no pairs
assert.equal(isSortedUp([7]), true); // edge case: one element
assert.equal(isSortedUp([5, 4]), false); // additional test: a single pair
console.log('Solution 17: all tests passed');
```

**Approach:** An array is sorted exactly when no neighbouring pair goes downwards. The loop starts at index 1 so that the previous element always exists, and it returns `false` the moment it finds a pair where the earlier element is bigger. Reaching the end means no such pair exists.

**Dry run:** `isSortedUp([1, 3, 2])`.

| Step | `index` | `numbers[index - 1]` | `numbers[index]` | `previous > current`? | Action |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 3 | no | continue |
| 2 | 2 | 3 | 2 | yes | return `false` |

**Time complexity:** O(n), where n is the number of elements; the loop makes at most n - 1 comparisons and may stop earlier.

**Space complexity:** O(1) auxiliary. Only the loop counter is stored.

**Edge cases:** Empty and one-element arrays skip the loop and return `true`. Equal neighbours do not count as out of order, because the test is `>` and not `>=`.

**Additional test:** `[5, 4]` returns `false` (also asserted in the code above).

### Solution 18: Same Letters

```js
const assert = require('node:assert/strict');

function lettersInOrder(word) {
  return word.toLowerCase().split('').sort().join('');
}

function haveSameLetters(first, second) {
  return lettersInOrder(first) === lettersInOrder(second);
}

assert.equal(haveSameLetters('listen', 'silent'), true);
assert.equal(haveSameLetters('cat', 'car'), false);
assert.equal(haveSameLetters('Apple', 'paple'), true); // capitals are ignored
assert.equal(haveSameLetters('', ''), true); // edge case: two empty words
assert.equal(haveSameLetters('abc', 'abcc'), false); // additional test: a repeated letter matters
console.log('Solution 18: all tests passed');
```

**Approach:** Two words use the same letters exactly when their letters, once sorted, form the same string. The helper lowercases, splits, sorts and joins; the main function compares the two results with `===` (strings compare by content, not identity).

**Dry run:** `haveSameLetters('listen', 'silent')`.

| Step | What happens | Value |
|---|---|---|
| 1 | `lettersInOrder('listen')` | `'eilnst'` |
| 2 | `lettersInOrder('silent')` | `'eilnst'` |
| 3 | `'eilnst' === 'eilnst'` | `true` |

**Time complexity:** O(L log L) for words of length up to L, because each word's letters are sorted.

**Space complexity:** O(L) auxiliary for the arrays of letters (plus the engine's scratch space).

**Edge cases:** Two empty words match. Words of different lengths give different sorted strings, so they never match.

**Additional test:** `'abc'` and `'abcc'` give `false` (also asserted in the code above).

### Solution 19: Kth Smallest

```js
const assert = require('node:assert/strict');

function kthSmallest(numbers, k) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  return sorted[k - 1];
}

const numbers = [7, 2, 9, 4];
assert.equal(kthSmallest(numbers, 2), 4);
assert.deepEqual(numbers, [7, 2, 9, 4]); // input unchanged
assert.equal(kthSmallest([5, 5, 1], 2), 5);
assert.equal(kthSmallest([3], 1), 3); // edge case: one element
assert.equal(kthSmallest([10, 9, 100], 3), 100); // additional test: numeric order, not text order
console.log('Solution 19: all tests passed');
```

**Approach:** After sorting ascending, the smallest element is at index 0, the second smallest at index 1, and the k-th at index `k - 1`, because `k` counts from 1 and indexes from 0. Sorting a copy leaves the input as it was.

**Dry run:** `kthSmallest([7, 2, 9, 4], 2)`.

| Step | What happens | Value |
|---|---|---|
| 1 | copy and sort ascending | `sorted` is `[2, 4, 7, 9]` |
| 2 | index is `k - 1` | 1 |
| 3 | `sorted[1]` | 4 |

**Time complexity:** O(n log n) for the sort of n numbers.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space).

**Edge cases:** `k = 1` gives the minimum and `k = n` the maximum. Repeated values occupy several positions.

**Additional test:** `[10, 9, 100]` with `k = 3` gives `100`, which a text-order sort would get wrong (also asserted in the code above).

### Solution 20: The Boolean Comparator

```js
const assert = require('node:assert/strict');

function fixedBiggestFirst(numbers) {
  return numbers.slice().sort((a, b) => b - a);
}

const numbers = [10, 40, 20, 30];
assert.deepEqual(fixedBiggestFirst([3, 1, 2]), [3, 2, 1]);
assert.deepEqual(fixedBiggestFirst(numbers), [40, 30, 20, 10]);
assert.deepEqual(numbers, [10, 40, 20, 30]); // input unchanged
assert.deepEqual(fixedBiggestFirst([]), []); // edge case
assert.deepEqual(fixedBiggestFirst([5, 5, 1, 9]), [9, 5, 5, 1]); // additional test: duplicates
console.log('Solution 20: all tests passed');
```

**Approach:** The comparator must return a **number**: negative to put `a` first. `a < b` returns `true` or `false`, which count as 1 and 0, so it can say "b first" or "tie" but never "a first". `b - a` returns a negative number when `a` is the bigger value, which is what biggest-first needs.

**Dry run:** the broken and fixed comparators on two pairs.

| Pair `(a, b)` | Broken `a < b` | Counts as | Fixed `b - a` | Verdict of the fixed one |
|---|---|---|---|---|
| `(3, 1)` | `false` | 0, a tie (wrong) | -2 | 3 goes first |
| `(1, 3)` | `true` | 1, `b` first (right by luck) | 2 | 3 goes first |

**Time complexity:** O(n log n) for n numbers.

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** An empty array works. Equal numbers give 0 and tie, as they should.

**Additional test:** `[5, 5, 1, 9]` gives `[9, 5, 5, 1]` (also asserted in the code above).

### Solution 21: Median

```js
const assert = require('node:assert/strict');

function medianOf(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const middle = Math.floor(sorted.length / 2);
  if (sorted.length % 2 === 1) {
    return sorted[middle];
  }
  return (sorted[middle - 1] + sorted[middle]) / 2;
}

const numbers = [4, 1, 3, 2];
assert.equal(medianOf([5, 3, 1]), 3);
assert.equal(medianOf(numbers), 2.5);
assert.deepEqual(numbers, [4, 1, 3, 2]); // input unchanged
assert.equal(medianOf([7]), 7); // edge case: one element
assert.equal(medianOf([10, 9, 100]), 10); // additional test: numeric order (text order would give 100)
console.log('Solution 21: all tests passed');
```

**Approach:** Sort a copy numerically. For an odd length, the middle element is at index `Math.floor(length / 2)`. For an even length there are two middle elements, at `middle - 1` and `middle`, and the median is their average.

**Dry run:** `medianOf([4, 1, 3, 2])`.

| Step | What happens | Value |
|---|---|---|
| 1 | copy and sort | `sorted` is `[1, 2, 3, 4]` |
| 2 | `middle = Math.floor(4 / 2)` | 2 |
| 3 | `4 % 2 === 1`? | no, the length is even |
| 4 | `(sorted[1] + sorted[2]) / 2` | `(2 + 3) / 2` is 2.5 |

**Time complexity:** O(n log n) for the sort of n numbers; the rest is constant.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space).

**Edge cases:** One element is its own median. Two elements give their average. The array is never empty (constraint), because the median of nothing is undefined.

**Additional test:** `[10, 9, 100]` gives `10` (also asserted in the code above). A text-order sort would have produced `[10, 100, 9]` and the wrong answer 100.

### Solution 22: Rank the Books

```js
const assert = require('node:assert/strict');

function rankBooks(books) {
  const sorted = books.slice().sort((a, b) => {
    if (a.rating !== b.rating) {
      return b.rating - a.rating; // first key: higher rating first
    }
    return a.title.localeCompare(b.title); // tie: title A to Z
  });
  return sorted.map((book) => book.title);
}

const books = [
  { title: 'Dune', rating: 5 },
  { title: 'Emma', rating: 4 },
  { title: 'Beloved', rating: 5 },
];
assert.deepEqual(rankBooks(books), ['Beloved', 'Dune', 'Emma']);
assert.equal(books[0].title, 'Dune'); // input unchanged
assert.deepEqual(rankBooks([{ title: 'B', rating: 3 }, { title: 'A', rating: 3 }]), ['A', 'B']);
assert.deepEqual(rankBooks([]), []); // edge case
assert.deepEqual(rankBooks([{ title: 'Z', rating: 5 }, { title: 'Y', rating: 1 }]), ['Z', 'Y']); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** The comparator checks the ratings first. If they differ it returns `b.rating - a.rating`, which puts the higher rating first. Only when the ratings are equal does it reach the second line, which orders titles A to Z. After the sort, `map` extracts the titles.

**Dry run:** the comparator on pairs from the example.

| Pair `(a, b)` | Ratings differ? | Value returned | Verdict |
|---|---|---|---|
| `(Dune 5, Emma 4)` | yes | `4 - 5` = -1 | Dune first |
| `(Dune 5, Beloved 5)` | no | `'Dune'.localeCompare('Beloved')` is positive | Beloved first |
| `(Emma 4, Beloved 5)` | yes | `5 - 4` = 1 | Beloved first |

The result is Beloved, Dune, Emma.

**Time complexity:** O(n log n) for n books, plus O(n) for the copy and the `map`.

**Space complexity:** O(n) auxiliary for the copy and the title array (plus the engine's scratch space).

**Edge cases:** An empty list gives `[]`. If every rating is equal, the order is purely alphabetical.

**Additional test:** `Z` with rating 5 comes before `Y` with rating 1 (also asserted in the code above): the title is never consulted when the ratings differ.

### Solution 23: Length Then Alphabet

```js
const assert = require('node:assert/strict');

function byLengthThenAlphabet(words) {
  return words.slice().sort((a, b) => a.length - b.length || a.localeCompare(b));
}

assert.deepEqual(byLengthThenAlphabet(['pear', 'fig', 'apple', 'kiwi', 'date']), ['fig', 'date', 'kiwi', 'pear', 'apple']);
assert.deepEqual(byLengthThenAlphabet(['b', 'a', 'cc', 'ab']), ['a', 'b', 'ab', 'cc']);
assert.deepEqual(byLengthThenAlphabet([]), []); // edge case
assert.deepEqual(byLengthThenAlphabet(['aa', 'aa', 'b']), ['b', 'aa', 'aa']); // additional test: repeated words
console.log('Solution 23: all tests passed');
```

**Approach:** `a.length - b.length` is the first rule. When the lengths are equal it is `0`, which counts as "false", so `||` evaluates and returns its right side, `a.localeCompare(b)`. When the lengths differ the left side is a non-zero number, which counts as "true", so `||` returns it unchanged and the second rule never runs.

**Dry run:** the comparator on pairs from `['pear', 'fig', 'apple', 'kiwi', 'date']`.

| Pair `(a, b)` | `a.length - b.length` | Is it 0? | Value returned | Verdict |
|---|---|---|---|---|
| `('pear', 'fig')` | 1 | no | 1 | `fig` first |
| `('pear', 'kiwi')` | 0 | yes | `'pear'.localeCompare('kiwi')`, positive | `kiwi` first |
| `('date', 'kiwi')` | 0 | yes | `'date'.localeCompare('kiwi')`, negative | `date` first |
| `('apple', 'date')` | 1 | no | 1 | `date` first |

**Time complexity:** O(n log n) comparisons for n words (plus O(n) for the copy).

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** Repeated words give 0 on both rules and stay together. An empty array stays empty.

**Additional test:** `['aa', 'aa', 'b']` gives `['b', 'aa', 'aa']` (also asserted in the code above).

### Solution 24: Two Passes, Two Keys

```js
const assert = require('node:assert/strict');

function sortCityThenName(people) {
  const copy = people.slice();
  copy.sort((a, b) => a.name.localeCompare(b.name)); // pass 1: the less important key
  copy.sort((a, b) => a.city.localeCompare(b.city)); // pass 2: the more important key
  return copy;
}

const people = [
  { name: 'Zoe', city: 'Oslo' },
  { name: 'Ann', city: 'Rome' },
  { name: 'Bob', city: 'Oslo' },
  { name: 'Cy', city: 'Rome' },
];
const result = sortCityThenName(people);
assert.deepEqual(result.map((person) => person.name), ['Bob', 'Zoe', 'Ann', 'Cy']);
assert.deepEqual(result.map((person) => person.city), ['Oslo', 'Oslo', 'Rome', 'Rome']);
assert.equal(people[0].name, 'Zoe'); // input unchanged
assert.deepEqual(sortCityThenName([]), []); // edge case
const same = [{ name: 'B', city: 'X' }, { name: 'A', city: 'X' }];
assert.deepEqual(sortCityThenName(same).map((person) => person.name), ['A', 'B']); // additional test: one city
console.log('Solution 24: all tests passed');
```

**Approach:** The second sort decides the final order by city. Where two people share a city, that sort returns 0, and because `sort` is stable they keep the order the first sort gave them, which was by name. So sorting by the less important key first and the most important key last gives city-then-name order without any tie-break code.

**Dry run:** `sortCityThenName` on the example (names with cities).

| Step | What happens | `copy` |
|---|---|---|
| 1 | `people.slice()` | Zoe Oslo, Ann Rome, Bob Oslo, Cy Rome |
| 2 | sort by name | Ann Rome, Bob Oslo, Cy Rome, Zoe Oslo |
| 3 | sort by city; Oslo people tie, Rome people tie | Bob Oslo, Zoe Oslo, Ann Rome, Cy Rome |

**Time complexity:** O(n log n) for two sorts of n people.

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** An empty list works. If everyone lives in one city, the second pass changes nothing and the result is ordered by name.

**Additional test:** one city, names `B` then `A`, gives `A`, `B` (also asserted in the code above).

### Solution 25: Has Duplicates

```js
const assert = require('node:assert/strict');

function containsDuplicate(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  for (let index = 1; index < sorted.length; index++) {
    if (sorted[index - 1] === sorted[index]) {
      return true;
    }
  }
  return false;
}

const numbers = [3, 1, 4, 1];
assert.equal(containsDuplicate(numbers), true);
assert.deepEqual(numbers, [3, 1, 4, 1]); // input unchanged
assert.equal(containsDuplicate([8, 2, 5]), false);
assert.equal(containsDuplicate([]), false); // edge case
assert.equal(containsDuplicate([2, 5, 9, 5]), true); // additional test: the equal values start far apart
console.log('Solution 25: all tests passed');
```

**Approach:** After sorting, equal numbers sit next to each other, so a duplicate exists exactly when some neighbouring pair is equal. The scan starts at index 1 so that the previous element exists, and it stops at the first equal pair.

**Dry run:** `containsDuplicate([3, 1, 4, 1])`.

| Step | `index` | `sorted[index - 1]` | `sorted[index]` | Equal? |
|---|---|---|---|---|
| start | | | | `sorted` is `[1, 1, 3, 4]` |
| 1 | 1 | 1 | 1 | yes, return `true` |

**Time complexity:** O(n log n) for the sort of n numbers, plus O(n) for the scan.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space).

**Edge cases:** Empty and one-element arrays never enter the loop and give `false`. The `===` test is strict, so `1` and `'1'` would not match (the constraints say numbers only).

**Additional test:** `[2, 5, 9, 5]` returns `true` (also asserted in the code above): sorting brings the two 5s together.

### Solution 26: Unscored Players Last

```js
const assert = require('node:assert/strict');

function scoredFirst(players) {
  const sorted = players.slice().sort((a, b) => {
    if (a.score === null && b.score === null) {
      return 0; // both unscored: tie, input order kept
    }
    if (a.score === null) {
      return 1; // only a is unscored: a goes after b
    }
    if (b.score === null) {
      return -1; // only b is unscored: a goes before b
    }
    return b.score - a.score; // both scored: higher first
  });
  return sorted.map((player) => player.name);
}

const players = [
  { name: 'Ann', score: null },
  { name: 'Ben', score: 70 },
  { name: 'Cy', score: 90 },
  { name: 'Di', score: null },
];
assert.deepEqual(scoredFirst(players), ['Cy', 'Ben', 'Ann', 'Di']);
assert.equal(players[0].name, 'Ann'); // input unchanged
assert.deepEqual(scoredFirst([{ name: 'A', score: null }, { name: 'B', score: 0 }, { name: 'C', score: 5 }]), ['C', 'B', 'A']);
assert.deepEqual(scoredFirst([]), []); // edge case
assert.deepEqual(scoredFirst([{ name: 'X', score: -4 }, { name: 'Y', score: null }]), ['X', 'Y']); // additional test: negative score is still a score
console.log('Solution 26: all tests passed');
```

**Approach:** The comparator handles the unscored players with explicit cases before it ever subtracts. Returning 1 means "`a` goes after `b`", and -1 means "`a` goes before `b`". Only when both players have scores does it use `b.score - a.score`. Because `null - 5` would quietly use 0, avoiding subtraction on `null` is what keeps real zeros ahead of unscored players.

**Dry run:** the comparator on pairs.

| Pair `(a, b)` | Which case | Value returned | Verdict |
|---|---|---|---|
| `(Ann null, Ben 70)` | only `a` is null | 1 | Ben first |
| `(Ben 70, Di null)` | only `b` is null | -1 | Ben first |
| `(Ann null, Di null)` | both null | 0 | tie, Ann stays before Di |
| `(Ben 70, Cy 90)` | both scored | `90 - 70` = 20 | Cy first |

The names come out as `['Cy', 'Ben', 'Ann', 'Di']`.

**Time complexity:** O(n log n) for n players (plus O(n) for the copy and the `map`).

**Space complexity:** O(n) auxiliary for the copy and the name array (plus the engine's scratch space).

**Edge cases:** All players unscored gives the input order. A score of 0 or a negative score counts as a real score.

**Additional test:** a score of `-4` still comes before an unscored player (also asserted in the code above).

### Solution 27: Birthdays in Order

```js
const assert = require('node:assert/strict');

function dateKey(text) {
  const parts = text.split('/'); // ['DD', 'MM', 'YYYY']
  const day = Number(parts[0]);
  const month = Number(parts[1]);
  const year = Number(parts[2]);
  return year * 10000 + month * 100 + day;
}

function sortBirthdays(dates) {
  return dates.slice().sort((a, b) => dateKey(a) - dateKey(b));
}

const dates = ['15/03/1990', '02/12/1985', '28/02/1990'];
assert.equal(dateKey('15/03/1990'), 19900315);
assert.deepEqual(sortBirthdays(dates), ['02/12/1985', '28/02/1990', '15/03/1990']);
assert.deepEqual(dates, ['15/03/1990', '02/12/1985', '28/02/1990']); // input unchanged
assert.deepEqual(sortBirthdays(['01/01/2000']), ['01/01/2000']);
assert.deepEqual(sortBirthdays([]), []); // edge case
assert.deepEqual(sortBirthdays(['05/05/2000', '05/05/2000', '04/05/2000']), ['04/05/2000', '05/05/2000', '05/05/2000']); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** The year is the most important part of a date, then the month, then the day. Multiplying the year by 10000 and the month by 100 puts each part in its own band of digits, so the resulting number grows with the calendar. The comparator subtracts two such numbers.

**Dry run:** `dateKey` for the three dates, then the order.

| Date text | `parts` | Key |
|---|---|---|
| `'15/03/1990'` | `['15', '03', '1990']` | `19900000 + 300 + 15` = 19900315 |
| `'02/12/1985'` | `['02', '12', '1985']` | `19850000 + 1200 + 2` = 19851202 |
| `'28/02/1990'` | `['28', '02', '1990']` | `19900000 + 200 + 28` = 19900228 |

Sorted by key: 19851202, 19900228, 19900315, which are `02/12/1985`, `28/02/1990`, `15/03/1990`.

**Time complexity:** O(n log n) comparisons for n dates, each computing two keys of constant size (the strings have a fixed length). Computing the keys once in advance would save repeated work (see Problem 37).

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** Equal dates tie and keep their order. Dates in the same year are decided by month, then by day.

**Additional test:** `['05/05/2000', '05/05/2000', '04/05/2000']` gives `['04/05/2000', '05/05/2000', '05/05/2000']` (also asserted in the code above).

### Solution 28: Order by Last Letter

```js
const assert = require('node:assert/strict');

function byLastLetter(words) {
  return words.slice().sort((a, b) => a[a.length - 1].localeCompare(b[b.length - 1]));
}

const words = ['bat', 'cab', 'tea', 'kid'];
assert.deepEqual(byLastLetter(words), ['tea', 'cab', 'kid', 'bat']);
assert.deepEqual(words, ['bat', 'cab', 'tea', 'kid']); // input unchanged
assert.deepEqual(byLastLetter(['dog', 'cat', 'pig']), ['dog', 'pig', 'cat']); // dog, pig tie on g
assert.deepEqual(byLastLetter([]), []); // edge case
assert.deepEqual(byLastLetter(['a', 'bb', 'ca']), ['a', 'ca', 'bb']); // additional test: one-letter word
console.log('Solution 28: all tests passed');
```

**Approach:** The sort key of a word is its last character, found at index `length - 1`. `localeCompare` on two one-letter strings orders them alphabetically, and when the letters are equal it returns 0, so the stable sort keeps the input order for those words.

**Dry run:** the comparator on pairs from `['bat', 'cab', 'tea', 'kid']`.

| Pair `(a, b)` | Last letters | Result | Verdict |
|---|---|---|---|
| `('bat', 'cab')` | `t`, `b` | positive | `cab` first |
| `('cab', 'tea')` | `b`, `a` | positive | `tea` first |
| `('tea', 'kid')` | `a`, `d` | negative | `tea` first |
| `('kid', 'bat')` | `d`, `t` | negative | `kid` first |

The result is `['tea', 'cab', 'kid', 'bat']`.

**Time complexity:** O(n log n) for n words (plus O(n) for the copy).

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** A one-letter word is its own last letter. An empty string would give `undefined` for the key and an error, which is why the constraints demand non-empty words.

**Additional test:** `['a', 'bb', 'ca']` gives `['a', 'ca', 'bb']` (also asserted in the code above): `a` and `ca` end in `a` and keep their order, then `bb` ends in `b`.

### Solution 29: Even Before Odd

```js
const assert = require('node:assert/strict');

function evensThenOdds(numbers) {
  return numbers.slice().sort((a, b) => {
    const aIsEven = a % 2 === 0;
    const bIsEven = b % 2 === 0;
    if (aIsEven && !bIsEven) {
      return -1; // a is even, b is odd: a first
    }
    if (!aIsEven && bIsEven) {
      return 1; // a is odd, b is even: b first
    }
    return a - b; // same group: smaller first
  });
}

const numbers = [5, 2, 8, 1, 4, 3];
assert.deepEqual(evensThenOdds(numbers), [2, 4, 8, 1, 3, 5]);
assert.deepEqual(numbers, [5, 2, 8, 1, 4, 3]); // input unchanged
assert.deepEqual(evensThenOdds([-3, -2, 0, 7]), [-2, 0, -3, 7]);
assert.deepEqual(evensThenOdds([]), []); // edge case
assert.deepEqual(evensThenOdds([9, 7, 11]), [7, 9, 11]); // additional test: only odds
console.log('Solution 29: all tests passed');
```

**Approach:** The comparator has two rules in order. Rule one looks at the **group** of each number (even or odd) and puts evens first. Rule two runs only when both numbers are in the same group and orders them by value. Evenness is tested with `% 2 === 0`, which is also correct for negative numbers (where `-3 % 2` is `-1`, so `=== 1` would miss them).

**Dry run:** the comparator on pairs from `[5, 2, 8, 1, 4, 3]`.

| Pair `(a, b)` | `aIsEven`, `bIsEven` | Value returned | Verdict |
|---|---|---|---|
| `(5, 2)` | false, true | 1 | 2 first |
| `(2, 1)` | true, false | -1 | 2 first |
| `(8, 4)` | true, true | `8 - 4` = 4 | 4 first |
| `(5, 3)` | false, false | `5 - 3` = 2 | 3 first |

The result is `[2, 4, 8, 1, 3, 5]`.

**Time complexity:** O(n log n) for n numbers (plus O(n) for the copy).

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** Zero is even. `-2 % 2` is `-0`, and `-0 === 0` is `true`, so negative evens are detected. An array with only one group is just sorted.

**Additional test:** `[9, 7, 11]` gives `[7, 9, 11]` (also asserted in the code above).

### Solution 30: Natural File Order

```js
const assert = require('node:assert/strict');

function naturalFileOrder(names) {
  return names.slice().sort((a, b) => a.localeCompare(b, undefined, { numeric: true }));
}

const names = ['file10', 'file2', 'file1'];
assert.deepEqual(naturalFileOrder(names), ['file1', 'file2', 'file10']);
assert.deepEqual(names, ['file10', 'file2', 'file1']); // input unchanged
assert.deepEqual(naturalFileOrder(['b2', 'a10', 'a2']), ['a2', 'a10', 'b2']);
assert.deepEqual(naturalFileOrder([]), []); // edge case
assert.deepEqual(names.slice().sort(), ['file1', 'file10', 'file2']); // additional test: the default order is not natural
console.log('Solution 30: all tests passed');
```

**Approach:** With `{ numeric: true }`, `localeCompare` reads each run of digits as one number, so `2` is smaller than `10`. Text outside the digit runs is compared as usual, and the result is still a negative, zero or positive number, as a comparator needs.

**Dry run:** the comparator on pairs from `['file10', 'file2', 'file1']`.

| Pair `(a, b)` | Compared as | Result | Verdict |
|---|---|---|---|
| `('file10', 'file2')` | `file` equal, then 10 against 2 | positive | `file2` first |
| `('file2', 'file1')` | `file` equal, then 2 against 1 | positive | `file1` first |
| `('file10', 'file1')` | `file` equal, then 10 against 1 | positive | `file1` first |

The result is `['file1', 'file2', 'file10']`.

**Time complexity:** O(n log n) comparisons for n names, each costing time proportional to the name length.

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** Names without digits sort alphabetically. The exact treatment of unusual characters can vary slightly between systems, which is why the constraints keep to lowercase letters and digits.

**Additional test:** the default `sort()` gives `['file1', 'file10', 'file2']` for the same input (also asserted in the code above).

### Solution 31: Smallest Gap

```js
const assert = require('node:assert/strict');

function smallestGap(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  let smallest = sorted[1] - sorted[0];
  for (let index = 2; index < sorted.length; index++) {
    const gap = sorted[index] - sorted[index - 1];
    if (gap < smallest) {
      smallest = gap;
    }
  }
  return smallest;
}

const numbers = [9, 1, 5, 12];
assert.equal(smallestGap(numbers), 3);
assert.deepEqual(numbers, [9, 1, 5, 12]); // input unchanged
assert.equal(smallestGap([4, 4]), 0); // edge case: two equal values
assert.equal(smallestGap([10, 3, 7]), 3);
assert.equal(smallestGap([-5, 0, -4]), 1); // additional test: negatives
console.log('Solution 31: all tests passed');
```

**Approach:** Sort a copy. The smallest gap must be between two neighbours: if a value `y` lay between `x` and `z`, then `y` is closer to each of them than `x` and `z` are to each other. So the answer is the smallest of the `n - 1` neighbour differences. The first gap is the starting best, and the loop from index 2 keeps the smaller one.

**Dry run:** `smallestGap([9, 1, 5, 12])`, with `sorted` equal to `[1, 5, 9, 12]`.

| Step | `index` | `gap` | `gap < smallest`? | `smallest` afterwards |
|---|---|---|---|---|
| start | | | | 4 (`5 - 1`) |
| 1 | 2 | `9 - 5` = 4 | no | 4 |
| 2 | 3 | `12 - 9` = 3 | yes | 3 |

**Time complexity:** O(n log n) for the sort of n numbers, plus O(n) for the scan.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space).

**Edge cases:** Exactly two numbers: the loop never runs and the one gap is returned. Equal numbers give 0. Fewer than two numbers is excluded by the constraints.

**Additional test:** `[-5, 0, -4]` sorts to `[-5, -4, 0]` and gives `1` (also asserted in the code above).

#### Alternative approach: compare every pair

```js
const assert = require('node:assert/strict');

function smallestGapAllPairs(numbers) {
  let smallest = Infinity;
  for (let first = 0; first < numbers.length; first++) {
    for (let second = first + 1; second < numbers.length; second++) {
      const gap = Math.abs(numbers[first] - numbers[second]);
      if (gap < smallest) {
        smallest = gap;
      }
    }
  }
  return smallest;
}

assert.equal(smallestGapAllPairs([9, 1, 5, 12]), 3);
assert.equal(smallestGapAllPairs([4, 4]), 0);
assert.equal(smallestGapAllPairs([-5, 0, -4]), 1);
console.log('Solution 31 (all pairs): all tests passed');
```

**Trade-offs:** Checking every pair needs no sort, no copy and O(1) extra space, but it makes about n × (n - 1) / 2 comparisons, which is O(n²) time. Sorting costs O(n log n) time and O(n) extra space and is far faster for large arrays. For a handful of numbers the difference does not matter.

### Solution 32: Closest to Target

```js
const assert = require('node:assert/strict');

function closestToTarget(numbers, target) {
  const sorted = numbers.slice().sort((a, b) => {
    return Math.abs(a - target) - Math.abs(b - target) || a - b;
  });
  return sorted[0];
}

const numbers = [1, 5, 9];
assert.equal(closestToTarget(numbers, 6), 5);
assert.deepEqual(numbers, [1, 5, 9]); // input unchanged
assert.equal(closestToTarget([2, 8], 5), 2); // tie: the smaller value
assert.equal(closestToTarget([4], 100), 4); // edge case: one element
assert.equal(closestToTarget([-3, 3, 10], 0), -3); // additional test: a tie around zero
console.log('Solution 32: all tests passed');
```

**Approach:** The first rule orders numbers by their distance to the target. When two distances are equal their difference is 0, which counts as "false", so `||` moves on to the second rule, `a - b`, which puts the smaller value first. The best number is then at index 0 of the sorted copy.

**Dry run:** `closestToTarget([2, 8], 5)`.

| Step | Pair `(a, b)` | Distances | Distance difference | Value returned | Verdict |
|---|---|---|---|---|---|
| 1 | `(2, 8)` | 3 and 3 | 0 | `2 - 8` = -6 | 2 first |
| 2 | `sorted[0]` | | | | 2 |

**Time complexity:** O(n log n) for the sort of n numbers. A single scan that remembers the best so far would be O(n).

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space).

**Edge cases:** One element is returned whatever the target. Ties are settled toward the smaller value. A target outside the array's range gives the nearest end.

**Additional test:** `[-3, 3, 10]` with target 0 gives `-3`, because `-3` and `3` tie on distance and `-3` is smaller (also asserted in the code above).

### Solution 33: Rank the Scores

```js
const assert = require('node:assert/strict');

function ranksOf(scores) {
  const sortedDescending = scores.slice().sort((a, b) => b - a);
  return scores.map((score) => sortedDescending.indexOf(score) + 1);
}

const scores = [50, 80, 70, 80];
assert.deepEqual(ranksOf(scores), [4, 1, 3, 1]);
assert.deepEqual(scores, [50, 80, 70, 80]); // input unchanged
assert.deepEqual(ranksOf([10]), [1]);
assert.deepEqual(ranksOf([]), []); // edge case
assert.deepEqual(ranksOf([5, 3, 9, 3]), [2, 3, 1, 3]); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** In a copy sorted biggest first, the index of a score's **first** occurrence equals the number of strictly bigger scores. Adding 1 gives the rank. Equal scores find the same first occurrence, so they share a rank, and the next rank is skipped automatically. `map` produces one rank per score in the original order.

**Dry run:** `ranksOf([50, 80, 70, 80])`, with `sortedDescending` equal to `[80, 80, 70, 50]`.

| `score` | `indexOf` in sorted copy | Rank (`+ 1`) |
|---|---|---|
| 50 | 3 | 4 |
| 80 | 0 | 1 |
| 70 | 2 | 3 |
| 80 | 0 | 1 |

**Time complexity:** O(n log n) for the sort, plus n calls to `indexOf` that each scan up to n elements, so O(n²) in the worst case overall.

**Space complexity:** O(n) auxiliary for the sorted copy and the result (plus the engine's scratch space).

**Edge cases:** An empty array gives `[]`. All scores equal gives all ranks 1.

**Additional test:** `[5, 3, 9, 3]` gives `[2, 3, 1, 3]` (also asserted in the code above).

#### Improved approach: sort the positions

```js
const assert = require('node:assert/strict');

function ranksOfFast(scores) {
  const order = scores.map((score, index) => {
    return { score: score, index: index };
  });
  order.sort((a, b) => b.score - a.score);
  const ranks = scores.slice(); // same length; every slot is overwritten below
  let rank = 1;
  for (let position = 0; position < order.length; position++) {
    if (position > 0 && order[position].score !== order[position - 1].score) {
      rank = position + 1;
    }
    ranks[order[position].index] = rank;
  }
  return ranks;
}

assert.deepEqual(ranksOfFast([50, 80, 70, 80]), [4, 1, 3, 1]);
assert.deepEqual(ranksOfFast([5, 3, 9, 3]), [2, 3, 1, 3]);
assert.deepEqual(ranksOfFast([]), []);
console.log('Solution 33 (fast): all tests passed');
```

**Trade-offs:** Sorting `{ score, index }` pairs remembers where each score came from, so one pass can write every rank into its original slot. The total is O(n log n) time and O(n) space, but the code is longer. For small arrays the `indexOf` version is easier to read.

### Solution 34: Third Largest Distinct

```js
const assert = require('node:assert/strict');

function thirdLargest(numbers) {
  const sorted = numbers.slice().sort((a, b) => b - a);
  const distinct = [];
  for (const number of sorted) {
    if (distinct.length === 0 || number !== distinct[distinct.length - 1]) {
      distinct.push(number);
    }
  }
  if (distinct.length >= 3) {
    return distinct[2];
  }
  return distinct[0];
}

const numbers = [5, 2, 9, 9, 7];
assert.equal(thirdLargest(numbers), 5);
assert.deepEqual(numbers, [5, 2, 9, 9, 7]); // input unchanged
assert.equal(thirdLargest([4, 4, 1]), 4); // only two distinct values
assert.equal(thirdLargest([10]), 10); // edge case: one element
assert.equal(thirdLargest([3, 2, 1]), 1); // additional test: exactly three
console.log('Solution 34: all tests passed');
```

**Approach:** Sort biggest first so equal values are neighbours, and build `distinct` by keeping a number only when it differs from the last one kept. The list `distinct` then holds the values from biggest to smallest with no repeats, so its element at index 2 is the third largest. If fewer than three exist, the answer falls back to the largest, `distinct[0]`.

**Dry run:** `thirdLargest([5, 2, 9, 9, 7])`, with `sorted` equal to `[9, 9, 7, 5, 2]`.

| Step | `number` | Differs from last kept? | `distinct` afterwards |
|---|---|---|---|
| 1 | 9 | yes (nothing kept yet) | `[9]` |
| 2 | 9 | no | `[9]` |
| 3 | 7 | yes | `[9, 7]` |
| 4 | 5 | yes | `[9, 7, 5]` |
| 5 | 2 | yes | `[9, 7, 5, 2]` |

`distinct[2]` is 5.

**Time complexity:** O(n log n) for the sort, plus O(n) for the pass.

**Space complexity:** O(n) auxiliary for the sorted copy and `distinct` (plus the engine's scratch space).

**Edge cases:** One value, or two distinct values, returns the largest. The input is never empty by the constraints.

**Additional test:** `[3, 2, 1]` gives `1` (also asserted in the code above).

### Solution 35: Unique and Sorted

```js
const assert = require('node:assert/strict');

function uniqueSorted(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const result = [];
  for (const number of sorted) {
    if (result.length === 0 || number !== result[result.length - 1]) {
      result.push(number);
    }
  }
  return result;
}

const numbers = [3, 1, 3, 2, 1];
assert.deepEqual(uniqueSorted(numbers), [1, 2, 3]);
assert.deepEqual(numbers, [3, 1, 3, 2, 1]); // input unchanged
assert.deepEqual(uniqueSorted([]), []); // edge case
assert.deepEqual(uniqueSorted([5, 5, 5]), [5]);
assert.deepEqual(uniqueSorted([10, 9, 10, 100]), [9, 10, 100]); // additional test: numeric order
console.log('Solution 35: all tests passed');
```

**Approach:** Sorting puts equal values together, so one pass is enough: push a number when the result is empty or when it differs from the last number pushed. The result is automatically ascending, because it follows the sorted order.

**Dry run:** `uniqueSorted([3, 1, 3, 2, 1])`, with `sorted` equal to `[1, 1, 2, 3, 3]`.

| Step | `number` | Last in `result` | Push? | `result` |
|---|---|---|---|---|
| 1 | 1 | (empty) | yes | `[1]` |
| 2 | 1 | 1 | no | `[1]` |
| 3 | 2 | 1 | yes | `[1, 2]` |
| 4 | 3 | 2 | yes | `[1, 2, 3]` |
| 5 | 3 | 3 | no | `[1, 2, 3]` |

**Time complexity:** O(n log n) for the sort, plus O(n) for the pass.

**Space complexity:** O(n) auxiliary for the sorted copy and the result (plus the engine's scratch space).

**Edge cases:** An empty array gives an empty array. All equal values give one element.

**Additional test:** `[10, 9, 10, 100]` gives `[9, 10, 100]` (also asserted in the code above).

### Solution 36: Leaderboard

```js
const assert = require('node:assert/strict');

function leaderboardOrder(players) {
  const sorted = players.slice().sort((a, b) => {
    if (a.points !== b.points) {
      return b.points - a.points; // rule 1: more points first
    }
    if (a.wins !== b.wins) {
      return b.wins - a.wins; // rule 2: more wins first
    }
    return a.name.localeCompare(b.name); // rule 3: name A to Z
  });
  return sorted.map((player) => player.name);
}

const players = [
  { name: 'Ana', points: 10, wins: 2 },
  { name: 'Ben', points: 10, wins: 3 },
  { name: 'Cy', points: 12, wins: 0 },
  { name: 'Dee', points: 10, wins: 3 },
];
assert.deepEqual(leaderboardOrder(players), ['Cy', 'Ben', 'Dee', 'Ana']);
assert.equal(players[0].name, 'Ana'); // input unchanged
assert.deepEqual(leaderboardOrder([{ name: 'Zed', points: 5, wins: 1 }, { name: 'Amy', points: 5, wins: 1 }]), ['Amy', 'Zed']);
assert.deepEqual(leaderboardOrder([]), []); // edge case
assert.deepEqual(leaderboardOrder([{ name: 'A', points: 1, wins: 9 }, { name: 'B', points: 2, wins: 0 }]), ['B', 'A']); // additional test: points beat wins
console.log('Solution 36: all tests passed');
```

**Approach:** The comparator is a ladder of rules. Each rule returns an answer only when its two values differ, and otherwise falls to the next rule. The last rule has no condition, because by then everything else is tied.

**Dry run:** the comparator on pairs from the example.

| Pair `(a, b)` | Points differ? | Wins differ? | Value returned | Verdict |
|---|---|---|---|---|
| `(Ana, Cy)` | yes (10, 12) | | `12 - 10` = 2 | Cy first |
| `(Ana, Ben)` | no | yes (2, 3) | `3 - 2` = 1 | Ben first |
| `(Ben, Dee)` | no | no | `'Ben'.localeCompare('Dee')`, negative | Ben first |

The names come out as Cy, Ben, Dee, Ana.

**Time complexity:** O(n log n) for n players (plus O(n) for the copy and the `map`).

**Space complexity:** O(n) auxiliary for the copy and the name array (plus the engine's scratch space).

**Edge cases:** An empty table gives `[]`. Players equal in all three keys cannot occur because names are compared last (and names of different players differ).

**Additional test:** a player with 2 points and 0 wins beats a player with 1 point and 9 wins (also asserted in the code above): rule 1 decides before wins are consulted.

### Solution 37: Sort by Average

```js
const assert = require('node:assert/strict');

let averageCalls = 0; // counts how often an average is calculated

function averageOf(grades) {
  averageCalls = averageCalls + 1;
  if (grades.length === 0) {
    return 0;
  }
  let total = 0;
  for (const grade of grades) {
    total = total + grade;
  }
  return total / grades.length;
}

function byAverageGrade(students) {
  const records = students.map((student) => {
    return { name: student.name, average: averageOf(student.grades) };
  });
  records.sort((a, b) => b.average - a.average || a.name.localeCompare(b.name));
  return records.map((record) => record.name);
}

const students = [
  { name: 'Ana', grades: [90, 80] },
  { name: 'Ben', grades: [100] },
  { name: 'Cy', grades: [70, 95, 90] },
];
assert.deepEqual(byAverageGrade(students), ['Ben', 'Ana', 'Cy']);
assert.equal(averageCalls, 3); // exactly one calculation per student
assert.equal(students[0].name, 'Ana'); // input unchanged
assert.deepEqual(byAverageGrade([{ name: 'Zed', grades: [] }, { name: 'Amy', grades: [10] }]), ['Amy', 'Zed']);
assert.deepEqual(byAverageGrade([]), []); // edge case
console.log('Solution 37: all tests passed');
```

**Approach:** Computing an average inside the comparator would repeat the loop over a student's grades every time that student is compared. Instead, `map` builds one small record per student, with the average already worked out, and the sort compares plain numbers. A final `map` keeps only the names. The counter proves that each student's average is calculated exactly once.

**Dry run:** `byAverageGrade` on the example.

| Step | What happens | Value |
|---|---|---|
| 1 | `map` calls `averageOf` once per student | Ana 85, Ben 100, Cy 85 |
| 2 | sort by `b.average - a.average` | Ben first; Ana and Cy tie |
| 3 | tie rule `a.name.localeCompare(b.name)` | Ana before Cy |
| 4 | final `map` to names | `['Ben', 'Ana', 'Cy']` |

**Time complexity:** O(G + n log n), where n is the number of students and G is the total number of grades: G for the averages, n log n for the sort of precomputed numbers.

**Space complexity:** O(n) auxiliary for the records and the names (plus the engine's scratch space).

**Edge cases:** No grades gives an average of 0 and avoids dividing by 0 (which would be `NaN`). An empty student list gives `[]`.

**Additional test:** `Zed` with no grades ranks below `Amy` with one grade of 10 (also asserted in the code above).

#### Alternative approach: compute inside the comparator

```js
const assert = require('node:assert/strict');

function averageOf(grades) {
  if (grades.length === 0) {
    return 0;
  }
  let total = 0;
  for (const grade of grades) {
    total = total + grade;
  }
  return total / grades.length;
}

function byAverageGradeSlow(students) {
  const sorted = students.slice().sort((a, b) => {
    return averageOf(b.grades) - averageOf(a.grades) || a.name.localeCompare(b.name);
  });
  return sorted.map((student) => student.name);
}

const students = [
  { name: 'Ana', grades: [90, 80] },
  { name: 'Ben', grades: [100] },
  { name: 'Cy', grades: [70, 95, 90] },
];
assert.deepEqual(byAverageGradeSlow(students), ['Ben', 'Ana', 'Cy']);
assert.deepEqual(byAverageGradeSlow([]), []);
console.log('Solution 37 (slow): all tests passed');
```

**Trade-offs:** The result is the same, and for three students the cost is invisible. But each comparison recomputes two averages, so the work grows with the number of comparisons (about n log n) times the grades per student. Precomputing keys once is a standard habit whenever a key is expensive to calculate.

### Solution 38: Surname First

```js
const assert = require('node:assert/strict');

function surnameFirst(fullNames) {
  const people = fullNames.map((fullName) => {
    const parts = fullName.split(' ');
    return { first: parts[0], last: parts[1] };
  });
  people.sort((a, b) => a.last.localeCompare(b.last) || a.first.localeCompare(b.first));
  return people.map((person) => person.last + ', ' + person.first);
}

const names = ['Maya Patel', 'Omar Khan', 'Ana Patel'];
assert.deepEqual(surnameFirst(names), ['Khan, Omar', 'Patel, Ana', 'Patel, Maya']);
assert.deepEqual(names, ['Maya Patel', 'Omar Khan', 'Ana Patel']); // input unchanged
assert.deepEqual(surnameFirst([]), []); // edge case
assert.deepEqual(surnameFirst(['Zoe Adams']), ['Adams, Zoe']);
assert.deepEqual(surnameFirst(['Al Young', 'Bo Young', 'Cy Abel']), ['Abel, Cy', 'Young, Al', 'Young, Bo']); // additional test
console.log('Solution 38: all tests passed');
```

**Approach:** Split each full name once into a first and a last name, so the comparator can read two fields and never has to split again. Sort by last name, and for equal last names by first name (the `||` shortcut runs the second rule only on a tie). Finally build the display text. The input array is untouched, because `map` produced new objects.

**Dry run:** `surnameFirst(['Maya Patel', 'Omar Khan', 'Ana Patel'])`.

| Step | What happens | Value |
|---|---|---|
| 1 | `map` splits each name | Maya/Patel, Omar/Khan, Ana/Patel |
| 2 | sort by last name | Khan before both Patels |
| 3 | tie between the Patels: first names `Maya` and `Ana` | Ana before Maya |
| 4 | final `map` formats `last + ', ' + first` | `['Khan, Omar', 'Patel, Ana', 'Patel, Maya']` |

**Time complexity:** O(n log n) comparisons for n names, with the splitting done once per name in O(n).

**Space complexity:** O(n) auxiliary for the records and the output (plus the engine's scratch space).

**Edge cases:** An empty list gives `[]`. Names with more or fewer than two words are excluded by the constraints.

**Additional test:** `['Al Young', 'Bo Young', 'Cy Abel']` gives `['Abel, Cy', 'Young, Al', 'Young, Bo']` (also asserted in the code above).

### Solution 39: Which Direction

```js
const assert = require('node:assert/strict');

function sortDirection(numbers) {
  let goesUp = false;
  let goesDown = false;
  for (let index = 1; index < numbers.length; index++) {
    if (numbers[index] > numbers[index - 1]) {
      goesUp = true;
    } else if (numbers[index] < numbers[index - 1]) {
      goesDown = true;
    }
  }
  if (goesUp && goesDown) {
    return 'unsorted';
  }
  if (goesUp) {
    return 'ascending';
  }
  if (goesDown) {
    return 'descending';
  }
  return 'constant';
}

assert.equal(sortDirection([1, 2, 2, 5]), 'ascending');
assert.equal(sortDirection([9, 4, 4]), 'descending');
assert.equal(sortDirection([3, 3, 3]), 'constant');
assert.equal(sortDirection([1, 3, 2]), 'unsorted');
assert.equal(sortDirection([]), 'constant'); // edge case
assert.equal(sortDirection([7]), 'constant'); // edge case
assert.equal(sortDirection([5, 5, 4, 4, 1]), 'descending'); // additional test: equal pairs inside a descending run
console.log('Solution 39: all tests passed');
```

**Approach:** Two flags record whether any pair went up and whether any pair went down. Equal pairs change neither flag. After the loop, the combination of flags names the answer: both means mixed, one means a direction, none means all equal.

**Dry run:** `sortDirection([1, 3, 2])`.

| Step | `index` | Pair | Up or down? | `goesUp` | `goesDown` |
|---|---|---|---|---|---|
| start | | | | false | false |
| 1 | 1 | 1, 3 | up | true | false |
| 2 | 2 | 3, 2 | down | true | true |
| end | | | | both true, so `'unsorted'` | |

**Time complexity:** O(n), where n is the number of elements; one pass.

**Space complexity:** O(1) auxiliary. Two booleans.

**Edge cases:** Empty and one-element arrays have no pairs, so both flags stay false and the answer is `'constant'`. Equal neighbours never set a flag.

**Additional test:** `[5, 5, 4, 4, 1]` is `'descending'` (also asserted in the code above).

### Solution 40: Sort the Points

```js
const assert = require('node:assert/strict');

function sortPoints(points) {
  return points.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
}

const points = [[3, 1], [1, 9], [3, 0], [1, 2]];
assert.deepEqual(sortPoints(points), [[1, 2], [1, 9], [3, 0], [3, 1]]);
assert.deepEqual(points, [[3, 1], [1, 9], [3, 0], [1, 2]]); // input unchanged
assert.deepEqual(sortPoints([[2, 2]]), [[2, 2]]);
assert.deepEqual(sortPoints([]), []); // edge case
assert.deepEqual(sortPoints([[0, -1], [-2, 5], [0, -3]]), [[-2, 5], [0, -3], [0, -1]]); // additional test: negatives
console.log('Solution 40: all tests passed');
```

**Approach:** Each item is a two-element array, so `a[0]` and `b[0]` are the x values and `a[1]` and `b[1]` the y values. The first rule `a[0] - b[0]` is 0 exactly for equal x, and then `||` runs the second rule on y. Only the outer array is copied; the little arrays are reused and left untouched.

**Dry run:** the comparator on pairs from the example.

| Pair `(a, b)` | `a[0] - b[0]` | Value returned | Verdict |
|---|---|---|---|
| `([3, 1], [1, 9])` | 2 | 2 | `[1, 9]` first |
| `([3, 1], [3, 0])` | 0 | `1 - 0` = 1 | `[3, 0]` first |
| `([1, 9], [1, 2])` | 0 | `9 - 2` = 7 | `[1, 2]` first |

**Time complexity:** O(n log n) for n points.

**Space complexity:** O(n) auxiliary for the copy of the outer array (plus the engine's scratch space).

**Edge cases:** Equal points tie and keep their order. This sort-by-first-then-second pattern is how intervals are ordered before merging them.

**Additional test:** `[[0, -1], [-2, 5], [0, -3]]` gives `[[-2, 5], [0, -3], [0, -1]]` (also asserted in the code above).

### Solution 41: How Many Out of Place

```js
const assert = require('node:assert/strict');

function countOutOfPlace(heights) {
  const sorted = heights.slice().sort((a, b) => a - b);
  let count = 0;
  for (let index = 0; index < heights.length; index++) {
    if (heights[index] !== sorted[index]) {
      count = count + 1;
    }
  }
  return count;
}

const heights = [1, 1, 4, 2, 1, 3];
assert.equal(countOutOfPlace(heights), 3);
assert.deepEqual(heights, [1, 1, 4, 2, 1, 3]); // input unchanged
assert.equal(countOutOfPlace([1, 2, 3]), 0);
assert.equal(countOutOfPlace([]), 0); // edge case
assert.equal(countOutOfPlace([5, 1, 2, 3, 4]), 5); // additional test: everyone shifts
console.log('Solution 41: all tests passed');
```

**Approach:** The sorted copy shows where every height ought to stand. Walking both arrays side by side, each index where the two disagree is one student out of place. Sorting a copy is essential, because the original must still be available for the comparison.

**Dry run:** `countOutOfPlace([1, 1, 4, 2, 1, 3])`, with `sorted` equal to `[1, 1, 1, 2, 3, 4]`.

| `index` | `heights[index]` | `sorted[index]` | Differ? | `count` |
|---|---|---|---|---|
| 0 | 1 | 1 | no | 0 |
| 1 | 1 | 1 | no | 0 |
| 2 | 4 | 1 | yes | 1 |
| 3 | 2 | 2 | no | 1 |
| 4 | 1 | 3 | yes | 2 |
| 5 | 3 | 4 | yes | 3 |

**Time complexity:** O(n log n) for the sort of n heights, plus O(n) for the comparison.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space).

**Edge cases:** An empty array gives 0. A sorted array gives 0. Equal heights in either order count as in place, because the comparison looks at values and not at which student stands there.

**Additional test:** `[5, 1, 2, 3, 4]` gives 5 (also asserted in the code above): every position differs from `[1, 2, 3, 4, 5]`.

### Solution 42: Largest Number From Pieces

```js
const assert = require('node:assert/strict');

function largestNumber(numbers) {
  const pieces = numbers.map((number) => String(number));
  pieces.sort((a, b) => {
    const aFirst = a + b;
    const bFirst = b + a;
    if (aFirst > bFirst) {
      return -1; // writing a first gives the bigger number
    }
    if (aFirst < bFirst) {
      return 1;
    }
    return 0;
  });
  const joined = pieces.join('');
  if (joined[0] === '0') {
    return '0'; // the biggest piece is 0, so every piece is 0
  }
  return joined;
}

const numbers = [3, 30, 34, 5, 9];
assert.equal(largestNumber(numbers), '9534330');
assert.deepEqual(numbers, [3, 30, 34, 5, 9]); // input unchanged
assert.equal(largestNumber([0, 0]), '0');
assert.equal(largestNumber([10, 2]), '210');
assert.equal(largestNumber([7]), '7'); // edge case: one piece
assert.equal(largestNumber([20, 1]), '201'); // additional test
console.log('Solution 42: all tests passed');
```

**Approach:** Subtracting the pieces cannot decide this, because the right order depends on how two pieces look when glued together. For two pieces `a` and `b`, compare the text `a + b` with `b + a`. Both have the same length, so comparing them as text with `>` gives the same answer as comparing them as numbers. The piece that gives the bigger result goes first. Since `map` builds a new array of strings, the input is untouched.

**Dry run:** the comparator on pairs from `[3, 30, 34, 5, 9]`.

| Pair `(a, b)` | `a + b` | `b + a` | Value returned | Verdict |
|---|---|---|---|---|
| `('3', '30')` | `'330'` | `'303'` | -1 | `3` first |
| `('34', '3')` | `'343'` | `'334'` | -1 | `34` first |
| `('30', '34')` | `'3034'` | `'3430'` | 1 | `34` first |
| `('5', '9')` | `'59'` | `'95'` | 1 | `9` first |

The final order is 9, 5, 34, 3, 30, which joins to `'9534330'`.

**Time complexity:** O(n log n) comparisons for n numbers, each building strings of length up to 14 characters, so O(n log n) for fixed-size numbers.

**Space complexity:** O(n) auxiliary for the strings (plus the engine's scratch space).

**Edge cases:** All zeros would join to `'00'`, so a leading `'0'` returns `'0'`. One piece is returned as it is. Pieces with equal `a + b` and `b + a` (such as `'1'` and `'11'`) tie.

**Additional test:** `[20, 1]` gives `'201'`, because `'201'` beats `'120'` (also asserted in the code above).

### Solution 43: Sort by Digit Sum

```js
const assert = require('node:assert/strict');

function digitSum(number) {
  let remaining = number;
  let total = 0;
  while (remaining > 0) {
    total = total + (remaining % 10); // the last digit
    remaining = Math.floor(remaining / 10); // drop the last digit
  }
  return total;
}

function byDigitSum(numbers) {
  return numbers.slice().sort((a, b) => digitSum(a) - digitSum(b) || a - b);
}

const numbers = [19, 100, 23, 5, 14];
assert.equal(digitSum(23), 5);
assert.deepEqual(byDigitSum(numbers), [100, 5, 14, 23, 19]);
assert.deepEqual(numbers, [19, 100, 23, 5, 14]); // input unchanged
assert.deepEqual(byDigitSum([11, 2, 20]), [2, 11, 20]);
assert.deepEqual(byDigitSum([]), []); // edge case
assert.deepEqual(byDigitSum([0, 10, 1]), [0, 1, 10]); // additional test: zero has digit sum 0
console.log('Solution 43: all tests passed');
```

**Approach:** The helper `digitSum` peels digits off the right: `% 10` is the last digit, and `Math.floor(remaining / 10)` removes it. The comparator uses the digit sums as the first rule and the values as the tie-break (the `||` shortcut runs the second rule only when the first returns 0).

**Dry run:** `digitSum(19)`.

| Step | `remaining` | `remaining % 10` | `total` afterwards | `remaining` afterwards |
|---|---|---|---|---|
| 1 | 19 | 9 | 9 | 1 |
| 2 | 1 | 1 | 10 | 0 |
| end | 0 | loop stops | 10 | |

**Time complexity:** O(n log n × d) for n numbers with at most d digits, because each comparison computes two digit sums of O(d) steps. Precomputing each digit sum once (as in Problem 37) gives O(n × d + n log n).

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** `digitSum(0)` is 0 because the loop never runs. Repeated numbers tie on both rules and keep their order.

**Additional test:** `[0, 10, 1]` gives `[0, 1, 10]` (also asserted in the code above): sums 0, 1 and 1, with 1 before 10 by value.

### Solution 44: Alien Dictionary Order

```js
const assert = require('node:assert/strict');

// Returns a negative number if first comes before second in the alien alphabet.
function compareByOrder(first, second, order) {
  const shortest = Math.min(first.length, second.length);
  for (let index = 0; index < shortest; index++) {
    if (first[index] !== second[index]) {
      return order.indexOf(first[index]) - order.indexOf(second[index]);
    }
  }
  return first.length - second.length; // one word is the start of the other
}

function isAlienSorted(words, order) {
  for (let index = 1; index < words.length; index++) {
    if (compareByOrder(words[index - 1], words[index], order) > 0) {
      return false;
    }
  }
  return true;
}

const alphabet = 'worldabcefghijkmnpqstuvxyz';
assert.equal(isAlienSorted(['hello', 'leetcode'], 'hlabcdefgijkmnopqrstuvwxyz'), true);
assert.equal(isAlienSorted(['word', 'world', 'row'], alphabet), false);
assert.equal(isAlienSorted(['apple', 'app'], 'abcdefghijklmnopqrstuvwxyz'), false); // a prefix must come first
assert.equal(isAlienSorted([], alphabet), true); // edge case
const sortedWords = ['word', 'world', 'row'].sort((a, b) => compareByOrder(a, b, alphabet));
assert.deepEqual(sortedWords, ['world', 'word', 'row']); // additional test: the same helper sorts
assert.equal(isAlienSorted(sortedWords, alphabet), true);
console.log('Solution 44: all tests passed');
```

**Approach:** Whether a list is sorted depends on the comparison rule, so the first job is a function with comparator behaviour: it finds the first position where two words differ and compares the **ranks** (`order.indexOf`) of the two letters; if no letters differ, the shorter word is smaller. A list is sorted when no neighbouring pair has a positive result. The same helper can also drive `sort`, as the additional test shows.

**Dry run:** `isAlienSorted(['word', 'world', 'row'], 'worldabcefghijkmnpqstuvxyz')`. Ranks: `w` 0, `o` 1, `r` 2, `l` 3, `d` 4.

| Step | Pair compared | First difference | Ranks | Result | Action |
|---|---|---|---|---|---|
| 1 | `'word'` and `'world'` | index 3: `d` against `l` | 4 and 3 | `4 - 3` = 1 | positive: return `false` |

**Time complexity:** O(S), where S is the total number of letters in all the words: each letter comparison does an `indexOf` on an alphabet of 26 letters, which counts as constant time.

**Space complexity:** O(1) auxiliary. A few variables.

**Edge cases:** An empty or one-word array has no pairs and is sorted. A word that is the start of the next one (`app` before `apple`) is fine, but `apple` before `app` is not.

**Additional test:** sorting `['word', 'world', 'row']` with the helper gives `['world', 'word', 'row']`, which `isAlienSorted` accepts (also asserted in the code above).

### Solution 45: Sort by Set Bits

```js
const assert = require('node:assert/strict');

function countOnes(number) {
  let remaining = number;
  let ones = 0;
  while (remaining > 0) {
    ones = ones + (remaining % 2); // the last binary digit
    remaining = Math.floor(remaining / 2); // drop the last binary digit
  }
  return ones;
}

function bySetBits(numbers) {
  return numbers.slice().sort((a, b) => countOnes(a) - countOnes(b) || a - b);
}

const numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8];
assert.equal(countOnes(5), 2);
assert.deepEqual(bySetBits(numbers), [0, 1, 2, 4, 8, 3, 5, 6, 7]);
assert.deepEqual(bySetBits([7, 8]), [8, 7]);
assert.deepEqual(numbers, [0, 1, 2, 3, 4, 5, 6, 7, 8]); // input unchanged
assert.deepEqual(bySetBits([]), []); // edge case
assert.deepEqual(bySetBits([15, 16, 17]), [16, 17, 15]); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** `n % 2` is the last binary digit of `n`, and `Math.floor(n / 2)` removes that digit, exactly as `% 10` and `/ 10` do for decimal digits. Counting the 1s this way gives the sort key. The comparator ranks by that count first, then by value.

**Dry run:** `countOnes(5)`.

| Step | `remaining` | `remaining % 2` | `ones` afterwards | `remaining` afterwards |
|---|---|---|---|---|
| 1 | 5 (`101`) | 1 | 1 | 2 |
| 2 | 2 (`10`) | 0 | 1 | 1 |
| 3 | 1 (`1`) | 1 | 2 | 0 |
| end | 0 | loop stops | 2 | |

**Time complexity:** O(n log n × b) for n numbers of at most b binary digits (about 20 for values up to a million), because each comparison counts bits twice.

**Space complexity:** O(n) auxiliary for the copy (plus the engine's scratch space).

**Edge cases:** `countOnes(0)` is 0. Powers of two (1, 2, 4, 8) all have exactly one set bit and are ordered by value.

**Additional test:** `[15, 16, 17]` gives `[16, 17, 15]` (also asserted in the code above): 16 is `10000` (one 1), 17 is `10001` (two), 15 is `1111` (four).

### Solution 46: Longest Consecutive Run

```js
const assert = require('node:assert/strict');

function longestConsecutive(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  const sorted = numbers.slice().sort((a, b) => a - b);
  let longest = 1;
  let current = 1;
  for (let index = 1; index < sorted.length; index++) {
    const step = sorted[index] - sorted[index - 1];
    if (step === 1) {
      current = current + 1; // the run grows
    } else if (step > 1) {
      current = 1; // a gap: a new run starts
    } // a step of 0 is a repeat and changes nothing
    if (current > longest) {
      longest = current;
    }
  }
  return longest;
}

const numbers = [100, 4, 200, 1, 3, 2];
assert.equal(longestConsecutive(numbers), 4);
assert.deepEqual(numbers, [100, 4, 200, 1, 3, 2]); // input unchanged
assert.equal(longestConsecutive([1, 2, 0, 1]), 3);
assert.equal(longestConsecutive([]), 0); // edge case
assert.equal(longestConsecutive([5, 5, 5]), 1); // additional test: repeats count once
assert.equal(longestConsecutive([-2, -1, 0, 10, 9]), 3);
console.log('Solution 46: all tests passed');
```

**Approach:** In sorted order a consecutive run is a stretch where every step to the next value is +1. A step of 0 is a repeated value and does not lengthen the run, and any bigger step breaks it. The variable `current` tracks the run being counted, and `longest` remembers the best so far.

**Dry run:** `longestConsecutive([100, 4, 200, 1, 3, 2])`, with `sorted` equal to `[1, 2, 3, 4, 100, 200]`.

| Step | `index` | `step` | `current` | `longest` |
|---|---|---|---|---|
| start | | | 1 | 1 |
| 1 | 1 | `2 - 1` = 1 | 2 | 2 |
| 2 | 2 | 1 | 3 | 3 |
| 3 | 3 | 1 | 4 | 4 |
| 4 | 4 | `100 - 4` = 96 | 1 | 4 |
| 5 | 5 | `200 - 100` = 100 | 1 | 4 |

**Time complexity:** O(n log n) for the sort of n numbers, plus O(n) for the pass.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space).

**Edge cases:** An empty array returns 0 (checked first, because the code starts from `longest = 1`). One element gives 1. Negative values work because only differences matter.

**Additional test:** `[5, 5, 5]` gives `1` (also asserted in the code above).

### Solution 47: Shortest Stretch to Sort

```js
const assert = require('node:assert/strict');

function shortestStretchToSort(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  let first = -1;
  let last = -1;
  for (let index = 0; index < numbers.length; index++) {
    if (numbers[index] !== sorted[index]) {
      if (first === -1) {
        first = index; // the first mismatch
      }
      last = index; // the most recent mismatch
    }
  }
  if (first === -1) {
    return 0;
  }
  return last - first + 1;
}

const numbers = [2, 6, 4, 8, 10, 9, 15];
assert.equal(shortestStretchToSort(numbers), 5);
assert.deepEqual(numbers, [2, 6, 4, 8, 10, 9, 15]); // input unchanged
assert.equal(shortestStretchToSort([1, 2, 3, 4]), 0);
assert.equal(shortestStretchToSort([]), 0); // edge case
assert.equal(shortestStretchToSort([2, 1]), 2);
assert.equal(shortestStretchToSort([1, 3, 2, 2, 2]), 4); // additional test: duplicates
console.log('Solution 47: all tests passed');
```

**Approach:** Every position where the array agrees with its sorted copy is already in its final place, so it need not be in the stretch. The stretch must cover every mismatch, so it runs from the first mismatch to the last. It cannot be shorter, because both end positions hold a wrong value, and sorting exactly that block fixes everything. The loop records `first` once and keeps overwriting `last`.

**Dry run:** `shortestStretchToSort([2, 6, 4, 8, 10, 9, 15])`, with `sorted` equal to `[2, 4, 6, 8, 9, 10, 15]`.

| `index` | `numbers[index]` | `sorted[index]` | Mismatch? | `first` | `last` |
|---|---|---|---|---|---|
| 0 | 2 | 2 | no | -1 | -1 |
| 1 | 6 | 4 | yes | 1 | 1 |
| 2 | 4 | 6 | yes | 1 | 2 |
| 3 | 8 | 8 | no | 1 | 2 |
| 4 | 10 | 9 | yes | 1 | 4 |
| 5 | 9 | 10 | yes | 1 | 5 |
| 6 | 15 | 15 | no | 1 | 5 |

The length is `5 - 1 + 1` = 5.

**Time complexity:** O(n log n) for the sort of n numbers, plus O(n) for the scan.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the engine's scratch space).

**Edge cases:** A sorted array has no mismatch, so `first` stays -1 and the answer is 0. Two swapped neighbours give 2. With duplicates, comparing values (not identities) still finds the right block.

**Additional test:** `[1, 3, 2, 2, 2]` gives `4` (also asserted in the code above): the sorted copy is `[1, 2, 2, 2, 3]`, so the mismatches are at indexes 1 and 4.

### Solution 48: Was the Sort Stable

```js
const assert = require('node:assert/strict');

function isStableResult(original, result, key) {
  for (let index = 1; index < result.length; index++) {
    const earlier = result[index - 1];
    const later = result[index];
    if (earlier[key] === later[key]) {
      // equal keys: the earlier object in result must also come earlier in original
      if (original.indexOf(earlier) > original.indexOf(later)) {
        return false;
      }
    }
  }
  return true;
}

const a = { id: 1, age: 30 };
const b = { id: 2, age: 25 };
const c = { id: 3, age: 30 };
assert.equal(isStableResult([a, b, c], [b, a, c], 'age'), true);
assert.equal(isStableResult([a, b, c], [b, c, a], 'age'), false);
const real = [a, b, c].slice().sort((x, y) => x.age - y.age);
assert.equal(isStableResult([a, b, c], real, 'age'), true); // the built-in sort is stable
assert.equal(isStableResult([], [], 'age'), true); // edge case
const d = { id: 4, age: 30 };
assert.equal(isStableResult([a, c, d, b], [b, c, a, d], 'age'), false); // additional test: three tied objects
console.log('Solution 48: all tests passed');
```

**Approach:** Only objects with equal keys can violate stability, and because the result is sorted, such objects sit next to each other. For every neighbouring pair with equal keys, `original.indexOf(...)` gives their positions before the sort (it finds the very same object, not a look-alike). If the earlier one in the result was originally later, the sort swapped them, and the answer is `false`. `earlier[key]` reads the field whose name is stored in `key`.

**Dry run:** `isStableResult([a, b, c], [b, c, a], 'age')`.

| Step | `index` | Pair `(earlier, later)` | Equal ages? | Original positions | Action |
|---|---|---|---|---|---|
| 1 | 1 | `(b, c)` | no (25, 30) | | skip |
| 2 | 2 | `(c, a)` | yes (30, 30) | `c` at 2, `a` at 0; `2 > 0` | return `false` |

**Time complexity:** O(n²) in the worst case for n objects, because each `indexOf` scans up to n elements for each of up to n - 1 neighbour pairs. Remembering each object's original position in advance would make it O(n), at the cost of extra space.

**Space complexity:** O(1) auxiliary. A few variables.

**Edge cases:** An empty or one-element result is stable. If all keys differ, no pair is compared and the answer is `true`.

**Additional test:** with `original = [a, c, d, b]` (ages 30, 30, 30, 25) the result `[b, c, a, d]` puts `c` before `a`, although `a` came first in `original`, so the answer is `false` (also asserted in the code above).

### Solution 49: Page Ranges

```js
const assert = require('node:assert/strict');

function pageRanges(pages) {
  const sorted = pages.slice().sort((a, b) => a - b);
  const pieces = [];
  let index = 0;
  while (index < sorted.length) {
    const start = sorted[index];
    let end = start;
    index = index + 1;
    // extend the range while the next page repeats the last one or is one more
    while (index < sorted.length && (sorted[index] === end || sorted[index] === end + 1)) {
      end = sorted[index];
      index = index + 1;
    }
    if (start === end) {
      pieces.push(String(start));
    } else {
      pieces.push(start + '-' + end);
    }
  }
  return pieces.join(', ');
}

const pages = [10, 1, 3, 2, 9, 7];
assert.equal(pageRanges(pages), '1-3, 7, 9-10');
assert.deepEqual(pages, [10, 1, 3, 2, 9, 7]); // input unchanged
assert.equal(pageRanges([2, 2, 3]), '2-3');
assert.equal(pageRanges([5]), '5');
assert.equal(pageRanges([]), ''); // edge case
assert.equal(pageRanges([4, 4, 4, 8]), '4, 8'); // additional test: repeats alone
console.log('Solution 49: all tests passed');
```

**Approach:** After sorting, each range is a stretch of pages where the next page equals the last one or is exactly one more. The outer loop starts a new range at the current page; the inner loop extends it. A range with `start === end` is written as one number, otherwise as `start-end`. `join(', ')` glues the pieces, and an empty list of pieces joins to `''`.

**Dry run:** `pageRanges([10, 1, 3, 2, 9, 7])`, with `sorted` equal to `[1, 2, 3, 7, 9, 10]`.

| Range started at | Pages taken while extending | `end` | Piece pushed |
|---|---|---|---|
| 1 | 2 (one more), 3 (one more); 7 does not fit | 3 | `'1-3'` |
| 7 | 9 does not fit | 7 | `'7'` |
| 9 | 10 (one more) | 10 | `'9-10'` |

The pieces `['1-3', '7', '9-10']` join to `'1-3, 7, 9-10'`.

**Time complexity:** O(n log n) for the sort of n pages, plus O(n) for the pass (each page is visited once across both loops).

**Space complexity:** O(n) auxiliary for the sorted copy and the pieces (plus the engine's scratch space).

**Edge cases:** No pages gives `''`. Repeated pages are absorbed by the `=== end` test. A two-page range such as `9-10` still uses a dash.

**Additional test:** `[4, 4, 4, 8]` gives `'4, 8'` (also asserted in the code above).

### Solution 50: Department Report

```js
const assert = require('node:assert/strict');

function departmentReport(employees) {
  const sorted = employees.slice().sort((a, b) => {
    if (a.dept !== b.dept) {
      return a.dept.localeCompare(b.dept); // rule 1: department A to Z
    }
    if (a.salary !== b.salary) {
      return b.salary - a.salary; // rule 2: higher salary first
    }
    return a.name.localeCompare(b.name); // rule 3: name A to Z
  });
  return sorted.map((employee) => `${employee.dept}: ${employee.name} (${employee.salary})`);
}

const employees = [
  { name: 'Ana', dept: 'Sales', salary: 50 },
  { name: 'Ben', dept: 'Eng', salary: 70 },
  { name: 'Cy', dept: 'Sales', salary: 60 },
  { name: 'Dee', dept: 'Eng', salary: 70 },
];
assert.deepEqual(departmentReport(employees), ['Eng: Ben (70)', 'Eng: Dee (70)', 'Sales: Cy (60)', 'Sales: Ana (50)']);
assert.equal(employees[0].name, 'Ana'); // input unchanged
assert.deepEqual(departmentReport([]), []); // edge case
assert.deepEqual(departmentReport([{ name: 'Zed', dept: 'Ops', salary: 40 }]), ['Ops: Zed (40)']);
const mixed = [{ name: 'B', dept: 'X', salary: 1 }, { name: 'A', dept: 'X', salary: 1 }, { name: 'C', dept: 'A', salary: 0 }];
assert.deepEqual(departmentReport(mixed), ['A: C (0)', 'X: A (1)', 'X: B (1)']); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** A three-rule comparator: department first, then salary (descending), then name. Each rule runs only when the rules before it tie. Sorting a copy leaves the input alone, and `map` turns each employee into one line with a template literal.

**Dry run:** the comparator on pairs from the example.

| Pair `(a, b)` | Department differs? | Salary differs? | Value returned | Verdict |
|---|---|---|---|---|
| `(Ana Sales, Ben Eng)` | yes | | `'Sales'.localeCompare('Eng')`, positive | Ben first |
| `(Ana Sales 50, Cy Sales 60)` | no | yes | `60 - 50` = 10 | Cy first |
| `(Ben Eng 70, Dee Eng 70)` | no | no | `'Ben'.localeCompare('Dee')`, negative | Ben first |

The lines come out as listed in the example.

**Time complexity:** O(n log n) for n employees (plus O(n) for the copy and the `map`).

**Space complexity:** O(n) auxiliary for the copy and the lines (plus the engine's scratch space).

**Edge cases:** An empty list gives `[]`. A salary of 0 still formats as `(0)`. Employees equal in all three keys cannot be told apart and keep their input order.

**Additional test:** the `mixed` list gives `['A: C (0)', 'X: A (1)', 'X: B (1)']` (also asserted in the code above).

