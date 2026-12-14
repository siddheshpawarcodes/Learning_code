# Arrays and Array Operations: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 1**
> **Prerequisites:** [Scope and Arrow Functions](../10-scope-and-arrow-functions/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Create arrays, read and replace elements by **index**, and use `length` correctly, including the **last index is `length - 1`** rule.
- Add and remove elements at both ends with `push`, `pop`, `unshift` and `shift`, and say what each one returns.
- Cut, copy and insert with `slice`, `splice` and `concat`, and tell **methods that change an array** from **methods that return a new one**.
- Turn strings into arrays with `split` and arrays into strings with `join`, and search with `indexOf` and `includes`.
- Walk an array with an index loop or `for...of` and write the standard patterns: sum, count, average, largest, and "build a new array".
- Write simple `map`, `filter` and `forEach` callbacks.
- Explain **aliasing** (two names, one array), make real copies, and compare arrays by content.
- Use first algorithm habits: swapping elements, working from both ends, scanning for a best-so-far, and keeping loops free of off-by-one slips.

## The concept in brief

An **array** is an ordered row of numbered slots under one name. Indexes start at 0, so the last index is `length - 1`, and reading a slot that does not exist gives `undefined` without an error. The variable holds a **reference**: `const b = a;` creates two names for one array, and `a.slice()` makes a real copy. Methods either **change** the array (`push`, `pop`, `shift`, `unshift`, `splice`, `reverse`) or **return something new** (`slice`, `concat`, `map`, `filter`, `join`, `indexOf`, `includes`). The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
const list = [10, 20, 30];     create an array          list[0]      first element
list[1] = 99;                  replace one element      list.length  how many elements (no parentheses)
list[list.length - 1]          the last element         list[7]      undefined, not an error
```

| Changes the array | Returns | | Leaves the array alone | Returns |
|---|---|---|---|---|
| `push(x)` | new length | | `slice(start, end)` | new array (stops before `end`) |
| `pop()` | removed last element | | `concat(other)` | new array |
| `unshift(x)` | new length | | `map(fn)`, `filter(fn)` | new array |
| `shift()` | removed first element | | `join(separator)` | a string |
| `splice(start, count, newItem)` | array of removed elements | | `indexOf(x)` | position, or `-1` |
| `reverse()` | the same array | | `includes(x)` | `true` or `false` |

`'a-b'.split('-')` is a string method that returns an array. `forEach(fn)` returns `undefined`.

**Checking your work.** Save your function in a file, put this line at the top, and write one check per example from the problem:

```js
const assert = require('node:assert/strict');
```

```js
assert.equal(countItems(['a', 'b']), 2);
assert.deepEqual(addToEnd(['a'], 'b'), ['a', 'b']);
```

Use `assert.equal(actual, expected)` for single values (numbers, strings, booleans). Use `assert.deepEqual(actual, expected)` for arrays: it compares element by element, whereas `equal` would ask whether the two arrays are the very same array. When a problem says the function **changes the array it was given**, keep the array in a variable, call the function, and then check the variable.

## Worked examples

### Worked Example 1: Count the Numbers Above a Limit

**Restate the task.** Write `countAbove` so that it counts how many numbers in an array are strictly greater than a limit.

**Inputs and output.** `numbers`: an array of numbers (possibly empty). `limit`: a number. Output: how many elements are greater than `limit`, as a number.

**Solve it by hand first.** Take `[4, 9, 2, 7, 10]` and limit `6`. Look at each element in order and keep a tally: 4 no, 9 yes (1), 2 no, 7 yes (2), 10 yes (3). The answer is `3`. An empty array has nothing to count, so the answer is `0`.

**Plan in pseudocode.**

```text
count = 0
for each number in numbers:
    if number > limit: count = count + 1
return count
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function countAbove(numbers, limit) {
  let count = 0;
  for (const number of numbers) {
    if (number > limit) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(countAbove([4, 9, 2, 7, 10], 6), 3);
assert.equal(countAbove([], 6), 0);
assert.equal(countAbove([6, 6], 6), 0); // equal to the limit does not count
console.log('countAbove works');
```

```output
countAbove works
```

**Trace of the first call.**

| Step | `number` | `number > 6`? | `count` |
|---|---|---|---|
| start | (none) | | 0 |
| 1 | 4 | no | 0 |
| 2 | 9 | yes | 1 |
| 3 | 2 | no | 1 |
| 4 | 7 | yes | 2 |
| 5 | 10 | yes | 3 |

**Why this shape?** The accumulator `count` starts at 0 so that an empty array gives the right answer without a special case. `for...of` is enough because the positions are not needed.

### Worked Example 2: Swap the Ends

**Restate the task.** Write `swapEnds` so that it swaps the first and last elements of the array it receives, **in place**. It returns nothing; the caller's array is what changes.

**Inputs and output.** `items`: an array. Output: none. After the call, the first and last slots have traded values. An array with fewer than two elements stays as it is.

**Solve it by hand first.** `['a', 'b', 'c', 'd']` becomes `['d', 'b', 'c', 'a']`. If you overwrite the first slot straight away, its old value is lost, so park it in a spare box first (the swap from [Values and Variables](../01-values-and-variables/lesson.md)). For an empty array there is no last slot (`items[-1]` is not a slot), so stop early.

**Plan in pseudocode.**

```text
if length < 2: stop
spare = first element
first slot = last element
last slot = spare
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function swapEnds(items) {
  if (items.length < 2) {
    return; // nothing to swap, and an empty array has no last slot
  }
  const lastIndex = items.length - 1;
  const spare = items[0];
  items[0] = items[lastIndex];
  items[lastIndex] = spare;
}

const letters = ['a', 'b', 'c', 'd'];
swapEnds(letters);
assert.deepEqual(letters, ['d', 'b', 'c', 'a']);

const single = [7];
swapEnds(single);
assert.deepEqual(single, [7]);

const empty = [];
swapEnds(empty);
assert.deepEqual(empty, []);
console.log('swapEnds works');
```

```output
swapEnds works
```

**Trace of the first call** (`lastIndex` is 3):

| Step | Line | `items` | `spare` |
|---|---|---|---|
| 1 | call starts | `['a', 'b', 'c', 'd']` | (none) |
| 2 | `const spare = items[0];` | `['a', 'b', 'c', 'd']` | `'a'` |
| 3 | `items[0] = items[lastIndex];` | `['d', 'b', 'c', 'd']` | `'a'` |
| 4 | `items[lastIndex] = spare;` | `['d', 'b', 'c', 'a']` | `'a'` |

**Testing habit to copy.** The test keeps the array in a variable, because the function's result is not the point: the variable is what changed.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C3, C4 and G.
2. **Do the problems in order.** Problems 01 to 10 each use one method. Later problems combine them.
3. **For every problem:**
   - Read the description and examples. Work an example out **by hand**, writing the array after each step.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one check for each example.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. The third hint gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the solution and compare. Read its trace table.
4. **Tick the Practice status boxes** as you go.
5. **Problems that change the array they receive** say so in their description. Problem 24 asks you to predict before you run anything, so do it on paper first.
6. **Allowed tools.** Use only what the lesson taught: array methods from section D, loops, and simple callbacks. `reduce`, spread (`...`) and `sort` are left for later topics. Where a problem says "without `reverse`" or similar, the point is to practise the underlying idea.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | First Locker | Beginner | reading index 0 |
| 2 | How Many Items | Beginner | `length`, including an empty array |
| 3 | Last Item | Beginner | the last index is `length - 1` |
| 4 | Replace One Item | Beginner | assigning to an index changes the array |
| 5 | Add to the End | Beginner | `push` |
| 6 | Take From the End | Beginner | `pop` returns the removed element |
| 7 | Cut in Line | Beginner | `unshift` |
| 8 | Serve the First | Beginner | `shift` returns the removed element |
| 9 | Join With Commas | Beginner | `join` |
| 10 | Split a Sentence | Beginner | `split` |
| 11 | Is It on the List | Beginner | `includes` |
| 12 | Where Is It | Beginner | `indexOf` and `-1` |
| 13 | Add Up the Numbers | Beginner | a sum loop with an accumulator |
| 14 | Total Letters | Beginner | `for...of` over an array of strings |
| 15 | Average Score | Beginner | sum divided by length, empty array |
| 16 | Largest Number | Beginner | largest so far, starting from the first element |
| 17 | First Three | Beginner | `slice` |
| 18 | Combine Two Lists | Beginner | `concat` leaves both lists alone |
| 19 | Reversed Copy | Beginner | reverse a copy, keep the original |
| 20 | Flip in Place | Beginner | `reverse` changes the array, returns nothing |
| 21 | Double Everything | Basic | `map` with a simple callback |
| 22 | Passing Scores | Basic | `filter` with a simple callback |
| 23 | Greet Everyone | Basic | `forEach` that builds a result |
| 24 | Predict the Line | Basic | predicting `push`, `pop`, `shift`, `unshift`, `splice` by hand |
| 25 | Cut Out a Section | Basic | `splice` removes and returns |
| 26 | Insert in the Middle | Basic | `splice` inserts |
| 27 | Fix the Off-by-One | Basic | `<` against `<=`, reading past the end |
| 28 | Fix the Shared Array | Basic | aliasing against a real copy |
| 29 | Same List? | Basic | comparing arrays element by element |
| 30 | Title Case | Basic | `split`, `map`, string slicing and `join` together |
| 31 | Top Student | Intermediate | index of the largest, parallel arrays |
| 32 | Remove Duplicates | Intermediate | building a result with `includes` |
| 33 | Running Totals | Intermediate | accumulating while building an array |
| 34 | Neighbour Differences | Intermediate | pairs at `index` and `index + 1` |
| 35 | Last N Items | Intermediate | `slice` with a negative start and its edge cases |
| 36 | Interleave | Intermediate | two lists of different lengths |
| 37 | Smallest and Largest Together | Intermediate | one pass instead of two, returning a pair |
| 38 | Remove Every Match | Intermediate | removing while looping, backwards |
| 39 | Trimmed Average | Intermediate | copy, `indexOf`, `splice` and sum combined |
| 40 | Clean the List | Intermediate | `split`, `map`, `filter` chained |
| 41 | Reverse by Swapping | Medium | in-place swaps from both ends |
| 42 | Grade Report | Medium | parallel arrays, average, building text |
| 43 | Digit Counts | Medium | using a value as an index |
| 44 | Missing Number | Medium | a formula against a sum of the array |
| 45 | Longest Run | Medium | a streak counter that resets |
| 46 | Best Profit | Medium | best-so-far with a running minimum |
| 47 | Mountain Check | Medium | scanning in two phases |
| 48 | Pascal Row | Medium | building each row from the previous row |
| 49 | Last Survivor | Medium | `splice` with a wrap-around index |
| 50 | Plus One | Medium | carrying through an array of digits |

## Problems

### Problem 01: First Locker

- **Difficulty:** Beginner
- **Concepts:** array, index 0, reading an element
- **Problem description:** Fill in `firstItem` so that it hands back the first element of an array. Remember the locker rule: the first slot is number 0, not 1.
- **Input:** `items`, an array with at least one element.
- **Output:** the element stored at index 0.
- **Constraints:** `items` is never empty. The elements can be numbers, strings or booleans.
- **Example:**

  ```text
  Input:  firstItem(['red', 'green', 'blue'])
  Output: red
  Input:  firstItem([42])
  Output: 42
  ```

- **Explanation:** In the first call the slots are 0: `'red'`, 1: `'green'`, 2: `'blue'`, so slot 0 holds `'red'`. An array with one element has only slot 0.
- **Hints:**
  - **Hint 1:** Square brackets after the array's name read one slot.
  - **Hint 2:** The number inside the brackets is the index, and the first index is 0.
  - **Hint 3:** `return items[0];`
- **Starter code:**

  ```js
  function firstItem(items) {
    // TODO: return the element at index 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: How Many Items

- **Difficulty:** Beginner
- **Concepts:** `length`
- **Problem description:** Fill in `countItems` so that it tells how many elements an array holds. The array stores this fact itself, so you do not need a loop.
- **Input:** `items`, an array (possibly empty).
- **Output:** the number of elements.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  countItems(['a', 'b', 'c'])
  Output: 3
  Input:  countItems([])
  Output: 0
  ```

- **Explanation:** Three elements give 3, and an empty array holds none. Note that the last index of the first array is 2, one less than the count.
- **Hints:**
  - **Hint 1:** Look at the array's properties in the lesson (section D2).
  - **Hint 2:** The property is called `length` and is written after a dot.
  - **Hint 3:** `length` has no parentheses, because it is a stored fact and not an action.
- **Starter code:**

  ```js
  function countItems(items) {
    // TODO: return how many elements there are
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Last Item

- **Difficulty:** Beginner
- **Concepts:** `length`, last index is `length - 1`
- **Problem description:** Fill in `lastItem` so that it hands back the last element of an array. The array's length is not the index of its last element, so you will need a small calculation.
- **Input:** `items`, an array with at least one element.
- **Output:** the last element.
- **Constraints:** `items` is never empty.
- **Example:**

  ```text
  Input:  lastItem([10, 20, 30])
  Output: 30
  Input:  lastItem(['only'])
  Output: only
  ```

- **Explanation:** `[10, 20, 30]` has length 3 and indexes 0, 1, 2, so the last element is at index `3 - 1 = 2`. In a one-element array the last index is `1 - 1 = 0`, which is also the first.
- **Hints:**
  - **Hint 1:** Count the slots of `[10, 20, 30]` and compare with the length.
  - **Hint 2:** An expression is allowed inside the square brackets.
  - **Hint 3:** The index is `items.length - 1`.
- **Starter code:**

  ```js
  function lastItem(items) {
    // TODO: return the last element
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Replace One Item

- **Difficulty:** Beginner
- **Concepts:** assignment to an index, changing an array in place
- **Problem description:** Fill in `replaceAt` so that the slot at `index` holds `newValue` afterwards. The function changes the array it was given and returns nothing. This works because the function receives the caller's array itself, not a copy of its contents.
- **Input:** `items`, an array; `index`, a valid index; `newValue`, the value to store.
- **Output:** nothing is returned. The array passed in has been changed.
- **Constraints:** `0 <= index < items.length`.
- **Example:**

  ```text
  Input:  const fruits = ['apple', 'pear', 'plum'];
          replaceAt(fruits, 1, 'fig');
  Output: fruits is now ['apple', 'fig', 'plum']
  Input:  const numbers = [5];
          replaceAt(numbers, 0, 9);
  Output: numbers is now [9]
  ```

- **Explanation:** Slot 1 of `fruits` held `'pear'`; it now holds `'fig'` and the other slots are untouched. Because `fruits` and the parameter `items` are two names for one array, the caller sees the change.
- **Hints:**
  - **Hint 1:** You have already read a slot with `items[index]`. Putting that on the left of `=` writes to the slot.
  - **Hint 2:** This is the same idea as `score = 10;`, except the "box" is a slot.
  - **Hint 3:** One line: `items[index] = newValue;`. No `return` is needed.
- **Starter code:**

  ```js
  function replaceAt(items, index, newValue) {
    // TODO: store newValue in the slot at index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Add to the End

- **Difficulty:** Beginner
- **Concepts:** `push`, return value of `push`
- **Problem description:** Fill in `addToEnd` so that it adds `item` after the last element of `items` (changing `items`) and hands back how many elements the array holds now. The method `push` does both jobs.
- **Input:** `items`, an array; `item`, the value to add.
- **Output:** the new number of elements. The array has also been changed.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const shelf = ['atlas', 'novel'];
          addToEnd(shelf, 'poems')
  Output: 3   (and shelf is now ['atlas', 'novel', 'poems'])
  Input:  const empty = [];
          addToEnd(empty, 'first')
  Output: 1   (and empty is now ['first'])
  ```

- **Explanation:** The shelf grows from 2 books to 3, and the new one sits at index 2. Adding to an empty array gives a length of 1.
- **Hints:**
  - **Hint 1:** Which method adds at the end? Look at the table in section D3 of the lesson.
  - **Hint 2:** It is called with a dot: `items.push(...)`.
  - **Hint 3:** `push` already returns the new length, so you can return its result directly.
- **Starter code:**

  ```js
  function addToEnd(items, item) {
    // TODO: add item at the end and return the new length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Take From the End

- **Difficulty:** Beginner
- **Concepts:** `pop`, return value of `pop`
- **Problem description:** Fill in `takeFromEnd` so that it removes the last element of an array and hands that element back. This is what "take the top plate off a stack" looks like in code. The array gets one element shorter.
- **Input:** `items`, an array (possibly empty).
- **Output:** the element that was removed, or `undefined` if the array was empty. The array has been changed.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const plates = ['a', 'b', 'c'];
          takeFromEnd(plates)
  Output: c   (and plates is now ['a', 'b'])
  Input:  const none = [];
          takeFromEnd(none)
  Output: undefined   (and none is still [])
  ```

- **Explanation:** The last plate, `'c'`, is removed and given back, leaving two plates. An empty array has nothing to remove, so the answer is `undefined` and nothing changes.
- **Hints:**
  - **Hint 1:** Check the table in section D3 for the method that removes from the end.
  - **Hint 2:** That method is `pop`, and it needs no arguments.
  - **Hint 3:** `pop()` already hands back the removed element, so return its result.
- **Starter code:**

  ```js
  function takeFromEnd(items) {
    // TODO: remove the last element and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Cut in Line

- **Difficulty:** Beginner
- **Concepts:** `unshift`
- **Problem description:** A line of people is stored in an array, with the front of the line at index 0. Fill in `cutInLine` so that a new person joins at the very front. The function changes the array and returns nothing.
- **Input:** `line`, an array of names; `name`, the person who joins.
- **Output:** nothing is returned. `line` has been changed.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const line = ['Ben', 'Cy'];
          cutInLine(line, 'Ana');
  Output: line is now ['Ana', 'Ben', 'Cy']
  Input:  const empty = [];
          cutInLine(empty, 'Zed');
  Output: empty is now ['Zed']
  ```

- **Explanation:** `'Ana'` goes to index 0 and everybody else moves one place back. In an empty line the new person is simply the only one.
- **Hints:**
  - **Hint 1:** `push` adds at the end. Is there a sibling method that adds at the front?
  - **Hint 2:** It is called `unshift`.
  - **Hint 3:** One line: `line.unshift(name);`.
- **Starter code:**

  ```js
  function cutInLine(line, name) {
    // TODO: add name at the front of line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Serve the First

- **Difficulty:** Beginner
- **Concepts:** `shift`, return value of `shift`
- **Problem description:** At a counter, the person at the front of the line (index 0) is served next. Fill in `serveFirst` so that it removes the first element of the array and hands it back.
- **Input:** `line`, an array of names (possibly empty).
- **Output:** the removed first element, or `undefined` if the line was empty. The array has been changed.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const line = ['Ana', 'Ben', 'Cy'];
          serveFirst(line)
  Output: Ana   (and line is now ['Ben', 'Cy'])
  Input:  const solo = ['Dee'];
          serveFirst(solo)
  Output: Dee   (and solo is now [])
  ```

- **Explanation:** `'Ana'` leaves, and `'Ben'` and `'Cy'` each move one place forward, so `'Ben'` is now at index 0.
- **Hints:**
  - **Hint 1:** Which method removes from the front of an array?
  - **Hint 2:** It is called `shift`, the front-door twin of `pop`.
  - **Hint 3:** Return the value that `line.shift()` gives back.
- **Starter code:**

  ```js
  function serveFirst(line) {
    // TODO: remove the first element and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Join With Commas

- **Difficulty:** Beginner
- **Concepts:** `join`, array to string
- **Problem description:** Fill in `joinWithCommas` so that it turns an array of words into one string, with a comma and a space between neighbouring words (and nothing before the first or after the last). The method `join` does this in one call.
- **Input:** `words`, an array of strings (possibly empty).
- **Output:** one string.
- **Constraints:** none beyond being an array of strings.
- **Example:**

  ```text
  Input:  joinWithCommas(['red', 'green', 'blue'])
  Output: red, green, blue
  Input:  joinWithCommas([])
  Output: (an empty string)
  ```

- **Explanation:** The separator `', '` goes between the three words, so there are two separators. An array with no elements gives the empty string.
- **Hints:**
  - **Hint 1:** The method name is a verb meaning "glue together".
  - **Hint 2:** `join` takes the separator text as its argument.
  - **Hint 3:** The separator is a comma followed by a space, written as `', '`.
- **Starter code:**

  ```js
  function joinWithCommas(words) {
    // TODO: return the words as one string separated by ', '
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Split a Sentence

- **Difficulty:** Beginner
- **Concepts:** `split`, string to array
- **Problem description:** Fill in `splitIntoWords` so that it cuts a sentence into an array of its words. The words are separated by single spaces. `split` is a method of **strings** (not arrays) and goes in the opposite direction to `join`.
- **Input:** `sentence`, a string of words separated by single spaces.
- **Output:** an array of the words, in order.
- **Constraints:** the sentence has at least one character, no leading or trailing spaces, and no double spaces.
- **Example:**

  ```text
  Input:  splitIntoWords('the quick brown fox')
  Output: ['the', 'quick', 'brown', 'fox']
  Input:  splitIntoWords('hello')
  Output: ['hello']
  ```

- **Explanation:** The text is cut at each of the three spaces, giving four words. A sentence with no spaces is one word, so the array has a single element.
- **Hints:**
  - **Hint 1:** You call the method on the string: `sentence.something(...)`.
  - **Hint 2:** The method is `split`, and its argument is the text to cut at.
  - **Hint 3:** The text to cut at is a single space, `' '`.
- **Starter code:**

  ```js
  function splitIntoWords(sentence) {
    // TODO: return the words of the sentence as an array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Is It on the List

- **Difficulty:** Beginner
- **Concepts:** `includes`, boolean result
- **Problem description:** A guest list is an array of names. Fill in `isOnList` so that it answers "is this name on the list?" with `true` or `false`. The comparison is exact, so capital letters matter.
- **Input:** `guestList`, an array of strings; `name`, a string.
- **Output:** `true` if some element equals `name`, otherwise `false`.
- **Constraints:** none beyond the types above.
- **Example:**

  ```text
  Input:  isOnList(['Ana', 'Ben', 'Cy'], 'Ben')
  Output: true
  Input:  isOnList(['Ana', 'Ben', 'Cy'], 'ben')
  Output: false
  ```

- **Explanation:** `'Ben'` is one of the elements. `'ben'` starts with a small `b`, which is a different character, so no element matches.
- **Hints:**
  - **Hint 1:** You want a yes-or-no answer, not a position.
  - **Hint 2:** One array method answers exactly that question.
  - **Hint 3:** `guestList.includes(name)` gives `true` or `false`.
- **Starter code:**

  ```js
  function isOnList(guestList, name) {
    // TODO: return true if name is in guestList, otherwise false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Where Is It

- **Difficulty:** Beginner
- **Concepts:** `indexOf`, the `-1` answer
- **Problem description:** Fill in `positionOf` so that it returns the index of the **first** element equal to `target`, or `-1` when there is none. The value `-1` is used because it can never be a real index.
- **Input:** `items`, an array; `target`, the value to look for.
- **Output:** the index of the first match, or `-1`.
- **Constraints:** none beyond the types above. Matching is strict (`===`), so `5` and `'5'` are different.
- **Example:**

  ```text
  Input:  positionOf(['a', 'b', 'c', 'b'], 'b')
  Output: 1
  Input:  positionOf(['a', 'b', 'c'], 'z')
  Output: -1
  ```

- **Explanation:** `'b'` appears at indexes 1 and 3, and the first one wins. `'z'` appears nowhere.
- **Hints:**
  - **Hint 1:** The answer is a position, so look at the "returns" column of the method table.
  - **Hint 2:** The method is `indexOf`.
  - **Hint 3:** `indexOf` already gives `-1` for "not found", so return its result unchanged.
- **Starter code:**

  ```js
  function positionOf(items, target) {
    // TODO: return the index of the first match, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Add Up the Numbers

- **Difficulty:** Beginner
- **Concepts:** index loop, accumulator, sum
- **Problem description:** Fill in `sumOfNumbers` so that it returns the total of all numbers in an array. Use a loop and an accumulator: a variable that starts at 0 and grows as you visit each element.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** the sum of all elements.
- **Constraints:** the numbers are whole numbers, possibly negative. The sum of an empty array is 0.
- **Example:**

  ```text
  Input:  sumOfNumbers([3, 5, 10])
  Output: 18
  Input:  sumOfNumbers([])
  Output: 0
  ```

- **Explanation:** `0 + 3 = 3`, then `3 + 5 = 8`, then `8 + 10 = 18`. With no elements the loop never runs, so the answer is still the starting 0.
- **Hints:**
  - **Hint 1:** Imagine adding the numbers on a calculator, one at a time. What is on the display before you press anything?
  - **Hint 2:** Create `let total = 0;`, then visit every element and add it to `total`.
  - **Hint 3:** `for (let index = 0; index < numbers.length; index++) { total = total + numbers[index]; }`, then `return total;`.
- **Starter code:**

  ```js
  function sumOfNumbers(numbers) {
    // TODO: add up every element and return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Total Letters

- **Difficulty:** Beginner
- **Concepts:** `for...of`, array of strings, string `length`
- **Problem description:** Fill in `totalLetters` so that it returns the combined number of characters in all the words of an array. Use `for...of`, which hands you each word directly because you do not need positions here.
- **Input:** `words`, an array of strings (possibly empty).
- **Output:** the total number of characters.
- **Constraints:** none beyond the types above.
- **Example:**

  ```text
  Input:  totalLetters(['cat', 'horse'])
  Output: 8
  Input:  totalLetters([])
  Output: 0
  ```

- **Explanation:** `'cat'` has 3 characters and `'horse'` has 5, so `3 + 5 = 8`.
- **Hints:**
  - **Hint 1:** This is the sum pattern again, but each step adds a string's length instead of the element itself.
  - **Hint 2:** `for (const word of words) { ... }` gives one word per pass, and `word.length` is its size.
  - **Hint 3:** `total = total + word.length;` inside the loop, starting from `let total = 0;`.
- **Starter code:**

  ```js
  function totalLetters(words) {
    // TODO: return the total number of characters in all the words
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Average Score

- **Difficulty:** Beginner
- **Concepts:** sum, `length`, empty array
- **Problem description:** Fill in `averageScore` so that it returns the average (the sum divided by how many there are) of an array of scores. If the array is empty, return 0 instead of dividing by zero.
- **Input:** `scores`, an array of numbers (possibly empty).
- **Output:** the average as a number, or 0 for an empty array.
- **Constraints:** the examples use values whose averages are exact in JavaScript (whole numbers and halves).
- **Example:**

  ```text
  Input:  averageScore([80, 90, 100])
  Output: 90
  Input:  averageScore([1, 2])
  Output: 1.5
  Input:  averageScore([])
  Output: 0
  ```

- **Explanation:** `80 + 90 + 100 = 270`, and `270 / 3 = 90`. For `[1, 2]`, `3 / 2 = 1.5`. An empty array would give `0 / 0`, which is `NaN`, so it needs its own answer.
- **Hints:**
  - **Hint 1:** You need two facts about the array: the total and the count.
  - **Hint 2:** Check for the empty array first and return early.
  - **Hint 3:** `if (scores.length === 0) { return 0; }`, then sum in a loop and return `total / scores.length`.
- **Starter code:**

  ```js
  function averageScore(scores) {
    // TODO: return the average, or 0 when scores is empty
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Largest Number

- **Difficulty:** Beginner
- **Concepts:** largest-so-far pattern, starting from the first element
- **Problem description:** Fill in `largestNumber` so that it returns the biggest number in an array. Keep a variable called `largest` that holds the biggest number seen so far, and update it whenever a bigger one turns up. Start it from the **first element**, not from 0, so that lists of negative numbers work too.
- **Input:** `numbers`, an array of numbers with at least one element.
- **Output:** the largest element.
- **Constraints:** the array is never empty.
- **Example:**

  ```text
  Input:  largestNumber([3, 9, 4])
  Output: 9
  Input:  largestNumber([-5, -2, -9])
  Output: -2
  ```

- **Explanation:** In the first array 9 beats 3 and 4. In the second every number is below 0, so starting from 0 would wrongly give 0; starting from the first element gives the correct `-2`.
- **Hints:**
  - **Hint 1:** Picture a podium. The first element stands on it before the contest starts.
  - **Hint 2:** Loop over the **remaining** elements, comparing each with the one on the podium.
  - **Hint 3:** `let largest = numbers[0];`, then an index loop from 1 with `if (numbers[index] > largest) { largest = numbers[index]; }`.
- **Starter code:**

  ```js
  function largestNumber(numbers) {
    // TODO: return the largest element
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: First Three

- **Difficulty:** Beginner
- **Concepts:** `slice`, new array, original unchanged
- **Problem description:** A leaderboard is an array sorted from best to worst. Fill in `firstThree` so that it returns a **new** array holding the first three elements (the podium). If the array has fewer than three elements, return all of them. The original array must stay as it was.
- **Input:** `items`, an array (possibly empty).
- **Output:** a new array of at most three elements.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  firstThree(['a', 'b', 'c', 'd', 'e'])
  Output: ['a', 'b', 'c']
  Input:  firstThree(['x', 'y'])
  Output: ['x', 'y']
  ```

- **Explanation:** `slice(0, 3)` copies indexes 0, 1 and 2 and stops before index 3. When the array is shorter, `slice` stops at the end without complaining.
- **Hints:**
  - **Hint 1:** You want a section of the array as a new array, and the original must not change.
  - **Hint 2:** `slice(start, end)` stops **before** `end`.
  - **Hint 3:** Start at 0 and stop before 3.
- **Starter code:**

  ```js
  function firstThree(items) {
    // TODO: return a new array with the first three elements
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Combine Two Lists

- **Difficulty:** Beginner
- **Concepts:** `concat`, methods that leave arrays alone
- **Problem description:** Fill in `combineLists` so that it returns a new array containing all the elements of `first` followed by all the elements of `second`. Neither input array may change.
- **Input:** `first` and `second`, two arrays (possibly empty).
- **Output:** a new array of length `first.length + second.length`.
- **Constraints:** none beyond being arrays.
- **Example:**

  ```text
  Input:  combineLists([1, 2], [3])
  Output: [1, 2, 3]
  Input:  combineLists([], ['a', 'b'])
  Output: ['a', 'b']
  ```

- **Explanation:** The elements of `first` come first, in order, and the elements of `second` follow. Afterwards `first` is still `[1, 2]` and `second` is still `[3]`.
- **Hints:**
  - **Hint 1:** Use a method that builds a new array and leaves the originals alone, not one that pushes into an existing array.
  - **Hint 2:** The method is `concat`, called on the array that should come first.
  - **Hint 3:** `first.concat(second)`.
- **Starter code:**

  ```js
  function combineLists(first, second) {
    // TODO: return a new array: all of first, then all of second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Reversed Copy

- **Difficulty:** Beginner
- **Concepts:** `reverse`, copy before changing, `slice()`
- **Problem description:** Fill in `reversedCopy` so that it returns a new array with the elements in the opposite order and leaves the original array exactly as it was. Careful: the method `reverse` flips the array it is called on, so calling it directly on `items` would damage the caller's array.
- **Input:** `items`, an array (possibly empty).
- **Output:** a new array in reverse order. `items` is unchanged.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const original = [1, 2, 3];
          reversedCopy(original)
  Output: [3, 2, 1]   (and original is still [1, 2, 3])
  Input:  reversedCopy([])
  Output: []
  ```

- **Explanation:** The result is `[3, 2, 1]`, but the test also checks that `original` was not flipped.
- **Hints:**
  - **Hint 1:** Make a separate copy of the array first. Which method copies?
  - **Hint 2:** `items.slice()` with no arguments is a full copy.
  - **Hint 3:** Flip the copy: `items.slice().reverse()`.
- **Starter code:**

  ```js
  function reversedCopy(items) {
    // TODO: return a reversed copy, leaving items unchanged
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Flip in Place

- **Difficulty:** Beginner
- **Concepts:** `reverse` changes the array, no return value
- **Problem description:** The opposite of Problem 19. Fill in `flipInPlace` so that the array **you were given** ends up in reverse order. The function returns nothing; the caller's array is what changes. Compare the two problems: one builds a new array, the other changes the old one.
- **Input:** `items`, an array (possibly empty).
- **Output:** nothing is returned. `items` is now reversed.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const row = ['a', 'b', 'c'];
          flipInPlace(row);
  Output: row is now ['c', 'b', 'a']
  Input:  const empty = [];
          flipInPlace(empty);
  Output: empty is still []
  ```

- **Explanation:** `reverse` rearranges the very array it is called on, which is exactly what is wanted here, so no copy is needed.
- **Hints:**
  - **Hint 1:** Which of the two families of methods do you need this time?
  - **Hint 2:** `reverse` changes the array it is called on.
  - **Hint 3:** One line: `items.reverse();`. Do not return anything.
- **Starter code:**

  ```js
  function flipInPlace(items) {
    // TODO: reverse items itself
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Double Everything

- **Difficulty:** Basic
- **Concepts:** `map`, arrow-function callback, new array of the same length
- **Problem description:** Fill in `doubleAll` so that it returns a new array in which every number is twice the matching number of the input. Use `map` with a small arrow function: `map` runs the function on every element and collects the results. The input array must not change.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** a new array of the same length.
- **Constraints:** none beyond being an array of numbers.
- **Example:**

  ```text
  Input:  doubleAll([1, 2, 3])
  Output: [2, 4, 6]
  Input:  doubleAll([])
  Output: []
  ```

- **Explanation:** The callback receives 1, 2 and 3 in turn and hands back 2, 4 and 6. An empty array has no elements, so the callback never runs and the result is empty.
- **Hints:**
  - **Hint 1:** The output has exactly as many elements as the input, each one made from the matching input element.
  - **Hint 2:** That is the job of `map`. Its callback takes one element and returns the new value for that slot.
  - **Hint 3:** `numbers.map((number) => number * 2)`.
- **Starter code:**

  ```js
  function doubleAll(numbers) {
    // TODO: return a new array with every number doubled
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Passing Scores

- **Difficulty:** Basic
- **Concepts:** `filter`, callback that returns `true` or `false`
- **Problem description:** Fill in `passingScores` so that it returns a new array with only the scores that are **at least** `passMark`, in their original order. Use `filter`: its callback returns `true` for an element to keep and `false` for one to drop.
- **Input:** `scores`, an array of numbers (possibly empty); `passMark`, a number.
- **Output:** a new array that is the same length or shorter.
- **Constraints:** a score equal to the pass mark passes.
- **Example:**

  ```text
  Input:  passingScores([55, 72, 40, 90], 50)
  Output: [55, 72, 90]
  Input:  passingScores([10, 20], 50)
  Output: []
  ```

- **Explanation:** 55, 72 and 90 are at least 50 and are kept. 40 is dropped. In the second call nothing passes, so the result is empty.
- **Hints:**
  - **Hint 1:** Some elements stay and some go, so the result may be shorter. Which of `map` and `filter` allows that?
  - **Hint 2:** The callback should return a yes-or-no answer about one score.
  - **Hint 3:** `scores.filter((score) => score >= passMark)`.
- **Starter code:**

  ```js
  function passingScores(scores, passMark) {
    // TODO: return the scores that are at least passMark
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Greet Everyone

- **Difficulty:** Basic
- **Concepts:** `forEach`, building a result array alongside
- **Problem description:** Fill in `greetEveryone` so that it returns an array of greetings, one per name, each in the form `Hello, NAME!`. Practise `forEach` here: it runs a callback for every element but **returns nothing itself**, so you need an empty array of your own to collect the greetings in. (`map` could do this in one line; the point of this problem is to see what `forEach` does and does not give back.)
- **Input:** `names`, an array of strings (possibly empty).
- **Output:** a new array of greeting strings, in the same order.
- **Constraints:** none beyond being an array of strings.
- **Example:**

  ```text
  Input:  greetEveryone(['Ana', 'Ben'])
  Output: ['Hello, Ana!', 'Hello, Ben!']
  Input:  greetEveryone([])
  Output: []
  ```

- **Explanation:** Each name is placed into the pattern `Hello, ` + name + `!`. With no names, nothing is pushed and the empty result array is returned.
- **Hints:**
  - **Hint 1:** Create `const greetings = [];` before the loop.
  - **Hint 2:** Inside the callback of `forEach`, push one greeting per name.
  - **Hint 3:** `names.forEach((name) => { greetings.push('Hello, ' + name + '!'); });` and then `return greetings;`.
- **Starter code:**

  ```js
  function greetEveryone(names) {
    // TODO: use forEach to build and return an array of greetings
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Predict the Line

- **Difficulty:** Basic
- **Concepts:** `push`, `pop`, `shift`, `unshift`, `splice`; tracing an array by hand
- **Problem description:** This is a predict-then-implement problem. A line of people starts as `['Mia', 'Noah', 'Owen']`. These five things happen **in this order**: (1) `unshift('Zoe')`, (2) `pop()`, (3) `push('Quinn')`, (4) `shift()`, (5) `splice(1, 0, 'Rae')`. Do **not** run anything yet. Write the array on paper after every step, then fill in `predictLine` so that it returns your predicted final array as an array literal. Afterwards, run the five steps in a scratch file to check yourself.
- **Input:** none.
- **Output:** an array holding the final line, front first.
- **Constraints:** each step acts on the result of the previous one.
- **Example:**

  ```text
  Input:  a line ['a', 'b'] with these steps: push('c'), shift()
  Output: ['b', 'c']
  ```

- **Explanation:** `push('c')` makes `['a', 'b', 'c']`, then `shift()` removes `'a'` from the front, leaving `['b', 'c']`. Your own five steps use the same method of tracing: re-write the whole array after each step.
- **Hints:**
  - **Hint 1:** Make a table with one row per step and the full array in each row.
  - **Hint 2:** `unshift` and `shift` work at the front; `push` and `pop` at the end. `splice(1, 0, 'Rae')` removes nothing and inserts `'Rae'` at index 1.
  - **Hint 3:** After step 1 the line is `['Zoe', 'Mia', 'Noah', 'Owen']`. Continue from there.
- **Starter code:**

  ```js
  function predictLine() {
    // TODO: trace the five steps on paper, then return the final array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Cut Out a Section

- **Difficulty:** Basic
- **Concepts:** `splice` as removal, return value of `splice`
- **Problem description:** Fill in `cutOut` so that it removes `count` elements from `items`, starting at index `start`, and hands back the removed elements as an array. The array you were given shrinks. This is the "cut and keep the pieces" operation: it changes the array **and** returns something.
- **Input:** `items`, an array; `start`, the index of the first element to remove; `count`, how many to remove.
- **Output:** a new array of the removed elements. `items` has been changed.
- **Constraints:** `0 <= start <= items.length` and `0 <= count <= items.length - start`.
- **Example:**

  ```text
  Input:  const letters = ['a', 'b', 'c', 'd', 'e'];
          cutOut(letters, 1, 2)
  Output: ['b', 'c']   (and letters is now ['a', 'd', 'e'])
  Input:  const numbers = [1, 2];
          cutOut(numbers, 0, 0)
  Output: []   (and numbers is still [1, 2])
  ```

- **Explanation:** Two elements starting at index 1 are `'b'` and `'c'`. They leave the array and come back as the result. Cutting zero elements removes nothing and returns an empty array.
- **Hints:**
  - **Hint 1:** Do not confuse the two look-alikes. Which one changes the array it is called on?
  - **Hint 2:** `splice(start, deleteCount)` removes elements and returns them.
  - **Hint 3:** `return items.splice(start, count);`.
- **Starter code:**

  ```js
  function cutOut(items, start, count) {
    // TODO: remove count elements from index start and return them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Insert in the Middle

- **Difficulty:** Basic
- **Concepts:** `splice` as insertion, deleting nothing
- **Problem description:** Fill in `insertAt` so that `item` ends up at position `index` of `items`, with every element that was at `index` or later moving one place towards the end. The function changes the array it was given and returns nothing. `splice` can insert when you ask it to delete zero elements.
- **Input:** `items`, an array; `index`, the position the new element should occupy; `item`, the value to insert.
- **Output:** nothing is returned. `items` has one more element.
- **Constraints:** `0 <= index <= items.length`. An `index` equal to the length means "add at the end".
- **Example:**

  ```text
  Input:  const letters = ['a', 'c', 'd'];
          insertAt(letters, 1, 'b');
  Output: letters is now ['a', 'b', 'c', 'd']
  Input:  const numbers = [1, 2];
          insertAt(numbers, 2, 3);
  Output: numbers is now [1, 2, 3]
  ```

- **Explanation:** `'b'` goes to index 1, and `'c'` and `'d'` slide back. In the second call the index equals the length, so the new element lands after the last one.
- **Hints:**
  - **Hint 1:** Look at the third row of the `splice` table in the lesson (section D4).
  - **Hint 2:** The arguments of `splice` are the position, how many to delete, and then what to insert.
  - **Hint 3:** Delete zero: `items.splice(index, 0, item);`.
- **Starter code:**

  ```js
  function insertAt(items, index, item) {
    // TODO: insert item so that it ends up at position index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Fix the Off-by-One

- **Difficulty:** Basic
- **Concepts:** reading past the end, `<` against `<=`, `undefined` and `NaN`
- **Problem description:** A classmate wrote `fixedSum` to add up an array of numbers, but `fixedSum([10, 20, 30])` returns `NaN` instead of `60`. Find the bug and fix the function. The loop condition is allowed to change, but the function must still use a loop and still start `total` at 0.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** the sum of the elements, with `0` for an empty array.
- **Constraints:** do not use any method to do the summing for you.
- **Example:**

  ```text
  Input:  fixedSum([10, 20, 30])
  Output: 60
  Input:  fixedSum([])
  Output: 0
  ```

- **Explanation:** The three elements add up to 60. With the buggy code the loop makes one extra pass with `index` equal to 3, reads the nonexistent slot (`undefined`) and `60 + undefined` is `NaN`. An empty array has the same trouble on its single extra pass.
- **Hints:**
  - **Hint 1:** The last index of a three-element array is 2. What does the loop do when `index` is 3?
  - **Hint 2:** The array's length is 3, but there is no slot 3.
  - **Hint 3:** The loop should run while `index < numbers.length`, not `<=`.
- **Starter code:**

  ```js
  function fixedSum(numbers) {
    let total = 0;
    // TODO: this loop makes one pass too many; fix its condition
    for (let index = 0; index <= numbers.length; index++) {
      total = total + numbers[index];
    }
    return total;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Fix the Shared Array

- **Difficulty:** Basic
- **Concepts:** aliasing, `slice()` as a copy
- **Problem description:** `makeBackup` should return a backup of an array: a separate array with the same contents, so that later changes to the original do not show up in the backup (and the reverse). The starter code looks right but is broken, because `const backup = items;` copies only the reference. Fix it.
- **Input:** `items`, an array (possibly empty).
- **Output:** a new array with the same elements.
- **Constraints:** the elements are numbers or strings, so a copy of the row of slots is a full copy.
- **Example:**

  ```text
  Input:  const scores = [50, 60];
          const backup = makeBackup(scores);
          scores.push(70);
  Output: backup is still [50, 60]   (scores is [50, 60, 70])
  Input:  makeBackup([])
  Output: []
  ```

- **Explanation:** After a correct copy there are two arrays. The `push` changes only `scores`. With the broken code there would be one array with two names, and `backup` would show `[50, 60, 70]`.
- **Hints:**
  - **Hint 1:** Draw `scores` and `backup` with arrows to the array(s). How many arrays does the broken code leave?
  - **Hint 2:** You need a method that returns a new array with the same elements.
  - **Hint 3:** `items.slice()`.
- **Starter code:**

  ```js
  function makeBackup(items) {
    // TODO: this returns the very same array; return a separate copy instead
    const backup = items;
    return backup;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Same List?

- **Difficulty:** Basic
- **Concepts:** comparing arrays by content, early return
- **Problem description:** Two arrays with the same elements in the same order are different arrays, so `===` says `false`. Fill in `sameList` so that it returns `true` when the two arrays have the **same length** and **equal elements at every position**, otherwise `false`. Compare the elements yourself with a loop, and do not use `===` on the arrays.
- **Input:** `first` and `second`, arrays of numbers or strings (possibly empty).
- **Output:** `true` or `false`.
- **Constraints:** order matters: `[1, 2]` and `[2, 1]` are different.
- **Example:**

  ```text
  Input:  sameList([1, 2, 3], [1, 2, 3])
  Output: true
  Input:  sameList([1, 2, 3], [1, 3, 2])
  Output: false
  Input:  sameList([], [])
  Output: true
  ```

- **Explanation:** In the first call every position matches. In the second, index 1 holds 2 in one array and 3 in the other. Two empty arrays have no positions to disagree about.
- **Hints:**
  - **Hint 1:** If the lengths differ, you already know the answer.
  - **Hint 2:** Otherwise visit each index and compare `first[index]` with `second[index]`. One mismatch settles it.
  - **Hint 3:** `if (first.length !== second.length) { return false; }`, then a loop that returns `false` on the first mismatch, and `return true;` after the loop.
- **Starter code:**

  ```js
  function sameList(first, second) {
    // TODO: return true if both arrays hold the same elements in the same order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Title Case

- **Difficulty:** Basic
- **Concepts:** `split`, `map`, string indexing and `slice`, `join`
- **Problem description:** Fill in `titleCase` so that every word of a sentence starts with a capital letter. Split the sentence into an array of words, change each word with `map`, and join the words back with single spaces. The rest of each word stays as it is. (For one word: its first character in capitals plus everything after the first character.)
- **Input:** `sentence`, words separated by single spaces.
- **Output:** the sentence with each word's first letter in upper case.
- **Constraints:** the sentence has at least one character, and no leading, trailing or double spaces, so every word has at least one character.
- **Example:**

  ```text
  Input:  titleCase('the quick brown fox')
  Output: The Quick Brown Fox
  Input:  titleCase('hello')
  Output: Hello
  ```

- **Explanation:** Splitting gives four words. `'the'` becomes `'T'` + `'he'`, and so on for the others. Joining with spaces restores the sentence.
- **Hints:**
  - **Hint 1:** Break it into three steps: text to array, change each element, array to text.
  - **Hint 2:** For one word, `word[0].toUpperCase()` is the capital first letter and `word.slice(1)` is everything after it.
  - **Hint 3:** `sentence.split(' ').map((word) => ...).join(' ')`.
- **Starter code:**

  ```js
  function titleCase(sentence) {
    // TODO: capitalise the first letter of every word
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Top Student

- **Difficulty:** Intermediate
- **Concepts:** parallel arrays, tracking the index of the best element
- **Problem description:** A teacher keeps two arrays of the same length: `names[i]` is a student and `scores[i]` is that student's score. They are **parallel arrays**: position `i` in both belongs to the same person. Fill in `topStudent` so that it returns the name of the student with the highest score. If two students tie, the one who appears first wins. Remember the **index** of the best score so far: it finds the name too.
- **Input:** `names`, an array of strings; `scores`, an array of numbers of the same length.
- **Output:** the name at the index of the highest score.
- **Constraints:** both arrays have the same length, at least 1.
- **Example:**

  ```text
  Input:  topStudent(['Ana', 'Ben', 'Cy'], [72, 95, 88])
  Output: Ben
  Input:  topStudent(['Ana', 'Ben'], [90, 90])
  Output: Ana
  ```

- **Explanation:** The highest score, 95, sits at index 1, and `names[1]` is `'Ben'`. In the tie, a later score must be strictly greater to replace the leader, so `'Ana'` stays.
- **Hints:**
  - **Hint 1:** Same pattern as "largest number", but what you keep is a position.
  - **Hint 2:** Start with `bestIndex = 0` and loop over the other indexes, comparing `scores[index]` with `scores[bestIndex]`.
  - **Hint 3:** Use `>` (not `>=`) so that ties keep the earlier student; finish with `return names[bestIndex];`.
- **Starter code:**

  ```js
  function topStudent(names, scores) {
    // TODO: return the name of the student with the highest score
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Remove Duplicates

- **Difficulty:** Intermediate
- **Concepts:** building a new array, `includes`, keeping first appearances
- **Problem description:** Fill in `removeDuplicates` so that it returns a new array that contains each distinct value of the input **once**, in the order in which each value first appeared. The input must not change. Build the result as you go: for each element, add it only if the result does not already contain it.
- **Input:** `items`, an array of numbers or strings (possibly empty).
- **Output:** a new array without repeats.
- **Constraints:** compare values with the strict equality that `includes` uses.
- **Example:**

  ```text
  Input:  removeDuplicates([3, 1, 3, 2, 1])
  Output: [3, 1, 2]
  Input:  removeDuplicates(['a', 'a', 'a'])
  Output: ['a']
  ```

- **Explanation:** 3 is new, 1 is new, the second 3 is already in the result, 2 is new, the second 1 is already there.
- **Hints:**
  - **Hint 1:** Start with an empty result array and decide for each element whether it belongs.
  - **Hint 2:** The question "is it already in the result?" is a yes-or-no method call.
  - **Hint 3:** `if (!result.includes(item)) { result.push(item); }` inside a `for...of` loop.
- **Starter code:**

  ```js
  function removeDuplicates(items) {
    // TODO: return a new array with each distinct value once, in first-seen order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Running Totals

- **Difficulty:** Intermediate
- **Concepts:** accumulator while building a new array
- **Problem description:** A running total (also called cumulative sum) at position `i` is the sum of all elements from index 0 up to and including `i`. Fill in `runningTotals` so that it returns the array of running totals. Think of a bank balance after each deposit. Do not add the whole prefix again for every position: keep one `total` and add one number per step.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** a new array of the same length.
- **Constraints:** the input must not change.
- **Example:**

  ```text
  Input:  runningTotals([1, 2, 3, 4])
  Output: [1, 3, 6, 10]
  Input:  runningTotals([])
  Output: []
  ```

- **Explanation:** `1`, then `1 + 2 = 3`, then `3 + 3 = 6`, then `6 + 4 = 10`. Each answer is the previous answer plus the current number.
- **Hints:**
  - **Hint 1:** What does the answer at position 2 have in common with the answer at position 1?
  - **Hint 2:** Keep `let total = 0;` and a result array; for each number, update `total` first.
  - **Hint 3:** `total = total + number; totals.push(total);` inside a loop.
- **Starter code:**

  ```js
  function runningTotals(numbers) {
    // TODO: return the running total after each element
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Neighbour Differences

- **Difficulty:** Intermediate
- **Concepts:** looking at `index` and `index - 1`, result one shorter than the input
- **Problem description:** Fill in `neighbourDifferences` so that it returns an array holding, for every pair of neighbouring elements, the later element minus the earlier one. The temperatures `[10, 14, 13]` change by `+4` and then `-1`. An array of `n` elements has `n - 1` neighbouring pairs.
- **Input:** `numbers`, an array of numbers (possibly empty or of length one).
- **Output:** a new array of length `numbers.length - 1`, or an empty array when there are fewer than two numbers.
- **Constraints:** the input must not change.
- **Example:**

  ```text
  Input:  neighbourDifferences([1, 4, 9, 16])
  Output: [3, 5, 7]
  Input:  neighbourDifferences([7])
  Output: []
  ```

- **Explanation:** `4 - 1 = 3`, `9 - 4 = 5`, `16 - 9 = 7`. One number has no neighbour, so there is nothing to report.
- **Hints:**
  - **Hint 1:** You need two positions at once, so an index loop is the right choice.
  - **Hint 2:** Start the loop at index 1, so that `index - 1` is always a real slot.
  - **Hint 3:** `differences.push(numbers[index] - numbers[index - 1]);`. For short arrays the loop simply does not run.
- **Starter code:**

  ```js
  function neighbourDifferences(numbers) {
    // TODO: return later-minus-earlier for each pair of neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Last N Items

- **Difficulty:** Intermediate
- **Concepts:** `slice` with a negative start, edge cases (zero, too many)
- **Problem description:** Fill in `lastN` so that it returns a new array of the last `count` elements of `items`. If `count` is larger than the array, return all the elements. If `count` is 0, return an empty array. A warning from the edge cases: `slice(-0)` is the same as `slice(0)`, which returns **everything**.
- **Input:** `items`, an array; `count`, a whole number, 0 or more.
- **Output:** a new array of at most `count` elements; `items` is unchanged.
- **Constraints:** `count >= 0`.
- **Example:**

  ```text
  Input:  lastN(['a', 'b', 'c', 'd'], 2)
  Output: ['c', 'd']
  Input:  lastN(['a', 'b'], 5)
  Output: ['a', 'b']
  Input:  lastN(['a', 'b'], 0)
  Output: []
  ```

- **Explanation:** The last two of four are `'c'` and `'d'`. Asking for five of two returns what exists. Asking for none must return an empty array, which a plain `slice(-count)` would get wrong.
- **Hints:**
  - **Hint 1:** A negative number in `slice` counts from the end: `slice(-2)` is "the last two".
  - **Hint 2:** Test `slice(-0)` in a scratch file. Why does it not give an empty array?
  - **Hint 3:** Handle `count === 0` first and return `[]`; otherwise `items.slice(-count)`.
- **Starter code:**

  ```js
  function lastN(items, count) {
    // TODO: return the last count elements as a new array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Interleave

- **Difficulty:** Intermediate
- **Concepts:** two arrays, one index, different lengths
- **Problem description:** Fill in `interleave` so that it merges two arrays by taking one element from each in turn: first's element 0, second's element 0, first's element 1, second's element 1, and so on, like shuffling two halves of a card deck. When one array runs out, the rest of the other array follows in order. Return a new array.
- **Input:** `first` and `second`, arrays (possibly empty, possibly of different lengths).
- **Output:** a new array of length `first.length + second.length`.
- **Constraints:** the inputs must not change.
- **Example:**

  ```text
  Input:  interleave([1, 3, 5], [2, 4, 6])
  Output: [1, 2, 3, 4, 5, 6]
  Input:  interleave([1, 2, 3], [9])
  Output: [1, 9, 2, 3]
  ```

- **Explanation:** In the second call, `second` has only one element. After `1, 9` the second array is empty, so `2` and `3` follow.
- **Hints:**
  - **Hint 1:** Loop over the **longer** length, so that no element of either array is missed.
  - **Hint 2:** Inside the loop, only read `first[index]` while `index < first.length`, and the same for `second`.
  - **Hint 3:** Two separate `if` statements per pass, each ending in a `push`: first, then second.
- **Starter code:**

  ```js
  function interleave(first, second) {
    // TODO: return the elements of first and second, taken alternately
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Smallest and Largest Together

- **Difficulty:** Intermediate
- **Concepts:** one pass for two answers, returning an array of two values
- **Problem description:** Fill in `minAndMax` so that it returns an array `[smallest, largest]`. A function can only return one value, but that value can be an array holding two answers. Do it with **one** loop, not two: on each element, update the smallest and the largest.
- **Input:** `numbers`, an array of numbers with at least one element.
- **Output:** a new two-element array: the smallest number first, then the largest.
- **Constraints:** the array is never empty. The input must not change.
- **Example:**

  ```text
  Input:  minAndMax([4, 9, 1, 7])
  Output: [1, 9]
  Input:  minAndMax([5])
  Output: [5, 5]
  ```

- **Explanation:** 1 is the smallest and 9 the largest. With a single element, that element is both.
- **Hints:**
  - **Hint 1:** You already know the "largest so far" pattern. Run a second variable beside it.
  - **Hint 2:** Start both `smallest` and `largest` at `numbers[0]`.
  - **Hint 3:** In one loop, `if (number < smallest) { smallest = number; }` and `if (number > largest) { largest = number; }`; return `[smallest, largest]`.
- **Starter code:**

  ```js
  function minAndMax(numbers) {
    // TODO: return [smallest, largest] using a single loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Remove Every Match

- **Difficulty:** Intermediate
- **Concepts:** removing while looping, looping backwards, `splice`
- **Problem description:** Fill in `removeAllInPlace` so that every element equal to `target` is removed from `items` itself, and the function returns how many were removed. A forward loop with `splice` has a trap: after a removal the next element slides into the current index, and the loop steps past it (see Mistake 7 in the lesson). Walk the array **backwards**, from the last index to 0, so that removals only move elements you have already visited.
- **Input:** `items`, an array; `target`, the value to remove.
- **Output:** the number of removed elements. `items` has been changed.
- **Constraints:** compare with strict equality.
- **Example:**

  ```text
  Input:  const letters = ['a', 'b', 'a', 'a', 'c'];
          removeAllInPlace(letters, 'a')
  Output: 3   (and letters is now ['b', 'c'])
  Input:  const numbers = [1, 2];
          removeAllInPlace(numbers, 9)
  Output: 0   (and numbers is still [1, 2])
  ```

- **Explanation:** Three `'a'` elements are removed, leaving `'b'` and `'c'` in their original order.
- **Hints:**
  - **Hint 1:** Which direction of looping never skips elements after a removal?
  - **Hint 2:** The loop header is `for (let index = items.length - 1; index >= 0; index--)`.
  - **Hint 3:** When `items[index] === target`, call `items.splice(index, 1)` and add 1 to a counter.
- **Starter code:**

  ```js
  function removeAllInPlace(items, target) {
    // TODO: remove every element equal to target, return how many were removed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Trimmed Average

- **Difficulty:** Intermediate
- **Concepts:** copying before changing, `indexOf`, `splice`, sum
- **Problem description:** In some contests the judges' highest and lowest scores are dropped before averaging, to reduce bias. Fill in `trimmedAverage` so that it removes **one** lowest and **one** highest score and returns the average of the rest. Work on a **copy** (`slice()`), because the caller's array must stay as it was. If the lowest or highest value occurs several times, only one occurrence of each is removed.
- **Input:** `scores`, an array of numbers with at least 3 elements.
- **Output:** the average of the remaining scores.
- **Constraints:** `scores.length >= 3`; the examples have exact averages (whole numbers or halves). The input must not change.
- **Example:**

  ```text
  Input:  trimmedAverage([5, 9, 7, 1])
  Output: 6
  Input:  trimmedAverage([4, 4, 4])
  Output: 4
  ```

- **Explanation:** For `[5, 9, 7, 1]` drop 1 and 9, leaving `[5, 7]`, whose average is 6. For `[4, 4, 4]` one 4 is dropped as the lowest and another as the highest, leaving a single 4.
- **Hints:**
  - **Hint 1:** Break it into four steps: copy, find the smallest and largest, remove one of each, average the rest.
  - **Hint 2:** `copy.indexOf(value)` finds the position that `splice(position, 1)` should remove.
  - **Hint 3:** Remove the smallest first, then look up the largest in the shortened copy.
- **Starter code:**

  ```js
  function trimmedAverage(scores) {
    // TODO: drop one lowest and one highest score, return the average of the rest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Clean the List

- **Difficulty:** Intermediate
- **Concepts:** `split`, `map`, `filter` chained
- **Problem description:** A user typed a comma-separated list such as `' Apple, banana ,, Cherry '`: extra spaces, mixed capitals, and an empty entry between two commas. Fill in `cleanList` so that it returns an array of the items with surrounding spaces removed, in lower case, with the empty entries dropped. Chain three array steps: split, then change every item, then keep only the non-empty ones.
- **Input:** `text`, a string of items separated by commas (possibly empty).
- **Output:** an array of cleaned, non-empty strings, in order.
- **Constraints:** commas only separate items; do not try to handle commas inside items.
- **Example:**

  ```text
  Input:  cleanList(' Apple, banana ,, Cherry ')
  Output: ['apple', 'banana', 'cherry']
  Input:  cleanList('')
  Output: []
  ```

- **Explanation:** Splitting at commas gives `' Apple'`, `' banana '`, `''` and `' Cherry '`. Trimming and lower-casing the items gives `'apple'`, `'banana'`, `''` and `'cherry'`, and the empty one is filtered out. The empty text splits into `['']`, one empty entry, which the filter removes.
- **Hints:**
  - **Hint 1:** Do the cleaning in the right order: you cannot judge emptiness before trimming.
  - **Hint 2:** `item.trim().toLowerCase()` cleans one item; `filter` can test `item.length > 0`.
  - **Hint 3:** `text.split(',').map(...).filter(...)`, each step working on the array from the step before.
- **Starter code:**

  ```js
  function cleanList(text) {
    // TODO: split on commas, clean every item, drop empty ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Reverse by Swapping

- **Difficulty:** Medium
- **Concepts:** swapping elements by index, two indexes moving towards each other, in-place change
- **Problem description:** Fill in `reverseBySwapping` so that it reverses the array it was given **without** calling `reverse`. Use two indexes: `left` starts at the first slot and `right` at the last. Swap the two elements (using a spare box, as in the swap from the first lesson), then move `left` one step right and `right` one step left, and repeat until they meet or cross. The function changes the array and returns nothing.
- **Input:** `items`, an array (possibly empty).
- **Output:** nothing is returned. `items` is now in reverse order.
- **Constraints:** do not use `reverse`, `slice` or any second array.
- **Example:**

  ```text
  Input:  const numbers = [1, 2, 3, 4, 5];
          reverseBySwapping(numbers);
  Output: numbers is now [5, 4, 3, 2, 1]
  Input:  const pair = ['a', 'b'];
          reverseBySwapping(pair);
  Output: pair is now ['b', 'a']
  ```

- **Explanation:** Swap slots 0 and 4, then slots 1 and 3. Slot 2 is in the middle and stays. When `left` reaches `right` (or passes it), every element is in its mirror position.
- **Hints:**
  - **Hint 1:** How many swaps does an array of 5 need? Of 4?
  - **Hint 2:** Loop while `left < right`. The middle element of an odd-length array never needs to move.
  - **Hint 3:** `const spare = items[left]; items[left] = items[right]; items[right] = spare; left = left + 1; right = right - 1;`.
- **Starter code:**

  ```js
  function reverseBySwapping(items) {
    // TODO: reverse items in place using two indexes and swaps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Grade Report

- **Difficulty:** Medium
- **Concepts:** parallel arrays, average, building strings with a loop
- **Problem description:** Fill in `gradeReport` so that it returns one line of text per student. A line is `NAME: SCORE`, and when the student's score is **strictly above the class average**, it ends with ` (above average)`. `names[i]` and `scores[i]` describe the same student. Work out the class average once, before building the lines.
- **Input:** `names`, an array of strings; `scores`, an array of numbers of the same length (possibly both empty).
- **Output:** an array of strings, one per student, in the original order. For no students, an empty array.
- **Constraints:** the examples use scores whose average is exact. The inputs must not change.
- **Example:**

  ```text
  Input:  gradeReport(['Ana', 'Ben', 'Cy'], [72, 95, 88])
  Output: ['Ana: 72', 'Ben: 95 (above average)', 'Cy: 88 (above average)']
  Input:  gradeReport(['Zed'], [50])
  Output: ['Zed: 50']
  ```

- **Explanation:** The average of 72, 95 and 88 is `255 / 3 = 85`. Ben and Cy are above 85, Ana is not. A lone student equals the average, which is not strictly above it.
- **Hints:**
  - **Hint 1:** Two jobs: find the average, then build the lines. Do them in two steps.
  - **Hint 2:** An index loop lets you read `names[index]` and `scores[index]` together.
  - **Hint 3:** Start each line as `names[index] + ': ' + scores[index]`, add the suffix only when `scores[index] > average`, then `push` it. Return `[]` early for no students.
- **Starter code:**

  ```js
  function gradeReport(names, scores) {
    // TODO: return one line per student, marking those above the class average
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Digit Counts

- **Difficulty:** Medium
- **Concepts:** using a value as an index, counting array
- **Problem description:** Fill in `digitCounts` so that, for an array of digits (each from 0 to 9), it returns an array of **ten** counts: element `d` of the result says how many times the digit `d` occurs in the input. The idea is to use each digit **as an index** into a counting array. No searching is needed: the digit tells you which slot to increase.
- **Input:** `digits`, an array of whole numbers from 0 to 9 (possibly empty).
- **Output:** a new array of length 10 with the counts.
- **Constraints:** every element of the input is a digit from 0 to 9. The input must not change.
- **Example:**

  ```text
  Input:  digitCounts([1, 1, 3, 9, 1])
  Output: [0, 3, 0, 1, 0, 0, 0, 0, 0, 1]
  Input:  digitCounts([])
  Output: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  ```

- **Explanation:** The digit 1 occurs three times (slot 1 holds 3), the digits 3 and 9 once each, and every other digit never.
- **Hints:**
  - **Hint 1:** Start with ten counters, all 0, written as an array literal.
  - **Hint 2:** For each digit, the slot to change is `counts[digit]`.
  - **Hint 3:** `counts[digit] = counts[digit] + 1;` inside a `for...of` loop.
- **Starter code:**

  ```js
  function digitCounts(digits) {
    // TODO: return an array of ten counts, one per digit 0 to 9
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Missing Number

- **Difficulty:** Medium
- **Concepts:** a formula against the sum of the array, comparing two approaches
- **Problem description:** An array holds `n` **different** whole numbers, all taken from the range `0` to `n` (that range has `n + 1` numbers, so exactly one of them is missing). Fill in `missingNumber` so that it returns the missing number. The solution shows two ways: check each candidate with `includes`, or compare the expected sum with the actual sum.
- **Input:** `numbers`, an array of `n` different whole numbers from `0..n` (possibly empty).
- **Output:** the one number of `0..n` that is not in the array.
- **Constraints:** `0 <= n <= 1000`. The numbers are all different and in any order.
- **Example:**

  ```text
  Input:  missingNumber([3, 0, 1])
  Output: 2
  Input:  missingNumber([])
  Output: 0
  ```

- **Explanation:** With three elements the range is `0..3`, and 2 is absent. An empty array has `n = 0`, so the range is just `0`, which is missing.
- **Hints:**
  - **Hint 1:** What is `n` in terms of the array? What would the complete range look like?
  - **Hint 2:** Approach A: try each candidate from 0 to `n` and ask whether the array includes it.
  - **Hint 3:** Approach B: the full range adds up to `n * (n + 1) / 2`; subtract the sum of the array.
- **Starter code:**

  ```js
  function missingNumber(numbers) {
    // TODO: return the one number from 0..n that is not in numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Longest Run

- **Difficulty:** Medium
- **Concepts:** streak counter that resets, comparing with the previous element
- **Problem description:** A **run** is a block of equal elements next to each other. Fill in `longestRun` so that it returns the length of the longest run in an array. In `[1, 1, 2, 2, 2, 3]` the runs are `1 1`, `2 2 2` and `3`, and the longest has length 3. Keep two counters: the length of the current run and the best length so far.
- **Input:** `items`, an array of numbers or strings (possibly empty).
- **Output:** the length of the longest run, or 0 for an empty array.
- **Constraints:** equal means strictly equal (`===`).
- **Example:**

  ```text
  Input:  longestRun([1, 1, 2, 2, 2, 3])
  Output: 3
  Input:  longestRun(['a', 'b', 'a'])
  Output: 1
  ```

- **Explanation:** In the second call no element is next to an equal one, so every run has length 1.
- **Hints:**
  - **Hint 1:** Compare each element with the one just before it.
  - **Hint 2:** If it matches, the current run grows by one; if not, a new run of length 1 starts.
  - **Hint 3:** After updating the current run, compare it with `best` and keep the larger. Handle the empty array first.
- **Starter code:**

  ```js
  function longestRun(items) {
    // TODO: return the length of the longest block of equal neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Best Profit

- **Difficulty:** Medium
- **Concepts:** best-so-far with a running minimum, nested loops against one pass
- **Problem description:** `prices[i]` is the price of a stock on day `i`. You may buy on one day and sell on a **later** day. Fill in `bestProfit` so that it returns the largest profit possible (selling price minus buying price), or 0 if every possible trade loses money or there is no later day to sell. The solution shows a nested-loop version and then a one-pass version.
- **Input:** `prices`, an array of non-negative whole numbers (possibly empty).
- **Output:** the maximum profit, or 0.
- **Constraints:** you must buy before you sell. You may do at most one trade.
- **Example:**

  ```text
  Input:  bestProfit([7, 1, 5, 3, 6, 4])
  Output: 5
  Input:  bestProfit([7, 6, 4, 3, 1])
  Output: 0
  ```

- **Explanation:** Buy at 1 (day 1) and sell at 6 (day 4) for a profit of 5. In the second call the price only falls, so no trade makes money.
- **Hints:**
  - **Hint 1:** The best day to sell for a fixed buying day is whichever later day has the highest price. Which buying day is best?
  - **Hint 2:** Walking left to right, keep the lowest price seen so far.
  - **Hint 3:** For each day, the best trade that sells today is `price - lowestSoFar`. Keep the best of those, and update `lowestSoFar` as you go.
- **Starter code:**

  ```js
  function bestProfit(prices) {
    // TODO: return the largest profit from one buy and one later sell, or 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Mountain Check

- **Difficulty:** Medium
- **Concepts:** scanning in two phases with one index
- **Problem description:** An array is a **mountain** if its values strictly increase up to a peak and then strictly decrease. There must be at least one step up and at least one step down. Fill in `isMountain` so that it returns `true` for a mountain and `false` otherwise. Use a single index: walk up while the next value is larger, check where you stopped, then walk down while the next value is smaller, and check that you reached the end.
- **Input:** `heights`, an array of numbers (possibly empty).
- **Output:** `true` or `false`.
- **Constraints:** equal neighbours break a mountain (the steps must be strictly up, then strictly down).
- **Example:**

  ```text
  Input:  isMountain([1, 3, 5, 4, 2])
  Output: true
  Input:  isMountain([1, 2, 3])
  Output: false
  Input:  isMountain([1, 3, 3, 2])
  Output: false
  ```

- **Explanation:** The first array climbs 1, 3, 5 and falls 4, 2. The second never descends, and the third has a flat step, so neither is a mountain.
- **Hints:**
  - **Hint 1:** Think of walking over the hill: first only uphill steps, then only downhill steps.
  - **Hint 2:** After the uphill walk, the peak cannot be the first or the last position.
  - **Hint 3:** `while (index + 1 < heights.length && heights[index] < heights[index + 1])` is the uphill walk. A mountain ends with `index` on the last slot.
- **Starter code:**

  ```js
  function isMountain(heights) {
    // TODO: return true if the values rise strictly, then fall strictly
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Pascal Row

- **Difficulty:** Medium
- **Concepts:** building each array from the previous one
- **Problem description:** Pascal's triangle starts with the row `[1]`. Every following row begins and ends with 1, and each element in between is the **sum of the two elements above it** in the previous row. The rows are `[1]`, `[1, 1]`, `[1, 2, 1]`, `[1, 3, 3, 1]`, `[1, 4, 6, 4, 1]`, and so on. Fill in `pascalRow` so that it returns the row with the given number (counting from row 0).
- **Input:** `rowNumber`, a whole number from 0 to 20.
- **Output:** the row as a new array of `rowNumber + 1` numbers.
- **Constraints:** `0 <= rowNumber <= 20`.
- **Example:**

  ```text
  Input:  pascalRow(4)
  Output: [1, 4, 6, 4, 1]
  Input:  pascalRow(0)
  Output: [1]
  ```

- **Explanation:** Row 3 is `[1, 3, 3, 1]`. The next row starts with 1, then `1 + 3 = 4`, `3 + 3 = 6`, `3 + 1 = 4`, and ends with 1.
- **Hints:**
  - **Hint 1:** Write rows 0 to 4 on paper and look at how row 4 comes from row 3.
  - **Hint 2:** To build the next row, start it with 1, push the sum of each pair of neighbours of the current row, then push a final 1.
  - **Hint 3:** Keep a variable `row` and repeat the building step `rowNumber` times, replacing `row` with the new row each time.
- **Starter code:**

  ```js
  function pascalRow(rowNumber) {
    // TODO: return row number rowNumber of Pascal's triangle
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Last Survivor

- **Difficulty:** Medium
- **Concepts:** `splice` for removal, wrap-around index with `%`, simulation
- **Problem description:** `count` people numbered `1` to `count` stand in a circle. Counting starts at person 1: every `step`-th person counted is removed from the circle, and counting carries on from the next person who is still there. Keep going until one person remains. Fill in `lastSurvivor` so that it returns that person's number. Keep the people in an array, remove with `splice`, and use `%` to wrap from the end back to the start.
- **Input:** `count`, how many people (at least 1); `step`, which person to remove each time (at least 1).
- **Output:** the number of the survivor.
- **Constraints:** `1 <= count <= 100` and `1 <= step <= 100`.
- **Example:**

  ```text
  Input:  lastSurvivor(5, 2)
  Output: 3
  Input:  lastSurvivor(1, 3)
  Output: 1
  ```

- **Explanation:** With 5 people and step 2, the people removed are 2, 4, 1 and 5, in that order, so 3 survives. One person is already the survivor.
- **Hints:**
  - **Hint 1:** Build the array `[1, 2, ..., count]` with a loop first.
  - **Hint 2:** Keep `index` as the position where counting starts. The position to remove is `(index + step - 1) % people.length`.
  - **Hint 3:** After `people.splice(index, 1)`, the next person has slid into the same index, so leave `index` as it is and let `%` wrap it next time.
- **Starter code:**

  ```js
  function lastSurvivor(count, step) {
    // TODO: return the number of the last person left in the circle
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Plus One

- **Difficulty:** Medium
- **Concepts:** carrying through an array of digits, `unshift`, copying first
- **Problem description:** A non-negative whole number is stored as an array of its digits, **most significant digit first**: `[1, 2, 9]` stands for 129. Fill in `plusOne` so that it returns a **new** array of digits for the number plus one. The trouble is the carry: `[1, 2, 9]` becomes `[1, 3, 0]`, and `[9, 9]` becomes `[1, 0, 0]`, which is one digit longer.
- **Input:** `digits`, a non-empty array of digits 0 to 9 with no leading zeros (except the number 0 itself, `[0]`).
- **Output:** a new array of digits for the number plus one.
- **Constraints:** `1 <= digits.length <= 100`. The input must not change. Do not convert the digits into one big number.
- **Example:**

  ```text
  Input:  plusOne([1, 2, 9])
  Output: [1, 3, 0]
  Input:  plusOne([9, 9])
  Output: [1, 0, 0]
  ```

- **Explanation:** `129 + 1 = 130`: the 9 turns into 0 and carries 1 into the tens place, where 2 becomes 3 and the carry stops. `99 + 1 = 100`: both 9s become 0 and the carry creates a new leading 1.
- **Hints:**
  - **Hint 1:** Do the addition on paper: add 1 to the last digit. When does it spill over?
  - **Hint 2:** Loop backwards over a copy. A digit below 9 can simply be increased, which finishes the job. A 9 becomes 0 and the loop continues.
  - **Hint 3:** If the loop finishes, every digit was 9, so put a 1 at the front with `unshift`.
- **Starter code:**

  ```js
  function plusOne(digits) {
    // TODO: return the digits of the number plus one, as a new array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can say the index of the first and last element of any array, and what reading a missing index gives.
- [ ] I can use `push`, `pop`, `shift` and `unshift`, and say what each one returns.
- [ ] I can say whether a method changes the array or returns a new one, and I check before I use it.
- [ ] I can use `slice` and `splice` correctly, including negative starts and inserting without deleting.
- [ ] I can explain why `const b = a;` shares an array, and make a real copy with `slice()`.
- [ ] I can write loops for sum, count, average, largest and "build a new array", and decide what an empty array should give.
- [ ] I can turn a string into an array with `split` and back with `join`.
- [ ] I can write simple `map`, `filter` and `forEach` callbacks and remember the `return` inside braces.
- [ ] I can compare two arrays by content, and I know why `===` is the wrong tool.
- [ ] I can swap elements by index and work from both ends of an array.

## Solutions and Explanations

### Solution 01: First Locker

```js
const assert = require('node:assert/strict');

function firstItem(items) {
  return items[0];
}

assert.equal(firstItem(['red', 'green', 'blue']), 'red');
assert.equal(firstItem([42]), 42);
assert.equal(firstItem([false, true]), false); // additional test: the first element may be a "false" value
assert.equal(firstItem([]), undefined); // edge case outside the constraint: an empty array has no slot 0
console.log('Solution 01: all tests passed');
```

**Approach:** Indexes start at 0, so the first element lives at `items[0]`. The function reads that slot and hands it back. Nothing is changed.

**Dry run:** the call `firstItem(['red', 'green', 'blue'])`, step by step.

| Step | What happens | `items` | Handed back |
|---|---|---|---|
| 1 | The call starts; `items` receives the array. | `['red', 'green', 'blue']` | |
| 2 | `items[0]` reads slot 0. | same | `'red'` |

**Time complexity:** O(1). Reading a slot by its index takes the same single step however long the array is (n is the number of elements).

**Space complexity:** O(1) auxiliary. No new boxes or arrays are created.

**Edge cases:** A one-element array works because slot 0 exists. An empty array has no slot 0, so the read silently gives `undefined`; the problem promises that this does not happen.

**Additional test:** `firstItem([false, true])` returns `false` (also asserted in the code above), proving that the function returns the element itself and not a yes-or-no answer about it.

### Solution 02: How Many Items

```js
const assert = require('node:assert/strict');

function countItems(items) {
  return items.length;
}

assert.equal(countItems(['a', 'b', 'c']), 3);
assert.equal(countItems([]), 0);
assert.equal(countItems([undefined, undefined]), 2); // additional test: empty-looking elements still count
console.log('Solution 02: all tests passed');
```

**Approach:** An array stores its own length, so `items.length` is the answer with no loop and no counting. `length` is a property, so it has no parentheses.

**Dry run:** the call `countItems(['a', 'b', 'c'])`, step by step.

| Step | What happens | Handed back |
|---|---|---|
| 1 | The call starts; `items` is `['a', 'b', 'c']`. | |
| 2 | `items.length` reads the stored length. | 3 |

**Time complexity:** O(1). The length is stored, so it is read in one step (n is the number of elements).

**Space complexity:** O(1) auxiliary. Nothing is created.

**Edge cases:** The empty array gives 0. Elements that are `undefined` still occupy slots, so they count.

**Additional test:** `countItems([undefined, undefined])` returns `2` (also asserted in the code above).

### Solution 03: Last Item

```js
const assert = require('node:assert/strict');

function lastItem(items) {
  return items[items.length - 1];
}

assert.equal(lastItem([10, 20, 30]), 30);
assert.equal(lastItem(['only']), 'only');
assert.equal(lastItem([1, 2, 3, 4, 5, 6, 7]), 7); // additional test: a longer array
assert.equal(lastItem([]), undefined); // edge case outside the constraint: index -1 does not exist
console.log('Solution 03: all tests passed');
```

**Approach:** If an array has `length` elements, its indexes run from 0 to `length - 1`. The last element is therefore at `items[items.length - 1]`. The expression inside the brackets is worked out first, then the slot is read.

**Dry run:** the call `lastItem([10, 20, 30])`, step by step.

| Step | What happens | `items.length` | Index used | Handed back |
|---|---|---|---|---|
| 1 | The call starts. | 3 | | |
| 2 | `items.length - 1` is worked out. | 3 | 2 | |
| 3 | `items[2]` reads slot 2. | 3 | 2 | 30 |

**Time complexity:** O(1). One subtraction and one read, whatever the array's size n.

**Space complexity:** O(1) auxiliary. No new storage.

**Edge cases:** A one-element array gives index 0. An empty array gives index `-1`, which is not a slot, so the result would be `undefined` (excluded by the constraints).

**Additional test:** `lastItem([1, 2, 3, 4, 5, 6, 7])` returns `7` (also asserted in the code above).

### Solution 04: Replace One Item

```js
const assert = require('node:assert/strict');

function replaceAt(items, index, newValue) {
  items[index] = newValue;
}

const fruits = ['apple', 'pear', 'plum'];
replaceAt(fruits, 1, 'fig');
assert.deepEqual(fruits, ['apple', 'fig', 'plum']);

const numbers = [5];
replaceAt(numbers, 0, 9);
assert.deepEqual(numbers, [9]);

const letters = ['a', 'b', 'c'];
assert.equal(replaceAt(letters, 2, 'z'), undefined); // additional test: the function returns nothing
assert.deepEqual(letters, ['a', 'b', 'z']); // edge case: replacing the last slot
console.log('Solution 04: all tests passed');
```

**Approach:** The parameter `items` and the caller's variable are two names for one array, so writing to a slot through `items` changes the array the caller sees. The assignment `items[index] = newValue;` puts the new value in the slot and discards the old one. There is no `return`, so a call hands back `undefined`.

**Dry run:** the call `replaceAt(fruits, 1, 'fig')`, step by step.

| Step | What happens | `items` (same array as `fruits`) |
|---|---|---|
| 1 | The call starts; `index` is 1 and `newValue` is `'fig'`. | `['apple', 'pear', 'plum']` |
| 2 | `items[index] = newValue;` writes `'fig'` into slot 1. | `['apple', 'fig', 'plum']` |
| 3 | The function ends. `fruits` shows the change. | `['apple', 'fig', 'plum']` |

**Time complexity:** O(1). One write by index, regardless of the array's size n.

**Space complexity:** O(1) auxiliary. The array is changed in place and nothing new is created.

**Edge cases:** Replacing the last slot works the same way. An index equal to the length would add a new element instead of replacing one, which is why the constraint excludes it.

**Additional test:** `replaceAt(letters, 2, 'z')` returns `undefined` and changes the last slot (also asserted in the code above).

### Solution 05: Add to the End

```js
const assert = require('node:assert/strict');

function addToEnd(items, item) {
  return items.push(item);
}

const shelf = ['atlas', 'novel'];
assert.equal(addToEnd(shelf, 'poems'), 3);
assert.deepEqual(shelf, ['atlas', 'novel', 'poems']);

const empty = [];
assert.equal(addToEnd(empty, 'first'), 1);
assert.deepEqual(empty, ['first']);

const numbers = [1];
addToEnd(numbers, 2);
addToEnd(numbers, 3);
assert.deepEqual(numbers, [1, 2, 3]); // additional test: repeated calls keep adding at the end
console.log('Solution 05: all tests passed');
```

**Approach:** `items.push(item)` adds the element after the last slot, which changes `items`, and returns the array's new length. The function passes that return value straight on to the caller.

**Dry run:** the call `addToEnd(shelf, 'poems')`, step by step.

| Step | What happens | `items` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `['atlas', 'novel']` | |
| 2 | `items.push('poems')` adds at the end and produces the new length 3. | `['atlas', 'novel', 'poems']` | |
| 3 | `return` hands that 3 back. | `['atlas', 'novel', 'poems']` | 3 |

**Time complexity:** O(1) typically. Adding at the end touches one slot (the engine now and then has to grow its storage, a cost spread over many pushes).

**Space complexity:** O(1) auxiliary. The array grows by one element, which is output rather than extra working space.

**Edge cases:** Pushing onto an empty array gives 1. Pushing `undefined` still adds a slot and increases the length.

**Additional test:** two pushes on `[1]` give `[1, 2, 3]` (also asserted in the code above).

### Solution 06: Take From the End

```js
const assert = require('node:assert/strict');

function takeFromEnd(items) {
  return items.pop();
}

const plates = ['a', 'b', 'c'];
assert.equal(takeFromEnd(plates), 'c');
assert.deepEqual(plates, ['a', 'b']);

const none = [];
assert.equal(takeFromEnd(none), undefined);
assert.deepEqual(none, []); // edge case: nothing to remove, nothing changes

const numbers = [7];
assert.equal(takeFromEnd(numbers), 7); // additional test: a one-element array becomes empty
assert.deepEqual(numbers, []);
console.log('Solution 06: all tests passed');
```

**Approach:** `pop` removes the last element from the array and returns it, so the function only has to pass the result on. On an empty array `pop` removes nothing and returns `undefined`.

**Dry run:** the call `takeFromEnd(plates)`, step by step.

| Step | What happens | `items` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `['a', 'b', 'c']` | |
| 2 | `items.pop()` removes the last element. | `['a', 'b']` | |
| 3 | `return` hands back the removed `'c'`. | `['a', 'b']` | `'c'` |

**Time complexity:** O(1). Only the last slot is touched, however many elements (n) there are.

**Space complexity:** O(1) auxiliary. The array shrinks in place.

**Edge cases:** An empty array returns `undefined` and stays empty. A one-element array becomes empty.

**Additional test:** `takeFromEnd([7])` returns `7` and leaves `[]` (also asserted in the code above).

### Solution 07: Cut in Line

```js
const assert = require('node:assert/strict');

function cutInLine(line, name) {
  line.unshift(name);
}

const line = ['Ben', 'Cy'];
cutInLine(line, 'Ana');
assert.deepEqual(line, ['Ana', 'Ben', 'Cy']);

const empty = [];
cutInLine(empty, 'Zed');
assert.deepEqual(empty, ['Zed']); // edge case: joining an empty line

cutInLine(line, 'Dee'); // additional test: a second person cuts in
assert.deepEqual(line, ['Dee', 'Ana', 'Ben', 'Cy']);
assert.equal(cutInLine(line, 'Eli'), undefined); // the function returns nothing
console.log('Solution 07: all tests passed');
```

**Approach:** `unshift` inserts an element at index 0 and shifts every existing element one slot towards the back. It changes the array in place, and because the problem asks for no return value, the function ends without a `return`.

**Dry run:** the call `cutInLine(line, 'Ana')`, step by step.

| Step | What happens | `line` |
|---|---|---|
| 1 | The call starts. | `['Ben', 'Cy']` |
| 2 | `line.unshift('Ana')` makes room at the front and stores `'Ana'` there. | `['Ana', 'Ben', 'Cy']` |

**Time complexity:** O(n), where n is the number of elements already in the array: every one of them moves one slot. Adding at the front costs more than `push` at the end.

**Space complexity:** O(1) auxiliary. The array grows by one element, which is the result, not extra working space.

**Edge cases:** An empty line becomes a one-person line. Repeated calls keep putting the newest name first.

**Additional test:** a second `cutInLine(line, 'Dee')` puts `'Dee'` ahead of `'Ana'` (also asserted in the code above).

### Solution 08: Serve the First

```js
const assert = require('node:assert/strict');

function serveFirst(line) {
  return line.shift();
}

const line = ['Ana', 'Ben', 'Cy'];
assert.equal(serveFirst(line), 'Ana');
assert.deepEqual(line, ['Ben', 'Cy']);

const solo = ['Dee'];
assert.equal(serveFirst(solo), 'Dee');
assert.deepEqual(solo, []);

assert.equal(serveFirst(solo), undefined); // edge case: serving an empty line
assert.equal(serveFirst(line), 'Ben'); // additional test: the next person moved to the front
console.log('Solution 08: all tests passed');
```

**Approach:** `shift` removes the element at index 0, moves every other element one slot towards the front, and returns the removed element. The function hands that value back.

**Dry run:** the call `serveFirst(line)`, step by step.

| Step | What happens | `line` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `['Ana', 'Ben', 'Cy']` | |
| 2 | `line.shift()` removes `'Ana'`; `'Ben'` and `'Cy'` move forward. | `['Ben', 'Cy']` | |
| 3 | `return` hands back the removed `'Ana'`. | `['Ben', 'Cy']` | `'Ana'` |

**Time complexity:** O(n), where n is the number of elements, because the remaining elements each move one slot forward.

**Space complexity:** O(1) auxiliary. The array shrinks in place.

**Edge cases:** A line of one becomes empty. Serving an empty line returns `undefined` and changes nothing.

**Additional test:** after serving `'Ana'`, the next call returns `'Ben'` (also asserted in the code above).

### Solution 09: Join With Commas

```js
const assert = require('node:assert/strict');

function joinWithCommas(words) {
  return words.join(', ');
}

assert.equal(joinWithCommas(['red', 'green', 'blue']), 'red, green, blue');
assert.equal(joinWithCommas([]), ''); // edge case: no words, empty string
assert.equal(joinWithCommas(['solo']), 'solo'); // additional test: no separator for one word
const words = ['a', 'b'];
joinWithCommas(words);
assert.deepEqual(words, ['a', 'b']); // join does not change the array
console.log('Solution 09: all tests passed');
```

**Approach:** `join(', ')` builds a string from the elements in order, placing the separator only **between** neighbours. It returns a new string and leaves the array alone, so no loop or special handling of the last word is needed.

**Dry run:** the call `joinWithCommas(['red', 'green', 'blue'])`, step by step.

| Step | What happens | Text built so far |
|---|---|---|
| 1 | `join` starts with the first element. | `red` |
| 2 | It adds the separator and the second element. | `red, green` |
| 3 | It adds the separator and the third element, then returns the text. | `red, green, blue` |

**Time complexity:** O(n), where n is the number of words, because every word is copied into the result once (the total text length also matters).

**Space complexity:** O(n) for the new string, which is the output. No other working space.

**Edge cases:** An empty array gives `''`. One word gives that word with no separator.

**Additional test:** `joinWithCommas(['solo'])` returns `'solo'` (also asserted in the code above).

### Solution 10: Split a Sentence

```js
const assert = require('node:assert/strict');

function splitIntoWords(sentence) {
  return sentence.split(' ');
}

assert.deepEqual(splitIntoWords('the quick brown fox'), ['the', 'quick', 'brown', 'fox']);
assert.deepEqual(splitIntoWords('hello'), ['hello']);
assert.deepEqual(splitIntoWords('a b'), ['a', 'b']); // additional test: two words
assert.deepEqual(splitIntoWords(''), ['']); // edge case outside the constraint: one empty "word", not an empty array
console.log('Solution 10: all tests passed');
```

**Approach:** `sentence.split(' ')` walks through the string, cuts it at every space, and returns the pieces in an array. It is a string method; the original string is unchanged (strings cannot be changed at all).

**Dry run:** the call `splitIntoWords('the quick brown fox')`, step by step.

| Step | What happens | Pieces so far |
|---|---|---|
| 1 | Text up to the first space becomes a piece. | `['the']` |
| 2 | Next piece, up to the second space. | `['the', 'quick']` |
| 3 | Next piece, up to the third space. | `['the', 'quick', 'brown']` |
| 4 | No more spaces: the rest is the last piece. | `['the', 'quick', 'brown', 'fox']` |

**Time complexity:** O(n), where n is the number of characters in the sentence, because each character is examined once.

**Space complexity:** O(n) for the new array of pieces, which is the output.

**Edge cases:** A sentence without spaces gives a one-element array. The empty string gives `['']`, one empty piece, which is why the problem promises a non-empty sentence.

**Additional test:** `splitIntoWords('a b')` returns `['a', 'b']` (also asserted in the code above).

### Solution 11: Is It on the List

```js
const assert = require('node:assert/strict');

function isOnList(guestList, name) {
  return guestList.includes(name);
}

assert.equal(isOnList(['Ana', 'Ben', 'Cy'], 'Ben'), true);
assert.equal(isOnList(['Ana', 'Ben', 'Cy'], 'ben'), false); // additional test: capital letters matter
assert.equal(isOnList([], 'Ana'), false); // edge case: nobody is on an empty list
assert.equal(isOnList(['Ana'], 'Ana'), true);
console.log('Solution 11: all tests passed');
```

**Approach:** `includes` compares the target with each element using strict equality and answers `true` as soon as one matches, or `false` if none does. It is the right tool when the question is "is it there?" rather than "where is it?".

**Dry run:** the call `isOnList(['Ana', 'Ben', 'Cy'], 'Ben')`, step by step.

| Step | Element looked at | Equal to `'Ben'`? | Result |
|---|---|---|---|
| 1 | `'Ana'` | no | keep looking |
| 2 | `'Ben'` | yes | `true` |

**Time complexity:** O(n), where n is the number of names. In the worst case (name absent or last) every element is compared once.

**Space complexity:** O(1) auxiliary. Only a boolean comes back.

**Edge cases:** An empty list returns `false`. Matching is exact, so `'ben'` does not match `'Ben'`.

**Additional test:** `isOnList(['Ana', 'Ben', 'Cy'], 'ben')` returns `false` (also asserted in the code above).

### Solution 12: Where Is It

```js
const assert = require('node:assert/strict');

function positionOf(items, target) {
  return items.indexOf(target);
}

assert.equal(positionOf(['a', 'b', 'c', 'b'], 'b'), 1);
assert.equal(positionOf(['a', 'b', 'c'], 'z'), -1);
assert.equal(positionOf([5, 6, 7], '6'), -1); // additional test: the string '6' is not the number 6
assert.equal(positionOf([], 1), -1); // edge case: an empty array
console.log('Solution 12: all tests passed');
```

**Approach:** `indexOf` scans from index 0 and returns the index of the first strictly equal element, or `-1` if the scan finishes without a match. The function has nothing to add, so it returns that value.

**Dry run:** the call `positionOf(['a', 'b', 'c', 'b'], 'b')`, step by step.

| Step | `index` | Element | Equal to `'b'`? | Result |
|---|---|---|---|---|
| 1 | 0 | `'a'` | no | keep looking |
| 2 | 1 | `'b'` | yes | stop and give back 1 |

**Time complexity:** O(n), where n is the number of elements: the scan may have to look at all of them.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Only the first match is reported, even if the value appears again later. The strict comparison treats `6` and `'6'` as different, and an empty array gives `-1`.

**Additional test:** `positionOf([5, 6, 7], '6')` returns `-1` (also asserted in the code above).

### Solution 13: Add Up the Numbers

```js
const assert = require('node:assert/strict');

function sumOfNumbers(numbers) {
  let total = 0;
  for (let index = 0; index < numbers.length; index++) {
    total = total + numbers[index];
  }
  return total;
}

assert.equal(sumOfNumbers([3, 5, 10]), 18);
assert.equal(sumOfNumbers([]), 0);
assert.equal(sumOfNumbers([-2, 2]), 0); // additional test: negatives cancel out
assert.equal(sumOfNumbers([7]), 7); // edge case: one element
console.log('Solution 13: all tests passed');
```

**Approach:** The accumulator `total` starts at 0, because adding 0 changes nothing, so an empty array gives the correct answer without a special case. Each pass reads one slot and adds it. The loop stops when `index < numbers.length` is false, so the slot after the last one is never read.

**Dry run:** the call `sumOfNumbers([3, 5, 10])`, step by step.

| Step | `index` | `numbers[index]` | `total` afterwards |
|---|---|---|---|
| start | (none) | (none) | 0 |
| 1 | 0 | 3 | 3 |
| 2 | 1 | 5 | 8 |
| 3 | 2 | 10 | 18 |
| end | 3 | (loop stops: `3 < 3` is false) | 18 |

**Time complexity:** O(n), where n is the number of elements: one addition per element.

**Space complexity:** O(1) auxiliary: just `total` and `index`.

**Edge cases:** Empty array gives 0. Negative numbers work with the same code.

**Additional test:** `sumOfNumbers([-2, 2])` returns `0` (also asserted in the code above).

### Solution 14: Total Letters

```js
const assert = require('node:assert/strict');

function totalLetters(words) {
  let total = 0;
  for (const word of words) {
    total = total + word.length;
  }
  return total;
}

assert.equal(totalLetters(['cat', 'horse']), 8);
assert.equal(totalLetters([]), 0);
assert.equal(totalLetters(['', 'a', '']), 1); // edge case: empty strings add nothing
assert.equal(totalLetters(['hello']), 5); // additional test: one word
console.log('Solution 14: all tests passed');
```

**Approach:** This is the sum pattern with a twist: the number added each time is the word's `length`, not the element itself. `for...of` gives each word in turn, so no index is needed.

**Dry run:** the call `totalLetters(['cat', 'horse'])`, step by step.

| Step | `word` | `word.length` | `total` afterwards |
|---|---|---|---|
| start | (none) | (none) | 0 |
| 1 | `'cat'` | 3 | 3 |
| 2 | `'horse'` | 5 | 8 |

**Time complexity:** O(n), where n is the number of words. Reading a word's length takes one step, so the characters are not counted one by one.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives 0, and empty strings add 0.

**Additional test:** `totalLetters(['hello'])` returns `5` (also asserted in the code above).

### Solution 15: Average Score

```js
const assert = require('node:assert/strict');

function averageScore(scores) {
  if (scores.length === 0) {
    return 0;
  }
  let total = 0;
  for (const score of scores) {
    total = total + score;
  }
  return total / scores.length;
}

assert.equal(averageScore([80, 90, 100]), 90);
assert.equal(averageScore([1, 2]), 1.5);
assert.equal(averageScore([]), 0); // edge case: no scores, no division by zero
assert.equal(averageScore([42]), 42); // additional test: a single score is its own average
console.log('Solution 15: all tests passed');
```

**Approach:** The average is the sum divided by the count. First guard the empty case, because `0 / 0` would give `NaN`. Then sum in a loop and divide by `scores.length`.

**Dry run:** the call `averageScore([80, 90, 100])`, step by step.

| Step | Line | `score` | `total` |
|---|---|---|---|
| 1 | `scores.length === 0` is false, so the guard is skipped | (none) | (none) |
| 2 | `let total = 0;` | (none) | 0 |
| 3 | loop pass 1 | 80 | 80 |
| 4 | loop pass 2 | 90 | 170 |
| 5 | loop pass 3 | 100 | 270 |
| 6 | `return 270 / 3` | (none) | 270, hands back 90 |

**Time complexity:** O(n), where n is the number of scores: one addition each, then one division.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty array returns 0 by decision. A single score is its own average.

**Additional test:** `averageScore([42])` returns `42` (also asserted in the code above).

### Solution 16: Largest Number

```js
const assert = require('node:assert/strict');

function largestNumber(numbers) {
  let largest = numbers[0];
  for (let index = 1; index < numbers.length; index++) {
    if (numbers[index] > largest) {
      largest = numbers[index];
    }
  }
  return largest;
}

assert.equal(largestNumber([3, 9, 4]), 9);
assert.equal(largestNumber([-5, -2, -9]), -2); // additional test: all negative
assert.equal(largestNumber([7]), 7); // edge case: one element, the loop never runs
assert.equal(largestNumber([2, 8, 8, 1]), 8); // repeated maximum
console.log('Solution 16: all tests passed');
```

**Approach:** The first element is the best candidate before anything has been compared. Every later element either beats the candidate, in which case it replaces it, or does not. After the last element, the candidate is the maximum. Starting from `numbers[0]` instead of 0 is what makes all-negative arrays work.

**Dry run:** the call `largestNumber([3, 9, 4])`, step by step.

| Step | `index` | `numbers[index]` | Bigger than `largest`? | `largest` afterwards |
|---|---|---|---|---|
| start | (none) | (none) | | 3 |
| 1 | 1 | 9 | 9 > 3, yes | 9 |
| 2 | 2 | 4 | 4 > 9, no | 9 |
| end | 3 | (loop stops) | | 9 |

**Time complexity:** O(n), where n is the number of elements: each element after the first is compared once.

**Space complexity:** O(1) auxiliary: `largest` and `index`.

**Edge cases:** A single element is returned as it is. All-negative arrays are correct because the start value is a real element. Repeated maxima are harmless.

**Additional test:** `largestNumber([-5, -2, -9])` returns `-2` (also asserted in the code above).

### Solution 17: First Three

```js
const assert = require('node:assert/strict');

function firstThree(items) {
  return items.slice(0, 3);
}

assert.deepEqual(firstThree(['a', 'b', 'c', 'd', 'e']), ['a', 'b', 'c']);
assert.deepEqual(firstThree(['x', 'y']), ['x', 'y']);
assert.deepEqual(firstThree([]), []); // edge case: empty array

const source = [1, 2, 3, 4];
const podium = firstThree(source);
podium.push(99);
assert.deepEqual(source, [1, 2, 3, 4]); // additional test: the result is a separate array
console.log('Solution 17: all tests passed');
```

**Approach:** `slice(0, 3)` copies the elements from index 0 up to, but not including, index 3 into a new array. When the array is shorter than three, `slice` stops at the last element instead of failing. Because the result is a new array, changing it later does not touch the original.

**Dry run:** the call `firstThree(['a', 'b', 'c', 'd', 'e'])`, step by step.

| Step | What happens | Result so far |
|---|---|---|
| 1 | `slice(0, 3)` copies index 0 | `['a']` |
| 2 | copies index 1 | `['a', 'b']` |
| 3 | copies index 2 | `['a', 'b', 'c']` |
| 4 | index 3 is the stop position and is not copied; the new array is returned | `['a', 'b', 'c']` |

**Time complexity:** O(1) for this fixed size: at most three elements are copied. (Copying a section of k elements costs O(k).)

**Space complexity:** O(1) auxiliary: the new array has at most three elements, which is the output.

**Edge cases:** Fewer than three elements returns them all. An empty array returns a new empty array.

**Additional test:** pushing onto the returned array leaves `source` unchanged (also asserted in the code above).

### Solution 18: Combine Two Lists

```js
const assert = require('node:assert/strict');

function combineLists(first, second) {
  return first.concat(second);
}

assert.deepEqual(combineLists([1, 2], [3]), [1, 2, 3]);
assert.deepEqual(combineLists([], ['a', 'b']), ['a', 'b']);
assert.deepEqual(combineLists([], []), []); // edge case: both empty

const left = [1, 2];
const right = [3];
combineLists(left, right);
assert.deepEqual(left, [1, 2]); // additional test: neither input changes
assert.deepEqual(right, [3]);
console.log('Solution 18: all tests passed');
```

**Approach:** `first.concat(second)` creates a new array holding the elements of `first` and then those of `second`. It does not modify either input, which is why it is safe to use on arrays the caller still needs.

**Dry run:** the call `combineLists([1, 2], [3])`, step by step.

| Step | What happens | New array | `first` | `second` |
|---|---|---|---|---|
| 1 | A new, empty array is started. | `[]` | `[1, 2]` | `[3]` |
| 2 | The elements of `first` are copied in. | `[1, 2]` | `[1, 2]` | `[3]` |
| 3 | The elements of `second` are copied in and the new array is returned. | `[1, 2, 3]` | `[1, 2]` | `[3]` |

**Time complexity:** O(n + m), where n and m are the lengths of the two arrays: every element is copied once.

**Space complexity:** O(n + m) for the new array, which is the output. No other working space.

**Edge cases:** Either or both arrays may be empty. Calling `first.push(...)` in a loop would also work but would change `first`, which the problem forbids.

**Additional test:** after the call, `left` and `right` still hold their original elements (also asserted in the code above).

### Solution 19: Reversed Copy

```js
const assert = require('node:assert/strict');

function reversedCopy(items) {
  return items.slice().reverse();
}

const original = [1, 2, 3];
assert.deepEqual(reversedCopy(original), [3, 2, 1]);
assert.deepEqual(original, [1, 2, 3]); // the original was not flipped
assert.deepEqual(reversedCopy([]), []); // edge case: empty array
assert.deepEqual(reversedCopy(['x']), ['x']); // additional test: one element

const result = reversedCopy(original);
assert.equal(result === original, false); // a new array, not the same one
console.log('Solution 19: all tests passed');
```

**Approach:** `reverse` changes the array it is called on, so we first make a separate array with `slice()` (a full copy) and flip **that**. The copy is created by one method and consumed by the next in the same line. The original array is never touched.

**Dry run:** the call `reversedCopy(original)`, step by step.

| Step | What happens | `original` | The copy |
|---|---|---|---|
| 1 | The call starts. | `[1, 2, 3]` | (none) |
| 2 | `items.slice()` creates a copy. | `[1, 2, 3]` | `[1, 2, 3]` |
| 3 | `.reverse()` flips the copy. | `[1, 2, 3]` | `[3, 2, 1]` |
| 4 | `return` hands the copy back. | `[1, 2, 3]` | `[3, 2, 1]` |

**Time complexity:** O(n), where n is the number of elements: one pass to copy and one to flip.

**Space complexity:** O(n) auxiliary for the copy, which is also the output.

**Edge cases:** Empty and one-element arrays come back unchanged but as new arrays. Writing `items.reverse()` instead would return the caller's own array, flipped, which is the bug this problem warns about.

**Additional test:** `reversedCopy(['x'])` returns `['x']`, and the result is never `===` to the input (also asserted in the code above).

### Solution 20: Flip in Place

```js
const assert = require('node:assert/strict');

function flipInPlace(items) {
  items.reverse();
}

const row = ['a', 'b', 'c'];
flipInPlace(row);
assert.deepEqual(row, ['c', 'b', 'a']);

const empty = [];
flipInPlace(empty);
assert.deepEqual(empty, []); // edge case: empty array

flipInPlace(row); // additional test: flipping twice restores the original order
assert.deepEqual(row, ['a', 'b', 'c']);
assert.equal(flipInPlace(row), undefined); // nothing is returned
console.log('Solution 20: all tests passed');
```

**Approach:** The caller wants **its own** array reversed, so no copy is made. `items.reverse()` rearranges the array in place; the parameter and the caller's variable are two names for that one array. There is no `return`, because the change is the result.

**Dry run:** the call `flipInPlace(row)`, step by step.

| Step | What happens | `items` (same array as `row`) |
|---|---|---|
| 1 | The call starts. | `['a', 'b', 'c']` |
| 2 | `items.reverse()` swaps the ends and leaves the middle. | `['c', 'b', 'a']` |
| 3 | The function ends. `row` shows the change. | `['c', 'b', 'a']` |

**Time complexity:** O(n), where n is the number of elements: about half of them are swapped with their mirror position.

**Space complexity:** O(1) auxiliary: the array is reversed in place, with no second array.

**Edge cases:** Empty and one-element arrays are unchanged. Flipping twice restores the original.

**Additional test:** two calls in a row restore `['a', 'b', 'c']` (also asserted in the code above).

### Solution 21: Double Everything

```js
const assert = require('node:assert/strict');

function doubleAll(numbers) {
  return numbers.map((number) => number * 2);
}

assert.deepEqual(doubleAll([1, 2, 3]), [2, 4, 6]);
assert.deepEqual(doubleAll([]), []); // edge case: no elements, no callback calls

const source = [5, -1];
assert.deepEqual(doubleAll(source), [10, -2]); // additional test: negatives
assert.deepEqual(source, [5, -1]); // map does not change the input
console.log('Solution 21: all tests passed');
```

**Approach:** `map` calls the arrow function once per element, in order, and collects each returned value into a new array of the same length. The arrow function `(number) => number * 2` has no braces, so its expression is returned automatically. The input is only read.

**Dry run:** the call `doubleAll([1, 2, 3])`, step by step.

| Step | `number` | Callback returns | New array so far |
|---|---|---|---|
| 1 | 1 | 2 | `[2]` |
| 2 | 2 | 4 | `[2, 4]` |
| 3 | 3 | 6 | `[2, 4, 6]` |

**Time complexity:** O(n), where n is the number of elements: one callback call each.

**Space complexity:** O(n) for the new array, which is the output.

**Edge cases:** An empty array gives a new empty array. The input is never modified.

**Additional test:** `doubleAll([5, -1])` returns `[10, -2]` and leaves the input as it was (also asserted in the code above).

### Solution 22: Passing Scores

```js
const assert = require('node:assert/strict');

function passingScores(scores, passMark) {
  return scores.filter((score) => score >= passMark);
}

assert.deepEqual(passingScores([55, 72, 40, 90], 50), [55, 72, 90]);
assert.deepEqual(passingScores([10, 20], 50), []);
assert.deepEqual(passingScores([50, 49], 50), [50]); // additional test: exactly the pass mark passes
assert.deepEqual(passingScores([], 50), []); // edge case: no scores
console.log('Solution 22: all tests passed');
```

**Approach:** `filter` calls the arrow function for each score and keeps the score when the function returns `true`. The comparison `score >= passMark` is that yes-or-no answer. The order of the kept scores is the original order, and the input array is untouched.

**Dry run:** the call `passingScores([55, 72, 40, 90], 50)`, step by step.

| Step | `score` | `score >= 50` | Kept so far |
|---|---|---|---|
| 1 | 55 | true | `[55]` |
| 2 | 72 | true | `[55, 72]` |
| 3 | 40 | false | `[55, 72]` |
| 4 | 90 | true | `[55, 72, 90]` |

**Time complexity:** O(n), where n is the number of scores: one callback call each.

**Space complexity:** O(k) for the result, where k is the number of passing scores (output size). No other working space.

**Edge cases:** Nobody passing gives `[]`. A score equal to the pass mark is kept because the test is `>=`.

**Additional test:** `passingScores([50, 49], 50)` returns `[50]` (also asserted in the code above).

### Solution 23: Greet Everyone

```js
const assert = require('node:assert/strict');

function greetEveryone(names) {
  const greetings = [];
  names.forEach((name) => {
    greetings.push('Hello, ' + name + '!');
  });
  return greetings;
}

assert.deepEqual(greetEveryone(['Ana', 'Ben']), ['Hello, Ana!', 'Hello, Ben!']);
assert.deepEqual(greetEveryone([]), []);
assert.deepEqual(greetEveryone(['Zed']), ['Hello, Zed!']); // additional test: one name
assert.deepEqual(greetEveryone(['', 'Ana']), ['Hello, !', 'Hello, Ana!']); // edge case: an empty name
console.log('Solution 23: all tests passed');
```

**Approach:** `forEach` runs its callback for every element but returns `undefined`, so the greetings must be collected somewhere else: the array `greetings`, created before the loop and returned after it. Each callback call pushes one greeting. The result has the same order and length as `names`.

**Dry run:** the call `greetEveryone(['Ana', 'Ben'])`, step by step.

| Step | `name` | `greetings` afterwards |
|---|---|---|
| start | (none) | `[]` |
| 1 | `'Ana'` | `['Hello, Ana!']` |
| 2 | `'Ben'` | `['Hello, Ana!', 'Hello, Ben!']` |
| end | (none) | `return` hands back the array |

**Time complexity:** O(n), where n is the number of names: one callback call and one push each.

**Space complexity:** O(n) for the `greetings` array, which is the output.

**Edge cases:** An empty array gives `[]`. An empty name still produces a greeting, `'Hello, !'`.

**Additional test:** `greetEveryone(['Zed'])` returns `['Hello, Zed!']` (also asserted in the code above).

#### Improved approach: `map`

```js
const assert = require('node:assert/strict');

function greetEveryone(names) {
  return names.map((name) => 'Hello, ' + name + '!');
}

assert.deepEqual(greetEveryone(['Ana', 'Ben']), ['Hello, Ana!', 'Hello, Ben!']);
assert.deepEqual(greetEveryone([]), []);
assert.deepEqual(greetEveryone(['Zed']), ['Hello, Zed!']);
console.log('Improved Solution 23: all tests passed');
```

**Trade-offs:** `map` is made for "one output per input", so it needs no helper array and no `return` statement of its own. Use `forEach` when you only want an effect (printing, or collecting into something that is not a one-to-one copy) and `map` when you want the transformed array.

### Solution 24: Predict the Line

```js
const assert = require('node:assert/strict');

function predictLine() {
  return ['Mia', 'Rae', 'Noah', 'Quinn'];
}

// Check the prediction by really running the five steps.
function actualLine() {
  const line = ['Mia', 'Noah', 'Owen'];
  line.unshift('Zoe');
  line.pop();
  line.push('Quinn');
  line.shift();
  line.splice(1, 0, 'Rae');
  return line;
}

assert.deepEqual(predictLine(), ['Mia', 'Rae', 'Noah', 'Quinn']);
assert.deepEqual(predictLine(), actualLine()); // the prediction matches the real run
assert.equal(predictLine().length, 4); // additional test: one added at each end, one removed at each end, one inserted
console.log('Solution 24: all tests passed');
```

**Approach:** Treat every step as acting on whatever the previous step left behind, and write the whole array after each step. Methods at the front (`unshift`, `shift`) and at the end (`push`, `pop`) change the ends; `splice(1, 0, 'Rae')` removes zero elements and inserts `'Rae'` at index 1, pushing the rest back. The `actualLine` helper replays the steps to confirm the prediction.

**Dry run:** the five steps, written out.

| Step | Call | Removed or new length | The line afterwards |
|---|---|---|---|
| start | | | `['Mia', 'Noah', 'Owen']` |
| 1 | `unshift('Zoe')` | new length 4 | `['Zoe', 'Mia', 'Noah', 'Owen']` |
| 2 | `pop()` | removes `'Owen'` | `['Zoe', 'Mia', 'Noah']` |
| 3 | `push('Quinn')` | new length 4 | `['Zoe', 'Mia', 'Noah', 'Quinn']` |
| 4 | `shift()` | removes `'Zoe'` | `['Mia', 'Noah', 'Quinn']` |
| 5 | `splice(1, 0, 'Rae')` | removes nothing | `['Mia', 'Rae', 'Noah', 'Quinn']` |

**Time complexity:** O(1) for the prediction, which only builds a fixed four-element array. The replay is also a fixed number of steps on a fixed-size array.

**Space complexity:** O(1) auxiliary: a four-element array.

**Edge cases:** The common slip is applying a step to the **original** array instead of the latest one. Another is forgetting that `splice(1, 0, ...)` inserts **before** the element currently at index 1.

**Additional test:** the final line has four elements (also asserted in the code above).

### Solution 25: Cut Out a Section

```js
const assert = require('node:assert/strict');

function cutOut(items, start, count) {
  return items.splice(start, count);
}

const letters = ['a', 'b', 'c', 'd', 'e'];
assert.deepEqual(cutOut(letters, 1, 2), ['b', 'c']);
assert.deepEqual(letters, ['a', 'd', 'e']);

const numbers = [1, 2];
assert.deepEqual(cutOut(numbers, 0, 0), []); // edge case: cut nothing
assert.deepEqual(numbers, [1, 2]);

const all = ['x', 'y', 'z'];
assert.deepEqual(cutOut(all, 0, 3), ['x', 'y', 'z']); // additional test: cut everything
assert.deepEqual(all, []);
console.log('Solution 25: all tests passed');
```

**Approach:** `splice(start, count)` removes `count` elements starting at `start`, closes the gap, and returns the removed elements in a new array. Unlike `slice`, it changes the array it is called on, and that is what the problem asks for.

**Dry run:** the call `cutOut(letters, 1, 2)`, step by step.

| Step | What happens | `items` | Handed back |
|---|---|---|---|
| 1 | The call starts. | `['a', 'b', 'c', 'd', 'e']` | |
| 2 | `splice(1, 2)` takes `'b'` and `'c'` out. | `['a', 'd', 'e']` | |
| 3 | `return` hands back the removed pair. | `['a', 'd', 'e']` | `['b', 'c']` |

**Time complexity:** O(n), where n is the number of elements: the elements after the cut must move to close the gap.

**Space complexity:** O(k) for the returned array of the k removed elements (output). No other working space.

**Edge cases:** `count` of 0 removes nothing and returns `[]`. Cutting everything leaves an empty array.

**Additional test:** `cutOut(all, 0, 3)` returns all three elements and leaves `[]` (also asserted in the code above).

### Solution 26: Insert in the Middle

```js
const assert = require('node:assert/strict');

function insertAt(items, index, item) {
  items.splice(index, 0, item);
}

const letters = ['a', 'c', 'd'];
insertAt(letters, 1, 'b');
assert.deepEqual(letters, ['a', 'b', 'c', 'd']);

const numbers = [1, 2];
insertAt(numbers, 2, 3); // index equal to the length appends
assert.deepEqual(numbers, [1, 2, 3]);

const empty = [];
insertAt(empty, 0, 'first'); // edge case: insert into an empty array
assert.deepEqual(empty, ['first']);

insertAt(letters, 0, 'z'); // additional test: insert at the very front
assert.deepEqual(letters, ['z', 'a', 'b', 'c', 'd']);
console.log('Solution 26: all tests passed');
```

**Approach:** `splice(index, 0, item)` means "at `index`, remove 0 elements, and put `item` there". Everything from `index` onwards moves one slot towards the end. The array is changed in place and no `return` is needed.

**Dry run:** the call `insertAt(letters, 1, 'b')`, step by step.

| Step | What happens | `items` |
|---|---|---|
| 1 | The call starts. | `['a', 'c', 'd']` |
| 2 | `splice(1, 0, 'b')` removes nothing, moves `'c'` and `'d'` one slot back, and stores `'b'` at index 1. | `['a', 'b', 'c', 'd']` |
| 3 | The function ends. `letters` shows the change. | `['a', 'b', 'c', 'd']` |

**Time complexity:** O(n), where n is the number of elements: everything after `index` has to move. Inserting at the end is cheaper, at the front the most costly.

**Space complexity:** O(1) auxiliary. The array grows by one element, which is the result.

**Edge cases:** `index` equal to the length appends. An empty array accepts index 0. Index 0 inserts at the front.

**Additional test:** `insertAt(letters, 0, 'z')` puts `'z'` first (also asserted in the code above).

### Solution 27: Fix the Off-by-One

```js
const assert = require('node:assert/strict');

function fixedSum(numbers) {
  let total = 0;
  for (let index = 0; index < numbers.length; index++) {
    total = total + numbers[index];
  }
  return total;
}

assert.equal(fixedSum([10, 20, 30]), 60);
assert.equal(fixedSum([]), 0);
assert.equal(fixedSum([5]), 5); // additional test: one element
assert.equal(fixedSum([-3, 3, 4]), 4); // edge case: negatives
console.log('Solution 27: all tests passed');
```

**Approach:** An array with `length` elements has indexes `0` to `length - 1`. The condition `index <= numbers.length` lets the loop run once more with `index` equal to the length, reading a slot that does not exist. JavaScript gives `undefined` for it instead of an error, and `total + undefined` is `NaN`, which then spreads through the rest of the calculation. Changing `<=` to `<` stops the loop at the last real slot.

**Dry run:** the fixed code on `[10, 20, 30]`.

| Step | `index` | `index < 3`? | `numbers[index]` | `total` |
|---|---|---|---|---|
| start | 0 | yes | | 0 |
| 1 | 0 | yes | 10 | 10 |
| 2 | 1 | yes | 20 | 30 |
| 3 | 2 | yes | 30 | 60 |
| end | 3 | no, loop stops | (never read) | 60 |

The buggy `<=` would allow a fourth pass with `index` equal to 3, reading `undefined` and making `total` `NaN`.

**Time complexity:** O(n), where n is the number of elements: one addition each.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For an empty array the loop condition `0 < 0` is false at once, so the answer is 0 (the buggy version would have returned `NaN` here too).

**Additional test:** `fixedSum([5])` returns `5` (also asserted in the code above).

### Solution 28: Fix the Shared Array

```js
const assert = require('node:assert/strict');

function makeBackup(items) {
  return items.slice();
}

const scores = [50, 60];
const backup = makeBackup(scores);
scores.push(70);
assert.deepEqual(backup, [50, 60]); // the backup did not grow
assert.deepEqual(scores, [50, 60, 70]);

backup[0] = 0; // additional test: changing the backup does not change the original
assert.deepEqual(scores, [50, 60, 70]);

assert.deepEqual(makeBackup([]), []); // edge case: empty array
assert.equal(makeBackup(scores) === scores, false); // a different array every time
console.log('Solution 28: all tests passed');
```

**Approach:** `const backup = items;` copies the reference, so `backup` and `items` are two names for one array and any change shows up under both names. `items.slice()` with no arguments builds a **new** array with the same elements. Because the elements are numbers or strings (copied by value), the copy is completely independent.

**Dry run:** the test sequence.

| Step | What happens | `scores` | `backup` |
|---|---|---|---|
| 1 | `makeBackup(scores)` returns a copy. | `[50, 60]` | `[50, 60]` |
| 2 | `scores.push(70)` changes only `scores`. | `[50, 60, 70]` | `[50, 60]` |
| 3 | `backup[0] = 0` changes only `backup`. | `[50, 60, 70]` | `[0, 60]` |

**Time complexity:** O(n), where n is the number of elements: each is copied once.

**Space complexity:** O(n) for the copy, which is the output.

**Edge cases:** An empty array gives a new empty array. The result is never `===` to the input, because it is a different array.

**Additional test:** changing `backup[0]` leaves `scores` alone (also asserted in the code above).

### Solution 29: Same List?

```js
const assert = require('node:assert/strict');

function sameList(first, second) {
  if (first.length !== second.length) {
    return false;
  }
  for (let index = 0; index < first.length; index++) {
    if (first[index] !== second[index]) {
      return false;
    }
  }
  return true;
}

assert.equal(sameList([1, 2, 3], [1, 2, 3]), true);
assert.equal(sameList([1, 2, 3], [1, 3, 2]), false);
assert.equal(sameList([], []), true); // edge case: two empty arrays
assert.equal(sameList([1, 2], [1, 2, 3]), false); // additional test: different lengths
assert.equal(sameList(['a'], ['a']), true);
console.log('Solution 29: all tests passed');
```

**Approach:** Arrays can only be equal if they have the same length, so that check comes first and settles many cases at once. After that, compare the elements position by position and `return false` at the **first** mismatch. If the loop finishes without finding one, every position matched, so return `true` after the loop. The `return true` must be outside the loop, otherwise the function would answer after looking only at index 0.

**Dry run:** the call `sameList([1, 2, 3], [1, 3, 2])`, step by step.

| Step | Check | Result |
|---|---|---|
| 1 | lengths 3 and 3 | equal, continue |
| 2 | `index` 0: `1 !== 1` | false, continue |
| 3 | `index` 1: `2 !== 3` | true, `return false` |

**Time complexity:** O(n), where n is the length of the arrays: in the worst case every position is compared once.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two empty arrays are equal. A different length ends the function at once. The strict comparison treats `1` and `'1'` as different.

**Additional test:** `sameList([1, 2], [1, 2, 3])` returns `false` (also asserted in the code above).

### Solution 30: Title Case

```js
const assert = require('node:assert/strict');

function titleCase(sentence) {
  const words = sentence.split(' ');
  const capitalised = words.map((word) => word[0].toUpperCase() + word.slice(1));
  return capitalised.join(' ');
}

assert.equal(titleCase('the quick brown fox'), 'The Quick Brown Fox');
assert.equal(titleCase('hello'), 'Hello');
assert.equal(titleCase('Already Fine'), 'Already Fine'); // additional test: capitals stay capitals
assert.equal(titleCase('a b'), 'A B'); // edge case: one-letter words
console.log('Solution 30: all tests passed');
```

**Approach:** Three steps, one per line: `split(' ')` turns the text into an array of words; `map` replaces each word by its first character in capitals (`word[0].toUpperCase()`) followed by the rest of the word (`word.slice(1)`); `join(' ')` glues the words back with single spaces. Every method returns a new value, so the original text is untouched.

**Dry run:** the call `titleCase('the quick brown fox')`, step by step.

| Step | What happens | Result |
|---|---|---|
| 1 | `split(' ')` | `['the', 'quick', 'brown', 'fox']` |
| 2 | `map` on `'the'`: `'T'` + `'he'` | `'The'` |
| 3 | `map` on `'quick'`, `'brown'`, `'fox'` | `'Quick'`, `'Brown'`, `'Fox'` |
| 4 | `join(' ')` | `'The Quick Brown Fox'` |

**Time complexity:** O(n), where n is the number of characters in the sentence: splitting, rebuilding each word and joining each touch every character a constant number of times.

**Space complexity:** O(n) for the array of words and the new text.

**Edge cases:** One-letter words work (`'a'.slice(1)` is the empty string). An empty word, which the constraints exclude, would make `word[0]` `undefined` and `.toUpperCase()` would then fail with a `TypeError`.

**Additional test:** `titleCase('Already Fine')` returns `'Already Fine'` (also asserted in the code above).

### Solution 31: Top Student

```js
const assert = require('node:assert/strict');

function topStudent(names, scores) {
  let bestIndex = 0;
  for (let index = 1; index < scores.length; index++) {
    if (scores[index] > scores[bestIndex]) {
      bestIndex = index;
    }
  }
  return names[bestIndex];
}

assert.equal(topStudent(['Ana', 'Ben', 'Cy'], [72, 95, 88]), 'Ben');
assert.equal(topStudent(['Ana', 'Ben'], [90, 90]), 'Ana'); // additional test: a tie keeps the first
assert.equal(topStudent(['Zed'], [10]), 'Zed'); // edge case: one student
assert.equal(topStudent(['A', 'B', 'C'], [-3, -1, -2]), 'B'); // negative scores
console.log('Solution 31: all tests passed');
```

**Approach:** Track the index of the leader instead of the best score. Start with index 0, and whenever a later score is **strictly** greater than the leader's score, move `bestIndex` there. Because the two arrays are parallel, the same index finds the name at the end. Using `>` rather than `>=` keeps the earlier student on ties.

**Dry run:** the call `topStudent(['Ana', 'Ben', 'Cy'], [72, 95, 88])`, step by step.

| Step | `index` | `scores[index]` | `scores[bestIndex]` | Greater? | `bestIndex` afterwards |
|---|---|---|---|---|---|
| start | (none) | (none) | 72 | | 0 |
| 1 | 1 | 95 | 72 | yes | 1 |
| 2 | 2 | 88 | 95 | no | 1 |

The function returns `names[1]`, which is `'Ben'`.

**Time complexity:** O(n), where n is the number of students: one comparison per student after the first.

**Space complexity:** O(1) auxiliary: `bestIndex` and `index`.

**Edge cases:** One student means the loop never runs and `names[0]` is returned. Ties keep the earliest. Negative scores work because the starting candidate is a real element.

**Additional test:** `topStudent(['Ana', 'Ben'], [90, 90])` returns `'Ana'` (also asserted in the code above).

### Solution 32: Remove Duplicates

```js
const assert = require('node:assert/strict');

function removeDuplicates(items) {
  const result = [];
  for (const item of items) {
    if (!result.includes(item)) {
      result.push(item);
    }
  }
  return result;
}

assert.deepEqual(removeDuplicates([3, 1, 3, 2, 1]), [3, 1, 2]);
assert.deepEqual(removeDuplicates(['a', 'a', 'a']), ['a']);
assert.deepEqual(removeDuplicates([]), []); // edge case: empty input

const source = [1, 1, 2];
removeDuplicates(source);
assert.deepEqual(source, [1, 1, 2]); // additional test: the input is not changed
console.log('Solution 32: all tests passed');
```

**Approach:** Build the answer as you go. For each element, ask the **result so far** whether it already has this value; if not, push it. Because elements are visited in input order and only added the first time, the result keeps the order of first appearance. The input array is only read.

**Dry run:** the call `removeDuplicates([3, 1, 3, 2, 1])`, step by step.

| Step | `item` | Already in `result`? | `result` afterwards |
|---|---|---|---|
| start | (none) | | `[]` |
| 1 | 3 | no | `[3]` |
| 2 | 1 | no | `[3, 1]` |
| 3 | 3 | yes | `[3, 1]` |
| 4 | 2 | no | `[3, 1, 2]` |
| 5 | 1 | yes | `[3, 1, 2]` |

**Time complexity:** O(n²) in the worst case, where n is the number of elements: `includes` may scan the whole result for every element (when all values are different). For short arrays that is fine; later topics show faster ways.

**Space complexity:** O(k) for the result, where k is the number of distinct values (output). No other working space.

**Edge cases:** An empty array gives `[]`. All-equal input gives one element. `includes` treats `1` and `'1'` as different.

**Additional test:** the input `[1, 1, 2]` is unchanged after the call (also asserted in the code above).

### Solution 33: Running Totals

```js
const assert = require('node:assert/strict');

function runningTotals(numbers) {
  const totals = [];
  let total = 0;
  for (const number of numbers) {
    total = total + number;
    totals.push(total);
  }
  return totals;
}

assert.deepEqual(runningTotals([1, 2, 3, 4]), [1, 3, 6, 10]);
assert.deepEqual(runningTotals([]), []);
assert.deepEqual(runningTotals([5]), [5]); // edge case: one element
assert.deepEqual(runningTotals([2, -2, 2]), [2, 0, 2]); // additional test: totals can go down
console.log('Solution 33: all tests passed');
```

**Approach:** Each running total is the **previous total plus the current number**. One accumulator `total` carries the previous total forward, and after updating it we push a snapshot of its value into `totals`. Adding the entire prefix again for every position would repeat work that the accumulator already did.

**Dry run:** the call `runningTotals([1, 2, 3, 4])`, step by step.

| Step | `number` | `total` after adding | `totals` afterwards |
|---|---|---|---|
| start | (none) | 0 | `[]` |
| 1 | 1 | 1 | `[1]` |
| 2 | 2 | 3 | `[1, 3]` |
| 3 | 3 | 6 | `[1, 3, 6]` |
| 4 | 4 | 10 | `[1, 3, 6, 10]` |

**Time complexity:** O(n), where n is the number of elements: one addition and one push each.

**Space complexity:** O(n) for the `totals` array, which is the output, plus O(1) for `total`.

**Edge cases:** An empty array gives `[]`. Negative numbers make the totals go down, which is fine.

**Additional test:** `runningTotals([2, -2, 2])` returns `[2, 0, 2]` (also asserted in the code above).

### Solution 34: Neighbour Differences

```js
const assert = require('node:assert/strict');

function neighbourDifferences(numbers) {
  const differences = [];
  for (let index = 1; index < numbers.length; index++) {
    differences.push(numbers[index] - numbers[index - 1]);
  }
  return differences;
}

assert.deepEqual(neighbourDifferences([1, 4, 9, 16]), [3, 5, 7]);
assert.deepEqual(neighbourDifferences([7]), []);
assert.deepEqual(neighbourDifferences([]), []); // edge case: no numbers
assert.deepEqual(neighbourDifferences([5, 3]), [-2]); // additional test: a decrease is negative
console.log('Solution 34: all tests passed');
```

**Approach:** Every difference involves two slots: the current one and the one before it. Starting the loop at index 1 guarantees that `index - 1` is a real slot (index 0). The loop therefore runs `n - 1` times for `n` elements, and for zero or one element it does not run at all, which gives the required empty array without a special case.

**Dry run:** the call `neighbourDifferences([1, 4, 9, 16])`, step by step.

| Step | `index` | `numbers[index]` | `numbers[index - 1]` | `differences` afterwards |
|---|---|---|---|---|
| start | (none) | (none) | (none) | `[]` |
| 1 | 1 | 4 | 1 | `[3]` |
| 2 | 2 | 9 | 4 | `[3, 5]` |
| 3 | 3 | 16 | 9 | `[3, 5, 7]` |

**Time complexity:** O(n), where n is the number of elements: one subtraction per neighbouring pair.

**Space complexity:** O(n) for the result (output). No other working space.

**Edge cases:** Length 0 and length 1 give `[]`. A decrease gives a negative difference.

**Additional test:** `neighbourDifferences([5, 3])` returns `[-2]` (also asserted in the code above).

### Solution 35: Last N Items

```js
const assert = require('node:assert/strict');

function lastN(items, count) {
  if (count === 0) {
    return []; // slice(-0) would mean slice(0), which copies everything
  }
  return items.slice(-count);
}

assert.deepEqual(lastN(['a', 'b', 'c', 'd'], 2), ['c', 'd']);
assert.deepEqual(lastN(['a', 'b'], 5), ['a', 'b']);
assert.deepEqual(lastN(['a', 'b'], 0), []); // edge case: asking for none
assert.deepEqual(lastN([], 3), []); // additional test: empty array
assert.deepEqual(lastN([1, 2, 3], 3), [1, 2, 3]);
console.log('Solution 35: all tests passed');
```

**Approach:** A negative `start` in `slice` counts from the end, so `slice(-2)` is "the last two", and when the count is larger than the array, `slice` simply starts at the beginning. The one trap is a count of 0: `-0` is the same number as `0`, so `slice(-0)` copies the whole array. The guard at the top handles that case.

**Dry run:** the call `lastN(['a', 'b', 'c', 'd'], 2)`, step by step.

| Step | What happens | Result |
|---|---|---|
| 1 | `count === 0` is false, so the guard is skipped | |
| 2 | `slice(-2)`: start two places from the end, which is index 2 | |
| 3 | Elements from index 2 to the end are copied | `['c', 'd']` |

**Time complexity:** O(k), where k is the number of elements copied (at most `count`).

**Space complexity:** O(k) for the new array (output).

**Edge cases:** `count` of 0 gives `[]`; `count` larger than the length gives a copy of everything; an empty array gives `[]`.

**Additional test:** `lastN([], 3)` returns `[]` (also asserted in the code above).

#### Improved approach: compute the start index

```js
const assert = require('node:assert/strict');

function lastN(items, count) {
  let start = items.length - count;
  if (start < 0) {
    start = 0;
  }
  return items.slice(start);
}

assert.deepEqual(lastN(['a', 'b', 'c', 'd'], 2), ['c', 'd']);
assert.deepEqual(lastN(['a', 'b'], 5), ['a', 'b']);
assert.deepEqual(lastN(['a', 'b'], 0), []); // start equals the length, so slice gives []
assert.deepEqual(lastN([], 3), []);
console.log('Improved Solution 35: all tests passed');
```

**Trade-offs:** Working out the start index yourself uses only non-negative numbers, so there is no `-0` surprise and no separate zero case: for `count` 0 the start equals the length and `slice` returns an empty array. It needs one extra clamp for the "too many" case. The negative-index version is shorter but hides a trap.

### Solution 36: Interleave

```js
const assert = require('node:assert/strict');

function interleave(first, second) {
  const result = [];
  let longest = first.length;
  if (second.length > longest) {
    longest = second.length;
  }
  for (let index = 0; index < longest; index++) {
    if (index < first.length) {
      result.push(first[index]);
    }
    if (index < second.length) {
      result.push(second[index]);
    }
  }
  return result;
}

assert.deepEqual(interleave([1, 3, 5], [2, 4, 6]), [1, 2, 3, 4, 5, 6]);
assert.deepEqual(interleave([1, 2, 3], [9]), [1, 9, 2, 3]);
assert.deepEqual(interleave([], ['a', 'b']), ['a', 'b']); // edge case: one side empty
assert.deepEqual(interleave([], []), []);
assert.deepEqual(interleave(['x'], ['y', 'z']), ['x', 'y', 'z']); // additional test: second is longer
console.log('Solution 36: all tests passed');
```

**Approach:** One index walks across both arrays. The loop must run as many times as the **longer** array has elements, otherwise the tail of the longer one would be lost. On each pass, an element is taken from an array only if the index is still inside it, which is what makes unequal lengths work: the shorter array simply stops contributing.

**Dry run:** the call `interleave([1, 2, 3], [9])`, step by step.

| Step | `index` | From `first` | From `second` | `result` afterwards |
|---|---|---|---|---|
| start | (none) | | | `[]` (`longest` is 3) |
| 1 | 0 | `0 < 3`: push 1 | `0 < 1`: push 9 | `[1, 9]` |
| 2 | 1 | `1 < 3`: push 2 | `1 < 1` is false: skip | `[1, 9, 2]` |
| 3 | 2 | `2 < 3`: push 3 | `2 < 1` is false: skip | `[1, 9, 2, 3]` |

**Time complexity:** O(n + m), where n and m are the lengths of the two arrays: the loop runs max(n, m) times and every element is pushed once.

**Space complexity:** O(n + m) for the result (output).

**Edge cases:** Both empty gives `[]` (the loop never runs). One side empty gives a copy of the other.

**Additional test:** `interleave(['x'], ['y', 'z'])` returns `['x', 'y', 'z']` (also asserted in the code above).

### Solution 37: Smallest and Largest Together

```js
const assert = require('node:assert/strict');

function minAndMax(numbers) {
  let smallest = numbers[0];
  let largest = numbers[0];
  for (const number of numbers) {
    if (number < smallest) {
      smallest = number;
    }
    if (number > largest) {
      largest = number;
    }
  }
  return [smallest, largest];
}

assert.deepEqual(minAndMax([4, 9, 1, 7]), [1, 9]);
assert.deepEqual(minAndMax([5]), [5, 5]); // edge case: one element is both
assert.deepEqual(minAndMax([-3, -8]), [-8, -3]); // additional test: negatives
assert.deepEqual(minAndMax([2, 2, 2]), [2, 2]);
console.log('Solution 37: all tests passed');
```

**Approach:** Two candidates start at the first element. For every element, two independent questions are asked: is it smaller than the smallest so far, is it larger than the largest so far? One pass answers both, instead of running the "largest" loop and then a "smallest" loop. The two results come back together in a two-element array. (The first element is compared with itself on the first pass, which changes nothing.)

**Dry run:** the call `minAndMax([4, 9, 1, 7])`, step by step.

| Step | `number` | `smallest` | `largest` |
|---|---|---|---|
| start | (none) | 4 | 4 |
| 1 | 4 | 4 | 4 |
| 2 | 9 | 4 | 9 |
| 3 | 1 | 1 | 9 |
| 4 | 7 | 1 | 9 |

**Time complexity:** O(n), where n is the number of elements: one pass with two comparisons per element. Two separate loops would also be O(n) but would read the array twice.

**Space complexity:** O(1) auxiliary: two variables, plus the two-element output array.

**Edge cases:** A single element is returned as `[x, x]`. Repeated values are harmless. Negative numbers work because the starting values are real elements.

**Additional test:** `minAndMax([-3, -8])` returns `[-8, -3]` (also asserted in the code above).

### Solution 38: Remove Every Match

```js
const assert = require('node:assert/strict');

function removeAllInPlace(items, target) {
  let removed = 0;
  for (let index = items.length - 1; index >= 0; index--) {
    if (items[index] === target) {
      items.splice(index, 1);
      removed = removed + 1;
    }
  }
  return removed;
}

const letters = ['a', 'b', 'a', 'a', 'c'];
assert.equal(removeAllInPlace(letters, 'a'), 3);
assert.deepEqual(letters, ['b', 'c']);

const numbers = [1, 2];
assert.equal(removeAllInPlace(numbers, 9), 0);
assert.deepEqual(numbers, [1, 2]); // edge case: no match, no change

const twos = [2, 2, 3];
assert.equal(removeAllInPlace(twos, 2), 2); // additional test: the case that breaks a forward loop
assert.deepEqual(twos, [3]);
console.log('Solution 38: all tests passed');
```

**Approach:** Going **backwards**, a removal at `index` only shifts elements that sit at higher indexes, and those have already been checked. The elements still to be visited (lower indexes) do not move, so none is skipped. A forward loop fails because after removing the element at `index`, the next element slides into `index` and the loop moves on without looking at it.

**Dry run:** the call `removeAllInPlace(['a', 'b', 'a', 'a', 'c'], 'a')`, step by step.

| Step | `index` | `items[index]` | Match? | `items` afterwards | `removed` |
|---|---|---|---|---|---|
| start | 4 | | | `['a', 'b', 'a', 'a', 'c']` | 0 |
| 1 | 4 | `'c'` | no | same | 0 |
| 2 | 3 | `'a'` | yes | `['a', 'b', 'a', 'c']` | 1 |
| 3 | 2 | `'a'` | yes | `['a', 'b', 'c']` | 2 |
| 4 | 1 | `'b'` | no | same | 2 |
| 5 | 0 | `'a'` | yes | `['b', 'c']` | 3 |

**Time complexity:** O(n²) in the worst case, where n is the number of elements: each `splice` may move up to n elements, and there may be up to n removals. For the work asked here that is acceptable; building a new array with `filter` would be O(n).

**Space complexity:** O(1) auxiliary: the array is changed in place.

**Edge cases:** No match changes nothing and returns 0. An array where every element matches ends up empty.

**Additional test:** `removeAllInPlace([2, 2, 3], 2)` returns `2` and leaves `[3]` (also asserted in the code above).

### Solution 39: Trimmed Average

```js
const assert = require('node:assert/strict');

function trimmedAverage(scores) {
  const remaining = scores.slice();
  let smallest = remaining[0];
  let largest = remaining[0];
  for (const score of remaining) {
    if (score < smallest) {
      smallest = score;
    }
    if (score > largest) {
      largest = score;
    }
  }
  remaining.splice(remaining.indexOf(smallest), 1);
  remaining.splice(remaining.indexOf(largest), 1);

  let total = 0;
  for (const score of remaining) {
    total = total + score;
  }
  return total / remaining.length;
}

const scores = [5, 9, 7, 1];
assert.equal(trimmedAverage(scores), 6);
assert.deepEqual(scores, [5, 9, 7, 1]); // the input is not changed
assert.equal(trimmedAverage([4, 4, 4]), 4); // edge case: only one of each extreme is removed
assert.equal(trimmedAverage([1, 2, 3, 4]), 2.5); // additional test: a half
assert.equal(trimmedAverage([10, 20, 30]), 20);
console.log('Solution 39: all tests passed');
```

**Approach:** Copy first, so the caller's array is safe. One pass finds the smallest and largest values. `indexOf` turns each value into a position, and `splice(position, 1)` removes exactly one occurrence. The largest is looked up **after** the smallest has been removed, which is still correct: if all values are equal, the second `indexOf` simply finds another occurrence. Then sum and divide.

**Dry run:** the call `trimmedAverage([5, 9, 7, 1])`, step by step.

| Step | What happens | `remaining` | `smallest` | `largest` |
|---|---|---|---|---|
| 1 | copy, then one pass finds the extremes | `[5, 9, 7, 1]` | 1 | 9 |
| 2 | `splice(indexOf(1), 1)`: `indexOf(1)` is 3 | `[5, 9, 7]` | 1 | 9 |
| 3 | `splice(indexOf(9), 1)`: `indexOf(9)` is 1 | `[5, 7]` | 1 | 9 |
| 4 | total is `5 + 7 = 12`; divide by 2 | `[5, 7]` | | returns 6 |

**Time complexity:** O(n), where n is the number of scores: the copy, the scan, two `indexOf` calls, two splices and the sum are each at most one pass.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** With exactly three scores the average of the one middle score is returned. Equal extremes remove only one occurrence each.

**Additional test:** `trimmedAverage([1, 2, 3, 4])` returns `2.5` (also asserted in the code above).

#### Improved approach: no copy needed

```js
const assert = require('node:assert/strict');

function trimmedAverage(scores) {
  let total = 0;
  let smallest = scores[0];
  let largest = scores[0];
  for (const score of scores) {
    total = total + score;
    if (score < smallest) {
      smallest = score;
    }
    if (score > largest) {
      largest = score;
    }
  }
  return (total - smallest - largest) / (scores.length - 2);
}

assert.equal(trimmedAverage([5, 9, 7, 1]), 6);
assert.equal(trimmedAverage([4, 4, 4]), 4);
assert.equal(trimmedAverage([1, 2, 3, 4]), 2.5);
assert.equal(trimmedAverage([10, 20, 30]), 20);
console.log('Improved Solution 39: all tests passed');
```

**Trade-offs:** The sum of everything minus the smallest minus the largest equals the sum of the rest, so one pass and no copy are enough: less memory and less code. The copy-and-splice version is closer to the problem's wording and practises `indexOf` and `splice`; the arithmetic version is better once you see the shortcut.

### Solution 40: Clean the List

```js
const assert = require('node:assert/strict');

function cleanList(text) {
  const pieces = text.split(',');
  const cleaned = pieces.map((piece) => piece.trim().toLowerCase());
  return cleaned.filter((piece) => piece.length > 0);
}

assert.deepEqual(cleanList(' Apple, banana ,, Cherry '), ['apple', 'banana', 'cherry']);
assert.deepEqual(cleanList(''), []); // edge case: empty text splits into one empty piece, which is filtered out
assert.deepEqual(cleanList('one'), ['one']); // additional test: no commas
assert.deepEqual(cleanList(' , , '), []);
console.log('Solution 40: all tests passed');
```

**Approach:** Three array steps, each working on the array from the step before. `split(',')` cuts the text at every comma. `map` cleans each piece with `trim()` (remove surrounding spaces) and `toLowerCase()`. `filter` keeps only pieces that still have characters. The order matters: a piece such as `' '` is only empty **after** trimming.

**Dry run:** the call `cleanList(' Apple, banana ,, Cherry ')`, step by step.

| Step | What happens | Result |
|---|---|---|
| 1 | `split(',')` | `[' Apple', ' banana ', '', ' Cherry ']` |
| 2 | `map` with `trim().toLowerCase()` | `['apple', 'banana', '', 'cherry']` |
| 3 | `filter` keeps `length > 0` | `['apple', 'banana', 'cherry']` |

**Time complexity:** O(n), where n is the number of characters in the text: each step passes over the text or its pieces once.

**Space complexity:** O(n) for the intermediate arrays and the result.

**Edge cases:** An empty text, or only commas and spaces, gives `[]`. A single item without commas gives a one-element array.

**Additional test:** `cleanList('one')` returns `['one']` (also asserted in the code above).

### Solution 41: Reverse by Swapping

```js
const assert = require('node:assert/strict');

function reverseBySwapping(items) {
  let left = 0;
  let right = items.length - 1;
  while (left < right) {
    const spare = items[left];
    items[left] = items[right];
    items[right] = spare;
    left = left + 1;
    right = right - 1;
  }
}

const numbers = [1, 2, 3, 4, 5];
reverseBySwapping(numbers);
assert.deepEqual(numbers, [5, 4, 3, 2, 1]);

const pair = ['a', 'b'];
reverseBySwapping(pair);
assert.deepEqual(pair, ['b', 'a']);

const empty = [];
reverseBySwapping(empty);
assert.deepEqual(empty, []); // edge case: right starts at -1, the loop never runs

const four = [1, 2, 3, 4]; // additional test: even length
reverseBySwapping(four);
assert.deepEqual(four, [4, 3, 2, 1]);
console.log('Solution 41: all tests passed');
```

**Approach:** Element `i` must end up where element `length - 1 - i` is now, and the other way round, so reversing means swapping mirror pairs. Two indexes start at the two ends and move inwards. Each swap uses a spare box, because overwriting one slot first would lose its value. The loop stops when `left` reaches `right` (a middle element in an odd-length array) or passes it (even length): all pairs are done by then.

**Dry run:** the call `reverseBySwapping([1, 2, 3, 4, 5])`, step by step.

| Step | `left` | `right` | `left < right`? | `spare` | `items` afterwards |
|---|---|---|---|---|---|
| start | 0 | 4 | yes | | `[1, 2, 3, 4, 5]` |
| 1 | 0 | 4 | yes | 1 | `[5, 2, 3, 4, 1]` |
| 2 | 1 | 3 | yes | 2 | `[5, 4, 3, 2, 1]` |
| end | 2 | 2 | no, loop stops | | `[5, 4, 3, 2, 1]` |

**Time complexity:** O(n), where n is the number of elements: about n / 2 swaps.

**Space complexity:** O(1) auxiliary: `left`, `right` and `spare`. No second array is used.

**Edge cases:** Empty and one-element arrays never enter the loop. Odd lengths leave the middle element in place.

**Additional test:** `[1, 2, 3, 4]` becomes `[4, 3, 2, 1]` (also asserted in the code above).

### Solution 42: Grade Report

```js
const assert = require('node:assert/strict');

function gradeReport(names, scores) {
  if (scores.length === 0) {
    return [];
  }
  let total = 0;
  for (const score of scores) {
    total = total + score;
  }
  const average = total / scores.length;

  const lines = [];
  for (let index = 0; index < names.length; index++) {
    let line = names[index] + ': ' + scores[index];
    if (scores[index] > average) {
      line = line + ' (above average)';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(gradeReport(['Ana', 'Ben', 'Cy'], [72, 95, 88]), [
  'Ana: 72',
  'Ben: 95 (above average)',
  'Cy: 88 (above average)',
]);
assert.deepEqual(gradeReport(['Zed'], [50]), ['Zed: 50']);
assert.deepEqual(gradeReport([], []), []); // edge case: no students, no division by zero
assert.deepEqual(gradeReport(['A', 'B'], [60, 60]), ['A: 60', 'B: 60']); // additional test: nobody is strictly above
console.log('Solution 42: all tests passed');
```

**Approach:** Two stages. First, one loop gives the total, and dividing by the count gives the class average, which is computed **once**. Second, an index loop builds each line from `names[index]` and `scores[index]`, which describe the same student, and adds the suffix only for scores strictly above the average. An early return handles the empty class, where the average would be `0 / 0`.

**Dry run:** the call `gradeReport(['Ana', 'Ben', 'Cy'], [72, 95, 88])`, step by step.

| Step | What happens | `average` | `lines` afterwards |
|---|---|---|---|
| 1 | total of the scores is 255, count 3 | 85 | `[]` |
| 2 | index 0: `'Ana: 72'`, `72 > 85` is false | 85 | `['Ana: 72']` |
| 3 | index 1: `'Ben: 95'`, `95 > 85`, add suffix | 85 | `['Ana: 72', 'Ben: 95 (above average)']` |
| 4 | index 2: `'Cy: 88'`, `88 > 85`, add suffix | 85 | all three lines |

**Time complexity:** O(n), where n is the number of students: one pass to total and one pass to build.

**Space complexity:** O(n) for the lines (output).

**Edge cases:** No students returns `[]`. A score equal to the average does not get the suffix. Computing the average inside the second loop would repeat the same work n times.

**Additional test:** `gradeReport(['A', 'B'], [60, 60])` has no suffixes (also asserted in the code above).

### Solution 43: Digit Counts

```js
const assert = require('node:assert/strict');

function digitCounts(digits) {
  const counts = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  for (const digit of digits) {
    counts[digit] = counts[digit] + 1;
  }
  return counts;
}

assert.deepEqual(digitCounts([1, 1, 3, 9, 1]), [0, 3, 0, 1, 0, 0, 0, 0, 0, 1]);
assert.deepEqual(digitCounts([]), [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]); // edge case: nothing to count
assert.deepEqual(digitCounts([0, 0]), [2, 0, 0, 0, 0, 0, 0, 0, 0, 0]); // additional test: the digit 0 is slot 0
assert.equal(digitCounts([7, 7, 7])[7], 3);
console.log('Solution 43: all tests passed');
```

**Approach:** The counting array has one slot per possible digit. A digit value is a valid index (0 to 9), so `counts[digit]` is the exact slot to increase: no loop through the counts and no `if` is needed. Reading the slot, adding 1 and writing it back is the same update as `score = score + 1;` from the first lesson.

**Dry run:** the call `digitCounts([1, 1, 3, 9, 1])`, step by step.

| Step | `digit` | Slot changed | `counts` afterwards |
|---|---|---|---|
| start | (none) | | `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]` |
| 1 | 1 | `counts[1]` | `[0, 1, 0, 0, 0, 0, 0, 0, 0, 0]` |
| 2 | 1 | `counts[1]` | `[0, 2, 0, 0, 0, 0, 0, 0, 0, 0]` |
| 3 | 3 | `counts[3]` | `[0, 2, 0, 1, 0, 0, 0, 0, 0, 0]` |
| 4 | 9 | `counts[9]` | `[0, 2, 0, 1, 0, 0, 0, 0, 0, 1]` |
| 5 | 1 | `counts[1]` | `[0, 3, 0, 1, 0, 0, 0, 0, 0, 1]` |

**Time complexity:** O(n), where n is the number of digits: one update each.

**Space complexity:** O(1) auxiliary: the counting array always has 10 slots, whatever n is (it is also the output).

**Edge cases:** No digits returns ten zeros. The digit 0 uses slot 0. A value outside 0 to 9 would not have a slot (excluded by the constraints).

**Additional test:** `digitCounts([0, 0])` returns 2 in slot 0 (also asserted in the code above).

### Solution 44: Missing Number

```js
const assert = require('node:assert/strict');

function missingNumber(numbers) {
  for (let candidate = 0; candidate <= numbers.length; candidate++) {
    if (!numbers.includes(candidate)) {
      return candidate;
    }
  }
}

assert.equal(missingNumber([3, 0, 1]), 2);
assert.equal(missingNumber([]), 0); // edge case: the range is just 0
assert.equal(missingNumber([1]), 0); // additional test: the smallest value is missing
assert.equal(missingNumber([0, 1, 2]), 3); // the largest value is missing
console.log('Solution 44: all tests passed');
```

**Approach:** If the array has `n` elements, the range is `0` to `n`. Try each candidate in turn and ask whether the array includes it; the first candidate that is not included is the answer. Because exactly one number is missing, the loop always returns.

**Dry run:** the call `missingNumber([3, 0, 1])`, step by step.

| Step | `candidate` | `numbers.includes(candidate)` | Result |
|---|---|---|---|
| 1 | 0 | true | keep going |
| 2 | 1 | true | keep going |
| 3 | 2 | false | `return 2` |

**Time complexity:** O(n²), where n is the number of elements: up to n + 1 candidates, and each `includes` may scan up to n elements.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0 on the first candidate. The missing number can be the smallest (0) or the largest (n).

**Additional test:** `missingNumber([1])` returns `0` (also asserted in the code above).

#### Improved approach: the sum formula

```js
const assert = require('node:assert/strict');

function missingNumber(numbers) {
  const n = numbers.length;
  const expectedTotal = (n * (n + 1)) / 2; // 0 + 1 + ... + n
  let actualTotal = 0;
  for (const number of numbers) {
    actualTotal = actualTotal + number;
  }
  return expectedTotal - actualTotal;
}

assert.equal(missingNumber([3, 0, 1]), 2);
assert.equal(missingNumber([]), 0);
assert.equal(missingNumber([1]), 0);
assert.equal(missingNumber([0, 1, 2]), 3);
console.log('Improved Solution 44: all tests passed');
```

**Trade-offs:** The numbers `0` to `n` add up to `n * (n + 1) / 2`. If one is missing, the actual sum is smaller by exactly that number. The difference is the answer after one pass: O(n) time and O(1) space, against O(n²) for the `includes` version. The formula needs the "distinct numbers from `0..n`" promise, while the `includes` version is easier to see at a glance.

### Solution 45: Longest Run

```js
const assert = require('node:assert/strict');

function longestRun(items) {
  if (items.length === 0) {
    return 0;
  }
  let best = 1;
  let current = 1;
  for (let index = 1; index < items.length; index++) {
    if (items[index] === items[index - 1]) {
      current = current + 1;
    } else {
      current = 1;
    }
    if (current > best) {
      best = current;
    }
  }
  return best;
}

assert.equal(longestRun([1, 1, 2, 2, 2, 3]), 3);
assert.equal(longestRun(['a', 'b', 'a']), 1);
assert.equal(longestRun([]), 0); // edge case: no elements, no runs
assert.equal(longestRun([7]), 1);
assert.equal(longestRun([4, 4, 4, 4]), 4); // additional test: the whole array is one run
console.log('Solution 45: all tests passed');
```

**Approach:** A run grows while each element equals the one before it, and a new run of length 1 starts when it does not. `current` is the length of the run that ends at the element being examined. After each update, if it beats `best`, it becomes the new `best`. The empty array is handled first, because every non-empty array has a run of at least 1.

**Dry run:** the call `longestRun([1, 1, 2, 2, 2, 3])`, step by step.

| Step | `index` | `items[index]` vs `items[index - 1]` | `current` | `best` |
|---|---|---|---|---|
| start | (none) | | 1 | 1 |
| 1 | 1 | 1 equals 1 | 2 | 2 |
| 2 | 2 | 2 differs from 1 | 1 | 2 |
| 3 | 3 | 2 equals 2 | 2 | 2 |
| 4 | 4 | 2 equals 2 | 3 | 3 |
| 5 | 5 | 3 differs from 2 | 1 | 3 |

**Time complexity:** O(n), where n is the number of elements: one pass with one comparison each.

**Space complexity:** O(1) auxiliary: `best`, `current` and `index`.

**Edge cases:** Empty array: 0. One element: 1. A whole array of equal values: its length. Remembering to update `best` only **after** adjusting `current` is what makes the last run count.

**Additional test:** `longestRun([4, 4, 4, 4])` returns `4` (also asserted in the code above).

### Solution 46: Best Profit

```js
const assert = require('node:assert/strict');

function bestProfit(prices) {
  let best = 0;
  for (let buyDay = 0; buyDay < prices.length; buyDay++) {
    for (let sellDay = buyDay + 1; sellDay < prices.length; sellDay++) {
      const profit = prices[sellDay] - prices[buyDay];
      if (profit > best) {
        best = profit;
      }
    }
  }
  return best;
}

assert.equal(bestProfit([7, 1, 5, 3, 6, 4]), 5);
assert.equal(bestProfit([7, 6, 4, 3, 1]), 0);
assert.equal(bestProfit([]), 0); // edge case: no days
assert.equal(bestProfit([5]), 0); // additional test: one day, nothing to sell to
assert.equal(bestProfit([2, 4]), 2);
console.log('Solution 46: all tests passed');
```

**Approach:** Try every pair of days where the sell day comes after the buy day, work out the profit, and remember the largest. `best` starts at 0, so if every trade loses money, 0 is returned (the "do nothing" option). The inner loop starts at `buyDay + 1` so that you can only sell later.

**Dry run:** the call `bestProfit([7, 1, 5, 3, 6, 4])`, showing the buy days.

| `buyDay` | Price | Best sale after it | Profit | `best` afterwards |
|---|---|---|---|---|
| 0 | 7 | 6 on day 4 | -1 | 0 |
| 1 | 1 | 6 on day 4 | 5 | 5 |
| 2 | 5 | 6 on day 4 | 1 | 5 |
| 3 | 3 | 6 on day 4 | 3 | 5 |
| 4 | 6 | 4 on day 5 | -2 | 5 |
| 5 | 4 | no later day | (no trade) | 5 |

**Time complexity:** O(n²), where n is the number of days: about n × (n − 1) / 2 pairs are examined.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array or a single day gives 0. A steadily falling price gives 0.

**Additional test:** `bestProfit([2, 4])` returns `2` (also asserted in the code above).

#### Improved approach: remember the lowest price so far

```js
const assert = require('node:assert/strict');

function bestProfit(prices) {
  if (prices.length === 0) {
    return 0;
  }
  let lowestSoFar = prices[0];
  let best = 0;
  for (let day = 1; day < prices.length; day++) {
    const profitIfSoldToday = prices[day] - lowestSoFar;
    if (profitIfSoldToday > best) {
      best = profitIfSoldToday;
    }
    if (prices[day] < lowestSoFar) {
      lowestSoFar = prices[day];
    }
  }
  return best;
}

assert.equal(bestProfit([7, 1, 5, 3, 6, 4]), 5);
assert.equal(bestProfit([7, 6, 4, 3, 1]), 0);
assert.equal(bestProfit([]), 0);
assert.equal(bestProfit([5]), 0);
assert.equal(bestProfit([2, 4]), 2);
console.log('Improved Solution 46: all tests passed');
```

**Trade-offs:** For a fixed selling day the best buying day is the cheapest day before it, so remembering the lowest price so far replaces the whole inner loop. The result is one pass: O(n) time and O(1) space, against O(n²) for the pairs. The nested-loop version is easier to believe at first glance and makes a good checker for the faster one.

### Solution 47: Mountain Check

```js
const assert = require('node:assert/strict');

function isMountain(heights) {
  const last = heights.length - 1;
  let index = 0;

  while (index < last && heights[index] < heights[index + 1]) {
    index = index + 1; // walk uphill
  }
  if (index === 0 || index === last) {
    return false; // no uphill part, or no downhill part
  }

  while (index < last && heights[index] > heights[index + 1]) {
    index = index + 1; // walk downhill
  }
  return index === last;
}

assert.equal(isMountain([1, 3, 5, 4, 2]), true);
assert.equal(isMountain([1, 2, 3]), false);
assert.equal(isMountain([1, 3, 3, 2]), false);
assert.equal(isMountain([3, 2, 1]), false); // additional test: only downhill
assert.equal(isMountain([]), false); // edge case: empty
assert.equal(isMountain([2]), false);
assert.equal(isMountain([1, 2, 1]), true); // the smallest mountain
console.log('Solution 47: all tests passed');
```

**Approach:** One index walks the array twice in a row. The first `while` climbs as long as the next element is strictly larger. If it stopped at index 0 (no climb) or at the last slot (no descent), it is not a mountain. The second `while` descends as long as the next element is strictly smaller. If the index then sits on the last slot, every step after the peak went down, so the shape is a mountain. A flat step stops both loops early and leaves the index short of the end.

**Dry run:** the call `isMountain([1, 3, 5, 4, 2])`, with `last` equal to 4.

| Step | Loop | `index` | Test | `index` afterwards |
|---|---|---|---|---|
| 1 | uphill | 0 | `1 < 3` yes | 1 |
| 2 | uphill | 1 | `3 < 5` yes | 2 |
| 3 | uphill | 2 | `5 < 4` no, stop | 2 |
| 4 | check | 2 | not 0 and not 4, continue | 2 |
| 5 | downhill | 2 | `5 > 4` yes | 3 |
| 6 | downhill | 3 | `4 > 2` yes | 4 |
| 7 | end | 4 | `index < last` is false, stop | 4 |

The function returns `4 === 4`, which is `true`.

**Time complexity:** O(n), where n is the number of elements: each element is passed once by one of the two loops.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives `last = -1`, so both checks fail safely. One element stays at index 0 and returns `false`. A flat step stops the uphill loop (equal is not smaller) or the downhill loop.

**Additional test:** `isMountain([3, 2, 1])` returns `false` because there is no uphill part (also asserted in the code above).

### Solution 48: Pascal Row

```js
const assert = require('node:assert/strict');

function pascalRow(rowNumber) {
  let row = [1];
  for (let rowIndex = 1; rowIndex <= rowNumber; rowIndex++) {
    const nextRow = [1];
    for (let index = 1; index < row.length; index++) {
      nextRow.push(row[index - 1] + row[index]);
    }
    nextRow.push(1);
    row = nextRow;
  }
  return row;
}

assert.deepEqual(pascalRow(4), [1, 4, 6, 4, 1]);
assert.deepEqual(pascalRow(0), [1]); // edge case: the first row
assert.deepEqual(pascalRow(1), [1, 1]);
assert.deepEqual(pascalRow(5), [1, 5, 10, 10, 5, 1]); // additional test
console.log('Solution 48: all tests passed');
```

**Approach:** Each row is built from the row before it. The new row starts with 1, then gets the sum of every pair of neighbours of the old row (`row[index - 1] + row[index]`), and ends with 1. The variable `row` is then pointed at the new row and the process repeats `rowNumber` times. `row` must be a `let` because it is replaced by a new array each round.

**Dry run:** the call `pascalRow(3)`, step by step.

| Step | `rowIndex` | Building `nextRow` from `row` | `row` afterwards |
|---|---|---|---|
| start | | | `[1]` |
| 1 | 1 | `[1]`, no pairs, then push 1 | `[1, 1]` |
| 2 | 2 | `[1]`, pair `1 + 1 = 2`, then push 1 | `[1, 2, 1]` |
| 3 | 3 | `[1]`, pairs `1 + 2 = 3` and `2 + 1 = 3`, then push 1 | `[1, 3, 3, 1]` |

**Time complexity:** O(n²), where n is `rowNumber`: row `k` has about `k` elements, and the rows `1` to `n` are all built.

**Space complexity:** O(n) auxiliary: two rows of up to n + 1 elements exist at a time (and the final row is the output).

**Edge cases:** Row 0 never enters the loop and returns `[1]`. Row 1 has no pairs to add.

**Additional test:** `pascalRow(5)` returns `[1, 5, 10, 10, 5, 1]` (also asserted in the code above).

### Solution 49: Last Survivor

```js
const assert = require('node:assert/strict');

function lastSurvivor(count, step) {
  const people = [];
  for (let person = 1; person <= count; person++) {
    people.push(person);
  }

  let index = 0;
  while (people.length > 1) {
    index = (index + step - 1) % people.length;
    people.splice(index, 1);
  }
  return people[0];
}

assert.equal(lastSurvivor(5, 2), 3);
assert.equal(lastSurvivor(1, 3), 1); // edge case: one person
assert.equal(lastSurvivor(7, 3), 4); // additional test: a longer circle
assert.equal(lastSurvivor(4, 1), 4); // step 1 removes people in order, so the last one survives
console.log('Solution 49: all tests passed');
```

**Approach:** The array holds the people still in the circle, in order. `index` is where counting starts. Counting `step` people starting there lands on `index + step - 1`, and `% people.length` wraps past the end of the array back to the start, which is what makes it a circle. `splice(index, 1)` removes that person; the person after them slides into the same index, so `index` already points at where counting restarts.

**Dry run:** the call `lastSurvivor(5, 2)`, step by step.

| Step | `index` before | `(index + 1) % length` | Removed | `people` afterwards |
|---|---|---|---|---|
| start | 0 | | | `[1, 2, 3, 4, 5]` |
| 1 | 0 | `1 % 5 = 1` | 2 | `[1, 3, 4, 5]` |
| 2 | 1 | `2 % 4 = 2` | 4 | `[1, 3, 5]` |
| 3 | 2 | `3 % 3 = 0` | 1 | `[3, 5]` |
| 4 | 0 | `1 % 2 = 1` | 5 | `[3]` |

The function returns `people[0]`, which is 3.

**Time complexity:** O(n²) in the worst case, where n is `count`: n − 1 removals, and each `splice` may move up to n elements.

**Space complexity:** O(n) for the array of people.

**Edge cases:** A single person never enters the loop. With `step` 1, the first person in the current circle is removed each time, so the last person survives. When `step` is larger than the number of people left, `%` wraps around correctly.

**Additional test:** `lastSurvivor(7, 3)` returns `4` (also asserted in the code above).

### Solution 50: Plus One

```js
const assert = require('node:assert/strict');

function plusOne(digits) {
  const result = digits.slice();
  for (let index = result.length - 1; index >= 0; index--) {
    if (result[index] < 9) {
      result[index] = result[index] + 1;
      return result; // no carry left to pass on
    }
    result[index] = 0; // 9 + 1 is 10: write 0 and carry 1 to the next digit
  }
  result.unshift(1); // every digit was 9, so the number grows by one digit
  return result;
}

assert.deepEqual(plusOne([1, 2, 9]), [1, 3, 0]);
assert.deepEqual(plusOne([9, 9]), [1, 0, 0]);
assert.deepEqual(plusOne([0]), [1]); // edge case: zero plus one
assert.deepEqual(plusOne([1, 2, 3]), [1, 2, 4]); // additional test: no carry at all

const input = [9];
assert.deepEqual(plusOne(input), [1, 0]);
assert.deepEqual(input, [9]); // the input is not changed
console.log('Solution 50: all tests passed');
```

**Approach:** Add 1 to the last digit, exactly as on paper. If that digit is below 9, it simply increases and the addition is finished, so the function returns at once. A 9 becomes 0 and "carries" 1, which means moving on to the next digit to the left. If the loop ends without returning, every digit was 9 and has been turned into 0, so the only thing left is the new leading 1, added with `unshift`. Working on a copy keeps the caller's array safe.

**Dry run:** the call `plusOne([1, 9, 9])`, step by step.

| Step | `index` | `result[index]` | Action | `result` afterwards |
|---|---|---|---|---|
| start | 2 | 9 | copy made | `[1, 9, 9]` |
| 1 | 2 | 9 | not below 9: set to 0, carry on | `[1, 9, 0]` |
| 2 | 1 | 9 | not below 9: set to 0, carry on | `[1, 0, 0]` |
| 3 | 0 | 1 | below 9: increase and return | `[2, 0, 0]` |

**Time complexity:** O(n), where n is the number of digits: the copy is O(n), and the backward loop runs at most n times. Only when every digit is 9 does `unshift` add another O(n).

**Space complexity:** O(n) for the copy (output).

**Edge cases:** `[0]` becomes `[1]`. All nines grow by one digit. A last digit below 9 returns after a single loop pass.

**Additional test:** `plusOne([1, 2, 3])` returns `[1, 2, 4]`, and `plusOne([9])` leaves its input untouched (also asserted in the code above).
