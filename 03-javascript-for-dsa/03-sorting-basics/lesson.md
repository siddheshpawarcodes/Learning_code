# Sorting Basics with sort() and Comparators

> **Phase 3 · Topic 3 of 12 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Searching and Filtering Arrays](../02-searching-and-filtering/lesson.md), which builds on [Array Traversal and Mutation](../01-array-traversal-and-mutation/lesson.md) and [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Almost every list a person looks at has been sorted: products from cheapest to dearest, a leaderboard from best to worst, files by name or by date, contacts from A to Z, search results by relevance. JavaScript gives every array a ready-made tool for this, the `sort` method. It is also the tool with the most famous trap in the language:

```js
console.log([10, 9, 100, 1].sort());
```

```output
[ 1, 10, 100, 9 ]
```

That is not smallest-to-largest, and nothing warned you. This lesson explains why it happens and how to get exactly the order you want.

- **In real programs.** Sorting appears in tables with clickable column headers, ranked results, schedules and "newest first" feeds. In each case someone must say which order they mean, and that rule is what you will learn to write.
- **In data structures and algorithms (DSA).** Sorted data answers questions cheaply: the smallest and largest sit at the two ends, the median sits in the middle, duplicates sit side by side, and the two closest values are neighbours. Binary search (Phase 6) needs sorted input. Greedy and interval problems begin with "sort by start time". Many interview solutions open with the line "sort first".
- **In your habits.** Sorting teaches you to check a default before trusting it, to know whether a method changes your array, and to describe an ordering as a precise rule that survives ties.

This lesson is about **using** the built-in `sort`. How a sorting algorithm works inside (bubble, merge, quick) is the subject of Phase 6. Until then, use `sort` as you would use a calculator before learning how it multiplies.

## B. Prerequisites

- You can create an array, copy it with `slice()`, loop over it, and know that `const b = a;` shares one array ([Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)).
- You can read and write an arrow function such as `(a, b) => a - b` and pass a function to a method ([Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md)).
- You can read an array of objects and use `object.field` ([Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).
- You know `toLowerCase`, string `length` and that strings are compared letter by letter ([Strings and Template Literals](../../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md)).
- You know that `0` counts as "false" inside `||` and `if` ([Type Conversion and Coercion](../../01-javascript-fundamentals/03-type-conversion-and-coercion/lesson.md)).
- You can scan an array for the smallest or largest value ([Searching and Filtering Arrays](../02-searching-and-filtering/lesson.md)).
- You can write `assert` tests, including empty and one-element cases ([Test Cases and Edge Cases](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md)).

## C. Explanation from zero

### C1. Sorting needs a rule for "which one goes first?"

Imagine lining up a class for a photo. Tall at the back, short at the front is one rule. Alphabetical by first name is another. A computer cannot guess which one you want. So **sorting** means rearranging a list so that each item comes before the next one according to a rule you choose. The rule always answers one question: given any **two** items, which goes first?

### C2. `sort` is a method that rearranges the array itself

Every array has a method called `sort`, called with a dot, like `scores.sort()`. Think of a referee at a running race. You do not tell the referee how to move people around; you only say how to decide between two runners ("the faster time wins"). Giving the rule is your job, and doing the shuffling is the job of `sort`.

### C3. The default rule: compare as text

If you give `sort` no rule, it uses a built-in one that is perfect for words and surprising for everything else. It turns each item into **text** and compares the texts character by character, using each character's code number (the position of the character in the computer's table of characters). In that table the digits come first, then the capital letters, then the lowercase letters.

Picture a library shelf with labels. To place the label `10` against the label `9`, you compare the first characters: `1` comes before `9`, so `10` goes first, exactly as `Apple` goes before `Banana` because `A` comes before `B`. The length never matters: to the default rule `10` is not ten, it is the two characters `1` and `0`.

Two consequences to remember:

- **Numbers sort wrongly by default**: `1, 10, 100, 9`.
- **Capitals sort before lowercase**: `Zed` comes before `apple`, because every capital letter has a smaller code than every lowercase letter.

### C4. The comparator: a rule written as a function

To change the rule, hand `sort` a function called a **comparator** (a function that compares two items). `sort` calls it with two items, usually named `a` and `b`, and the comparator answers with a number:

| The comparator returns | Meaning |
|---|---|
| a **negative** number | `a` goes before `b` |
| a **positive** number | `b` goes before `a` |
| **zero** | a tie: no preference |

Only the **sign** matters, not the size. A race referee might subtract finishing times: if runner `a` took 8 seconds and runner `b` took 11, then `8 - 11 = -3` is negative, so `a` goes first. That is exactly the comparator `(a, b) => a - b`, which sorts numbers **smallest first** (ascending). Swapping the two names gives `(a, b) => b - a`, which puts the **biggest first** (descending).

### C5. `sort` changes your array, and hands it back

`sort` belongs to the "changes the array" family from the arrays lesson, next to `push`, `splice` and `reverse`. It rearranges the array it was called on and returns **that same array**, not a new one. So after `const result = scores.sort(...)`, the names `scores` and `result` are two tickets for one array, and the old order is gone.

```text
before:  scores --->  [ 30 | 10 | 20 ]

after scores.sort((a, b) => a - b):
         scores --->  [ 10 | 20 | 30 ]      the same array, rearranged
         result --->  (same array again)
```

When you still need the original order, sort a **copy**: `scores.slice().sort(...)`. Read it left to right: `slice()` builds a new array, and `sort` rearranges that new one.

### C6. Stability: ties keep their original order

When the comparator says two items tie (it returns 0), what happens to them? In current JavaScript the answer is guaranteed: they stay in the order they were in before. A sort with that guarantee is called **stable**. Think of a class list already in alphabetical order, which you then sort by grade. Everyone with the same grade stays in alphabetical order, because the grade rule saw no difference between them. This lets you predict ties, and sort in two passes (the less important key first, then the more important one).

### C7. Sorted data answers questions

Once a list is sorted, many questions are answered by looking at **positions** instead of searching:

```text
unsorted: 7  1  9  3  3  4        sorted: 1  3  3  4  7  9
                                          ^  ^^^^        ^
                            smallest ----|   |           |---- largest
                            duplicates sit side by side (3, 3)
                            closest values are neighbours
                            the median is in the middle
```

Sorting is not free. Sorting n items (n is the number of elements) takes roughly n × log₂(n) comparisons: about 10,000 for a thousand items, where one scan costs about 1,000. So do not sort just to find the largest value; sort when the order itself is needed, or when several questions can be answered from one sorted list.

## D. Syntax and rules

### D1. The two ways to call `sort`

```js
const scores = [30, 10, 20];
scores.sort();                       // default rule: compare as text
scores.sort((a, b) => a - b);        // your rule: a comparator
```

Taking `scores.sort((a, b) => a - b)` apart:

1. `scores.sort(` calls the method on the array.
2. `(a, b) =>` is an arrow function that receives two items. The names are your choice.
3. `a - b` is the function body, an expression whose value is returned automatically. It must be a **number**.
4. `)` closes the call. The result of `sort` is the same array, now rearranged.

### D2. Recipes for the usual orders

| You want | Comparator |
|---|---|
| numbers, smallest first | `(a, b) => a - b` |
| numbers, biggest first | `(a, b) => b - a` |
| words, A to Z | `(a, b) => a.localeCompare(b)` |
| words, Z to A | `(a, b) => b.localeCompare(a)` |
| words, ignoring capitals | `(a, b) => a.toLowerCase().localeCompare(b.toLowerCase())` |
| strings, shortest first | `(a, b) => a.length - b.length` |
| objects by a number field | `(a, b) => a.price - b.price` |
| objects by a text field | `(a, b) => a.name.localeCompare(b.name)` |
| a computed value | work out the value for `a` and for `b`, then compare the two results |

**The rule of thumb:** to reverse any comparator, swap `a` and `b`.

### D3. `localeCompare` for words

`first.localeCompare(second)` is a string method that returns a negative number if `first` comes before `second` in dictionary order, `0` if they are the same, and a positive number if it comes after. It orders like a dictionary: `a`, `B`, `c` are in alphabet order, and capitals only break ties between otherwise identical words (the lowercase word first, in Node's default setting). You need it because a comparator must return a **number**, while `<` and `>` give `true` or `false` and use raw character codes (`Zed < apple` is true).

The order of accented letters and punctuation can differ slightly between computers, so the examples here stick to ordinary letters. To sort `file2` before `file10` the way a person would, add an option: `a.localeCompare(b, undefined, { numeric: true })` (the `undefined` means "use the default language").

### D4. Ties: one rule, then another

To sort by grade and then by name, check the first key, and look at the second key only when the first one ties:

```js
function compareStudents(first, second) {
  if (first.grade !== second.grade) {
    return second.grade - first.grade;           // first key: bigger grade first
  }
  return first.name.localeCompare(second.name);  // tie: second key, A to Z
}
```

A short form is `second.grade - first.grade || first.name.localeCompare(second.name)`. It works because `0` counts as "false", so `||` moves on to the second rule exactly when the first rule returned 0. Use the `if` version until the short form feels natural.

### D5. Copy first when the original order matters

| You write | Effect |
|---|---|
| `scores.sort(...)` | rearranges `scores` itself |
| `scores.slice().sort(...)` | rearranges a copy; `scores` keeps its order |

Newer JavaScript also offers `[...scores].sort(...)` and `scores.toSorted(...)`, which copy first. This course writes `slice().sort(...)` because it works everywhere and makes the copying step visible. A function meant to return a sorted list should sort a copy, so that it does not surprise its caller.

### D6. Rules a comparator must follow

- **It must return a number.** Returning `true` or `false` (as `a > b` does) is a bug, because `true` counts as 1 and `false` as 0, so the comparator can never say "a goes first". Returning nothing (a `{ }` body without `return`) gives `undefined`, which counts as a tie.
- **It must be consistent.** If `compare(a, b)` is negative then `compare(b, a)` must be positive, and the same pair must always give the same answer.
- **`a - b` is for numbers.** With text it gives `NaN` ("not a number"), which `sort` treats as a tie, so the array silently stays unsorted.
- **`undefined` always goes last,** whatever the comparator says, and the comparator is never called with it.

### D7. Sorting the characters of a string

`sort` belongs to arrays, and a string cannot be rearranged in place. So the round trip goes through an array:

```js
const letters = 'banana'.split('');   // ['b', 'a', 'n', 'a', 'n', 'a']
letters.sort();                       // default order is right for letters of one case
const sortedWord = letters.join('');  // 'aaabnn'
```

In one line: `word.split('').sort().join('')`. To treat capitals and lowercase as the same letter, lowercase the word first with `toLowerCase()`.

### D8. Checking whether an array is sorted

Do not sort and compare. Walk through once and look at each **neighbouring pair**; if any pair is out of order, the array is not sorted.

```text
for index from 1 to length - 1:
    if numbers[index - 1] is greater than numbers[index]: answer is no
answer is yes
```

An empty array and a one-element array have no pairs that could be wrong, so they count as sorted. Equal neighbours are allowed here; for a strictly increasing check, say no when `numbers[index - 1] >= numbers[index]`. For a descending check flip the comparison.

### D9. Questions answered by a sorted copy

Let `sorted` be a sorted copy of length `n` (smallest first):

| Question | Answer |
|---|---|
| smallest / largest | `sorted[0]` / `sorted[n - 1]` |
| k-th smallest (k counts from 1) | `sorted[k - 1]` |
| k-th largest | `sorted[n - k]` |
| median, `n` odd | `sorted[(n - 1) / 2]` |
| median, `n` even | the average of `sorted[n / 2 - 1]` and `sorted[n / 2]` |
| any duplicate? | is there an `index` with `sorted[index - 1] === sorted[index]`? |
| smallest gap between two values | the smallest `sorted[index] - sorted[index - 1]` |

The **median** is the middle value of a sorted list (for an even count, the average of the two middle values).

### D10. What `sort` costs

For n elements, `sort` takes about n × log₂(n) steps (time O(n log n)). The language does not promise how much scratch memory it uses; Node's engine needs up to about n extra slots, so this course counts O(n) auxiliary space for a sort, plus n more for a copy. Real speed also depends on the engine.

## E. Code examples

Each example gives the problem, a plan, the code, the verified output and a line-by-line explanation. The same ideas, with checks, are in [examples.js](./examples.js): run it with `node examples.js`.

### Example 1: Default order against a comparator

**Problem in words.** Sort the numbers `10, 9, 100, 1` with the default rule, smallest first and biggest first, while keeping the original list.

**Plan.** Sort three copies and print them next to the untouched original.

```js
const scores = [10, 9, 100, 1];

const defaultOrder = scores.slice().sort();
const smallestFirst = scores.slice().sort((a, b) => a - b);
const biggestFirst = scores.slice().sort((a, b) => b - a);

console.log('default:     ', defaultOrder);
console.log('a - b:       ', smallestFirst);
console.log('b - a:       ', biggestFirst);
console.log('original:    ', scores);
```

```output
default:      [ 1, 10, 100, 9 ]
a - b:        [ 1, 9, 10, 100 ]
b - a:        [ 100, 10, 9, 1 ]
original:     [ 10, 9, 100, 1 ]
```

**Line by line.**

1. `scores` holds four numbers in no particular order.
2. `scores.slice().sort()` copies the array, then sorts the copy as text. `'1'` comes before `'10'`, which comes before `'100'`, which comes before `'9'`.
3. `(a, b) => a - b` is negative when `a` is smaller, so smaller numbers go first: `1, 9, 10, 100`.
4. `(a, b) => b - a` swaps the roles, so the order is reversed.
5. `scores` is printed last and is unchanged, because every sort ran on a copy.

### Example 2: Words, dictionary order and ties

**Problem in words.** Sort five names with the default rule, in dictionary order, and shortest first.

**Plan.** Use the default rule, then `localeCompare`, then `length`, and watch what happens to names of equal length.

```js
const names = ['maya', 'Omar', 'lena', 'Zed', 'Ana'];

const defaultOrder = names.slice().sort();
const dictionaryOrder = names.slice().sort((a, b) => a.localeCompare(b));
const shortestFirst = names.slice().sort((a, b) => a.length - b.length);

console.log('default:   ', defaultOrder);
console.log('dictionary:', dictionaryOrder);
console.log('by length: ', shortestFirst);
```

```output
default:    [ 'Ana', 'Omar', 'Zed', 'lena', 'maya' ]
dictionary: [ 'Ana', 'lena', 'maya', 'Omar', 'Zed' ]
by length:  [ 'Zed', 'Ana', 'maya', 'Omar', 'lena' ]
```

**Line by line.**

1. The default rule puts the three capitalised names before the two lowercase ones, because capitals have smaller character codes.
2. `a.localeCompare(b)` orders like a dictionary, ignoring capitals for the main order, so `lena` and `maya` slot in between `Ana` and `Omar`.
3. `a.length - b.length` is negative when `a` is shorter. `Zed` and `Ana` (3 letters) come first, and `maya`, `Omar`, `lena` (4 letters) after.
4. Names of equal length keep their original relative order (`Zed` before `Ana`; `maya`, `Omar`, `lena`), because the length rule returned 0 for them and the sort is stable.

### Example 3: Sorting objects by two keys

**Problem in words.** Rank students by grade (highest first). When grades tie, order the tied students A to Z.

**Plan.** Write one comparator that checks the grade first and the name only on a tie, then sort a copy.

```js
const students = [
  { name: 'Maya', grade: 90 },
  { name: 'Omar', grade: 85 },
  { name: 'Lena', grade: 90 },
  { name: 'Ben', grade: 85 },
  { name: 'Ana', grade: 70 },
];

function compareStudents(first, second) {
  if (first.grade !== second.grade) {
    return second.grade - first.grade; // higher grade first
  }
  return first.name.localeCompare(second.name); // same grade: A to Z
}

const ranking = students.slice().sort(compareStudents);

for (const student of ranking) {
  console.log(student.grade, student.name);
}
console.log('first in the original list:', students[0].name);
```

```output
90 Lena
90 Maya
85 Ben
85 Omar
70 Ana
first in the original list: Maya
```

**Line by line.**

1. `compareStudents` receives two student objects. If their grades differ, it returns `second.grade - first.grade`, which is negative when `first` has the higher grade, so the higher grade goes first.
2. When the grades are equal the first rule would return 0, so the function falls through to `first.name.localeCompare(second.name)`.
3. The comparator is passed by name, without parentheses: `sort(compareStudents)`. Writing `sort(compareStudents())` would call it right away with no arguments.
4. The loop prints the 90s in name order (Lena, Maya), then the 85s (Ben, Omar), then Ana.
5. `students[0]` is still Maya, because the sort ran on a copy.

### Example 4: Letters, sortedness, median and duplicates

**Problem in words.** Sort the letters of a word, check whether a list is sorted, find a median, and detect a duplicate.

**Plan.** `sortLetters` uses the split-sort-join round trip. `isSortedAscending` checks neighbouring pairs. `median` and `hasDuplicate` sort a copy and read positions.

```js
function sortLetters(word) {
  return word.split('').sort().join('');
}

function isSortedAscending(numbers) {
  for (let index = 1; index < numbers.length; index++) {
    if (numbers[index - 1] > numbers[index]) {
      return false;
    }
  }
  return true;
}

function median(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const middle = Math.floor(sorted.length / 2);
  if (sorted.length % 2 === 1) {
    return sorted[middle];
  }
  return (sorted[middle - 1] + sorted[middle]) / 2;
}

function hasDuplicate(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  for (let index = 1; index < sorted.length; index++) {
    if (sorted[index - 1] === sorted[index]) {
      return true;
    }
  }
  return false;
}

console.log(sortLetters('listen'), sortLetters('silent'));
console.log(isSortedAscending([2, 5, 5, 9]), isSortedAscending([2, 5, 3, 9]));
console.log(median([4, 8, 1]), median([7, 1, 9, 3]));
console.log(hasDuplicate([4, 8, 1, 8]), hasDuplicate([4, 8, 1]));
```

```output
eilnst eilnst
true false
4 5
true false
```

**Line by line.**

1. `sortLetters('listen')` gives `'eilnst'`, and so does `'silent'`: words with equal sorted letters are anagrams.
2. `isSortedAscending` starts at index 1, so `numbers[index - 1]` always exists. In `[2, 5, 5, 9]` no pair is decreasing (equal is fine). In `[2, 5, 3, 9]` the pair `5, 3` fails, so it returns `false` on the spot.
3. `median` sorts a copy. `[4, 8, 1]` becomes `[1, 4, 8]` with `middle = 1`, and the length is odd, so the answer is `4`. `[7, 1, 9, 3]` becomes `[1, 3, 7, 9]` with `middle = 2`; the length is even, so the answer is `(3 + 7) / 2 = 5`.
4. `hasDuplicate` relies on equal values being neighbours after sorting: `[1, 4, 8, 8]` has a matching pair.

## F. Manual dry runs

### Dry run 1: How a comparator decides

You cannot see the order in which `sort` asks its questions, but you can work out every answer by hand. Take `(a, b) => a - b` on some pairs, then the default rule on two numbers.

| Pair `(a, b)` | `a - b` | Sign | Verdict |
|---|---|---|---|
| `(3, 8)` | -5 | negative | `a` (3) goes first |
| `(8, 3)` | 5 | positive | `b` (3) goes first |
| `(5, 5)` | 0 | zero | tie: stay in original order |
| `(10, 9)` | 1 | positive | 9 goes first |

The default rule never subtracts. It writes both numbers as text and compares the first characters:

```text
compare "10" with "9":
  position 0:  "1" versus "9"   ->  "1" has the smaller code
  verdict: "10" goes first      (length never mattered)
```

### Dry run 2: Checking neighbouring pairs

Trace `isSortedAscending([2, 5, 5, 3])` from Example 4. The loop starts at index 1.

| Step | `index` | `numbers[index - 1]` | `numbers[index]` | Out of order? | Result |
|---|---|---|---|---|---|
| 1 | 1 | 2 | 5 | `2 > 5`? no | keep going |
| 2 | 2 | 5 | 5 | `5 > 5`? no (equal is allowed) | keep going |
| 3 | 3 | 5 | 3 | `5 > 3`? yes | return `false` |

The function stops at step 3. For `[7]` the condition `1 < 1` is false at once, so it reaches `return true`.

### Dry run 3: A two-key comparator on pairs

Trace `compareStudents` from Example 3 on four pairs of students.

| `first` | `second` | Grades differ? | Value returned | Verdict |
|---|---|---|---|---|
| Maya 90 | Omar 85 | yes | `85 - 90` = -5 | Maya first |
| Ana 70 | Ben 85 | yes | `85 - 70` = 15 | Ben first |
| Omar 85 | Ben 85 | no, tie | `'Omar'.localeCompare('Ben')` is positive | Ben first |
| Maya 90 | Lena 90 | no, tie | `'Maya'.localeCompare('Lena')` is positive | Lena first |

These verdicts give the printed ranking `Lena, Maya, Ben, Omar, Ana`.

## G. Common mistakes

### Mistake 1: Sorting numbers without a comparator

**What you will see.** A list that looks almost sorted:

```js
const ages = [30, 4, 100, 25];
ages.sort();
console.log(ages);
```

```output
[ 100, 25, 30, 4 ]
```

**Why.** The default rule compares text, so `'100'` comes before `'25'`, before `'30'`, before `'4'` (compare first characters: 1, 2, 3, 4).

**Fix.** Pass `(a, b) => a - b` (or `b - a`) whenever the items are numbers.

### Mistake 2: Thinking `sort` returns a new array

**What you will see.** The "original" list has changed order, and the result is the same array:

```js
const prices = [30, 10, 20];
const sortedPrices = prices.sort((a, b) => a - b);
console.log(prices);
console.log(sortedPrices === prices);
```

```output
[ 10, 20, 30 ]
true
```

**Why.** `sort` rearranges the array it is called on and returns that very array, so there is only one array and two names for it.

**Fix.** Sort a copy, `prices.slice().sort(...)`, whenever other code (or the caller of your function) still expects the old order.

### Mistake 3: A comparator that returns `true` or `false`

**What you will see.** No error, and the array may come back unchanged:

```js
const values = [5, 1, 4];
values.sort((a, b) => a > b);
console.log(values);
```

```output
[ 5, 1, 4 ]
```

**Why.** `a > b` gives `true` (counts as 1) or `false` (counts as 0), so the comparator can never say "a goes first". The exact result depends on the engine; the output above is from Node.

**Fix.** Return a number: `a - b` for numbers, or `localeCompare` for words.

### Mistake 4: A comparator with braces and no `return`

**What you will see.** Again the array does not change:

```js
const other = [5, 1, 4];
other.sort((a, b) => { a - b; });
console.log(other);
```

```output
[ 5, 1, 4 ]
```

**Why.** With braces an arrow function returns nothing unless you write `return`. `undefined` counts as a tie for every pair.

**Fix.** Drop the braces, `(a, b) => a - b`, or write `{ return a - b; }`.

### Mistake 5: Expecting the default order to be alphabetical

**What you will see.** Capitalised words jump to the front:

```js
const words = ['pear', 'Zoe', 'apple', 'Ben'];
console.log(words.slice().sort());
```

```output
[ 'Ben', 'Zoe', 'apple', 'pear' ]
```

**Why.** Every capital letter has a smaller code than every lowercase letter, so `Zoe` beats `apple`.

**Fix.** Use `a.localeCompare(b)`, or lowercase both sides first when capitals must not matter.

### Mistake 6: Sorting objects or strings with the wrong tool

**What you will see.** Either an array of objects that stays in its old order, or an error for a string:

```js
const items = [{ name: 'pen', price: 3 }, { name: 'ink', price: 1 }];
items.sort();
console.log(items);
```

```output
[ { name: 'pen', price: 3 }, { name: 'ink', price: 1 } ]
```

```text
TypeError: "dcba".sort is not a function
```

**Why.** The default rule turns every object into the same text, `[object Object]`, so all items tie. And `sort` exists only on arrays.

**Fix.** Name the field: `items.sort((a, b) => a.price - b.price)`. For a string use `text.split('').sort().join('')`.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this print?

```js
const marks = [3, 25, 100, 1];
console.log(marks.slice().sort());
console.log(marks.slice().sort((a, b) => b - a));
console.log(marks);
```

<details>
<summary>Check your answer</summary>

```text
[ 1, 100, 25, 3 ]
[ 100, 25, 3, 1 ]
[ 3, 25, 100, 1 ]
```

The first line is text order: `'1'`, `'100'`, `'25'`, `'3'` (compare first characters, and a text that is the start of another comes first). The second line is numeric and biggest first. The third line shows the original is untouched.

</details>

### Guided exercise 2: Fix the function

`cheapestThree` should return the three smallest prices as a new list and leave the caller's list alone. It has two bugs. Find and fix both.

```js
function cheapestThree(prices) {
  return prices.sort().slice(0, 3);
}
```

<details>
<summary>Check your answer</summary>

Bug 1: `sort()` without a comparator sorts numbers as text. Bug 2: it rearranges the caller's array. Sort a copy with a numeric comparator, then take the first three:

```js
const assert = require('node:assert/strict');

function cheapestThree(prices) {
  return prices.slice().sort((a, b) => a - b).slice(0, 3);
}

const prices = [40, 5, 100, 12, 7];
assert.deepEqual(cheapestThree(prices), [5, 7, 12]);
assert.deepEqual(prices, [40, 5, 100, 12, 7]); // the caller's list is unchanged
assert.deepEqual(cheapestThree([9, 2]), [2, 9]); // fewer than three prices
console.log('cheapestThree works');
```

```output
cheapestThree works
```

`slice(0, 3)` stops before index 3, so it takes up to three items and returns whatever exists when there are fewer.

</details>

### Guided exercise 3: Fill in the template

Support tickets are objects such as `{ id: 7, priority: 3 }`. Complete `compareTickets` so that higher priority comes first, and tickets with equal priority are ordered by smaller `id` first.

```js
function compareTickets(first, second) {
  // TODO: compare priority first, then id
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function compareTickets(first, second) {
  if (first.priority !== second.priority) {
    return second.priority - first.priority; // bigger priority first
  }
  return first.id - second.id; // tie: smaller id first
}

const tickets = [
  { id: 7, priority: 1 },
  { id: 3, priority: 3 },
  { id: 5, priority: 3 },
  { id: 2, priority: 2 },
];
const ids = tickets.slice().sort(compareTickets).map((ticket) => ticket.id);
assert.deepEqual(ids, [3, 5, 2, 7]);
assert.equal(tickets[0].id, 7); // the original list is unchanged
assert.equal(compareTickets(tickets[1], tickets[2]) < 0, true);
console.log('compareTickets works');
```

```output
compareTickets works
```

The priority rule runs first. Only when priorities are equal does the id rule decide.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with one sort at a time, move on to words, objects and ties, and finish with problems where a sorted list answers a question or where you design the comparator yourself.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. For **21 to 30**, write down by hand what the comparator returns for two or three pairs before running. For **31 to 50**, plan on paper first and decide whether a sort is needed or one scan is enough. Check arrays with `assert.deepEqual` and single values with `assert.equal`.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can explain why `[10, 9, 100, 1].sort()` gives `[1, 10, 100, 9]`, and fix it.
- [ ] I can write comparators for numbers ascending and descending, and say what a negative, zero and positive result mean.
- [ ] I can sort words with `localeCompare`, and explain why capital letters come first with the default rule.
- [ ] I can sort an array of objects by a number field, by a text field, and by two keys with a tie-break.
- [ ] I can say that `sort` changes the array and returns the same array, and I copy with `slice()` when the original order matters.
- [ ] I can explain stability and use it to predict the order of tied items.
- [ ] I can sort the characters of a string with `split`, `sort` and `join`.
- [ ] I can check whether an array is sorted with one pass over neighbouring pairs, including empty and one-element arrays.
- [ ] I can answer median, duplicate, k-th smallest and smallest-gap questions from a sorted copy.
- [ ] I can recognise a broken comparator (boolean result, missing `return`, `a - b` on text).

## K. Revision

### Recap

`sort` rearranges an array **in place** and returns that same array, so sort a `slice()` copy when you need the original order. With no argument it compares items as **text**, which puts `10` before `9` and capitals before lowercase. A **comparator** `(a, b) => ...` replaces that rule: negative means `a` goes first, positive means `b` goes first, `0` is a tie. Use `a - b` for numbers, `localeCompare` for words, a field for objects, and a second key that is checked only when the first one ties. Sorting is **stable**, so ties keep their original order. A sorted copy answers questions by position: the ends, the median, duplicates and nearest neighbours.

### Rules to remember

- `sort()` with no comparator sorts as text. Always pass a comparator for numbers.
- A comparator returns a number: negative, zero or positive. Never `true` or `false`, and never nothing.
- To reverse a comparator, swap `a` and `b`.
- `sort` changes the array and returns the same array. Copy with `slice()` first when the order matters.
- Use `localeCompare` for words, `a - b` only for numbers.
- For two keys, return the first key's difference unless it is 0, and only then use the second key.
- Sorting is stable: items the comparator calls equal keep their original order.
- A string has no `sort`: use `split('')`, `sort()` and `join('')`.
- Sorting n items costs about n log n steps. If one scan answers the question, do not sort.

### Self-test

**1.** What does `[3, 20, 100].sort()` return, and why?

<details>
<summary>Answer</summary>

`[100, 20, 3]`. The default rule compares text: `'100'` starts with `1`, `'20'` with `2`, `'3'` with `3`. Use `sort((a, b) => a - b)` to get `[3, 20, 100]`.

</details>

**2.** A comparator is called with `a = 8` and `b = 11` and returns `-3`. Which one goes first? What would `(a, b) => b - a` return for the same pair?

<details>
<summary>Answer</summary>

`a` (8) goes first, because a negative result means "a before b". `b - a` gives `11 - 8 = 3`, which is positive, so 11 goes first: that comparator sorts biggest first.

</details>

**3.** After `const sorted = scores.sort((a, b) => a - b);`, how many arrays exist, and what happened to the original order?

<details>
<summary>Answer</summary>

One array with two names (`scores` and `sorted`). The original order is gone, because `sort` rearranged the array itself. To keep it, write `scores.slice().sort(...)`.

</details>

**4.** Two players both have 85 points and the comparator sorts by points only. Which one comes first in the result?

<details>
<summary>Answer</summary>

The one that was first in the original array. The comparator returns 0 for them, and `sort` is stable, so tied items keep their original relative order.

</details>

**5.** What is the median of `[9, 1, 5, 3]`?

<details>
<summary>Answer</summary>

Sorted it is `[1, 3, 5, 9]`. The length 4 is even, so the median is the average of the two middle values: `(3 + 5) / 2 = 4`.

</details>

**Previous:** [Searching and Filtering Arrays](../02-searching-and-filtering/lesson.md) · **Next:** [Strings and Character Processing](../04-strings-and-character-processing/lesson.md)
