# Recursion, the Call Stack and Base Cases: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 3**
> **Prerequisites:** [Reusable Helpers and Function Composition](../10-helpers-and-function-composition/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Draw the **call stack** of a recursive call as it grows and unwinds, and say what each waiting call still has to do.
- Draw the **recursion tree** of a function that calls itself twice or more, and read off the number of calls (the time) and the maximum depth (the space).
- Choose the right number of **base cases**, including for the empty input, and fix a recursion that has too few.
- Walk through arrays and text with **index parameters** (one index, two indexes, a `low` to `high` range) instead of `slice`, behind a **wrapper**.
- Carry an answer, an index or a flag down in an **accumulator**.
- Recognise, catch, measure and avoid a **stack overflow**, for example by halving the range.
- **Translate** between recursion and loops in both directions, including with an array used as your own stack.
- Count calls with a counter that is reset before each run, and compare two versions by their counted work.

## The concept in brief

Every call pushes a **frame** on the **call stack**, and every return pops one. A recursion's calls form a **tree**: the number of boxes is the number of calls (time), and the longest path from the top is the **maximum depth** (auxiliary space, and the thing that causes `RangeError`). A recursion needs a base case for every step it reaches back. An **index** avoids copying data, an **accumulator** carries an answer down, and an array with `push` and `pop` can replace the call stack. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
Two calls:     f(n): if n is a base case: return answer
                     return combine(f(n - 1), f(n - 2))        calls form a tree
Index:         f(data, index): if index === data.length: return answer
                               return combine(data[index], f(data, index + 1))
Range:         f(data, low, high): if low === high: return data[low]
                                   middle = Math.floor((low + high) / 2)
                                   return combine(f(data, low, middle), f(data, middle + 1, high))
Accumulator:   f(data, index, total): if index === data.length: return total   (not 0!)
                                      return f(data, index + 1, newTotal)
Wrapper:       solve(data): check the input once; return f(data, 0, startValue)
Own stack:     pending = [first task]; while (pending.length > 0) { task = pending.pop(); ... push new tasks }
```

- **Counting.** Calls = boxes in the tree. Maximum depth = longest path. Put a counter outside the function and reset it (`calls = 0`) before every run you measure.
- **Overflow.** Node allows roughly ten thousand frames, and the exact number varies, so never print it or compare against it. Tests in this file only use numbers that are far from the limit (100) or far past it (millions).
- **Testing.** `assert.equal(call, expected)` for numbers, text and booleans; `assert.deepEqual(call, expected)` for arrays and objects.
- **Complexity.** Each solution defines `n`. Time is the number of calls times the work per call. Auxiliary space is the maximum depth, plus any new data built.

## Worked examples

### Worked Example 1: Count the Leaves of fib's Tree

**Restate the task.** When `fib(n)` is computed with two recursive calls, a **leaf** is a call that hits a base case and makes no further calls. Write `fibLeaves(n)` so that it returns the number of leaves in the recursion tree of `fib(n)`.

**Inputs and output.** Input: `n`, a whole number, `0 <= n <= 25`. Output: a whole number of at least 1.

**Solve it by hand first.** The tree of `fib(4)` has five boxes with no children: `fib(1)` three times and `fib(0)` twice. So the answer for 4 is 5. For `n = 0` or `n = 1` the tree is a single box, which is a leaf, so the answer is 1.

**Plan in pseudocode.** The tree of `fib(n)` is a box with the tree of `fib(n - 1)` and the tree of `fib(n - 2)` below it, so the leaves are the leaves of both.

```text
fibLeaves(n):
    if n < 2: return 1                 a base-case call is a leaf
    return fibLeaves(n - 1) + fibLeaves(n - 2)
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function fibLeaves(n) {
  if (n < 2) {
    return 1;
  }
  return fibLeaves(n - 1) + fibLeaves(n - 2);
}

assert.equal(fibLeaves(4), 5);
assert.equal(fibLeaves(1), 1);
assert.equal(fibLeaves(0), 1);
assert.equal(fibLeaves(10), 89);
console.log('fibLeaves(4) is', fibLeaves(4));
```

```output
fibLeaves(4) is 5
```

**Trace of `fibLeaves(3)`** (each row is a call; a leaf returns 1).

| Call | Base case? | Returns |
|---|---|---|
| `fibLeaves(3)` | no | `fibLeaves(2) + fibLeaves(1)` |
| `fibLeaves(2)` | no | `fibLeaves(1) + fibLeaves(0)` |
| `fibLeaves(1)` | yes | 1 |
| `fibLeaves(0)` | yes | 1 |
| `fibLeaves(1)` | yes | 1 |

So `fibLeaves(2)` is `1 + 1 = 2` and `fibLeaves(3)` is `2 + 1 = 3`.

**Why this shape?** The function has the same two calls as `fib`, so it visits the same tree, and each visit adds 1 only at a leaf. The test `fibLeaves(10) === 89` shows a pattern: the number of leaves of `fib(n)` is `fib(n + 1)`.

### Worked Example 2: Count the Zeros, Three Ways

**Restate the task.** Write `countZeros(numbers)` so that it returns how many items of the list are `0`. Use an index and an accumulator, and then write the loop twin.

**Inputs and output.** Input: `numbers`, an array of whole numbers, possibly empty. Output: a whole number.

**Solve it by hand first.** Take `[0, 5, 0]`. Look at index 0: a zero, so the count becomes 1. Index 1: not a zero. Index 2: a zero, so 2. Index 3 is past the end: stop with 2. An empty list stops at once with 0.

**Plan in pseudocode.** The helper carries `index` and `count`. The wrapper supplies the starting values. The loop twin keeps the same two names as variables.

```text
countZerosFrom(numbers, index, count):
    if index === numbers.length: return count
    next = count + 1 if numbers[index] is 0, else count
    return countZerosFrom(numbers, index + 1, next)
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function countZerosFrom(numbers, index, count) {
  if (index === numbers.length) {
    return count;
  }
  const next = numbers[index] === 0 ? count + 1 : count;
  return countZerosFrom(numbers, index + 1, next);
}

function countZeros(numbers) {
  return countZerosFrom(numbers, 0, 0);
}

function countZerosLoop(numbers) {
  let index = 0;
  let count = 0;
  while (index !== numbers.length) {
    if (numbers[index] === 0) {
      count = count + 1;
    }
    index = index + 1;
  }
  return count;
}

assert.equal(countZeros([0, 5, 0]), 2);
assert.equal(countZeros([]), 0);
assert.equal(countZeros([3, 4]), 0);
assert.equal(countZerosLoop([0, 5, 0]), 2);
console.log('countZeros([0, 5, 0]) is', countZeros([0, 5, 0]));
```

```output
countZeros([0, 5, 0]) is 2
```

**Trace of `countZerosFrom([0, 5, 0], 0, 0)`.**

| Call | `index` | `count` | Past the end? | Next call |
|---|---|---|---|---|
| 1 | 0 | 0 | no | `(1, 1)` because `numbers[0]` is 0 |
| 2 | 1 | 1 | no | `(2, 1)` |
| 3 | 2 | 1 | no | `(3, 2)` because `numbers[2]` is 0 |
| 4 | 3 | 2 | yes | returns 2 |

**Why this shape?** The base case returns `count`, not `0`, because the answer was built on the way down. The empty list works because `index` starts equal to `numbers.length`. The loop keeps the same variables, and its `while` test is the base-case test turned around.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C4, C5, C9 and G.
2. **Do the problems in order.** Problems 01 to 10 each teach one idea. Later problems reuse them.
3. **For every problem:**
   - Read the description and the examples. Draw the call stack or the recursion tree of the first example on paper before you code.
   - Copy the starter code into a new file (for example `problem-01.js`), put `const assert = require('node:assert/strict');` at the top, and write one assertion per example. Add the smallest input and the empty input.
   - Write your code and run `node problem-01.js`. A `RangeError` means the calls never reach a base case: write out the arguments of the first few calls.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Open the solution after a passing version or an honest attempt, and compare the dry run with your own drawing.
4. **Every solution is recursive.** A loop or an explicit stack appears only as a comparison: Problems 33 (given), 34, 35, 36 and 50 are the ones that ask for it.
5. **Broken code.** Problems 11, 16 and 30 give code with a bug in the starter. Read it first, then repair it.
6. **The stack limit.** Problems 08, 21 and 28 touch the real limit of the engine. Use only wide margins in tests, as the starters do.
7. **Printing.** Nothing here prints. Every function returns its answer.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Stack at the Bottom | Beginner | the frames waiting at the deepest moment |
| 2 | Pending Additions | Beginner | unfinished work held by waiting calls |
| 3 | Fibonacci by Two Calls | Beginner | two recursive calls and two base cases |
| 4 | Calls Made by fib | Beginner | counting the boxes of a recursion tree |
| 5 | Deepest Stack of fib | Beginner | maximum depth is the longest path |
| 6 | Sum from an Index | Beginner | an index parameter instead of `slice` |
| 7 | Largest by Halves | Beginner | a range split into two halves |
| 8 | Does It Overflow? | Beginner | catching a stack overflow |
| 9 | Product with an Accumulator | Beginner | an accumulator that starts at 1 |
| 10 | Reverse with an Accumulator | Beginner | carrying text down with an index |
| 11 | Fix the Single Base Case | Beginner | one base case per step reached back |
| 12 | Calls of a Halving Split | Beginner | counting calls when the pieces are halves |
| 13 | Last Position of a Value | Beginner | an index that counts down, and a wrapper |
| 14 | Palindrome with Two Indexes | Beginner | two indexes moving inwards |
| 15 | Reverse in Place by Indexes | Beginner | changing an array from inside a recursion |
| 16 | Fix the Counter That Never Resets | Beginner | a counter outside the function |
| 17 | Validate Once, Recurse Inside | Beginner | a wrapper that checks the input once |
| 18 | Frame Return Values | Beginner | the values returned while the stack unwinds |
| 19 | Recursion Depth Limit | Beginner | a depth parameter and our own guard |
| 20 | Index of the Largest | Beginner | an accumulator that is an index |
| 21 | Overflow to Null | Basic | `try`/`catch` for a stack overflow only |
| 22 | Call Order of fib | Basic | depth-first order of a recursion tree |
| 23 | English Ruler | Basic | building a list around one stored call |
| 24 | Team Choices | Basic | two parameters, two calls, edge base cases |
| 25 | Alternating Case by Turns | Basic | two functions calling each other |
| 26 | Collect Evens | Basic | an array accumulator that is never changed |
| 27 | Calls Until Found | Basic | best and worst case in counted calls |
| 28 | Measure the Stack Limit | Basic | measuring depth until the error |
| 29 | Slice Cost Counter | Basic | counting the items copied by `slice` |
| 30 | Ask Once, Not Twice | Basic | storing a result instead of repeating a call |
| 31 | Draw the Call Tree | Intermediate | a depth parameter and lines in call order |
| 32 | Fibonacci with Two Accumulators | Intermediate | turning two calls into one |
| 33 | Translate a Branching Loop | Intermediate | loop variables become parameters |
| 34 | Count Above Both Ways | Intermediate | an accumulator recursion and its loop twin |
| 35 | Range Sum with an Explicit Stack | Intermediate | an array of ranges as your own stack |
| 36 | Alternating Total with a Stack | Intermediate | work after the call becomes `pop` order |
| 37 | Repeated Work in fib | Intermediate | how often one call repeats in the tree |
| 38 | Deepest Nesting of Parentheses | Intermediate | two accumulators and an early failure |
| 39 | Linear or Halving Depth | Intermediate | measuring two depths side by side |
| 40 | Calls per Level | Intermediate | the width of each level of a tree |
| 41 | Hanoi Move List | Medium | two different calls around one move |
| 42 | Ackermann Small Values | Medium | a call inside an argument |
| 43 | Halving Search Calls | Medium | counting the calls of a search on a range |
| 44 | Stack Movie | Medium | a snapshot at every push and pop |
| 45 | Wildcard Match | Medium | two calls and two indexes on text |
| 46 | Sum Pyramid | Medium | a recursion that calls a recursive helper |
| 47 | Quadrant Sum | Medium | four calls on a rectangle |
| 48 | Settle the Smallest First | Medium | recursion, a helper and in-place swaps |
| 49 | Hofstadter Pair | Medium | two functions, nested calls, base cases |
| 50 | Hanoi with an Explicit Stack | Medium | a stack of tasks replaces the recursion |

## Problems

### Problem 01: Stack at the Bottom

- **Difficulty:** Beginner
- **Concepts:** call stack, frames, base case
- **Problem description:** A recursive function `show(n)` calls `show(n - 1)` until it reaches `show(0)`. While `show(0)` is running, the call stack holds one frame for every call that is still waiting. Write `stackAtBottom(n)` so that it returns that stack as text, from the bottom frame to the top frame, with ` > ` between frames. Each frame is written `show(k)`, where `k` is its argument.
- **Input:** `n`, the first argument of `show`.
- **Output:** the text of the stack at the moment `show(0)` runs.
- **Constraints:** `n` is a whole number, `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  stackAtBottom(2)
  Output: 'show(2) > show(1) > show(0)'
  Input:  stackAtBottom(0)
  Output: 'show(0)'
  ```

- **Explanation:** For 2, the first call `show(2)` is on the bottom. It calls `show(1)`, which calls `show(0)`, so three frames are alive. For 0, the first call is already the base case, so the stack has one frame.
- **Hints:**
  - **Hint 1:** Draw the stack for `show(2)` on paper. Which frame is on the bottom, and which is on top?
  - **Hint 2:** The bottom frame is always the one for `n`. Everything above it is what the call for `n - 1` has on its own stack.
  - **Hint 3:** Pseudocode: if `n` is 0, return `'show(0)'`; otherwise return `'show(n) > '` followed by `stackAtBottom(n - 1)`.
- **Starter code:**

  ```js
  function stackAtBottom(n) {
    // TODO: return the stack of show(n) at the moment show(0) runs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Pending Additions

- **Difficulty:** Beginner
- **Concepts:** waiting frames, unfinished work, returning an array
- **Problem description:** The function `sumTo(n)` returns `n + sumTo(n - 1)`, and `sumTo(0)` returns 0. When `sumTo(0)` is running, every call below it on the stack is still waiting with an addition it cannot finish. Write `pendingAdditions(n)` so that it returns those unfinished additions as an array of text, bottom frame first. The addition of the call with argument `k` is written `k + ?`, where `?` stands for the answer still to come. The base call is not waiting, so it is not listed.
- **Input:** `n`, the first argument of `sumTo`.
- **Output:** an array of `n` pieces of text.
- **Constraints:** `n` is a whole number, `0 <= n <= 500`.
- **Example:**

  ```text
  Input:  pendingAdditions(3)
  Output: ['3 + ?', '2 + ?', '1 + ?']
  Input:  pendingAdditions(0)
  Output: []
  ```

- **Explanation:** At the base, the calls for 3, 2 and 1 are waiting, and the one for 3 is at the bottom, so it comes first. For 0 the first call is the base call, and nothing is waiting.
- **Hints:**
  - **Hint 1:** Which calls are waiting when `sumTo(0)` runs, and in which order do you list them from the bottom?
  - **Hint 2:** The first item is the addition of `n`. The remaining items are exactly what `pendingAdditions(n - 1)` returns. Spread (`...`) copies an array's items into a new array.
  - **Hint 3:** Pseudocode: if `n` is 0, return an empty array; otherwise return a new array that starts with the text for `n` and continues with all the items of `pendingAdditions(n - 1)`.
- **Starter code:**

  ```js
  function pendingAdditions(n) {
    // TODO: return the unfinished additions, bottom frame first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Fibonacci by Two Calls

- **Difficulty:** Beginner
- **Concepts:** two recursive calls, two base cases, recursion tree
- **Problem description:** The Fibonacci numbers begin 0, 1, 1, 2, 3, 5, 8, 13 and each is the sum of the two before it. Write `fibByCalls(n)` so that it returns the `n`-th Fibonacci number, counting from index 0, by calling itself twice: once for `n - 1` and once for `n - 2`. Use no loop.
- **Input:** `n`, the index in the sequence.
- **Output:** the `n`-th Fibonacci number.
- **Constraints:** `n` is a whole number, `0 <= n <= 25`. (The two-call version is slow for large `n` on purpose, as the lesson shows.)
- **Example:**

  ```text
  Input:  fibByCalls(7)
  Output: 13
  Input:  fibByCalls(0)
  Output: 0
  ```

- **Explanation:** From index 0 the numbers are 0, 1, 1, 2, 3, 5, 8, 13, so index 7 is 13. Index 0 is 0 and index 1 is 1, and those two are answered without any further call.
- **Hints:**
  - **Hint 1:** Draw the tree of `fibByCalls(4)`. What do the boxes with no children return?
  - **Hint 2:** The call for `n` needs `n - 1` and `n - 2`, so the smallest input that makes a recursive call is 2, and it asks for 1 and 0. Both must be base cases.
  - **Hint 3:** Pseudocode: if `n` is less than 2, return `n`; otherwise return `fibByCalls(n - 1) + fibByCalls(n - 2)`.
- **Starter code:**

  ```js
  function fibByCalls(n) {
    // TODO: return the n-th Fibonacci number with two recursive calls
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Calls Made by fib

- **Difficulty:** Beginner
- **Concepts:** counting calls, recursion tree, boxes
- **Problem description:** The two-call `fib(n)` of Problem 03 makes a tree of calls, and the work it does is the number of boxes in that tree. Write `countFibCalls(n)` so that it returns how many calls `fib(n)` makes, counting the first one. Do not compute Fibonacci numbers and do not use a counter variable. Follow the shape of the tree: this call counts as 1, plus everything its two children count.
- **Input:** `n`, the argument of the first `fib` call.
- **Output:** the total number of calls.
- **Constraints:** `n` is a whole number, `0 <= n <= 25`.
- **Example:**

  ```text
  Input:  countFibCalls(4)
  Output: 9
  Input:  countFibCalls(1)
  Output: 1
  ```

- **Explanation:** The tree of `fib(4)` has nine boxes: `fib(4)`, `fib(3)`, two `fib(2)`, three `fib(1)` and two `fib(0)`. For 1 the first call is the base case and makes no other call, so there is one call.
- **Hints:**
  - **Hint 1:** Count the boxes of `fib(2)` and of `fib(3)` by hand. Can you see how `fib(3)` is built from them?
  - **Hint 2:** A call that hits a base case counts 1 and has no children. Any other call counts itself plus the calls of both children.
  - **Hint 3:** Pseudocode: if `n` is less than 2, return 1; otherwise return `1 + countFibCalls(n - 1) + countFibCalls(n - 2)`.
- **Starter code:**

  ```js
  function countFibCalls(n) {
    // TODO: return the number of calls the two-call fib(n) makes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Deepest Stack of fib

- **Difficulty:** Beginner
- **Concepts:** maximum depth, longest path, `Math.max`
- **Problem description:** While `fib(n)` runs, the stack is tallest when the deepest call of the tree is running. Write `fibStackDepth(n)` so that it returns the largest number of frames alive at the same time, counting the first call as 1. Follow the shape of the tree: the depth of a call is 1 plus the depth of its deeper child.
- **Input:** `n`, the argument of the first `fib` call.
- **Output:** the maximum number of frames alive at once.
- **Constraints:** `n` is a whole number, `0 <= n <= 25`.
- **Example:**

  ```text
  Input:  fibStackDepth(4)
  Output: 4
  Input:  fibStackDepth(1)
  Output: 1
  ```

- **Explanation:** In the tree of `fib(4)` the longest path is `fib(4)`, `fib(3)`, `fib(2)`, `fib(1)`, which is four frames. For 1 there is a single call.
- **Hints:**
  - **Hint 1:** Which path of the tree of `fib(4)` is the longest, the one through `fib(3)` or the one through `fib(2)`?
  - **Hint 2:** A call with no children has depth 1. Any other call has depth 1 plus the larger of its two children's depths, and `Math.max(a, b)` picks the larger.
  - **Hint 3:** Pseudocode: if `n` is less than 2, return 1; otherwise return `1 + Math.max(fibStackDepth(n - 1), fibStackDepth(n - 2))`.
- **Starter code:**

  ```js
  function fibStackDepth(n) {
    // TODO: return the maximum number of frames alive during fib(n)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Sum from an Index

- **Difficulty:** Beginner
- **Concepts:** index parameter, no `slice`, base case "past the end"
- **Problem description:** Copying a list with `slice(1)` in every call wastes work. Instead, keep the list as it is and pass a number that says where to start. Write `sumFromIndex(numbers, index)` so that it returns the sum of the items from position `index` to the end of the list. Do not use `slice` and do not use a loop.
- **Input:** `numbers`, an array of whole numbers; `index`, the position to start from.
- **Output:** the sum of `numbers[index]`, `numbers[index + 1]`, and so on to the end; `0` when no items are left.
- **Constraints:** `0 <= numbers.length <= 1000`, `0 <= index <= numbers.length`. Do not change the array.
- **Example:**

  ```text
  Input:  sumFromIndex([4, 8, 15], 1)
  Output: 23
  Input:  sumFromIndex([4, 8, 15], 3)
  Output: 0
  ```

- **Explanation:** From position 1 the items are 8 and 15, and `8 + 15 = 23`. Position 3 is just past the last item (the list has positions 0, 1 and 2), so nothing is left to add.
- **Hints:**
  - **Hint 1:** At which value of `index` is there nothing left to add? Remember that the last valid position is `numbers.length - 1`.
  - **Hint 2:** The smaller problem is the same list from `index + 1`. The current item is `numbers[index]`.
  - **Hint 3:** Pseudocode: if `index` equals `numbers.length`, return 0; otherwise return `numbers[index]` plus `sumFromIndex(numbers, index + 1)`.
- **Starter code:**

  ```js
  function sumFromIndex(numbers, index) {
    // TODO: return the sum of the items from position index to the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Largest by Halves

- **Difficulty:** Beginner
- **Concepts:** a `low` to `high` range, two calls, `Math.max`
- **Problem description:** To find the largest number in a stretch of a list, split the stretch in the middle, find the largest of each half with the same function, and keep the larger of the two answers. Write `largestByHalves(numbers, low, high)` so that it returns the largest of `numbers[low]` to `numbers[high]`, both ends included. A stretch with one item is its own largest. Use no loop.
- **Input:** `numbers`, an array of numbers; `low` and `high`, the first and last position of the stretch.
- **Output:** the largest number in that stretch.
- **Constraints:** `0 <= low <= high < numbers.length`. The list can hold up to 100,000 items.
- **Example:**

  ```text
  Input:  largestByHalves([3, 9, 2, 7], 0, 3)
  Output: 9
  Input:  largestByHalves([5], 0, 0)
  Output: 5
  ```

- **Explanation:** The stretch 0 to 3 splits into 0 to 1 (items 3 and 9, largest 9) and 2 to 3 (items 2 and 7, largest 7). The larger of 9 and 7 is 9. A stretch of one item has nothing to compare.
- **Hints:**
  - **Hint 1:** What is the largest of a stretch with exactly one item, and how can you tell from `low` and `high` that you have one?
  - **Hint 2:** The middle position is `Math.floor((low + high) / 2)`. The left half runs from `low` to the middle, the right half from the middle plus 1 to `high`. Together they cover every position once.
  - **Hint 3:** Pseudocode: if `low` equals `high`, return `numbers[low]`; otherwise compute `middle`, then return the larger of `largestByHalves(numbers, low, middle)` and `largestByHalves(numbers, middle + 1, high)`.
- **Starter code:**

  ```js
  function largestByHalves(numbers, low, high) {
    // TODO: return the largest of numbers[low] to numbers[high] by splitting in halves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Does It Overflow?

- **Difficulty:** Beginner
- **Concepts:** stack overflow, `RangeError`, `try`/`catch`
- **Problem description:** The function `dive` below uses one stack frame per level. A recursion that goes too deep makes JavaScript throw a `RangeError`. Write `survivesDepth(levels)` so that it runs `dive(levels)` and returns `true` when the call finishes, or `false` when the stack overflows. The only error `dive` can throw is the stack overflow.
- **Input:** `levels`, how many levels deep to dive.
- **Output:** a boolean.
- **Constraints:** `levels` is a whole number, `0 <= levels <= 10000000`. The engine's limit is roughly ten thousand frames and varies, so the tests only use `100` (far below it) and `5000000` (far above it).
- **Example:**

  ```text
  Input:  survivesDepth(100)
  Output: true
  Input:  survivesDepth(5000000)
  Output: false
  ```

- **Explanation:** A hundred frames fit easily on the stack. Five million frames do not, so JavaScript throws the error, the function catches it and answers `false`. The program carries on normally afterwards, because the stack has unwound.
- **Hints:**
  - **Hint 1:** A stack overflow is an error that is thrown. How does JavaScript let you run code that might throw?
  - **Hint 2:** Put the call to `dive` inside `try`. If it returns normally, the next line can return `true`. A `catch` block runs only if something was thrown.
  - **Hint 3:** Pseudocode: `try` { call `dive(levels)`; return `true` } `catch` { return `false` }.
- **Starter code:**

  ```js
  function dive(levels) {
    if (levels === 0) {
      return 0;
    }
    return 1 + dive(levels - 1);
  }

  function survivesDepth(levels) {
    // TODO: return true if dive(levels) finishes, false if it overflows the stack
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Product with an Accumulator

- **Difficulty:** Beginner
- **Concepts:** accumulator parameter, default parameters, base case returns the accumulator
- **Problem description:** Instead of multiplying on the way back up, carry the product so far down through the calls. Write `productCarry(numbers, index = 0, product = 1)` so that it returns the product of all the items of the list. The parameter `product` holds the product of the items already visited, and the defaults let callers write `productCarry([2, 3])`. The product of an empty list is `1`.
- **Input:** `numbers`, an array of whole numbers; `index`, the position to look at next (default 0); `product`, the product so far (default 1).
- **Output:** the product of all items.
- **Constraints:** `0 <= numbers.length <= 100`; the items are whole numbers between 0 and 9, so the product stays small and positive or zero.
- **Example:**

  ```text
  Input:  productCarry([2, 3, 4])
  Output: 24
  Input:  productCarry([])
  Output: 1
  ```

- **Explanation:** The visited items multiply into `product` one at a time: `1 * 2 = 2`, then `2 * 3 = 6`, then `6 * 4 = 24`. When `index` reaches the end, the product is complete. An empty list multiplies nothing, and `1` is the neutral value.
- **Hints:**
  - **Hint 1:** What should the function return when there are no items left? Think about which value holds the finished answer.
  - **Hint 2:** The base case returns the accumulator, not `1` or `0`. The recursive call passes `index + 1` and the product including the current item.
  - **Hint 3:** Pseudocode: if `index` equals `numbers.length`, return `product`; otherwise return `productCarry(numbers, index + 1, product * numbers[index])`.
- **Starter code:**

  ```js
  function productCarry(numbers, index = 0, product = 1) {
    // TODO: return the product of the items by carrying it down
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Reverse with an Accumulator

- **Difficulty:** Beginner
- **Concepts:** text accumulator, index parameter, order of joining
- **Problem description:** Write `reverseCarry(text, index = 0, reversed = '')` so that it returns the text with its letters in the opposite order. Walk through the text with `index`, and put each new letter in **front** of the accumulator `reversed`. Do not use `slice`, `split` or `reverse`.
- **Input:** `text`, a text; `index`, the position of the next letter (default 0); `reversed`, the letters handled so far, already reversed (default `''`).
- **Output:** the reversed text.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  reverseCarry('stack')
  Output: 'kcats'
  Input:  reverseCarry('')
  Output: ''
  ```

- **Explanation:** `'s'` goes in front of `''`, giving `'s'`. Then `'t'` goes in front, giving `'ts'`, then `'a'` gives `'ats'`, and so on until `'kcats'`. An empty text has no letters to move.
- **Hints:**
  - **Hint 1:** If the first letter you read must end up last, where should each newer letter go compared with the older ones?
  - **Hint 2:** The new accumulator is the current letter joined **before** the old accumulator. The base case returns the accumulator.
  - **Hint 3:** Pseudocode: if `index` equals `text.length`, return `reversed`; otherwise return `reverseCarry(text, index + 1, text[index] + reversed)`.
- **Starter code:**

  ```js
  function reverseCarry(text, index = 0, reversed = '') {
    // TODO: return the text reversed by carrying the answer down
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Single Base Case

- **Difficulty:** Beginner
- **Concepts:** number of base cases, reaching back two steps, `RangeError`
- **Problem description:** The Lucas numbers start 2, 1 and then each number is the sum of the two before it: 2, 1, 3, 4, 7, 11, 18, 29. The starter code below is meant to return the `n`-th Lucas number (counting from index 0), but it throws a `RangeError` for every `n` from 1 upwards. Repair `lucasNumber` so that it works for all `n`.
- **Input:** `n`, the index in the sequence.
- **Output:** the `n`-th Lucas number.
- **Constraints:** `n` is a whole number, `0 <= n <= 25`.
- **Example:**

  ```text
  Input:  lucasNumber(0)
  Output: 2
  Input:  lucasNumber(5)
  Output: 11
  ```

- **Explanation:** Index 0 is 2 and index 1 is 1. Index 2 is `1 + 2 = 3`, index 3 is `3 + 1 = 4`, index 4 is `4 + 3 = 7` and index 5 is `7 + 4 = 11`.
- **Hints:**
  - **Hint 1:** Trace `lucasNumber(1)` by hand. Which two calls does it make, and what are their arguments?
  - **Hint 2:** The call for `n` asks for `n - 1` and `n - 2`. Which smallest inputs must be answered without any recursive call?
  - **Hint 3:** Pseudocode: if `n` is 0, return 2; if `n` is 1, return 1; otherwise return the sum of the two smaller calls.
- **Starter code:**

  ```js
  function lucasNumber(n) {
    // TODO: this function overflows the stack for n >= 1. Fix the base cases.
    if (n === 0) {
      return 2;
    }
    return lucasNumber(n - 1) + lucasNumber(n - 2);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Calls of a Halving Split

- **Difficulty:** Beginner
- **Concepts:** counting calls, halving, `Math.ceil` and `Math.floor`
- **Problem description:** A function like Problem 07 splits a stretch of `count` items into a left half and a right half. With the middle chosen as `Math.floor((low + high) / 2)`, the left half holds `Math.ceil(count / 2)` items and the right half holds `Math.floor(count / 2)`. A call on a stretch of one item makes no further calls. Write `halvingSplitCalls(count)` so that it returns the total number of calls the splitting makes, counting the first one. Follow the shape of the tree, and do not use a counter variable.
- **Input:** `count`, the number of items in the first stretch.
- **Output:** the total number of calls.
- **Constraints:** `count` is a whole number, `1 <= count <= 100000`.
- **Example:**

  ```text
  Input:  halvingSplitCalls(4)
  Output: 7
  Input:  halvingSplitCalls(1)
  Output: 1
  ```

- **Explanation:** For 4 items: one call for 4, two calls for 2 items, and four calls for 1 item, so `1 + 2 + 4 = 7`. A stretch of one item is a single call.
- **Hints:**
  - **Hint 1:** Draw the tree for 5 items. The first call splits into stretches of 3 and 2. How many boxes does each side have?
  - **Hint 2:** The two children have different sizes when `count` is odd, so they are two different calls. Use `Math.ceil(count / 2)` for one and `Math.floor(count / 2)` for the other.
  - **Hint 3:** Pseudocode: if `count` is 1, return 1; otherwise return `1 + halvingSplitCalls(Math.ceil(count / 2)) + halvingSplitCalls(Math.floor(count / 2))`.
- **Starter code:**

  ```js
  function halvingSplitCalls(count) {
    // TODO: return the number of calls made when splitting count items in halves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Last Position of a Value

- **Difficulty:** Beginner
- **Concepts:** an index that counts down, early exit, a wrapper
- **Problem description:** Find the **last** position where a value appears in a list, without a loop and without `lastIndexOf`. The wrapper `lastPositionOf` is already written. Complete the helper `lastPositionFrom(items, target, index)`, which looks at position `index` and moves **left**: it returns the highest position at or before `index` that holds `target`, or `-1` when there is none.
- **Input:** `items`, an array; `target`, the value to find; `index`, the position to look at first.
- **Output:** the position of the last match, or `-1`.
- **Constraints:** `0 <= items.length <= 1000`. The wrapper passes `items.length - 1` as the first `index`. Use `===` to compare.
- **Example:**

  ```text
  Input:  lastPositionOf([4, 7, 4, 9], 4)
  Output: 2
  Input:  lastPositionOf([4, 7], 5)
  Output: -1
  ```

- **Explanation:** In `[4, 7, 4, 9]` the value 4 sits at positions 0 and 2. Searching from the right, position 3 holds 9 (no), and position 2 holds 4 (yes), so the answer is 2. In `[4, 7]` no position matches, so the search runs off the left end and answers `-1`.
- **Hints:**
  - **Hint 1:** Where does the search start, and in which direction does it move? What marks "ran off the left end"?
  - **Hint 2:** Check the item at `index` first. If it matches, that is the last match, and you can stop. Otherwise ask the same question about `index - 1`.
  - **Hint 3:** Pseudocode: if `index` is below 0, return `-1`; if `items[index]` equals `target`, return `index`; otherwise return `lastPositionFrom(items, target, index - 1)`.
- **Starter code:**

  ```js
  function lastPositionOf(items, target) {
    return lastPositionFrom(items, target, items.length - 1);
  }

  function lastPositionFrom(items, target, index) {
    // TODO: return the last position at or before index that holds target, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Palindrome with Two Indexes

- **Difficulty:** Beginner
- **Concepts:** two index parameters, shrinking from both ends, no `slice`
- **Problem description:** A palindrome reads the same forwards and backwards. Write `isMirrored(text, left, right)` so that it returns `true` when the part of `text` from position `left` to position `right` (both included) reads the same in both directions. Compare the two end letters, then move both indexes inwards. Do not use `slice`, `split` or `reverse`. A caller checks the whole text with `left` equal to `0` and `right` equal to `text.length - 1`.
- **Input:** `text`, a text; `left` and `right`, the first and last positions of the part to check.
- **Output:** a boolean.
- **Constraints:** `left >= 0` and `right < text.length`; `left` may be larger than `right`, which means an empty part.
- **Example:**

  ```text
  Input:  isMirrored('racecar', 0, 6)
  Output: true
  Input:  isMirrored('abca', 0, 3)
  Output: false
  ```

- **Explanation:** In `'racecar'` the pairs are r and r, a and a, c and c, and the middle e has no partner, so it is a palindrome. In `'abca'` the end letters a and a match, but then b and c do not.
- **Hints:**
  - **Hint 1:** When are there no pairs left to compare? Think about both an empty part and a one-letter part.
  - **Hint 2:** If the two end letters differ, the answer is `false` at once. If they match, the answer is the answer for the part strictly between them.
  - **Hint 3:** Pseudocode: if `left >= right`, return `true`; if `text[left] !== text[right]`, return `false`; otherwise return `isMirrored(text, left + 1, right - 1)`.
- **Starter code:**

  ```js
  function isMirrored(text, left, right) {
    // TODO: return true if text from left to right reads the same both ways
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Reverse in Place by Indexes

- **Difficulty:** Beginner
- **Concepts:** changing an array from inside a recursion, swap, two indexes
- **Problem description:** Write `reverseStretch(items, left, right)` so that it reverses the stretch of `items` from position `left` to position `right` (both included) **inside the same array**. Swap the two end items, then reverse the stretch strictly between them. The function changes the array and returns nothing. Do not use `reverse`, `slice` or a loop.
- **Input:** `items`, an array; `left` and `right`, the first and last positions of the stretch.
- **Output:** nothing (`undefined`). The array is changed.
- **Constraints:** `0 <= left` and `right < items.length`; `left` may be larger than `right`, which means there is nothing to do.
- **Example:**

  ```text
  Input:  letters = ['a', 'b', 'c', 'd'];  reverseStretch(letters, 0, 3)
  Output: letters is now ['d', 'c', 'b', 'a']
  Input:  numbers = [1, 2, 3, 4, 5];  reverseStretch(numbers, 1, 3)
  Output: numbers is now [1, 4, 3, 2, 5]
  ```

- **Explanation:** In the first example `'a'` and `'d'` swap, then `'b'` and `'c'` swap. In the second only positions 1 to 3 take part: 2 and 4 swap, and 3 stays in the middle.
- **Hints:**
  - **Hint 1:** Which two items swap first? What must be true before there is anything left to swap?
  - **Hint 2:** Swapping needs a spare variable to hold one item. After the swap, the same job remains for `left + 1` and `right - 1`. Stop when the stretch holds zero or one item.
  - **Hint 3:** Pseudocode: if `left >= right`, stop; otherwise save `items[left]` in a spare, copy `items[right]` into `items[left]`, put the spare into `items[right]`, then call `reverseStretch(items, left + 1, right - 1)`.
- **Starter code:**

  ```js
  function reverseStretch(items, left, right) {
    // TODO: reverse items from left to right inside the same array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Counter That Never Resets

- **Difficulty:** Beginner
- **Concepts:** counting calls, a counter outside the function, resetting before a run
- **Problem description:** The function `halveUntilOne(n)` halves `n` (rounding down) until it reaches 1 and returns how many halvings that took. It also counts its own calls in a counter, `halvingCalls`, that lives outside the function. The helper `countHalvingCalls(n)` is meant to return the number of calls **one run** makes, but its second answer is too big. Repair it so that every call to `countHalvingCalls` gives the count for that run alone.
- **Input:** `n`, the number to halve.
- **Output:** the number of calls `halveUntilOne(n)` makes, counting the first.
- **Constraints:** `n` is a whole number, `1 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  countHalvingCalls(8)
  Output: 4
  Input:  countHalvingCalls(8)   (called a second time)
  Output: 4
  ```

- **Explanation:** For 8 the calls are made for 8, 4, 2 and 1, which is four calls. The buggy version answers 4 the first time and 8 the second time, because the counter still holds the first run's 4 when the second run starts.
- **Hints:**
  - **Hint 1:** The counter is declared outside the function. When does it go back to 0 in the starter code?
  - **Hint 2:** A fair measurement needs a clean start. Reset the counter immediately before the run you want to measure.
  - **Hint 3:** Pseudocode: set `halvingCalls` to 0, run `halveUntilOne(n)`, then return `halvingCalls`.
- **Starter code:**

  ```js
  let halvingCalls = 0;

  function halveUntilOne(n) {
    halvingCalls = halvingCalls + 1;
    if (n <= 1) {
      return 0;
    }
    return 1 + halveUntilOne(Math.floor(n / 2));
  }

  function countHalvingCalls(n) {
    // TODO: the second call gives a wrong answer. Fix it.
    halveUntilOne(n);
    return halvingCalls;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Validate Once, Recurse Inside

- **Difficulty:** Beginner
- **Concepts:** a wrapper, checking input once, `TypeError` and `RangeError`
- **Problem description:** The two-call Fibonacci function makes millions of calls for large inputs, and it makes no sense for fractions or negative numbers. Checking the input inside the recursive function would repeat the check in every one of those calls. Write the wrapper `safeFib(n)` so that it checks `n` **once** and then calls the unchecked helper `fibInside(n)`. It must throw a `TypeError` with the message `'n must be a whole number'` when `n` is not a whole number (use `Number.isInteger`), and a `RangeError` with the message `'n must be between 0 and 30'` when `n` is below 0 or above 30. Otherwise it returns the Fibonacci number.
- **Input:** `n`, any value.
- **Output:** the `n`-th Fibonacci number, or a thrown error.
- **Constraints:** Check the type before the range.
- **Example:**

  ```text
  Input:  safeFib(10)
  Output: 55
  Input:  safeFib(31)
  Output: throws a RangeError
  ```

- **Explanation:** 10 is a whole number inside the range, so the helper runs and returns 55. 31 is a whole number but above 30, so the wrapper throws before any recursion starts. `2.5` would throw a `TypeError` for not being a whole number.
- **Hints:**
  - **Hint 1:** Which function is called once, and which is called millions of times? Where should the checks live?
  - **Hint 2:** `Number.isInteger(value)` is `false` for fractions, text and `NaN`. Use `throw new TypeError(message)` and `throw new RangeError(message)`.
  - **Hint 3:** Pseudocode: if `n` is not a whole number, throw a `TypeError`; if `n` is below 0 or above 30, throw a `RangeError`; otherwise return `fibInside(n)`.
- **Starter code:**

  ```js
  function fibInside(n) {
    if (n < 2) {
      return n;
    }
    return fibInside(n - 1) + fibInside(n - 2);
  }

  function safeFib(n) {
    // TODO: check n once, then call fibInside(n)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Frame Return Values

- **Difficulty:** Beginner
- **Concepts:** unwinding, order of returns, spread
- **Problem description:** When `factorial(n)` runs, with `factorial(0)` returning 1 and every other call returning `n * factorial(n - 1)`, the calls finish **deepest first**, and each returns a value. Write `returnedValues(n)` so that it returns an array of the values the calls return, in the order the calls finish. Build it recursively, without a loop.
- **Input:** `n`, the argument of the first `factorial` call.
- **Output:** an array of `n + 1` numbers, the return value of the call for 0, then of the call for 1, and so on up to the call for `n`.
- **Constraints:** `n` is a whole number, `0 <= n <= 15`.
- **Example:**

  ```text
  Input:  returnedValues(3)
  Output: [1, 1, 2, 6]
  Input:  returnedValues(0)
  Output: [1]
  ```

- **Explanation:** The call for 0 finishes first and returns 1. The call for 1 returns `1 * 1 = 1`, the call for 2 returns `2 * 1 = 2`, and the call for 3 returns `3 * 2 = 6`. For 0 there is only the one call.
- **Hints:**
  - **Hint 1:** Which call finishes first, and what does it return? Which call finishes last?
  - **Hint 2:** The call for `n` finishes after all the smaller calls. Its value is `n` times the value the call just before it returned, which is the **last** item of the smaller answer.
  - **Hint 3:** Pseudocode: if `n` is 0, return `[1]`; otherwise get `earlier = returnedValues(n - 1)`, take its last item, and return a new array made of `earlier` followed by `n` times that last item.
- **Starter code:**

  ```js
  function returnedValues(n) {
    // TODO: return the values returned by the calls of factorial(n), deepest call first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Recursion Depth Limit

- **Difficulty:** Beginner
- **Concepts:** a depth parameter, our own guard, `RangeError` with a message
- **Problem description:** Instead of waiting for the engine's stack overflow, a function can enforce its own limit. Write `sumToLimited(n, maxDepth, depth = 1)` so that it returns `1 + 2 + ... + n` by recursion (`n` plus the answer for `n - 1`, with 0 for `n === 0`), but throws `new RangeError('too deep')` as soon as a call would be more than `maxDepth` frames deep. The parameter `depth` counts the frames alive **including this call**, and the first call has depth 1. Computing `n` needs `n + 1` frames in all: the calls for `n`, `n - 1`, ..., 0.
- **Input:** `n`, the number to add up to; `maxDepth`, the most frames allowed; `depth`, the depth of this call (default 1).
- **Output:** the sum, or a thrown `RangeError` with the message `'too deep'`.
- **Constraints:** `0 <= n <= 1000`, `0 <= maxDepth <= 2000`.
- **Example:**

  ```text
  Input:  sumToLimited(3, 4)
  Output: 6
  Input:  sumToLimited(3, 3)
  Output: throws RangeError: too deep
  ```

- **Explanation:** For 3 the calls are made for 3, 2, 1 and 0, so four frames are alive at the deepest moment. A limit of 4 allows that. A limit of 3 does not, because the call for 0 would be the fourth frame.
- **Hints:**
  - **Hint 1:** How many frames are alive when the call for 0 runs? Count the calls for 3, 2, 1 and 0.
  - **Hint 2:** Every call knows its own depth, so each call can check it at its very start, before doing anything else.
  - **Hint 3:** Pseudocode: if `depth` is greater than `maxDepth`, throw the error; if `n` is 0, return 0; otherwise return `n + sumToLimited(n - 1, maxDepth, depth + 1)`.
- **Starter code:**

  ```js
  function sumToLimited(n, maxDepth, depth = 1) {
    // TODO: add 1 to n recursively, but throw a RangeError if the depth passes maxDepth
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Index of the Largest

- **Difficulty:** Beginner
- **Concepts:** an accumulator that is a position, an index parameter
- **Problem description:** Write `indexOfLargest(numbers, index = 0, bestIndex = 0)` so that it returns the **position** of the largest item in a non-empty list. Walk through the list with `index`, and carry down `bestIndex`, the position of the largest item seen so far. If the largest value appears more than once, return the first position. Use no loop.
- **Input:** `numbers`, a non-empty array of numbers; `index`, the next position to look at (default 0); `bestIndex`, the position of the best item so far (default 0).
- **Output:** the position of the first largest item.
- **Constraints:** `1 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  indexOfLargest([3, 9, 2, 9])
  Output: 1
  Input:  indexOfLargest([5])
  Output: 0
  ```

- **Explanation:** The largest value is 9, and it first appears at position 1. The second 9 at position 3 is not **bigger** than the best so far, so it does not replace it.
- **Hints:**
  - **Hint 1:** What do you need to remember about the items you have already looked at?
  - **Hint 2:** Remember the best **position**; the value is `numbers[bestIndex]`. Replace the best position only when the current item is strictly bigger.
  - **Hint 3:** Pseudocode: if `index` equals `numbers.length`, return `bestIndex`; otherwise choose `index` when `numbers[index]` is bigger than `numbers[bestIndex]`, else keep `bestIndex`, and call `indexOfLargest(numbers, index + 1, chosen)`.
- **Starter code:**

  ```js
  function indexOfLargest(numbers, index = 0, bestIndex = 0) {
    // TODO: return the position of the first largest item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Overflow to Null

- **Difficulty:** Basic
- **Concepts:** `try`/`catch`, telling errors apart, throwing an error again
- **Problem description:** A test helper must run a function that might recurse too deeply. Write `runOrNull(task)`. It calls `task()` (a function that takes no arguments) and returns what the task returns. If the task throws the **stack overflow** error, return `null` instead. Every other error, including a `RangeError` of some other kind, must not be hidden: throw it again so the caller sees it. In Node the stack overflow is a `RangeError` whose message contains `call stack`.
- **Input:** `task`, a function with no parameters.
- **Output:** the task's result, or `null` after a stack overflow.
- **Constraints:** The tests use `deepDive(100)`, which is far below the stack limit, and `deepDive(5000000)`, which is far above it.
- **Example:**

  ```text
  Input:  runOrNull(() => deepDive(100))
  Output: 100
  Input:  runOrNull(() => deepDive(5000000))
  Output: null
  ```

- **Explanation:** A hundred levels fit on the stack, so the result 100 is returned. Five million levels overflow, so the helper catches the error and returns `null`. A task that throws `new TypeError('bad')` is not an overflow, so that error must come out of `runOrNull` unchanged.
- **Hints:**
  - **Hint 1:** A caught error can be examined, and `throw error;` inside `catch` throws it again.
  - **Hint 2:** `error instanceof RangeError` tests the kind, and `error.message.includes('call stack')` tells the overflow apart from other `RangeError`s.
  - **Hint 3:** Pseudocode: `try` { return `task()` } `catch` (error) { if error is a `RangeError` and its message includes `call stack`, return `null`; otherwise throw `error` }.
- **Starter code:**

  ```js
  function deepDive(levels) {
    if (levels === 0) {
      return 0;
    }
    return 1 + deepDive(levels - 1);
  }

  function runOrNull(task) {
    // TODO: return the task's result, null for a stack overflow, and rethrow anything else
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Call Order of fib

- **Difficulty:** Basic
- **Concepts:** depth-first order, recursion tree, building text
- **Problem description:** The computer visits the tree of two-call `fib(n)` **depth first**: it finishes the whole left call, with everything below it, before it starts the right call. Write `callOrder(n)` so that it returns the arguments of all the calls, in the order the calls **start**, as text with single spaces between the numbers.
- **Input:** `n`, the argument of the first call.
- **Output:** the arguments in start order, separated by spaces.
- **Constraints:** `n` is a whole number, `0 <= n <= 15`.
- **Example:**

  ```text
  Input:  callOrder(3)
  Output: '3 2 1 0 1'
  Input:  callOrder(0)
  Output: '0'
  ```

- **Explanation:** `fib(3)` starts first. It calls `fib(2)`, which starts `fib(1)` and `fib(0)` before it returns. Only then does `fib(3)` start its second call, `fib(1)`. For 0 there is a single call.
- **Hints:**
  - **Hint 1:** Draw the tree of `fib(3)` and walk it with a finger, writing each number as you first reach its box. Always finish the left child's whole subtree before the right child.
  - **Hint 2:** This call's own number comes first, then everything the left call lists, then everything the right call lists. A base-case call lists only itself.
  - **Hint 3:** Pseudocode: if `n` is less than 2, return the number as text; otherwise return `n`, a space, `callOrder(n - 1)`, a space and `callOrder(n - 2)`.
- **Starter code:**

  ```js
  function callOrder(n) {
    // TODO: return the arguments of the fib calls in the order they start
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: English Ruler

- **Difficulty:** Basic
- **Concepts:** two uses of one stored call, building a list, spread
- **Problem description:** The marks on an English ruler follow a pattern. A ruler of **order 1** has one mark, `'-'`. A ruler of order `k` is the ruler of order `k - 1`, then one longer mark of `k` dashes, then the ruler of order `k - 1` again. Write `rulerMarks(order)` so that it returns the marks as an array of text, in order. Order 0 has no marks. Use no loop.
- **Input:** `order`, the order of the ruler.
- **Output:** an array of `2^order - 1` pieces of text made of dashes.
- **Constraints:** `order` is a whole number, `0 <= order <= 12`.
- **Example:**

  ```text
  Input:  rulerMarks(2)
  Output: ['-', '--', '-']
  Input:  rulerMarks(3)
  Output: ['-', '--', '-', '---', '-', '--', '-']
  ```

- **Explanation:** Order 3 is order 2 (`'-'`, `'--'`, `'-'`), then the longest mark `'---'`, then order 2 again. The two copies are identical.
- **Hints:**
  - **Hint 1:** Compare the answers for order 2 and order 3. Where does the order 2 answer appear inside the order 3 answer?
  - **Hint 2:** The two copies are the same list, so ask for it once and keep it in a variable. `'-'.repeat(k)` makes `k` dashes, and `[...a, middle, ...a]` builds the new array.
  - **Hint 3:** Pseudocode: if `order` is 0, return `[]`; otherwise store `smaller = rulerMarks(order - 1)` and return `smaller`, then `'-'` repeated `order` times, then `smaller` again.
- **Starter code:**

  ```js
  function rulerMarks(order) {
    // TODO: return the marks of a ruler of the given order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Team Choices

- **Difficulty:** Basic
- **Concepts:** two parameters, two calls, two kinds of base case
- **Problem description:** How many different teams of `size` people can be chosen from `people` people? Count by a rule that picks out one particular person. The teams **with** that person need `size - 1` more people chosen from the other `people - 1`. The teams **without** that person need `size` people chosen from the other `people - 1`. Add the two counts. Write `teamChoices(people, size)` with that rule, and use no loop and no formula with factorials.
- **Input:** `people`, how many people there are; `size`, how many to choose.
- **Output:** the number of different teams (the order of the members does not matter).
- **Constraints:** `0 <= size <= people <= 15`.
- **Example:**

  ```text
  Input:  teamChoices(4, 2)
  Output: 6
  Input:  teamChoices(5, 5)
  Output: 1
  ```

- **Explanation:** From the people A, B, C, D the teams of 2 are AB, AC, AD, BC, BD and CD: six. There is only one way to choose all five of five people.
- **Hints:**
  - **Hint 1:** List the teams of 2 from 4 people. How many include person A and how many do not?
  - **Hint 2:** When `size` is 0 the only team is the empty team. When `size` equals `people`, everyone is chosen, which is one team. Check which arguments the two calls pass to make sure the recursion stops.
  - **Hint 3:** Pseudocode: if `size` is 0 or `size` equals `people`, return 1; otherwise return `teamChoices(people - 1, size - 1) + teamChoices(people - 1, size)`.
- **Starter code:**

  ```js
  function teamChoices(people, size) {
    // TODO: return how many different teams of the given size can be chosen
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Alternating Case by Turns

- **Difficulty:** Basic
- **Concepts:** mutual recursion, two functions calling each other, the stack alternates
- **Problem description:** Two functions take turns. `upperTurn(text, index)` handles the character at `index`: it turns it to upper case, and then hands the rest of the text (from `index + 1`) to `lowerTurn`. `lowerTurn` does the same with lower case and hands the rest to `upperTurn`. Each returns the text from `index` to the end, converted. Complete both, so that `alternatingCase(text)` returns the whole text with upper and lower case alternating by **position**, starting with upper case. Characters that are not letters have no case, but they still take a turn. Use no loop.
- **Input:** `text`, a text; `index`, the position of the next character.
- **Output:** the converted text.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  alternatingCase('hello')
  Output: 'HeLlO'
  Input:  alternatingCase('ab cd')
  Output: 'Ab cD'
  ```

- **Explanation:** Positions 0, 2 and 4 are upper-case turns and positions 1 and 3 are lower-case turns. In `'ab cd'` the space at position 2 takes an upper-case turn without changing, so `'c'` at position 3 gets a lower-case turn and `'d'` gets an upper-case one.
- **Hints:**
  - **Hint 1:** Which function handles position 0, and which one handles position 1? How do the two hand over to each other?
  - **Hint 2:** Both functions share the same base case: when `index` reaches the end of the text, nothing is left. Use `.toUpperCase()` and `.toLowerCase()` on one character.
  - **Hint 3:** Pseudocode for `upperTurn`: if `index` equals `text.length`, return `''`; otherwise return the upper-case `text[index]` joined with `lowerTurn(text, index + 1)`. `lowerTurn` is the mirror image.
- **Starter code:**

  ```js
  function alternatingCase(text) {
    return upperTurn(text, 0);
  }

  function upperTurn(text, index) {
    // TODO: upper-case this character, then hand the rest to lowerTurn
  }

  function lowerTurn(text, index) {
    // TODO: lower-case this character, then hand the rest to upperTurn
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Collect Evens

- **Difficulty:** Basic
- **Concepts:** an array accumulator, no mutation, default parameters
- **Problem description:** Write `collectEvens(numbers, index = 0, found = [])` so that it returns a **new** array holding the even numbers of the list, in their original order. Carry the even numbers found so far down in `found`. Never change `found` or `numbers`: when an even number is found, pass down a new, longer array built with spread (`[...found, number]`). Use no loop and no `filter`.
- **Input:** `numbers`, an array of whole numbers; `index`, the next position to look at (default 0); `found`, the even numbers so far (default `[]`).
- **Output:** a new array of the even numbers.
- **Constraints:** `0 <= numbers.length <= 500`. Negative numbers and 0 are allowed.
- **Example:**

  ```text
  Input:  collectEvens([1, 2, 3, 4, 6])
  Output: [2, 4, 6]
  Input:  collectEvens([1, 3])
  Output: []
  ```

- **Explanation:** The numbers 2, 4 and 6 are divisible by 2, so they are collected in the order they appear. A list with only odd numbers collects nothing.
- **Hints:**
  - **Hint 1:** What should the function return when the whole list has been looked at? Where is the answer by then?
  - **Hint 2:** An even number leaves remainder 0 when divided by 2 (`number % 2 === 0`). For an even number, pass a longer copy of `found`; for an odd one, pass `found` unchanged.
  - **Hint 3:** Pseudocode: if `index` equals `numbers.length`, return `found`; if `numbers[index]` is even, return `collectEvens(numbers, index + 1, [...found, numbers[index]])`; otherwise return `collectEvens(numbers, index + 1, found)`.
- **Starter code:**

  ```js
  function collectEvens(numbers, index = 0, found = []) {
    // TODO: return a new array of the even numbers, carried down in found
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Calls Until Found

- **Difficulty:** Basic
- **Concepts:** counting calls, best and worst case, early exit
- **Problem description:** A recursive search looks at position `index`. If `index` is past the end of the list, the search stops (not found). If the item equals the target, the search stops (found). Otherwise it calls itself for `index + 1`. Write `callsUntilFound(items, target, index = 0)` so that it returns how many calls such a search makes, counting the first call and the call that stops the search. Do not use a counter variable: return `1` plus the count of the call you make.
- **Input:** `items`, an array; `target`, the value searched for; `index`, the position to look at (default 0).
- **Output:** the number of calls made.
- **Constraints:** `0 <= items.length <= 1000`. Use `===` to compare.
- **Example:**

  ```text
  Input:  callsUntilFound([5, 8, 2], 8)
  Output: 2
  Input:  callsUntilFound([5, 8, 2], 9)
  Output: 4
  ```

- **Explanation:** Searching for 8: the first call looks at 5 (no) and calls again, and the second call looks at 8 (yes) and stops, so two calls. Searching for 9: three calls each look at an item and fail, and a fourth call finds `index` past the end and stops, so four calls.
- **Hints:**
  - **Hint 1:** For `[5, 8, 2]` and the target 5, how many calls are made? What stops the search?
  - **Hint 2:** Both stopping cases (past the end, and found) count as exactly one call, because they make no further call.
  - **Hint 3:** Pseudocode: if `index` equals `items.length`, return 1; if `items[index]` equals `target`, return 1; otherwise return `1 + callsUntilFound(items, target, index + 1)`.
- **Starter code:**

  ```js
  function callsUntilFound(items, target, index = 0) {
    // TODO: return the number of calls a recursive search makes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Measure the Stack Limit

- **Difficulty:** Basic
- **Concepts:** stack depth, `RangeError`, measuring a limit
- **Problem description:** How many frames fit on the call stack? Write `measureStackLimit(depth = 1)` to find out. Each call tries to call itself with `depth + 1`. When the stack is full, that attempt throws a `RangeError`, and the call that made the attempt catches it and returns its own `depth`, which is then returned unchanged by every call above it. The result is the number of frames that existed when the stack filled up. Because the engine and the machine decide the limit, the number differs from system to system and even from run to run, so a test can only check that it is large.
- **Input:** `depth`, the depth of this call (default 1).
- **Output:** a whole number, the depth of the deepest call that could still make a call.
- **Constraints:** The test only checks that the result is a whole number between 1000 and 10000000.
- **Example:**

  ```text
  Input:  measureStackLimit()
  Output: a whole number such as 9593 (the exact value varies)
  ```

- **Explanation:** In Node a simple function fits roughly ten thousand frames, so a result near that size is expected. Never print the number as if it were fixed, and never compare it with an exact value.
- **Hints:**
  - **Hint 1:** The function keeps calling itself with a larger depth. What finally stops it?
  - **Hint 2:** Put the recursive call inside `try`. The `catch` block runs in the call that made the failed attempt, and it knows its own `depth`.
  - **Hint 3:** Pseudocode: `try` { return `measureStackLimit(depth + 1)` } `catch` { return `depth` }.
- **Starter code:**

  ```js
  function measureStackLimit(depth = 1) {
    // TODO: return how many frames fit on the stack before it overflows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Slice Cost Counter

- **Difficulty:** Basic
- **Concepts:** comparing two versions, counting work, the cost of `slice`
- **Problem description:** A recursive sum that shrinks the list with `slice(1)` copies the rest of the list in every call. Write `sumBySlicing(numbers)` so that it returns an object `{ total, copied }`: `total` is the sum of the list, and `copied` is the number of items copied by all the `slice(1)` calls together (the length of each `rest` list, added up over all calls). Do it with recursion only: this call's `rest` is `numbers.slice(1)`, and the answer combines this call's item and copies with the answer of the call on `rest`.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** an object with `total` (the sum) and `copied` (the total number of copied items).
- **Constraints:** `0 <= numbers.length <= 500`.
- **Example:**

  ```text
  Input:  sumBySlicing([4, 8, 15])
  Output: { total: 27, copied: 3 }
  Input:  sumBySlicing([])
  Output: { total: 0, copied: 0 }
  ```

- **Explanation:** For `[4, 8, 15]` the first call copies the rest `[8, 15]` (2 items), the second copies `[15]` (1 item) and the third copies `[]` (0 items), so 3 items are copied. An empty list makes no copy.
- **Hints:**
  - **Hint 1:** In the example, which call creates which `rest`, and how long is each?
  - **Hint 2:** Each call copies `rest.length` items itself, and the recursive call on `rest` returns the copies of all the calls below it.
  - **Hint 3:** Pseudocode: if the list is empty, return `{ total: 0, copied: 0 }`; otherwise make `rest = numbers.slice(1)`, get `inner = sumBySlicing(rest)`, and return `{ total: numbers[0] + inner.total, copied: rest.length + inner.copied }`.
- **Starter code:**

  ```js
  function sumBySlicing(numbers) {
    // TODO: return { total, copied } using slice(1) in every call
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Ask Once, Not Twice

- **Difficulty:** Basic
- **Concepts:** repeated calls, storing a result, call counting
- **Problem description:** The function `smallestFrom(numbers, index)` returns the smallest item from position `index` to the end of a non-empty list. It gives right answers, but on a descending list such as `[22, 21, ..., 1]` it makes millions of calls, because it calls `smallestFrom(numbers, index + 1)` **twice** at every level. Repair it so that it asks for that answer once and uses the stored answer. After the repair, a run from index 0 over a list of `n` items must make exactly `n` calls, which the counter `smallestCalls` records.
- **Input:** `numbers`, a non-empty array of numbers; `index`, the position to start from.
- **Output:** the smallest item from `index` to the end.
- **Constraints:** `1 <= numbers.length <= 25`, `0 <= index < numbers.length`.
- **Example:**

  ```text
  Input:  smallestFrom([5, 3, 8], 0)
  Output: 3
  Input:  smallestFrom([9], 0)
  Output: 9
  ```

- **Explanation:** The smallest of 5, 3 and 8 is 3. A one-item list is its own smallest. In the slow version each level whose rest has a smaller item makes two calls, so the calls double at each level.
- **Hints:**
  - **Hint 1:** Count how many times `smallestFrom(numbers, index + 1)` is written in the function. How many calls does one run of this line make?
  - **Hint 2:** Calling a function twice with the same arguments gives the same answer but costs twice as much. Keep the first answer in a `const` variable.
  - **Hint 3:** Pseudocode: after the base case, store `smallestOfRest = smallestFrom(numbers, index + 1)`, then return whichever is smaller: `smallestOfRest` or `numbers[index]`.
- **Starter code:**

  ```js
  let smallestCalls = 0;

  function smallestFrom(numbers, index) {
    smallestCalls = smallestCalls + 1;
    if (index === numbers.length - 1) {
      return numbers[index];
    }
    // TODO: the next lines call smallestFrom(numbers, index + 1) twice. Ask once instead.
    if (smallestFrom(numbers, index + 1) < numbers[index]) {
      return smallestFrom(numbers, index + 1);
    }
    return numbers[index];
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Draw the Call Tree

- **Difficulty:** Intermediate
- **Concepts:** a depth parameter, lines in call order, spread
- **Problem description:** Write `callTreeLines(n, depth = 0)` so that it returns the recursion tree of the two-call `fib(n)` as an array of text lines, one per call, in the order the calls start. A call is written `fib(k)` and indented by **two spaces for every level of depth**: the first call has no indent and its children have two spaces. The parameter `depth` is the depth of this call.
- **Input:** `n`, the argument of this call; `depth`, how deep this call is (default 0).
- **Output:** an array of lines.
- **Constraints:** `n` is a whole number, `0 <= n <= 12`.
- **Example:**

  ```text
  Input:  callTreeLines(3)
  Output: ['fib(3)', '  fib(2)', '    fib(1)', '    fib(0)', '  fib(1)']
  Input:  callTreeLines(1)
  Output: ['fib(1)']
  ```

- **Explanation:** `fib(3)` is the first call. Its left child `fib(2)` is one level down and has the children `fib(1)` and `fib(0)` two levels down. Its right child `fib(1)` is one level down again. The lines follow the order the calls start.
- **Hints:**
  - **Hint 1:** Each line has the indentation, which depends on `depth` (`'  '.repeat(depth)` makes it), and the label `fib(n)`.
  - **Hint 2:** A call's lines are its own line, then all the lines of its left call, then all of its right call, one level deeper. A base-case call has only its own line.
  - **Hint 3:** Pseudocode: `line = indentation + 'fib(' + n + ')'`; if `n` is less than 2, return `[line]`; otherwise return a new array of `line`, then every line of `callTreeLines(n - 1, depth + 1)`, then every line of `callTreeLines(n - 2, depth + 1)`.
- **Starter code:**

  ```js
  function callTreeLines(n, depth = 0) {
    // TODO: return one indented line per call of fib(n), in the order the calls start
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Fibonacci with Two Accumulators

- **Difficulty:** Intermediate
- **Concepts:** two accumulators, turning two calls into one, counting calls
- **Problem description:** The two-call Fibonacci of Problem 03 repeats a huge amount of work. Write `fibCarry(n, previous = 0, current = 1)` so that it makes only **one** call per level. The accumulators are two neighbouring Fibonacci numbers: `previous` and `current`. Each call moves the pair one step along the sequence, and the answer is ready when `n` reaches 0. Use no loop.
- **Input:** `n`, how many steps remain; `previous` and `current`, two neighbouring Fibonacci numbers (defaults 0 and 1, which are the numbers at index 0 and 1).
- **Output:** the Fibonacci number at index `n` from the starting pair.
- **Constraints:** `n` is a whole number, `0 <= n <= 70`.
- **Example:**

  ```text
  Input:  fibCarry(10)
  Output: 55
  Input:  fibCarry(1)
  Output: 1
  ```

- **Explanation:** The pair starts at `(0, 1)`. Each step replaces `(previous, current)` by `(current, previous + current)`, so the pair becomes `(1, 1)`, `(1, 2)`, `(2, 3)`, and so on. After `n` steps, `previous` is the number at index `n`.
- **Hints:**
  - **Hint 1:** At every step you only need the two latest numbers. What if the function carried exactly those two?
  - **Hint 2:** Each call hands on `current` as the new `previous`, and `previous + current` as the new `current`. When `n` is 0 the pair is in position, and `previous` is the answer.
  - **Hint 3:** Pseudocode: if `n` is 0, return `previous`; otherwise return `fibCarry(n - 1, current, previous + current)`.
- **Starter code:**

  ```js
  function fibCarry(n, previous = 0, current = 1) {
    // TODO: return the Fibonacci number at index n using one call per level
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Translate a Branching Loop

- **Difficulty:** Intermediate
- **Concepts:** loop variables become parameters, a branch inside the loop, the base case is the opposite of the loop test
- **Problem description:** The Collatz rule starts from a number and repeats: if it is even, halve it; if it is odd, triple it and add 1. The loop `collatzStepsLoop` below counts how many steps it takes to reach 1. Write the recursive twin `collatzSteps(value, steps = 0)` with the same answers. Each loop variable becomes a parameter, the loop test `value !== 1` becomes the base case, and the `if`/`else` that picks the next value picks the first argument of the next call.
- **Input:** `value`, the current number; `steps`, the steps taken so far (default 0).
- **Output:** the number of steps from `value` to 1.
- **Constraints:** `value` is a whole number, `1 <= value <= 10000` (such a recursion is at most about 260 levels deep).
- **Example:**

  ```text
  Input:  collatzSteps(6)
  Output: 8
  Input:  collatzSteps(1)
  Output: 0
  ```

- **Explanation:** From 6 the numbers are 6, 3, 10, 5, 16, 8, 4, 2, 1, which is eight steps. Starting at 1 needs no step.
- **Hints:**
  - **Hint 1:** Which variables change inside the loop? Each of them needs a matching parameter.
  - **Hint 2:** The loop runs while `value !== 1`, so the recursion stops when `value === 1` and hands back the accumulator `steps`. The branch decides the new value, and the step counter goes up by one in both branches.
  - **Hint 3:** Pseudocode: if `value` is 1, return `steps`; otherwise compute `next` (half of `value` when it is even, else `3 * value + 1`) and return `collatzSteps(next, steps + 1)`.
- **Starter code:**

  ```js
  function collatzStepsLoop(start) {
    let value = start;
    let steps = 0;
    while (value !== 1) {
      if (value % 2 === 0) {
        value = value / 2;
      } else {
        value = 3 * value + 1;
      }
      steps = steps + 1;
    }
    return steps;
  }

  function collatzSteps(value, steps = 0) {
    // TODO: the recursive twin of collatzStepsLoop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Count Above Both Ways

- **Difficulty:** Intermediate
- **Concepts:** accumulator recursion, the loop recipe, comparing two versions
- **Problem description:** Count the items of a list that are **strictly greater** than a limit, in two ways. First write the recursion `countAboveCarry(numbers, limit, index = 0, count = 0)`, which walks with `index` and carries the number found so far in `count`. Then write the loop twin `countAboveLoop(numbers, limit)` using the recipe from the lesson: each parameter that changes becomes a variable, the base-case test becomes the loop test turned around, and the recursive call becomes assignments. Both must return the same answers.
- **Input:** `numbers`, an array of numbers; `limit`, the number to beat; `index` and `count`, the carried values.
- **Output:** how many items are greater than `limit`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  countAboveCarry([3, 9, 5, 12], 5)
  Output: 2
  Input:  countAboveLoop([3, 9, 5, 12], 5)
  Output: 2
  ```

- **Explanation:** Only 9 and 12 are greater than 5. The item 5 is equal to the limit, so it does not count.
- **Hints:**
  - **Hint 1:** In the recursion, what should the base case return when `index` has passed the last item?
  - **Hint 2:** The recursive call passes `count + 1` when the current item is above the limit, and `count` otherwise. In the loop, `index` and `count` become `let` variables.
  - **Hint 3:** Pseudocode (recursion): if `index` equals `numbers.length`, return `count`; otherwise call itself with `index + 1` and the updated count. Pseudocode (loop): `index = 0`, `count = 0`; while `index` is not `numbers.length`, update `count`, then `index = index + 1`; return `count`.
- **Starter code:**

  ```js
  function countAboveCarry(numbers, limit, index = 0, count = 0) {
    // TODO: recursion with an index and a count carried down
  }

  function countAboveLoop(numbers, limit) {
    // TODO: the loop twin of countAboveCarry
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Range Sum with an Explicit Stack

- **Difficulty:** Intermediate
- **Concepts:** an array as your own stack, pairs on the stack, replacing two calls
- **Problem description:** Write two functions that add all whole numbers from `low` to `high`. `rangeSumHalves(low, high)` splits the range in the middle and adds the halves with two recursive calls. `rangeSumWithStack(low, high)` does the same with **no recursion**: an array `pending` holds the ranges still to process, each an array `[low, high]`. Each turn takes the last range with `pop`. A range with one number is added to the total; a longer one is split and both halves are pushed back.
- **Input:** `low` and `high`, the ends of the range, both included.
- **Output:** the sum of all whole numbers from `low` to `high`.
- **Constraints:** `1 <= low <= high <= 100000`.
- **Example:**

  ```text
  Input:  rangeSumHalves(1, 10)
  Output: 55
  Input:  rangeSumWithStack(5, 5)
  Output: 5
  ```

- **Explanation:** `1 + 2 + ... + 10` is 55, and a range holding only 5 is its own sum. Both functions must agree on every range, including the largest.
- **Hints:**
  - **Hint 1:** In the recursive version, what is the base case, and which two ranges are the halves?
  - **Hint 2:** Each entry stands for one pending call: popping starts the next call, and pushing two halves makes two calls. Push the right half first so the left half is taken first.
  - **Hint 3:** Pseudocode (stack): `pending = [[low, high]]`, `total = 0`; while `pending` is not empty: pop a range; if its two ends are equal, add that number to `total`; otherwise compute `middle`, push `[middle + 1, high]`, then push `[low, middle]`. Return `total`.
- **Starter code:**

  ```js
  function rangeSumHalves(low, high) {
    // TODO: split the range in halves with two recursive calls
  }

  function rangeSumWithStack(low, high) {
    // TODO: the same sum with an array of pending ranges and no recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Alternating Total with a Stack

- **Difficulty:** Intermediate
- **Concepts:** work after the call, an array as a stack, pop order
- **Problem description:** Define `alt(0) = 0` and `alt(n) = n - alt(n - 1)`, so `alt(4) = 4 - (3 - (2 - (1 - 0)))`, which is 2. The subtraction happens **after** the recursive call returns, so each waiting call must remember its own `n`. Write `alternatingTotal(n)` with the recursion. Then write `alternatingTotalWithStack(n)` with no recursion: `push` the numbers `n`, `n - 1`, ..., 1 onto an array, then pop them one at a time, starting a running value at 0 and replacing it by `number - value` at each pop.
- **Input:** `n`, the starting number.
- **Output:** the value of `alt(n)`.
- **Constraints:** `0 <= n <= 1000` for the recursive version; the stack version should also work for `n = 1000000`.
- **Example:**

  ```text
  Input:  alternatingTotal(4)
  Output: 2
  Input:  alternatingTotalWithStack(5)
  Output: 3
  ```

- **Explanation:** `alt(1) = 1`, `alt(2) = 2 - 1 = 1`, `alt(3) = 3 - 1 = 2`, `alt(4) = 4 - 2 = 2`, `alt(5) = 5 - 2 = 3`. The calls finish deepest first, so the **smallest** number is used first.
- **Hints:**
  - **Hint 1:** In the recursion, who remembers `n` while the inner calls run? Without calls, where would you keep those numbers?
  - **Hint 2:** The last number pushed is the first one popped, so after pushing `n` down to 1, the first number popped is 1, as in the recursion's unwinding. The value starts at 0, the base case's answer.
  - **Hint 3:** Pseudocode (stack): push `n`, `n - 1`, ..., `1`; `value = 0`; while the array is not empty, pop `number` and set `value = number - value`; return `value`.
- **Starter code:**

  ```js
  function alternatingTotal(n) {
    // TODO: the recursive version
  }

  function alternatingTotalWithStack(n) {
    // TODO: the same answer with an array as your own stack and no recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Repeated Work in fib

- **Difficulty:** Intermediate
- **Concepts:** overlapping calls, recursion tree, counting one kind of box
- **Problem description:** In the tree of the two-call `fib(n)`, the same argument shows up in many boxes: the same work is done again and again. Write `timesComputed(n, target)` so that it returns how many calls in the tree of `fib(n)` have the argument `target`. The first call counts if `n` equals `target`. Follow the shape of the tree, and do not compute Fibonacci numbers.
- **Input:** `n`, the argument of the first call; `target`, the argument to count.
- **Output:** the number of calls in the tree whose argument is `target`.
- **Constraints:** `n` and `target` are whole numbers, `0 <= n <= 25`, `0 <= target <= 30`. A `target` larger than `n` never appears.
- **Example:**

  ```text
  Input:  timesComputed(4, 2)
  Output: 2
  Input:  timesComputed(4, 5)
  Output: 0
  ```

- **Explanation:** The tree of `fib(4)` has two boxes `fib(2)`, so the answer is 2. The argument 5 never appears in the tree of `fib(4)`. A later phase shows how to avoid this repeated work by remembering answers.
- **Hints:**
  - **Hint 1:** Draw the tree of `fib(4)` and circle every box with the number 2. How many are there? How many boxes have the number 1?
  - **Hint 2:** This call contributes 1 when `n` equals `target`, and 0 otherwise. A base-case call has no children. Any other call adds the counts of both children.
  - **Hint 3:** Pseudocode: `mine = 1` if `n` equals `target`, else `0`; if `n` is less than 2, return `mine`; otherwise return `mine + timesComputed(n - 1, target) + timesComputed(n - 2, target)`.
- **Starter code:**

  ```js
  function timesComputed(n, target) {
    // TODO: return how many calls in the tree of fib(n) have the argument target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Deepest Nesting of Parentheses

- **Difficulty:** Intermediate
- **Concepts:** two accumulators, an early failure, an index parameter
- **Problem description:** The nesting depth of a text is the largest number of parentheses open at the same moment. Write `deepestNesting(text, index = 0, open = 0, deepest = 0)` so that it returns that depth, or `-1` when the parentheses do not match (a `)` with nothing open, or a `(` still open at the end). Ignore all other characters. Walk by `index`, carry `open` and `deepest` down, and use no loop.
- **Input:** `text`, a text; `index`, the next position (default 0); `open` and `deepest`, the carried values (default 0).
- **Output:** the nesting depth, or `-1`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  deepestNesting('(a(b)c)')
  Output: 2
  Input:  deepestNesting('(()')
  Output: -1
  ```

- **Explanation:** In `'(a(b)c)'` two parentheses are open after the second `(`, so the depth is 2. In `'(()'` one `(` is never closed, so the parentheses do not match.
- **Hints:**
  - **Hint 1:** What must you remember while moving along the text? The number open right now, and the highest it has been.
  - **Hint 2:** A `(` raises `open` and may raise `deepest`. A `)` lowers `open`, but if `open` is already 0 the answer is `-1`. At the end `open` must be 0.
  - **Hint 3:** Pseudocode: if `index` is at the end, return `deepest` when `open` is 0, else `-1`; if the character is `(`, call with `open + 1` and `deepest` raised to `open + 1` if that is larger; if it is `)`, return `-1` when `open` is 0, else call with `open - 1`; otherwise call with everything unchanged.
- **Starter code:**

  ```js
  function deepestNesting(text, index = 0, open = 0, deepest = 0) {
    // TODO: return the largest number of open parentheses, or -1 if they do not match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Linear or Halving Depth

- **Difficulty:** Intermediate
- **Concepts:** measuring maximum depth, comparing two recursions, depth parameters
- **Problem description:** Adding 1 to `n` can use one call per number, or split the range in halves. Compare how tall the stack gets. `linearDepth(n, depth = 1)` returns the largest depth of the one-call version (calls for `n`, `n - 1`, ..., 0). `halvingDepth(low, high, depth = 1)` returns the largest depth when `low` to `high` is split at the middle (a range of one number is a base case). Each call passes `depth + 1` to the calls it makes. `compareDepths(n)` returns `{ linear, halving }` for the range 1 to `n`.
- **Input:** `n`, the top of the range; `depth`, the depth of this call (default 1); `low` and `high`, the ends of a range.
- **Output:** for `compareDepths`, an object with the two largest depths.
- **Constraints:** `n` is a whole number, `1 <= n <= 5000`, so that even the linear version stays below the stack limit.
- **Example:**

  ```text
  Input:  compareDepths(8)
  Output: { linear: 9, halving: 4 }
  Input:  compareDepths(1)
  Output: { linear: 2, halving: 1 }
  ```

- **Explanation:** For 8 the one-call version has calls for 8, 7, ..., 0: 9 frames. Splitting 1 to 8 gives ranges of 8, 4, 2 and 1 numbers: 4 frames. For 1 the linear version needs the calls for 1 and 0, and the halving version needs one frame.
- **Hints:**
  - **Hint 1:** How many frames are alive when the call for 0 runs, for `n = 3`? How many when a one-number range runs?
  - **Hint 2:** Both functions return the depth of their deepest call. A base case returns its own `depth`. For `halvingDepth`, take the larger of the two halves' answers.
  - **Hint 3:** Pseudocode: `linearDepth`: if `n` is 0, return `depth`; otherwise return `linearDepth(n - 1, depth + 1)`. `halvingDepth`: if `low` equals `high`, return `depth`; otherwise return the larger of the two halves' answers, each called with `depth + 1`.
- **Starter code:**

  ```js
  function linearDepth(n, depth = 1) {
    // TODO: the largest depth of the one-call recursion for n, n - 1, ..., 0
  }

  function halvingDepth(low, high, depth = 1) {
    // TODO: the largest depth when the range low..high is split in halves
  }

  function compareDepths(n) {
    // TODO: return { linear, halving } for the range 1 to n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Calls per Level

- **Difficulty:** Intermediate
- **Concepts:** the width of each level of a recursion tree, a shared array, level numbers
- **Problem description:** Number the rows of the tree of the two-call `fib(n)`: the first call is level 0, its children are level 1, and so on. Write `callsPerLevel(n)` so that it returns an array whose item at position `d` is the number of calls on level `d`. Pass the level and one shared array `tally` down through the calls, and let every call add 1 at its own level. The function `callsPerLevel` makes the array and returns it.
- **Input:** `n`, the argument of the first call.
- **Output:** an array with one count per level.
- **Constraints:** `n` is a whole number, `0 <= n <= 20`.
- **Example:**

  ```text
  Input:  callsPerLevel(4)
  Output: [1, 2, 4, 2]
  Input:  callsPerLevel(1)
  Output: [1]
  ```

- **Explanation:** In the tree of `fib(4)`, level 0 has `fib(4)`; level 1 has `fib(3)` and `fib(2)`; level 2 has `fib(2)`, `fib(1)`, `fib(1)` and `fib(0)`; level 3 has `fib(1)` and `fib(0)`.
- **Hints:**
  - **Hint 1:** Draw the tree of `fib(4)` and count the boxes in each row.
  - **Hint 2:** One array is shared by all the calls, so a call changes it in place. A level seen for the first time has no count (`tally[level]` is `undefined`), so start it at 0 before adding 1.
  - **Hint 3:** Pseudocode: `callsPerLevel` makes `tally = []`, calls a helper with `n`, level 0 and `tally`, and returns `tally`. The helper adds 1 at `tally[level]`; if `n` is at least 2 it calls itself for `n - 1` and `n - 2` with `level + 1`.
- **Starter code:**

  ```js
  function callsPerLevel(n) {
    // TODO: return the number of calls on each level of the tree of fib(n)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Hanoi Move List

- **Difficulty:** Medium
- **Concepts:** two different recursive calls, one move between them, building a list
- **Problem description:** The Tower of Hanoi has three pegs and `disks` disks stacked on the first peg, the biggest at the bottom. You may move one disk at a time and may never put a bigger disk on a smaller one. To move `disks` disks from `from` to `to` using `spare`: move `disks - 1` disks from `from` to `spare`, move the biggest disk from `from` to `to`, then move the `disks - 1` disks from `spare` to `to`. Write `hanoiMoveList(disks, from, to, spare)` so that it returns the moves in order as an array of text such as `'A->C'`.
- **Input:** `disks`, the number of disks; `from`, `to` and `spare`, the names of the three pegs.
- **Output:** an array of `2^disks - 1` moves, each written `from->to`.
- **Constraints:** `0 <= disks <= 12`. The three peg names are different.
- **Example:**

  ```text
  Input:  hanoiMoveList(1, 'A', 'C', 'B')
  Output: ['A->C']
  Input:  hanoiMoveList(2, 'A', 'C', 'B')
  Output: ['A->B', 'A->C', 'B->C']
  ```

- **Explanation:** With two disks, the small disk goes aside to `B`, the big disk goes to `C`, and the small disk goes on top of it. With no disks there is nothing to move.
- **Hints:**
  - **Hint 1:** Solve the problem for 1 disk and for 2 disks by hand. What happens to the smaller disk?
  - **Hint 2:** The two recursive calls have **different** arguments, because the pegs change roles, so you cannot store one answer and use it twice. The biggest disk's move happens between them.
  - **Hint 3:** Pseudocode: if `disks` is 0, return `[]`; otherwise return a new array made of the moves for `disks - 1` from `from` to `spare` (using `to`), then the single move `from + '->' + to`, then the moves for `disks - 1` from `spare` to `to` (using `from`).
- **Starter code:**

  ```js
  function hanoiMoveList(disks, from, to, spare) {
    // TODO: return the moves, in order, as an array of text like 'A->C'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Ackermann Small Values

- **Difficulty:** Medium
- **Concepts:** a recursive call inside an argument, three cases, deep stacks
- **Problem description:** The Ackermann function takes two numbers and is defined by three rules. Write `ackermann(m, n)` with these rules and no loop:

  ```text
  A(0, n) = n + 1
  A(m, 0) = A(m - 1, 1)                    when m is above 0
  A(m, n) = A(m - 1, A(m, n - 1))          when m and n are both above 0
  ```

  The last rule calls the function **inside its own argument**: the inner call must finish first, because its answer is the second argument of the outer call. The values grow so fast that only small inputs are practical.
- **Input:** `m` and `n`, two whole numbers.
- **Output:** the value `A(m, n)`.
- **Constraints:** `0 <= m <= 3`, `0 <= n <= 6`. Larger inputs need far more calls and a far deeper stack.
- **Example:**

  ```text
  Input:  ackermann(1, 2)
  Output: 4
  Input:  ackermann(2, 3)
  Output: 9
  ```

- **Explanation:** `A(1, 2) = A(0, A(1, 1))`, and `A(1, 1) = A(0, A(1, 0))`, and `A(1, 0) = A(0, 1) = 2`. So `A(1, 1) = A(0, 2) = 3`, and `A(1, 2) = A(0, 3) = 4`.
- **Hints:**
  - **Hint 1:** Which of the three rules applies when `m` is 0? Which when only `n` is 0? Check them in that order.
  - **Hint 2:** In the third rule, evaluate `A(m, n - 1)` first and use its answer as the second argument of the outer call. The outer call is also a call to the same function.
  - **Hint 3:** Pseudocode: if `m` is 0, return `n + 1`; if `n` is 0, return `ackermann(m - 1, 1)`; otherwise return `ackermann(m - 1, ackermann(m, n - 1))`.
- **Starter code:**

  ```js
  function ackermann(m, n) {
    // TODO: implement the three rules of the Ackermann function
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Halving Search Calls

- **Difficulty:** Medium
- **Concepts:** a search on an index range, counting calls, depth of about log n
- **Problem description:** A search in a **sorted** array looks at the middle of the range `low` to `high`. If the middle item equals the target, it stops: found. If the target is smaller, it searches `low` to `middle - 1`; if larger, `middle + 1` to `high`. If the range is empty (`low` is greater than `high`), it stops: not found. Write `halvingSearchCalls(sorted, target, low = 0, high = sorted.length - 1)` so that it returns the **number of calls** the search makes, counting the first one and the one that stops it. Use `middle = Math.floor((low + high) / 2)` and no counter variable.
- **Input:** `sorted`, an array of different numbers in increasing order; `target`, the number searched for; `low` and `high`, the ends of the range.
- **Output:** the number of calls made.
- **Constraints:** `0 <= sorted.length <= 100000`.
- **Example:**

  ```text
  Input:  halvingSearchCalls([1, 3, 5, 7, 9, 11, 13], 7)
  Output: 1
  Input:  halvingSearchCalls([1, 3, 5, 7, 9, 11, 13], 4)
  Output: 4
  ```

- **Explanation:** The first middle item is 7, so searching for 7 stops at once. Searching for 4: the middle 7 is too big, so search 1 to 5; the middle 3 is too small, so search 5 alone; the middle 5 is too big, so the range is empty. That is four calls.
- **Hints:**
  - **Hint 1:** For the target 1 in the example list, which middle items do the calls look at?
  - **Hint 2:** Every stopping outcome (empty range, or found) counts as one call. Any other call counts itself plus the one call it makes on the left or the right part.
  - **Hint 3:** Pseudocode: if `low` is greater than `high`, return 1; compute `middle`; if `sorted[middle]` equals `target`, return 1; if `target` is smaller, return `1 + halvingSearchCalls(sorted, target, low, middle - 1)`; otherwise return `1 + halvingSearchCalls(sorted, target, middle + 1, high)`.
- **Starter code:**

  ```js
  function halvingSearchCalls(sorted, target, low = 0, high = sorted.length - 1) {
    // TODO: return how many calls the halving search makes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Stack Movie

- **Difficulty:** Medium
- **Concepts:** snapshots of the call stack, carrying the stack below down, building a list
- **Problem description:** Let `f(n)` be a recursive function that calls `f(n - 1)` and stops at `f(0)`. Write `stackMovie(n)` so that it returns the call stack as snapshots, one after **every push and every pop**, in the order they happen. A snapshot lists the frames from bottom to top, written `f(k)` and joined with ` > `; an empty stack is `'(empty)'`. Do it recursively, without `push` or `pop` on a stack: carry the text of the stack below the current call down as a parameter.
- **Input:** `n`, the argument of the first call.
- **Output:** an array of `2 * (n + 1)` snapshots.
- **Constraints:** `n` is a whole number, `0 <= n <= 200`.
- **Example:**

  ```text
  Input:  stackMovie(1)
  Output: ['f(1)', 'f(1) > f(0)', 'f(1)', '(empty)']
  Input:  stackMovie(0)
  Output: ['f(0)', '(empty)']
  ```

- **Explanation:** For 1: `f(1)` is pushed, then `f(0)` is pushed on top, then `f(0)` is popped (back to `'f(1)'`), then `f(1)` is popped. With `n = 0` there is one push and one pop.
- **Hints:**
  - **Hint 1:** Each call causes one push and one pop. Which snapshot comes first for a call, and which comes last?
  - **Hint 2:** A helper can take `below`, the stack text just before this call starts (empty for the first call). After this call's push the snapshot is `below > f(n)` (or `f(n)` when `below` is empty). After its pop it is `below` (or `'(empty)'`).
  - **Hint 3:** Pseudocode (helper with `n` and `below`): `here` = the pushed snapshot; `after` = the popped snapshot; if `n` is 0, return `[here, after]`; otherwise return `[here, ...(the movie of the call for n - 1 with below = here), after]`.
- **Starter code:**

  ```js
  function stackMovie(n) {
    // TODO: return the snapshots of the call stack, one after every push and every pop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Wildcard Match

- **Difficulty:** Medium
- **Concepts:** two recursive calls on text, two index parameters, a wrapper
- **Problem description:** A pattern may contain `?`, which matches **exactly one** character, and `*`, which matches **any run of characters**, including none. Every other character matches only itself. Write `wildcardMatch(text, pattern)`, which returns `true` when the **whole** text matches the **whole** pattern. The wrapper is given. Complete `matchesFrom(text, pattern, textIndex, patternIndex)`, which checks the text from `textIndex` against the pattern from `patternIndex`. Use no loop, no regular expressions and no `slice`.
- **Input:** `text` and `pattern`, two texts; `textIndex` and `patternIndex`, the positions reached so far.
- **Output:** a boolean.
- **Constraints:** `text.length <= 20` and `pattern.length <= 20`. A pattern with many `*` characters can make the plain recursion slow.
- **Example:**

  ```text
  Input:  wildcardMatch('abc', 'a?c')
  Output: true
  Input:  wildcardMatch('abc', 'ab')
  Output: false
  ```

- **Explanation:** In `'a?c'` the `?` matches `'b'`, so all three letters match. The pattern `'ab'` uses up before the text does, and the whole text must be matched, so the answer is `false`.
- **Hints:**
  - **Hint 1:** A `*` has two choices: match nothing (move on in the pattern), or swallow one more character of the text (stay on the `*`, move on in the text). The answer is `true` if either choice works.
  - **Hint 2:** When the pattern is used up, the text must be used up too. For `?` or a normal character, a text character must still be available, and it must fit.
  - **Hint 3:** Pseudocode: if the pattern is used up, return whether the text is used up. If the pattern letter is `*`, try skipping it, then (when text is left) try swallowing one text letter. Otherwise, if a text letter is left and fits, move both indexes on; else return `false`.
- **Starter code:**

  ```js
  function wildcardMatch(text, pattern) {
    return matchesFrom(text, pattern, 0, 0);
  }

  function matchesFrom(text, pattern, textIndex, patternIndex) {
    // TODO: does text from textIndex match pattern from patternIndex?
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Sum Pyramid

- **Difficulty:** Medium
- **Concepts:** a recursion that calls a recursive helper, depth of nested recursions
- **Problem description:** Build a pyramid from a row of numbers. Each row above has one number fewer than the row below, and each number is the **sum of the two numbers below it**. From `[1, 2, 3, 4]` the next row is `[3, 5, 7]`, then `[8, 12]`, then `[20]`; the single number at the top is the answer. Write two recursive functions: `neighbourSums(numbers, index = 0)` returns the row of sums of neighbouring pairs, and `pyramidTop(numbers)` uses it to climb the pyramid. Use no loop.
- **Input:** `numbers`, an array of whole numbers; `index`, the position of the next pair (default 0).
- **Output:** for `neighbourSums`, an array one item shorter than the input (empty when the input has fewer than 2 items); for `pyramidTop`, the number at the top.
- **Constraints:** `1 <= numbers.length <= 30`, and every number is between 0 and 9.
- **Example:**

  ```text
  Input:  neighbourSums([1, 2, 3, 4])
  Output: [3, 5, 7]
  Input:  pyramidTop([1, 2, 3, 4])
  Output: 20
  ```

- **Explanation:** The pairs of `[1, 2, 3, 4]` sum to 3, 5 and 7. The same step on `[3, 5, 7]` gives `[8, 12]`, and on `[8, 12]` gives `[20]`. A row with one number is the top.
- **Hints:**
  - **Hint 1:** Write out the rows for `[1, 2, 3, 4]` by hand. Which job repeats, and when does the repetition stop?
  - **Hint 2:** In `neighbourSums`, the pair at `index` needs the item at `index + 1`; with no such item there are no pairs left. In `pyramidTop`, a one-number row is the answer; otherwise climb one row and ask again.
  - **Hint 3:** Pseudocode: `neighbourSums`: if `index + 1` is past the end, return `[]`; otherwise return the sum of the pair at `index`, followed by all of `neighbourSums(numbers, index + 1)`. `pyramidTop`: if the row has one item, return it; otherwise return `pyramidTop(neighbourSums(numbers))`.
- **Starter code:**

  ```js
  function neighbourSums(numbers, index = 0) {
    // TODO: return the sums of neighbouring pairs, starting at index
  }

  function pyramidTop(numbers) {
    // TODO: return the single number at the top of the pyramid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Quadrant Sum

- **Difficulty:** Medium
- **Concepts:** four recursive calls, index ranges on rows and columns, a wrapper
- **Problem description:** A grid is an array of rows, each an array of numbers. Add up every number in a **rectangle** of the grid by splitting it into four quadrants and summing them with four recursive calls. The rectangle is given by `top` and `bottom` (rows) and `left` and `right` (columns), all four **included**. Split the rows at `middleRow = Math.floor((top + bottom) / 2)` and the columns at `middleColumn = Math.floor((left + right) / 2)`. An empty rectangle (`top > bottom` or `left > right`) sums to 0, and a single cell is that cell. The wrapper `gridSum` is given. Complete `quadrantSum` with no loop.
- **Input:** `grid`, an array of equal-length rows; `top`, `bottom`, `left` and `right`, the ends of the rectangle.
- **Output:** the sum of the numbers inside the rectangle.
- **Constraints:** `0 <= grid.length <= 200`, and all rows have the same length, at most 200.
- **Example:**

  ```text
  Input:  gridSum([[1, 2], [3, 4]])
  Output: 10
  Input:  gridSum([[1, 2, 3], [4, 5, 6]])
  Output: 21
  ```

- **Explanation:** The first grid splits into four single cells, 1, 2, 3 and 4. The second has three columns, so the split at the middle column gives a left part with two columns and a right part with one.
- **Hints:**
  - **Hint 1:** Draw a 4 by 4 grid and cut it into four rectangles. What happens to a rectangle with only one row?
  - **Hint 2:** With one row, `middleRow` equals `top`, so the bottom quadrants start after `bottom`: they are empty and sum to 0 by the empty-rectangle base case. The same holds for one column.
  - **Hint 3:** Pseudocode: if the rectangle is empty, return 0; if it is a single cell, return that cell; otherwise compute `middleRow` and `middleColumn`, and return the sum of four calls: top left, top right, bottom left and bottom right.
- **Starter code:**

  ```js
  function gridSum(grid) {
    if (grid.length === 0 || grid[0].length === 0) {
      return 0;
    }
    return quadrantSum(grid, 0, grid.length - 1, 0, grid[0].length - 1);
  }

  function quadrantSum(grid, top, bottom, left, right) {
    // TODO: add the cells of the rectangle by splitting it into four quadrants
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Settle the Smallest First

- **Difficulty:** Medium
- **Concepts:** a recursion with a recursive helper, in-place swaps, index parameters
- **Problem description:** Sort an array **in place** by putting the smallest item in position 0, then the smallest of the rest in position 1, and so on. Write two recursive functions. `positionOfSmallest(items, index, bestIndex)` returns the position of the smallest item from `index` to the end, carrying down `bestIndex`, the position of the smallest seen so far (the first wins a tie). `settleSmallestFirst(items, start = 0)` finds the smallest position from `start`, swaps that item into `start`, and then settles the rest from `start + 1`. It returns the same array. Use no loop and no `sort`.
- **Input:** `items`, an array of numbers; `start`, the first position that is not settled yet.
- **Output:** the same array, now in increasing order.
- **Constraints:** `0 <= items.length <= 200`.
- **Example:**

  ```text
  Input:  items = [4, 1, 3, 2];  settleSmallestFirst(items)
  Output: [1, 2, 3, 4]   (and items itself is now [1, 2, 3, 4])
  Input:  settleSmallestFirst([])
  Output: []
  ```

- **Explanation:** In `[4, 1, 3, 2]` the smallest is 1 at position 1, which swaps with the 4: `[1, 4, 3, 2]`. In the rest the smallest is 2, which swaps with the 4: `[1, 2, 3, 4]`. A single unsettled item is already in place.
- **Hints:**
  - **Hint 1:** Do the example by hand. Which item goes to position 0? Which to position 1?
  - **Hint 2:** Each level does two jobs: find the position of the smallest item from `start` on (the helper), then swap it into `start`. Stop when `start` reaches the last position.
  - **Hint 3:** Pseudocode: `positionOfSmallest`: if `index` is past the end, return `bestIndex`; otherwise carry down whichever of `index` and `bestIndex` holds the smaller item. `settleSmallestFirst`: if `start` is at or past the last position, return `items`; otherwise find the smallest position from `start + 1` with `bestIndex = start`, swap it with `start`, and return `settleSmallestFirst(items, start + 1)`.
- **Starter code:**

  ```js
  function positionOfSmallest(items, index, bestIndex) {
    // TODO: return the position of the smallest item from index to the end
  }

  function settleSmallestFirst(items, start = 0) {
    // TODO: sort items in place by settling the smallest item first, and return items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Hofstadter Pair

- **Difficulty:** Medium
- **Concepts:** two functions defined in terms of each other, calls nested in arguments, base cases
- **Problem description:** Two sequences are defined in terms of each other: `F(0) = 1` and `M(0) = 0`, and for `n` above 0, `F(n) = n - M(F(n - 1))` and `M(n) = n - F(M(n - 1))`. Write `femaleNumber(n)` for `F(n)` and `maleNumber(n)` for `M(n)`, each calling the other, with the inner call inside the argument of the outer one. Use no loop and no stored table.
- **Input:** `n`, the index in the sequence.
- **Output:** the value of `F(n)` or `M(n)`.
- **Constraints:** `n` is a whole number, `0 <= n <= 30`.
- **Example:**

  ```text
  Input:  femaleNumber(5)
  Output: 3
  Input:  maleNumber(7)
  Output: 4
  ```

- **Explanation:** The female sequence begins 1, 1, 2, 2, 3, 3, 4, 5 and the male sequence begins 0, 0, 1, 2, 2, 3, 4, 4. For example `F(1) = 1 - M(F(0)) = 1 - M(1) = 1 - 0 = 1`.
- **Hints:**
  - **Hint 1:** Each function has one base case, at `n = 0`. Check that the argument of each inner call is smaller than `n`.
  - **Hint 2:** In `n - M(F(n - 1))`, the call `F(n - 1)` finishes first, and its answer is the argument of `M`.
  - **Hint 3:** Pseudocode: `femaleNumber(n)`: if `n` is 0, return 1; otherwise return `n - maleNumber(femaleNumber(n - 1))`. `maleNumber(n)`: if `n` is 0, return 0; otherwise return `n - femaleNumber(maleNumber(n - 1))`.
- **Starter code:**

  ```js
  function femaleNumber(n) {
    // TODO: F(0) = 1, and F(n) = n - M(F(n - 1))
  }

  function maleNumber(n) {
    // TODO: M(0) = 0, and M(n) = n - F(M(n - 1))
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Hanoi with an Explicit Stack

- **Difficulty:** Medium
- **Concepts:** replacing recursion with your own stack, work between two calls, tasks as objects
- **Problem description:** Write the Tower of Hanoi twice. `hanoiAppendMoves(disks, from, to, spare, moves)` is a recursion that **appends** each move (like `'A->C'`) to the shared array `moves`, in order (the rule of Problem 41). `hanoiWithStack(disks, from, to, spare)` uses **no recursion** and returns the array of moves: it keeps an array `pending` of tasks, each either `{ kind: 'solve', disks, from, to, spare }` (a call still to make) or `{ kind: 'move', from, to }` (a move still to record). The move happens **between** the two calls, so push the three tasks in the **reverse** of the order they must run.
- **Input:** `disks`, the number of disks; `from`, `to` and `spare`, the three peg names; `moves`, the array to append to.
- **Output:** `hanoiWithStack` returns the array of moves; `hanoiAppendMoves` returns nothing and fills `moves`.
- **Constraints:** `0 <= disks <= 12`.
- **Example:**

  ```text
  Input:  hanoiWithStack(2, 'A', 'C', 'B')
  Output: ['A->B', 'A->C', 'B->C']
  Input:  hanoiWithStack(0, 'A', 'C', 'B')
  Output: []
  ```

- **Explanation:** For 2 disks, the task `solve(2)` is replaced by `solve(1)` (small disk to `B`), `move A->C` and `solve(1)` (small disk to `C`). They run in that order because they are pushed in reverse. A `solve` task with 0 disks does nothing.
- **Hints:**
  - **Hint 1:** What happens between the two recursive calls? A plain list of calls cannot represent it, so it needs a task of its own.
  - **Hint 2:** The last task pushed is the first one popped. To run the first-half `solve`, then the `move`, then the second-half `solve`, push them as: second half, move, first half.
  - **Hint 3:** Pseudocode: `pending = [solve(disks, from, to, spare)]`; while `pending` is not empty, pop a task; if it is a `move`, append its text to `moves`; if it is a `solve` with more than 0 disks, push the second-half `solve`, then the `move`, then the first-half `solve`. Return `moves`.
- **Starter code:**

  ```js
  function hanoiAppendMoves(disks, from, to, spare, moves) {
    // TODO: the recursion: append each move to the shared array, in order
  }

  function hanoiWithStack(disks, from, to, spare) {
    // TODO: the same moves with an array of tasks and no recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can draw the call stack of a recursion at its deepest moment and say what each waiting call still has to do.
- [ ] I can draw the recursion tree of a two-call function and read off its calls and maximum depth.
- [ ] I can choose the base cases for a recursion that reaches back more than one step, and I test the empty input.
- [ ] I can use an index, two indexes or a `low` to `high` range instead of `slice`, behind a wrapper.
- [ ] I can write an accumulator recursion and the loop twin made from it by the recipe.
- [ ] I can replace a recursion with a loop and an array used as a stack.
- [ ] I can explain a stack overflow, catch it in a test, and fix it by halving the range or by a loop.
- [ ] I can count calls with a counter that I reset, and say when a repeated call doubles the work.

## Solutions and Explanations

### Solution 01: Stack at the Bottom

```js
const assert = require('node:assert/strict');

function stackAtBottom(n) {
  if (n === 0) {
    return 'show(0)';
  }
  return 'show(' + n + ') > ' + stackAtBottom(n - 1);
}

assert.equal(stackAtBottom(2), 'show(2) > show(1) > show(0)');
assert.equal(stackAtBottom(0), 'show(0)');
assert.equal(stackAtBottom(1), 'show(1) > show(0)');
assert.equal(stackAtBottom(5), 'show(5) > show(4) > show(3) > show(2) > show(1) > show(0)'); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** The recursion mirrors the stack it describes. The call for `n` is the bottom frame, so the answer starts with its label. Everything above it is the stack that the call for `n - 1` builds, so the rest of the answer is whatever `stackAtBottom(n - 1)` returns. The base case is a stack of one frame.

**Dry run (call `stackAtBottom(2)`):**

| Step | Call | Waiting for | Returns |
|---|---|---|---|
| 1 | `stackAtBottom(2)` | `stackAtBottom(1)` | `'show(2) > '` + the answer |
| 2 | `stackAtBottom(1)` | `stackAtBottom(0)` | `'show(1) > '` + the answer |
| 3 | `stackAtBottom(0)` | nothing (base case) | `'show(0)'` |
| 4 | back in the call for 1 | | `'show(1) > show(0)'` |
| 5 | back in the call for 2 | | `'show(2) > show(1) > show(0)'` |

**Time complexity:** O(n) calls, where `n` is the argument. Each `+` copies the text built so far, so counted in characters the work is O(n²).

**Space complexity:** O(n) auxiliary for the `n + 1` waiting frames, plus the O(n) result text.

**Edge cases:** `n = 0` returns the one-frame stack and makes no recursive call.

**Additional test:** `stackAtBottom(5)` returns six frames from `show(5)` down to `show(0)` (also asserted above).

### Solution 02: Pending Additions

```js
const assert = require('node:assert/strict');

function pendingAdditions(n) {
  if (n === 0) {
    return [];
  }
  return [n + ' + ?', ...pendingAdditions(n - 1)];
}

assert.deepEqual(pendingAdditions(3), ['3 + ?', '2 + ?', '1 + ?']);
assert.deepEqual(pendingAdditions(0), []);
assert.deepEqual(pendingAdditions(1), ['1 + ?']);
assert.equal(pendingAdditions(6).length, 6); // additional test: one waiting call per level
assert.equal(pendingAdditions(6)[5], '1 + ?');
console.log('Solution 02: all tests passed');
```

**Approach:** The call for `n` is the bottom frame, so its unfinished addition comes first. The calls above it are the waiting calls of the smaller problem, so the rest of the list is `pendingAdditions(n - 1)`. The base case lists nothing, because at `n = 0` no call waits below the base. `[first, ...rest]` builds a new array from one item and the items of another.

**Dry run (call `pendingAdditions(2)`):**

| Step | Call | Returns |
|---|---|---|
| 1 | `pendingAdditions(2)` | waits for `pendingAdditions(1)` |
| 2 | `pendingAdditions(1)` | waits for `pendingAdditions(0)` |
| 3 | `pendingAdditions(0)` | `[]` (base case) |
| 4 | back in the call for 1 | `['1 + ?']` |
| 5 | back in the call for 2 | `['2 + ?', '1 + ?']` |

**Time complexity:** O(n) calls, where `n` is the argument. Each spread copies the smaller list, so the items copied in total are about `n * n / 2`: O(n²).

**Space complexity:** O(n) auxiliary for the waiting frames, plus the O(n) result list.

**Edge cases:** `0` gives an empty array. The text `n + ' + ?'` works because adding text to a number joins them.

**Additional test:** `pendingAdditions(6)` has six items and ends with `'1 + ?'` (also asserted above).

### Solution 03: Fibonacci by Two Calls

```js
const assert = require('node:assert/strict');

function fibByCalls(n) {
  if (n < 2) {
    return n; // fib(0) is 0 and fib(1) is 1
  }
  return fibByCalls(n - 1) + fibByCalls(n - 2);
}

assert.equal(fibByCalls(7), 13);
assert.equal(fibByCalls(0), 0);
assert.equal(fibByCalls(1), 1);
assert.equal(fibByCalls(2), 1);
assert.equal(fibByCalls(20), 6765); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** The two smaller answers are `fib(n - 1)` and `fib(n - 2)`, so the function calls itself twice and adds the results. The call for 2 asks for 1 and 0, so both are base cases. Writing `n < 2` covers both at once, because returning `n` is correct for 0 and for 1.

**Dry run (call `fibByCalls(3)`):** five calls are made, in this order.

| Step | Call | Base case? | Returns |
|---|---|---|---|
| 1 | `fibByCalls(3)` | no | waits for `(2)` and `(1)` |
| 2 | `fibByCalls(2)` | no | waits for `(1)` and `(0)` |
| 3 | `fibByCalls(1)` | yes | 1 |
| 4 | `fibByCalls(0)` | yes | 0 |
| 5 | back in `(2)` | | `1 + 0 = 1` |
| 6 | `fibByCalls(1)` | yes | 1 |
| 7 | back in `(3)` | | `1 + 1 = 2` |

**Time complexity:** The number of calls is `2 * fib(n + 1) - 1`, which grows by about 1.6 times for each step of `n`: exponential in `n`, the argument.

**Space complexity:** O(n) auxiliary: the maximum depth is `n` frames, even though there are exponentially many calls.

**Edge cases:** 0 and 1 are answered at once. A negative `n` would fall through every base case and overflow, so the constraint rules it out.

**Additional test:** `fibByCalls(20)` returns `6765` (also asserted above).

### Solution 04: Calls Made by fib

```js
const assert = require('node:assert/strict');

function countFibCalls(n) {
  if (n < 2) {
    return 1; // a base-case call is one box with no children
  }
  return 1 + countFibCalls(n - 1) + countFibCalls(n - 2);
}

assert.equal(countFibCalls(4), 9);
assert.equal(countFibCalls(1), 1);
assert.equal(countFibCalls(0), 1);
assert.equal(countFibCalls(2), 3);
assert.equal(countFibCalls(10), 177); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** Count the boxes of the tree by the same recursion that builds it. A box with no children counts 1. Any other box counts itself (the leading `1`) plus the boxes of its two children. The function never computes a Fibonacci number: the shape of the tree is all it needs.

**Dry run (call `countFibCalls(3)`):**

| Step | Call | Result |
|---|---|---|
| 1 | `countFibCalls(3)` | `1 + (2) + (1)`, waits |
| 2 | `countFibCalls(2)` | `1 + (1) + (0)`, waits |
| 3 | `countFibCalls(1)` | 1 |
| 4 | `countFibCalls(0)` | 1 |
| 5 | back in `(2)` | `1 + 1 + 1 = 3` |
| 6 | `countFibCalls(1)` | 1 |
| 7 | back in `(3)` | `1 + 3 + 1 = 5` |

**Time complexity:** The function itself makes as many calls as it reports, so it is exponential in `n`, the argument.

**Space complexity:** O(n) auxiliary: the maximum depth is `n` frames.

**Edge cases:** For 0 and 1 the answer is 1, because the first call is already a base case.

**Additional test:** `countFibCalls(10)` returns `177` (also asserted above). Compare `countFibCalls(n)` with `2 * fib(n + 1) - 1`: for 10 that is `2 * 89 - 1 = 177`.

### Solution 05: Deepest Stack of fib

```js
const assert = require('node:assert/strict');

function fibStackDepth(n) {
  if (n < 2) {
    return 1; // a base-case call is one frame
  }
  return 1 + Math.max(fibStackDepth(n - 1), fibStackDepth(n - 2));
}

assert.equal(fibStackDepth(4), 4);
assert.equal(fibStackDepth(1), 1);
assert.equal(fibStackDepth(0), 1);
assert.equal(fibStackDepth(2), 2);
assert.equal(fibStackDepth(25), 25); // additional test: depth grows by one per step of n
console.log('Solution 05: all tests passed');
```

**Approach:** The stack at any moment is one path from the top box down. The tallest stack is therefore the longest path. A box with no children is a path of 1 frame. Any other box adds its own frame to the longer of its two children's paths. Only the longer path matters, because the two children never run at the same time: the left one finishes before the right one starts.

**Dry run (call `fibStackDepth(4)`):** the values come back from the bottom up.

| Call | Children's depths | Returns |
|---|---|---|
| `fibStackDepth(1)` and `fibStackDepth(0)` | base cases | 1 each |
| `fibStackDepth(2)` | 1 and 1 | `1 + max(1, 1) = 2` |
| `fibStackDepth(3)` | 2 and 1 | `1 + max(2, 1) = 3` |
| `fibStackDepth(4)` | 3 and 2 | `1 + max(3, 2) = 4` |

**Time complexity:** Exponential in `n`, the argument: it visits the same tree as `fib`.

**Space complexity:** O(n) auxiliary: this function's own stack is as deep as the path it measures.

**Edge cases:** 0 and 1 give depth 1. The longest path always goes through `n - 1`, so the answer equals `n` once `n` is at least 1.

**Additional test:** `fibStackDepth(25)` returns `25` (also asserted above).

### Solution 06: Sum from an Index

```js
const assert = require('node:assert/strict');

function sumFromIndex(numbers, index) {
  if (index === numbers.length) {
    return 0; // past the last item: nothing left to add
  }
  return numbers[index] + sumFromIndex(numbers, index + 1);
}

const scores = [4, 8, 15];
assert.equal(sumFromIndex(scores, 1), 23);
assert.equal(sumFromIndex(scores, 3), 0);
assert.equal(sumFromIndex([], 0), 0);
assert.equal(sumFromIndex(scores, 0), 27); // additional test: the whole list
assert.deepEqual(scores, [4, 8, 15]); // the array was not changed
console.log('Solution 06: all tests passed');
```

**Approach:** The list never changes. Only `index` moves, so no data is copied. The smaller problem is "the same list from `index + 1`". The base case is `index === numbers.length`, which also covers the empty list at index 0. The combine step adds the current item to the answer for the rest.

**Dry run (call `sumFromIndex([4, 8, 15], 1)`):**

| Step | Call | `numbers[index]` | Returns |
|---|---|---|---|
| 1 | `sumFromIndex(scores, 1)` | 8 | `8 + (answer for index 2)` |
| 2 | `sumFromIndex(scores, 2)` | 15 | `15 + (answer for index 3)` |
| 3 | `sumFromIndex(scores, 3)` | (none) | 0, the base case |
| 4 | back in index 2 | 15 | `15 + 0 = 15` |
| 5 | back in index 1 | 8 | `8 + 15 = 23` |

**Time complexity:** O(n) calls, where `n` is the number of items from `index` to the end. Each call does constant work and copies nothing.

**Space complexity:** O(n) auxiliary for the waiting frames.

**Edge cases:** An empty list or `index === length` returns 0 at once.

**Additional test:** `sumFromIndex([4, 8, 15], 0)` returns `27` (also asserted above).

### Solution 07: Largest by Halves

```js
const assert = require('node:assert/strict');

function largestByHalves(numbers, low, high) {
  if (low === high) {
    return numbers[low]; // one item is its own largest
  }
  const middle = Math.floor((low + high) / 2);
  const leftLargest = largestByHalves(numbers, low, middle);
  const rightLargest = largestByHalves(numbers, middle + 1, high);
  return Math.max(leftLargest, rightLargest);
}

assert.equal(largestByHalves([3, 9, 2, 7], 0, 3), 9);
assert.equal(largestByHalves([5], 0, 0), 5);
assert.equal(largestByHalves([3, 9, 2, 7], 2, 3), 7);
assert.equal(largestByHalves([-8, -3, -5], 0, 2), -3); // additional test: negative numbers
const big = [];
for (let i = 0; i < 100000; i++) {
  big.push(i % 977); // largest value is 976
}
assert.equal(largestByHalves(big, 0, big.length - 1), 976); // about 18 frames deep, so no overflow
console.log('Solution 07: all tests passed');
```

**Approach:** A stretch of one item is its own largest. Otherwise split at `middle`: the left half is `low` to `middle` and the right half is `middle + 1` to `high`, so every position is in exactly one half. Two calls find each half's largest, and `Math.max` keeps the bigger. Each call halves the stretch, so the stack stays shallow even for 100,000 items.

**Dry run (call `largestByHalves([3, 9, 2, 7], 0, 3)`):**

| Step | Call (`low`, `high`) | `middle` | Returns |
|---|---|---|---|
| 1 | (0, 3) | 1 | waits for (0, 1) and (2, 3) |
| 2 | (0, 1) | 0 | waits for (0, 0) and (1, 1) |
| 3 | (0, 0) and (1, 1) | | 3 and 9 |
| 4 | back in (0, 1) | | `Math.max(3, 9) = 9` |
| 5 | (2, 3), then (2, 2) and (3, 3) | 2 | 2 and 7, so 7 |
| 6 | back in (0, 3) | | `Math.max(9, 7) = 9` |

**Time complexity:** O(n) calls, where `n = high - low + 1` is the number of items in the stretch: `2n - 1` calls in total.

**Space complexity:** O(log n) auxiliary: the maximum depth is about `log2(n) + 1` frames.

**Edge cases:** A one-item stretch returns at once. A two-item stretch splits into two one-item stretches.

**Additional test:** The 100,000-item list returns 976 without a stack overflow (asserted above). A one-call-per-item version would need 100,000 frames.

### Solution 08: Does It Overflow?

```js
const assert = require('node:assert/strict');

function dive(levels) {
  if (levels === 0) {
    return 0;
  }
  return 1 + dive(levels - 1);
}

function survivesDepth(levels) {
  try {
    dive(levels);
    return true;
  } catch (error) {
    return false; // the only error dive can throw is the stack overflow
  }
}

assert.equal(survivesDepth(100), true);
assert.equal(survivesDepth(0), true);
assert.equal(survivesDepth(5000000), false);
assert.equal(survivesDepth(1000), true); // additional test: still far below the limit
assert.equal(survivesDepth(100), true); // the program works normally after an overflow
console.log('Solution 08: all tests passed');
```

**Approach:** The engine throws a `RangeError` when the stack is full. Code that may throw goes inside `try`. If `dive` returns normally, execution continues to `return true`. If it throws, the rest of the `try` block is skipped and the `catch` block returns `false`. The throw also unwinds every frame, so the stack is empty again and the next call works normally.

**Dry run (call `survivesDepth(5000000)`):**

| Step | What happens |
|---|---|
| 1 | `try` starts and `dive(5000000)` is called. |
| 2 | Each call waits for the next, so frames pile up. |
| 3 | After roughly ten thousand frames the stack is full and the engine throws `RangeError`. |
| 4 | The throw unwinds all the waiting frames. `return true` is never reached. |
| 5 | `catch` runs and returns `false`. |

For `survivesDepth(100)` the 101 frames fit, `dive` returns, and `return true` runs.

**Time complexity:** O(min(levels, limit)), where `limit` is the engine's frame limit: the dive stops at the overflow.

**Space complexity:** O(min(levels, limit)) frames at the deepest moment.

**Edge cases:** `0` levels returns at once with `true`. The exact limit is not tested, because it differs between engines and versions.

**Additional test:** `survivesDepth(1000)` returns `true` (also asserted above).

### Solution 09: Product with an Accumulator

```js
const assert = require('node:assert/strict');

function productCarry(numbers, index = 0, product = 1) {
  if (index === numbers.length) {
    return product; // the answer was built on the way down
  }
  return productCarry(numbers, index + 1, product * numbers[index]);
}

assert.equal(productCarry([2, 3, 4]), 24);
assert.equal(productCarry([]), 1);
assert.equal(productCarry([3, 0, 5]), 0);
assert.equal(productCarry([7]), 7); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** `product` is the product of the items visited so far, and it starts at `1` because multiplying by 1 changes nothing. Each call multiplies the current item into it and passes the new value down with the next index. When `index` reaches the end, every item has been included, so the base case returns the accumulator itself. A base case that returned `1` would throw the answer away (Mistake 4 in the lesson).

**Dry run (call `productCarry([2, 3, 4])`):**

| Step | `index` | `product` | Past the end? | Next call |
|---|---|---|---|---|
| 1 | 0 | 1 | no | `(1, 1 * 2 = 2)` |
| 2 | 1 | 2 | no | `(2, 2 * 3 = 6)` |
| 3 | 2 | 6 | no | `(3, 6 * 4 = 24)` |
| 4 | 3 | 24 | yes | returns 24 |

The three calls above step 4 each return 24 unchanged.

**Time complexity:** O(n) calls, where `n` is the number of items.

**Space complexity:** O(n) auxiliary. The accumulator does not remove the waiting frames: Node does not turn the last call into a loop.

**Edge cases:** An empty list returns the starting value `1`. A single 0 makes the whole product 0.

**Additional test:** `productCarry([7])` returns `7` (also asserted above).

### Solution 10: Reverse with an Accumulator

```js
const assert = require('node:assert/strict');

function reverseCarry(text, index = 0, reversed = '') {
  if (index === text.length) {
    return reversed;
  }
  return reverseCarry(text, index + 1, text[index] + reversed);
}

assert.equal(reverseCarry('stack'), 'kcats');
assert.equal(reverseCarry(''), '');
assert.equal(reverseCarry('a'), 'a');
assert.equal(reverseCarry('ab'), 'ba');
assert.equal(reverseCarry('level'), 'level'); // additional test: a palindrome reads the same
console.log('Solution 10: all tests passed');
```

**Approach:** The accumulator `reversed` holds the letters handled so far, already in reverse order. A newer letter must come **before** the older ones, so the new accumulator is `text[index] + reversed`. Joining at the back instead would rebuild the original text. When `index` reaches the end of the text, every letter has moved, and the base case returns the accumulator.

**Dry run (call `reverseCarry('abc')`):**

| Step | `index` | `text[index]` | `reversed` (before) | Next call |
|---|---|---|---|---|
| 1 | 0 | `'a'` | `''` | `(1, 'a')` |
| 2 | 1 | `'b'` | `'a'` | `(2, 'ba')` |
| 3 | 2 | `'c'` | `'ba'` | `(3, 'cba')` |
| 4 | 3 | (past the end) | `'cba'` | returns `'cba'` |

**Time complexity:** O(n) calls, where `n` is the length of the text. Each join copies the accumulator, so counted in characters the work is O(n²).

**Space complexity:** O(n) auxiliary for the waiting frames, plus the O(n) result text.

**Edge cases:** `''` returns `''` at once. A one-letter text returns itself.

**Additional test:** `reverseCarry('level')` returns `'level'` (also asserted above).

### Solution 11: Fix the Single Base Case

```js
const assert = require('node:assert/strict');

function lucasNumber(n) {
  if (n === 0) {
    return 2;
  }
  if (n === 1) {
    return 1;
  }
  return lucasNumber(n - 1) + lucasNumber(n - 2);
}

// The starter's version, kept only to show the bug.
function lucasOneBase(n) {
  if (n === 0) {
    return 2;
  }
  return lucasOneBase(n - 1) + lucasOneBase(n - 2);
}

assert.equal(lucasNumber(0), 2);
assert.equal(lucasNumber(5), 11);
assert.equal(lucasNumber(1), 1);
assert.equal(lucasNumber(7), 29);
assert.throws(() => lucasOneBase(1), RangeError); // additional test: the original bug
console.log('Solution 11: all tests passed');
```

**Approach:** The call for `n` asks for `n - 1` and `n - 2`, so it reaches back two steps and needs two base cases: one for index 0 (the value 2) and one for index 1 (the value 1). With only the first, `lucasOneBase(1)` calls `lucasOneBase(0)` (fine) and `lucasOneBase(-1)`, whose argument jumps over the only base case and keeps falling: `-2`, `-3`, ... until the stack overflows. The values of the two base cases come from the definition. They cannot both be `n`, as they could for Fibonacci.

**Dry run (call `lucasNumber(3)`):**

| Step | Call | Base case? | Returns |
|---|---|---|---|
| 1 | `lucasNumber(3)` | no | waits for `(2)` and `(1)` |
| 2 | `lucasNumber(2)` | no | waits for `(1)` and `(0)` |
| 3 | `lucasNumber(1)` | yes | 1 |
| 4 | `lucasNumber(0)` | yes | 2 |
| 5 | back in `(2)` | | `1 + 2 = 3` |
| 6 | `lucasNumber(1)` | yes | 1 |
| 7 | back in `(3)` | | `3 + 1 = 4` |

**Time complexity:** Exponential in `n`, the index: two calls per run make a tree whose size grows by about 1.6 times per step.

**Space complexity:** O(n) auxiliary: the maximum depth is about `n` frames.

**Edge cases:** Indexes 0 and 1 are answered at once. A negative `n` is outside the constraints and would overflow.

**Additional test:** `lucasOneBase(1)` throws a `RangeError` (asserted above).

### Solution 12: Calls of a Halving Split

```js
const assert = require('node:assert/strict');

function halvingSplitCalls(count) {
  if (count === 1) {
    return 1; // one item: a call that makes no further calls
  }
  const leftCalls = halvingSplitCalls(Math.ceil(count / 2));
  const rightCalls = halvingSplitCalls(Math.floor(count / 2));
  return 1 + leftCalls + rightCalls;
}

assert.equal(halvingSplitCalls(4), 7);
assert.equal(halvingSplitCalls(1), 1);
assert.equal(halvingSplitCalls(5), 9);
assert.equal(halvingSplitCalls(1000), 1999); // additional test: the pattern is 2 * count - 1
assert.equal(halvingSplitCalls(100000), 199999);
console.log('Solution 12: all tests passed');
```

**Approach:** The tree has one box for this call plus the boxes of the left stretch and the right stretch. For an odd `count` the two stretches differ by one item, so they are two different calls (a stored single call would be wrong). Only the base case, one item, has no children. The totals follow a pattern: `2 * count - 1`, so doubling the items about doubles the calls, unlike `fib`, where each step multiplies them by 1.6.

**Dry run (call `halvingSplitCalls(5)`):**

| Step | Call | Returns |
|---|---|---|
| 1 | `halvingSplitCalls(5)` | `1 + (3) + (2)`, waits |
| 2 | `halvingSplitCalls(3)` | `1 + (2) + (1)`, waits |
| 3 | `halvingSplitCalls(2)` | `1 + (1) + (1) = 3` |
| 4 | `halvingSplitCalls(1)` | 1 |
| 5 | back in `(3)` | `1 + 3 + 1 = 5` |
| 6 | `halvingSplitCalls(2)` | 3 |
| 7 | back in `(5)` | `1 + 5 + 3 = 9` |

**Time complexity:** O(n) calls, where `n` is `count`: exactly `2n - 1` calls.

**Space complexity:** O(log n) auxiliary: the maximum depth is about `log2(n) + 1` frames (18 for 100,000).

**Edge cases:** `count = 1` returns 1. A `count` of 0 would never reach the base case, which is why the constraint starts at 1.

**Additional test:** `halvingSplitCalls(1000)` returns `1999` (also asserted above).

### Solution 13: Last Position of a Value

```js
const assert = require('node:assert/strict');

function lastPositionOf(items, target) {
  return lastPositionFrom(items, target, items.length - 1);
}

function lastPositionFrom(items, target, index) {
  if (index < 0) {
    return -1; // ran off the left end: no match
  }
  if (items[index] === target) {
    return index; // the first match from the right is the last position
  }
  return lastPositionFrom(items, target, index - 1);
}

assert.equal(lastPositionOf([4, 7, 4, 9], 4), 2);
assert.equal(lastPositionOf([4, 7, 4, 9], 7), 1);
assert.equal(lastPositionOf([4, 7], 5), -1);
assert.equal(lastPositionOf([], 3), -1);
assert.equal(lastPositionOf([4, 7, 4, 9], 9), 3); // additional test: a match at the very end
console.log('Solution 13: all tests passed');
```

**Approach:** Start at the right end and move left, so the first match found is the last position. The base case `index < 0` means every position was checked without a match. The wrapper hides the starting index, so callers write `lastPositionOf(items, target)`. The recursion stops at the first match instead of visiting the rest.

**Dry run (call `lastPositionOf([4, 7, 4, 9], 4)`):**

| Step | `index` | `items[index]` | `index < 0`? | Matches? | Result |
|---|---|---|---|---|---|
| 1 | 3 | 9 | no | no | call with `index = 2` |
| 2 | 2 | 4 | no | yes | returns 2 |

The call for index 3 returns the same 2. The two earlier positions were never visited.

**Time complexity:** O(n) calls in the worst case, where `n` is the number of items: no match, so every position is checked. The best case is 1 call.

**Space complexity:** O(n) auxiliary in the worst case, for the waiting frames.

**Edge cases:** An empty list starts at `index = -1` and returns `-1` at once. A match at position 0 is found last.

**Additional test:** `lastPositionOf([4, 7, 4, 9], 9)` returns `3` (also asserted above).

### Solution 14: Palindrome with Two Indexes

```js
const assert = require('node:assert/strict');

function isMirrored(text, left, right) {
  if (left >= right) {
    return true; // zero or one letter left: nothing can differ
  }
  if (text[left] !== text[right]) {
    return false;
  }
  return isMirrored(text, left + 1, right - 1);
}

assert.equal(isMirrored('racecar', 0, 6), true);
assert.equal(isMirrored('abca', 0, 3), false);
assert.equal(isMirrored('abba', 1, 2), true);
assert.equal(isMirrored('', 0, -1), true);
assert.equal(isMirrored('ab', 0, 1), false); // additional test: two different letters
console.log('Solution 14: all tests passed');
```

**Approach:** A palindrome is a text whose end letters match and whose middle part is also a palindrome. The two indexes are the ends of the part still to check, and they move inwards one step each. When `left >= right`, zero or one letter remains and nothing can differ, so the answer is `true`. One mismatch ends the check with `false` at once. No new text is made, unlike a `slice(1, -1)` version.

**Dry run (call `isMirrored('racecar', 0, 6)`):**

| Step | `left` | `right` | Letters | Result |
|---|---|---|---|---|
| 1 | 0 | 6 | r and r | equal, call `(1, 5)` |
| 2 | 1 | 5 | a and a | equal, call `(2, 4)` |
| 3 | 2 | 4 | c and c | equal, call `(3, 3)` |
| 4 | 3 | 3 | (same letter) | `left >= right`, returns `true` |

**Time complexity:** O(n) calls in the worst case, where `n` is the length of the checked part: about `n / 2` calls.

**Space complexity:** O(n) auxiliary for the waiting frames (about `n / 2`), and no copying.

**Edge cases:** An empty part (`left > right`) and a one-letter part both return `true`.

**Additional test:** `isMirrored('ab', 0, 1)` returns `false` (also asserted above).

### Solution 15: Reverse in Place by Indexes

```js
const assert = require('node:assert/strict');

function reverseStretch(items, left, right) {
  if (left >= right) {
    return; // zero or one item: already reversed
  }
  const spare = items[left];
  items[left] = items[right];
  items[right] = spare;
  reverseStretch(items, left + 1, right - 1);
}

const letters = ['a', 'b', 'c', 'd'];
assert.equal(reverseStretch(letters, 0, 3), undefined);
assert.deepEqual(letters, ['d', 'c', 'b', 'a']);
const numbers = [1, 2, 3, 4, 5];
reverseStretch(numbers, 1, 3);
assert.deepEqual(numbers, [1, 4, 3, 2, 5]);
const empty = [];
reverseStretch(empty, 0, -1);
assert.deepEqual(empty, []);
const odd = [1, 2, 3];
reverseStretch(odd, 0, 2); // additional test: the middle item stays
assert.deepEqual(odd, [3, 2, 1]);
console.log('Solution 15: all tests passed');
```

**Approach:** The outermost pair swaps first, using `spare` to hold one item while the other moves. The same job then remains for the stretch between them, `left + 1` to `right - 1`, so the function calls itself with the indexes moved inwards. When the stretch has zero or one item, there is nothing to swap and the function stops. The function is called for its effect on the array, so it returns nothing, and every call works on the same array.

**Dry run (call `reverseStretch([1, 2, 3, 4, 5], 1, 3)`):**

| Step | `left` | `right` | What happens | Array after |
|---|---|---|---|---|
| 1 | 1 | 3 | `left < right`: swap positions 1 and 3 | `[1, 4, 3, 2, 5]` |
| 2 | 2 | 2 | `left >= right`: stop | `[1, 4, 3, 2, 5]` |

**Time complexity:** O(n) calls, where `n` is the length of the stretch: about `n / 2` calls, each swapping once.

**Space complexity:** O(n) auxiliary for the waiting frames (about `n / 2`). No new array is made.

**Edge cases:** An empty array (`right = -1`) and a one-item stretch change nothing. In an odd-length stretch the middle item stays.

**Additional test:** `reverseStretch([1, 2, 3], 0, 2)` leaves `[3, 2, 1]` (also asserted above).

### Solution 16: Fix the Counter That Never Resets

```js
const assert = require('node:assert/strict');

let halvingCalls = 0;

function halveUntilOne(n) {
  halvingCalls = halvingCalls + 1;
  if (n <= 1) {
    return 0;
  }
  return 1 + halveUntilOne(Math.floor(n / 2));
}

function countHalvingCalls(n) {
  halvingCalls = 0; // a clean start for this measurement
  halveUntilOne(n);
  return halvingCalls;
}

assert.equal(countHalvingCalls(8), 4);
assert.equal(countHalvingCalls(8), 4); // a second run gives the same answer
assert.equal(countHalvingCalls(1), 1);
assert.equal(countHalvingCalls(1000), 10); // additional test: 1000, 500, 250, 125, 62, 31, 15, 7, 3, 1
assert.equal(halveUntilOne(8), 3);
console.log('Solution 16: all tests passed');
```

**Approach:** `halvingCalls` lives outside the function, so it keeps its value after a run ends. The first run starts from the initial 0 and is right by luck. The second run starts from whatever the first one left. The fix is one line: set the counter to 0 immediately before the run being measured. Then each measurement counts only its own calls.

**Dry run (two calls of `countHalvingCalls(8)`):**

| Step | What happens | `halvingCalls` |
|---|---|---|
| start | the program begins | 0 |
| 1 | first measurement: reset to 0, then four calls (for 8, 4, 2, 1) | 4 |
| 2 | returns 4 | 4 |
| 3 | second measurement: reset to 0, then four calls | 4 |
| 4 | returns 4 (without the reset it would be 8) | 4 |

**Time complexity:** O(log n) calls, where `n` is the argument: the value is halved each call.

**Space complexity:** O(log n) auxiliary for the waiting frames, plus one shared counter.

**Edge cases:** `n = 1` is the base case on the first call, so the count is 1.

**Additional test:** `countHalvingCalls(1000)` returns `10` (also asserted above).

### Solution 17: Validate Once, Recurse Inside

```js
const assert = require('node:assert/strict');

function fibInside(n) {
  if (n < 2) {
    return n;
  }
  return fibInside(n - 1) + fibInside(n - 2);
}

function safeFib(n) {
  if (!Number.isInteger(n)) {
    throw new TypeError('n must be a whole number');
  }
  if (n < 0 || n > 30) {
    throw new RangeError('n must be between 0 and 30');
  }
  return fibInside(n);
}

assert.equal(safeFib(10), 55);
assert.equal(safeFib(0), 0);
assert.equal(safeFib(30), 832040);
assert.throws(() => safeFib(31), { name: 'RangeError', message: 'n must be between 0 and 30' });
assert.throws(() => safeFib(-1), RangeError);
assert.throws(() => safeFib(2.5), { name: 'TypeError', message: 'n must be a whole number' });
assert.throws(() => safeFib('5'), TypeError); // additional test: text is not a whole number
console.log('Solution 17: all tests passed');
```

**Approach:** The wrapper runs once per use, and the helper runs once per call of the tree. Putting the checks in the wrapper makes them cost one check instead of millions. The type check comes first: `Number.isInteger` is `false` for fractions, text and `NaN`, and comparing a text with numbers would give misleading answers. The range check refuses inputs that are too large (the call count grows exponentially, so 31 is already too slow to be sensible) and negative inputs, which would never reach a base case.

**Dry run (three calls):**

| Call | `Number.isInteger`? | In range 0 to 30? | Result |
|---|---|---|---|
| `safeFib(10)` | yes | yes | `fibInside(10)` returns 55 |
| `safeFib(31)` | yes | no | throws `RangeError` before any recursion |
| `safeFib(2.5)` | no | (not checked) | throws `TypeError` |

**Time complexity:** The checks are O(1). The helper then makes exponentially many calls in `n`: for 30 about 2.7 million.

**Space complexity:** O(n) auxiliary for the helper's waiting frames, where `n` is the argument (at most 30).

**Edge cases:** 0 and 30 are the allowed edges. `'5'`, `NaN` and `2.5` all fail the whole-number test.

**Additional test:** `safeFib('5')` throws a `TypeError` (also asserted above).

### Solution 18: Frame Return Values

```js
const assert = require('node:assert/strict');

function returnedValues(n) {
  if (n === 0) {
    return [1]; // the deepest call finishes first and returns 1
  }
  const earlier = returnedValues(n - 1);
  const lastValue = earlier[earlier.length - 1];
  return [...earlier, n * lastValue];
}

assert.deepEqual(returnedValues(3), [1, 1, 2, 6]);
assert.deepEqual(returnedValues(0), [1]);
assert.deepEqual(returnedValues(5), [1, 1, 2, 6, 24, 120]);
assert.equal(returnedValues(10).length, 11); // additional test: one value per call
assert.equal(returnedValues(10)[10], 3628800);
console.log('Solution 18: all tests passed');
```

**Approach:** The calls finish deepest first, so the values returned by all the smaller calls come before the value of the call for `n`. That is exactly the answer for `n - 1`, followed by one more value. The new value is `n` times the value the call for `n - 1` returned, which is the last item of `earlier`. The recursion therefore describes the unwinding of the stack: each level adds the value its frame returns after the frames above it are gone.

**Dry run (call `returnedValues(3)`):**

| Step | Call | `earlier` | `lastValue` | Returns |
|---|---|---|---|---|
| 1 | `returnedValues(3)` | waits | | |
| 2 | `returnedValues(2)` | waits | | |
| 3 | `returnedValues(1)` | waits | | |
| 4 | `returnedValues(0)` | | | `[1]` (base case) |
| 5 | back in the call for 1 | `[1]` | 1 | `[1, 1 * 1]` = `[1, 1]` |
| 6 | back in the call for 2 | `[1, 1]` | 1 | `[1, 1, 2]` |
| 7 | back in the call for 3 | `[1, 1, 2]` | 2 | `[1, 1, 2, 6]` |

**Time complexity:** O(n) calls, where `n` is the argument. Each spread copies the earlier array, so the items copied in total are O(n²).

**Space complexity:** O(n) auxiliary for the waiting frames, plus the O(n) result.

**Edge cases:** `n = 0` returns `[1]`: even the base call returns a value.

**Additional test:** `returnedValues(10)` has eleven values and ends with `3628800` (also asserted above).

### Solution 19: Recursion Depth Limit

```js
const assert = require('node:assert/strict');

function sumToLimited(n, maxDepth, depth = 1) {
  if (depth > maxDepth) {
    throw new RangeError('too deep');
  }
  if (n === 0) {
    return 0;
  }
  return n + sumToLimited(n - 1, maxDepth, depth + 1);
}

assert.equal(sumToLimited(3, 4), 6);
assert.throws(() => sumToLimited(3, 3), { name: 'RangeError', message: 'too deep' });
assert.equal(sumToLimited(0, 1), 0);
assert.throws(() => sumToLimited(0, 0), RangeError); // even the first call needs one frame
assert.equal(sumToLimited(100, 101), 5050); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** Each call carries its own depth: 1 for the first call, and one more for every call it makes. The guard comes first in the function, so a call that is too deep throws before it does anything else. The error then travels up the stack and ends every waiting call. A guard of our own lets us choose the limit and the message, instead of waiting for the engine to run out of room.

**Dry run (call `sumToLimited(2, 2)`):**

| Step | `n` | `depth` | `depth > maxDepth`? | What happens |
|---|---|---|---|---|
| 1 | 2 | 1 | no | calls with `n = 1`, `depth = 2` |
| 2 | 1 | 2 | no | calls with `n = 0`, `depth = 3` |
| 3 | 0 | 3 | yes | throws `RangeError('too deep')` |

The error ends the calls for 1 and 2 as well, so the caller receives it. With `maxDepth = 3` step 3 would pass and return 0.

**Time complexity:** O(n) calls, where `n` is the argument, or fewer when the limit stops the recursion.

**Space complexity:** O(min(n, maxDepth)) auxiliary: the limit caps the stack.

**Edge cases:** `maxDepth = 0` fails on the very first call. `n = 0` with `maxDepth = 1` needs exactly one frame.

**Additional test:** `sumToLimited(100, 101)` returns `5050`, because 101 frames are allowed and needed (asserted above).

### Solution 20: Index of the Largest

```js
const assert = require('node:assert/strict');

function indexOfLargest(numbers, index = 0, bestIndex = 0) {
  if (index === numbers.length) {
    return bestIndex;
  }
  const chosen = numbers[index] > numbers[bestIndex] ? index : bestIndex;
  return indexOfLargest(numbers, index + 1, chosen);
}

assert.equal(indexOfLargest([3, 9, 2, 9]), 1);
assert.equal(indexOfLargest([5]), 0);
assert.equal(indexOfLargest([1, 2, 3]), 2);
assert.equal(indexOfLargest([-4, -9, -1]), 2);
assert.equal(indexOfLargest([7, 7, 7]), 0); // additional test: ties keep the first position
console.log('Solution 20: all tests passed');
```

**Approach:** The accumulator is a position, not a value. `bestIndex` starts at 0, the first item. Each call compares the current item with the best one seen so far and carries the winner's position down. The test uses `>` and not `>=`, so an equal later item never replaces an earlier one, which keeps the first position. When `index` passes the end, the best position is final, and the base case returns it.

**Dry run (call `indexOfLargest([3, 9, 2, 9])`):**

| Step | `index` | `bestIndex` | `numbers[index] > numbers[bestIndex]`? | Next call |
|---|---|---|---|---|
| 1 | 0 | 0 | 3 > 3, no | `(1, 0)` |
| 2 | 1 | 0 | 9 > 3, yes | `(2, 1)` |
| 3 | 2 | 1 | 2 > 9, no | `(3, 1)` |
| 4 | 3 | 1 | 9 > 9, no | `(4, 1)` |
| 5 | 4 | 1 | past the end | returns 1 |

**Time complexity:** O(n) calls, where `n` is the length of the list.

**Space complexity:** O(n) auxiliary for the waiting frames.

**Edge cases:** A one-item list starts at `index = 0` and the first comparison is the item with itself, so it returns 0 after one more call. An empty list is outside the constraints.

**Additional test:** `indexOfLargest([7, 7, 7])` returns `0` (also asserted above).

### Solution 21: Overflow to Null

```js
const assert = require('node:assert/strict');

function deepDive(levels) {
  if (levels === 0) {
    return 0;
  }
  return 1 + deepDive(levels - 1);
}

function runOrNull(task) {
  try {
    return task();
  } catch (error) {
    if (error instanceof RangeError && error.message.includes('call stack')) {
      return null; // the stack overflow: the one error we agreed to absorb
    }
    throw error; // anything else is a real problem and must stay visible
  }
}

assert.equal(runOrNull(() => deepDive(100)), 100);
assert.equal(runOrNull(() => deepDive(5000000)), null);
assert.throws(
  () => runOrNull(() => { throw new TypeError('bad'); }),
  { name: 'TypeError', message: 'bad' }
);
assert.throws(
  () => runOrNull(() => { throw new RangeError('other'); }), // additional test: a different RangeError
  { name: 'RangeError', message: 'other' }
);
console.log('Solution 21: all tests passed');
```

**Approach:** `try` runs the task, and its result is returned straight away if nothing is thrown. In `catch`, two tests decide whether this is the error we expect: `instanceof RangeError` for the kind, and the message for the cause, because `RangeError` is also used for other things such as a bad array length. Only the stack overflow becomes `null`. Anything else is thrown again with `throw error;`, so it keeps its original type and message. Hiding every error would turn real bugs into silent `null` results.

**Dry run (three tasks):**

| Task | What the `try` block does | `catch` | Result |
|---|---|---|---|
| `() => deepDive(100)` | returns 100 | not run | 100 |
| `() => deepDive(5000000)` | the stack fills and the engine throws a `RangeError` about the call stack | both tests are true | `null` |
| `() => { throw new TypeError('bad'); }` | throws a `TypeError` | the first test is false | the `TypeError` is thrown again |

**Time complexity:** O(min(levels, limit)) calls for a deep dive, where `limit` is the engine's frame limit. The checks in `catch` are O(1).

**Space complexity:** O(min(levels, limit)) frames at the deepest moment.

**Edge cases:** A task that returns `null` itself is indistinguishable from an overflow, so use a task whose results are never `null`. Another `RangeError` passes through, as the last assertion shows.

**Additional test:** A task that throws `new RangeError('other')` is thrown again unchanged (asserted above).

### Solution 22: Call Order of fib

```js
const assert = require('node:assert/strict');

function callOrder(n) {
  if (n < 2) {
    return String(n); // a base-case call lists only itself
  }
  return n + ' ' + callOrder(n - 1) + ' ' + callOrder(n - 2);
}

assert.equal(callOrder(3), '3 2 1 0 1');
assert.equal(callOrder(0), '0');
assert.equal(callOrder(4), '4 3 2 1 0 1 2 1 0');
assert.equal(callOrder(1), '1');
assert.equal(callOrder(2), '2 1 0'); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** The order in which calls start is: this call first, then the whole left subtree, then the whole right subtree. The join in `n + ' ' + left + ' ' + right` writes the answer in that order, so the left call's text, which the left call finishes completely, comes before anything from the right call. The depth-first order is not an extra rule: it is what the two calls on one line do when run one after the other.

**Dry run (call `callOrder(3)`):**

| Step | Call that starts | Text so far (the order of starting) |
|---|---|---|
| 1 | `callOrder(3)` | `3` |
| 2 | `callOrder(2)` | `3 2` |
| 3 | `callOrder(1)` | `3 2 1` |
| 4 | `callOrder(0)` | `3 2 1 0` |
| 5 | `callOrder(1)` (the second call of `(3)`) | `3 2 1 0 1` |

The call for 2 returns `'2 1 0'`, and the final answer is `'3 ' + '2 1 0' + ' ' + '1'`.

**Time complexity:** O(calls) = exponential in `n`, the argument (`2 * fib(n + 1) - 1` calls). The joined text adds copying on top.

**Space complexity:** O(n) auxiliary for the waiting frames, plus the result text, whose length grows with the number of calls.

**Edge cases:** 0 and 1 return just their own digit. `String(n)` turns a number into text, so the answer is always text.

**Additional test:** `callOrder(2)` returns `'2 1 0'` (also asserted above).

### Solution 23: English Ruler

```js
const assert = require('node:assert/strict');

function rulerMarks(order) {
  if (order === 0) {
    return [];
  }
  const smaller = rulerMarks(order - 1); // ask once, use twice
  return [...smaller, '-'.repeat(order), ...smaller];
}

assert.deepEqual(rulerMarks(0), []);
assert.deepEqual(rulerMarks(1), ['-']);
assert.deepEqual(rulerMarks(2), ['-', '--', '-']);
assert.deepEqual(rulerMarks(3), ['-', '--', '-', '---', '-', '--', '-']);
assert.equal(rulerMarks(10).length, 1023); // additional test: 2^10 - 1 marks
assert.equal(rulerMarks(10)[511], '----------');
console.log('Solution 23: all tests passed');
```

**Approach:** Order `k` is the smaller ruler, a longer mark, and the smaller ruler again. Both copies are the same list, so the function asks for `rulerMarks(order - 1)` **once**, stores it in `smaller`, and uses it twice in the new array. Calling the function twice would give the same answer, but it would double the calls at every level: `2^order` calls instead of `order + 1`. The result still has `2^order - 1` marks, so building it takes that much work however you do it.

**Dry run (call `rulerMarks(2)`):**

| Step | Call | `smaller` | Returns |
|---|---|---|---|
| 1 | `rulerMarks(2)` | waits for `(1)` | |
| 2 | `rulerMarks(1)` | waits for `(0)` | |
| 3 | `rulerMarks(0)` | | `[]` (base case) |
| 4 | back in the call for 1 | `[]` | `[...[], '-', ...[]]` = `['-']` |
| 5 | back in the call for 2 | `['-']` | `['-', '--', '-']` |

**Time complexity:** O(2^n) item copies, where `n` is `order`, because each level copies the smaller list twice and the lists double in length. There are only `n + 1` calls.

**Space complexity:** O(n) auxiliary for the waiting frames, plus the O(2^n) result.

**Edge cases:** Order 0 returns an empty array. The middle mark of any ruler is its longest.

**Additional test:** `rulerMarks(10)` has 1023 marks and the one in the middle (position 511) is ten dashes (also asserted above).

### Solution 24: Team Choices

```js
const assert = require('node:assert/strict');

function teamChoices(people, size) {
  if (size === 0 || size === people) {
    return 1; // the empty team, or everyone
  }
  const withOne = teamChoices(people - 1, size - 1);
  const withoutOne = teamChoices(people - 1, size);
  return withOne + withoutOne;
}

assert.equal(teamChoices(4, 2), 6);
assert.equal(teamChoices(5, 0), 1);
assert.equal(teamChoices(5, 5), 1);
assert.equal(teamChoices(6, 3), 20);
assert.equal(teamChoices(8, 3), teamChoices(8, 5)); // additional test: choosing who stays out is the same count
assert.equal(teamChoices(10, 5), 252);
console.log('Solution 24: all tests passed');
```

**Approach:** Pick one person. Every team either includes them, which leaves `size - 1` places to fill from `people - 1` people, or excludes them, which leaves `size` places to fill from `people - 1` people. The two groups cover every team once, so the answer is their sum. Both calls shrink `people` by one, and the stopping cases are the ones that the calls can reach: `size === 0` (the empty team) and `size === people` (take everyone). A call with `size > people` is never made, because the second call only runs when `size < people`.

**Dry run (call `teamChoices(4, 2)`):**

| Step | Call | Result |
|---|---|---|
| 1 | `teamChoices(4, 2)` | `(3, 1) + (3, 2)`, waits |
| 2 | `teamChoices(3, 1)` | `(2, 0) + (2, 1)`, waits |
| 3 | `teamChoices(2, 0)` | 1 (`size` is 0) |
| 4 | `teamChoices(2, 1)` | `(1, 0) + (1, 1)` = `1 + 1 = 2` |
| 5 | back in `(3, 1)` | `1 + 2 = 3` |
| 6 | `teamChoices(3, 2)` | `(2, 1) + (2, 2)` = `2 + 1 = 3` |
| 7 | back in `(4, 2)` | `3 + 3 = 6` |

**Time complexity:** At most O(2^p) calls, where `p` is `people`: every call makes two calls and the depth is at most `p`.

**Space complexity:** O(p) auxiliary: the maximum depth is at most `p + 1` frames.

**Edge cases:** `size = 0` and `size = people` give 1 at once. `teamChoices(1, 1)` is `1`.

**Additional test:** `teamChoices(8, 3)` equals `teamChoices(8, 5)`, which is 56 (asserted above).

### Solution 25: Alternating Case by Turns

```js
const assert = require('node:assert/strict');

function alternatingCase(text) {
  return upperTurn(text, 0);
}

function upperTurn(text, index) {
  if (index === text.length) {
    return '';
  }
  return text[index].toUpperCase() + lowerTurn(text, index + 1);
}

function lowerTurn(text, index) {
  if (index === text.length) {
    return '';
  }
  return text[index].toLowerCase() + upperTurn(text, index + 1);
}

assert.equal(alternatingCase('hello'), 'HeLlO');
assert.equal(alternatingCase(''), '');
assert.equal(alternatingCase('ab cd'), 'Ab cD');
assert.equal(alternatingCase('a'), 'A');
assert.equal(alternatingCase('WORLD'), 'WoRlD'); // additional test: already upper case
console.log('Solution 25: all tests passed');
```

**Approach:** This is **mutual recursion**: `upperTurn` never calls itself, it calls `lowerTurn`, and `lowerTurn` calls `upperTurn`. Each function handles exactly one character and passes the rest on, so the position decides who is on turn: even positions are `upperTurn` calls and odd positions are `lowerTurn` calls. Both functions need the same base case. The call stack shows the turns as alternating frames.

**Dry run (call `alternatingCase('abc')`):**

| Step | Call | Stack at this moment, bottom to top | Handles | Returns |
|---|---|---|---|---|
| 1 | `upperTurn('abc', 0)` | `alternatingCase > upperTurn` | `'a'` | `'A' +` the rest |
| 2 | `lowerTurn('abc', 1)` | `... > upperTurn > lowerTurn` | `'b'` | `'b' +` the rest |
| 3 | `upperTurn('abc', 2)` | `... > lowerTurn > upperTurn` | `'c'` | `'C' +` the rest |
| 4 | `lowerTurn('abc', 3)` | `... > upperTurn > lowerTurn` | (past the end) | `''` |
| 5 | unwinding | | | `'C'`, then `'bC'`, then `'AbC'` |

**Time complexity:** O(n) calls, where `n` is the length of the text. Each join copies the result built so far.

**Space complexity:** O(n) auxiliary for the waiting frames, plus the O(n) result.

**Edge cases:** The empty text returns `''` from the first turn. Characters without a case, such as a space, are unchanged but still take a turn.

**Additional test:** `alternatingCase('WORLD')` returns `'WoRlD'` (also asserted above).

### Solution 26: Collect Evens

```js
const assert = require('node:assert/strict');

function collectEvens(numbers, index = 0, found = []) {
  if (index === numbers.length) {
    return found; // the answer was built on the way down
  }
  if (numbers[index] % 2 === 0) {
    return collectEvens(numbers, index + 1, [...found, numbers[index]]);
  }
  return collectEvens(numbers, index + 1, found);
}

const input = [1, 2, 3, 4, 6];
assert.deepEqual(collectEvens(input), [2, 4, 6]);
assert.deepEqual(input, [1, 2, 3, 4, 6]); // the input is untouched
assert.deepEqual(collectEvens([1, 3]), []);
assert.deepEqual(collectEvens([]), []);
assert.deepEqual(collectEvens([-2, -3, 0]), [-2, 0]); // additional test: negatives and zero
collectEvens([2]);
assert.deepEqual(collectEvens([4]), [4]); // the default [] is fresh for every call
console.log('Solution 26: all tests passed');
```

**Approach:** `found` is the accumulator. It starts empty and, whenever an even number appears, the next call receives a **new** array with that number added at the end (`[...found, number]`). Odd numbers pass `found` along unchanged. When `index` reaches the end, `found` holds every even number in order, and the base case returns it. Nothing is changed in place, so a caller's array is never altered, and the default `[]` is built fresh for every call that needs it.

**Dry run (call `collectEvens([1, 2, 3, 4])`):**

| Step | `index` | `numbers[index]` | Even? | `found` passed on |
|---|---|---|---|---|
| 1 | 0 | 1 | no | `[]` |
| 2 | 1 | 2 | yes | `[2]` |
| 3 | 2 | 3 | no | `[2]` |
| 4 | 3 | 4 | yes | `[2, 4]` |
| 5 | 4 | past the end | | returns `[2, 4]` |

**Time complexity:** O(n) calls, where `n` is the length of the list. Each even number copies `found`, so in the worst case (all even) the copying is O(n²).

**Space complexity:** O(n) auxiliary for the waiting frames, plus the result and the temporary copies.

**Edge cases:** An empty list returns the default `[]`. `-2 % 2` is `-0`, which `===` treats as equal to 0, so negative evens count.

**Additional test:** `collectEvens([-2, -3, 0])` returns `[-2, 0]` (also asserted above).

### Solution 27: Calls Until Found

```js
const assert = require('node:assert/strict');

function callsUntilFound(items, target, index = 0) {
  if (index === items.length) {
    return 1; // ran off the end: this call stops the search
  }
  if (items[index] === target) {
    return 1; // found: this call stops the search
  }
  return 1 + callsUntilFound(items, target, index + 1);
}

assert.equal(callsUntilFound([5, 8, 2], 8), 2);
assert.equal(callsUntilFound([5, 8, 2], 5), 1);
assert.equal(callsUntilFound([5, 8, 2], 9), 4);
assert.equal(callsUntilFound([], 1), 1);
const long = [];
for (let i = 0; i < 500; i++) {
  long.push(i);
}
assert.equal(callsUntilFound(long, 499), 500); // additional test: the worst case that still finds it
assert.equal(callsUntilFound(long, -1), 501); // not found: one extra call at the end
console.log('Solution 27: all tests passed');
```

**Approach:** Every call counts as 1, and a call that stops the search contributes only that 1. A call that does not stop makes one more call, so it adds the count of that call. The best case is the first position (1 call). The worst case is a missing target, which visits every position and then the end: `length + 1` calls. Counting by returning a value needs no outside counter and cannot be left un-reset.

**Dry run (call `callsUntilFound([5, 8, 2], 9)`):**

| Step | `index` | Item | Past the end? | Found? | Returns |
|---|---|---|---|---|---|
| 1 | 0 | 5 | no | no | `1 +` the next call |
| 2 | 1 | 8 | no | no | `1 +` the next call |
| 3 | 2 | 2 | no | no | `1 +` the next call |
| 4 | 3 | (none) | yes | | 1 |
| 5 | back up | | | | `1 + 1 = 2`, then 3, then 4 |

**Time complexity:** O(n) calls in the worst case, where `n` is the number of items. The best case is 1 call.

**Space complexity:** O(n) auxiliary in the worst case, for the waiting frames.

**Edge cases:** An empty list is one call. A target at position 0 is also one call.

**Additional test:** For a 500-item list, a target in the last position takes 500 calls and a missing target takes 501 (asserted above).

### Solution 28: Measure the Stack Limit

```js
const assert = require('node:assert/strict');

function measureStackLimit(depth = 1) {
  try {
    return measureStackLimit(depth + 1);
  } catch (error) {
    return depth; // this call made the attempt that overflowed
  }
}

const limit = measureStackLimit();
assert.ok(Number.isInteger(limit));
assert.ok(limit > 1000); // far more than a few hundred frames fit
assert.ok(limit < 10000000); // and the stack is not unlimited
assert.ok(measureStackLimit() > 1000); // the stack is usable again after an overflow
console.log('Solution 28: all tests passed');
```

**Approach:** Every call tries to make one more call. When the stack is full, the attempt throws a `RangeError`, which the **caller** catches, because the failed call never started. The caller returns its own `depth`, the number of frames that existed, and each call above returns the value it received. The `catch` block needs no extra stack, so it cannot overflow again. The number depends on the engine and the machine, so the test checks only wide limits.

**Dry run (shape of one run, with a stack that holds 5 frames to keep the table short):**

| Step | Call | What happens |
|---|---|---|
| 1 to 5 | `measureStackLimit(1)` to `(5)` | each call enters `try` and calls the next |
| 6 | the call `(6)` | the stack is full, so the engine throws `RangeError` before it starts |
| 7 | the call `(5)` | its `catch` runs and returns 5 |
| 8 | the calls `(4)` down to `(1)` | each returns the 5 it received |

**Time complexity:** O(L) calls, where `L` is the engine's frame limit (a constant of roughly ten thousand in Node).

**Space complexity:** O(L) frames at the deepest moment.

**Edge cases:** Do not print or compare the exact value. A smaller or larger result on another machine is normal.

**Additional test:** Calling it a second time still gives a large number, which shows the stack is usable after an overflow (asserted above).

### Solution 29: Slice Cost Counter

```js
const assert = require('node:assert/strict');

function sumBySlicing(numbers) {
  if (numbers.length === 0) {
    return { total: 0, copied: 0 };
  }
  const rest = numbers.slice(1); // copies rest.length items
  const inner = sumBySlicing(rest);
  return { total: numbers[0] + inner.total, copied: rest.length + inner.copied };
}

assert.deepEqual(sumBySlicing([4, 8, 15]), { total: 27, copied: 3 });
assert.deepEqual(sumBySlicing([]), { total: 0, copied: 0 });
assert.deepEqual(sumBySlicing([9]), { total: 9, copied: 0 });
const hundred = [];
for (let i = 0; i < 100; i++) {
  hundred.push(1);
}
assert.deepEqual(sumBySlicing(hundred), { total: 100, copied: 4950 }); // additional test: 99 + 98 + ... + 0
console.log('Solution 29: all tests passed');
```

**Approach:** Each call makes `rest` with `slice(1)`, which copies `rest.length` items. That cost belongs to this call, and the call on `rest` adds the copies of all the calls below it. For `n` items the copies are `(n - 1) + (n - 2) + ... + 0`, which is `n * (n - 1) / 2`: 4950 for 100 items. The sum needs only `n` additions, so most of the work is copying.

**Dry run (call `sumBySlicing([4, 8, 15])`):**

| Step | `numbers` | `rest` | Returns |
|---|---|---|---|
| 1 | `[4, 8, 15]` | `[8, 15]` (2 items) | waits for the call on `rest` |
| 2 | `[8, 15]` | `[15]` (1 item) | waits |
| 3 | `[15]` | `[]` (0 items) | waits |
| 4 | `[]` | | `{ total: 0, copied: 0 }` |
| 5 | back in step 3 | | `{ total: 15, copied: 0 + 0 }` |
| 6 | back in step 2 | | `{ total: 23, copied: 1 + 0 }` |
| 7 | back in step 1 | | `{ total: 27, copied: 2 + 1 }` |

**Time complexity:** O(n) calls, where `n` is the length of the list, but O(n²) items copied in total.

**Space complexity:** O(n) auxiliary for the waiting frames. Each `rest` is also held by its call until it returns, so the lists alive at the deepest moment hold about `n * n / 2` items in total.

**Edge cases:** An empty list and a one-item list copy nothing.

**Additional test:** For 100 items the copies are `4950` (asserted above).

#### Improved approach: an index instead of `slice`

```js
const assert = require('node:assert/strict');

function sumByIndexing(numbers, index = 0) {
  if (index === numbers.length) {
    return 0;
  }
  return numbers[index] + sumByIndexing(numbers, index + 1);
}

const hundred = [];
for (let i = 0; i < 100; i++) {
  hundred.push(1);
}
assert.equal(sumByIndexing(hundred), 100);
assert.equal(sumByIndexing([4, 8, 15]), 27);
assert.equal(sumByIndexing([]), 0);
console.log('Improved approach: all tests passed');
```

**Trade-offs:** The index version makes the same `n` calls but copies **no** items, so its total work is O(n) instead of O(n²). The `slice` version reads a little more like the mathematical definition ("the first item plus the sum of the rest"), but the cost of copying is hidden until the list is long.

### Solution 30: Ask Once, Not Twice

```js
const assert = require('node:assert/strict');

let smallestCalls = 0;

function smallestFrom(numbers, index) {
  smallestCalls = smallestCalls + 1;
  if (index === numbers.length - 1) {
    return numbers[index];
  }
  const smallestOfRest = smallestFrom(numbers, index + 1); // ask once
  return smallestOfRest < numbers[index] ? smallestOfRest : numbers[index];
}

assert.equal(smallestFrom([5, 3, 8], 0), 3);
assert.equal(smallestFrom([9], 0), 9);
const descending = [];
for (let value = 22; value >= 1; value--) {
  descending.push(value);
}
smallestCalls = 0;
assert.equal(smallestFrom(descending, 0), 1);
assert.equal(smallestCalls, 22); // additional test: one call per item, not millions
console.log('Solution 30: all tests passed');
```

**Approach:** The slow version wrote `smallestFrom(numbers, index + 1)` once in the test and again in the `return`. On a descending list the test is true at every level, so every level makes two calls, and the calls double from level to level: about `2^22`, which is four million, for 22 items. The fix stores the first answer in `smallestOfRest` and uses the variable twice. Now each level makes one call, so a run over `n` items makes exactly `n` calls.

**Dry run (call `smallestFrom([5, 3, 8], 0)`):**

| Step | `index` | Call made | `smallestOfRest` | Returns |
|---|---|---|---|---|
| 1 | 0 | asks `smallestFrom(..., 1)` once | waits | |
| 2 | 1 | asks `smallestFrom(..., 2)` once | waits | |
| 3 | 2 | base case (last position) | | 8 |
| 4 | back in index 1 | | 8 | `8 < 3`? no, so 3 |
| 5 | back in index 0 | | 3 | `3 < 5`? yes, so 3 |

**Time complexity:** O(n) calls, where `n` is the number of items from `index` to the end. The slow version was O(2^n) on a descending list.

**Space complexity:** O(n) auxiliary for the waiting frames.

**Edge cases:** A one-item list returns it at once. The counter is reset by the test before the measured run.

**Additional test:** On the 22-item descending list `smallestCalls` is exactly `22` (asserted above).

### Solution 31: Draw the Call Tree

```js
const assert = require('node:assert/strict');

function callTreeLines(n, depth = 0) {
  const line = '  '.repeat(depth) + 'fib(' + n + ')';
  if (n < 2) {
    return [line]; // a base-case call has no children
  }
  return [line, ...callTreeLines(n - 1, depth + 1), ...callTreeLines(n - 2, depth + 1)];
}

assert.deepEqual(callTreeLines(3), ['fib(3)', '  fib(2)', '    fib(1)', '    fib(0)', '  fib(1)']);
assert.deepEqual(callTreeLines(1), ['fib(1)']);
assert.deepEqual(callTreeLines(0), ['fib(0)']);
assert.equal(callTreeLines(4).length, 9); // additional test: 9 calls, matching Problem 04
assert.equal(callTreeLines(4)[8], '    fib(0)');
console.log('Solution 31: all tests passed');
```

**Approach:** A line has the indentation (`depth` times two spaces) and the label. A call's lines are its own line, then every line of the left subtree, then every line of the right subtree, which is the order the calls start. `depth` is carried **down**: each call gives its children `depth + 1`. Each child returns an array, and spread joins them after this call's line.

**Dry run (call `callTreeLines(3)`):**

| Step | Call | `depth` | Its own line | Returns |
|---|---|---|---|---|
| 1 | `callTreeLines(3, 0)` | 0 | `'fib(3)'` | waits for `(2, 1)` and `(1, 1)` |
| 2 | `callTreeLines(2, 1)` | 1 | `'  fib(2)'` | waits for `(1, 2)` and `(0, 2)` |
| 3 | `callTreeLines(1, 2)` | 2 | `'    fib(1)'` | `['    fib(1)']` |
| 4 | `callTreeLines(0, 2)` | 2 | `'    fib(0)'` | `['    fib(0)']` |
| 5 | back in `(2, 1)` | | | `['  fib(2)', '    fib(1)', '    fib(0)']` |
| 6 | `callTreeLines(1, 1)` | 1 | `'  fib(1)'` | `['  fib(1)']` |
| 7 | back in `(3, 0)` | | | the five lines of the example |

**Time complexity:** The tree has `c = 2 * fib(n + 1) - 1` calls, which is exponential in `n`. Each call copies its children's lines with spread, so the copying adds up to about O(c * n) in the worst case.

**Space complexity:** O(n) auxiliary for the waiting frames, plus the O(c) result lines.

**Edge cases:** For 0 and 1 the result is a single line. The first call has `depth` 0, so no indentation.

**Additional test:** `callTreeLines(4)` has 9 lines, the same number as the calls counted in Problem 04, and its last line is `'    fib(0)'` (asserted above).

### Solution 32: Fibonacci with Two Accumulators

```js
const assert = require('node:assert/strict');

let carryCalls = 0;

function fibCarry(n, previous = 0, current = 1) {
  carryCalls = carryCalls + 1;
  if (n === 0) {
    return previous; // the pair is in position: previous is the answer
  }
  return fibCarry(n - 1, current, previous + current);
}

assert.equal(fibCarry(10), 55);
assert.equal(fibCarry(1), 1);
assert.equal(fibCarry(0), 0);
assert.equal(fibCarry(50), 12586269025);
assert.equal(fibCarry(70), 190392490709135);
carryCalls = 0;
fibCarry(25); // additional test: one call per step, not hundreds of thousands
assert.equal(carryCalls, 26);
console.log('Solution 32: all tests passed');
```

**Approach:** The two-call version recomputes the same Fibonacci numbers many times. This version remembers only the two it needs: the pair `(previous, current)` starts at `(0, 1)` and moves one step along the sequence per call, `(current, previous + current)`. After `n` steps `previous` is the Fibonacci number at index `n`, and the base case returns it. The accumulators replace the second call, so a run makes `n + 1` calls. The counter `carryCalls` lives outside the function and is reset by the test before the measured run.

**Dry run (call `fibCarry(5)`):**

| Step | `n` | `previous` | `current` | Next call |
|---|---|---|---|---|
| 1 | 5 | 0 | 1 | `(4, 1, 1)` |
| 2 | 4 | 1 | 1 | `(3, 1, 2)` |
| 3 | 3 | 1 | 2 | `(2, 2, 3)` |
| 4 | 2 | 2 | 3 | `(1, 3, 5)` |
| 5 | 1 | 3 | 5 | `(0, 5, 8)` |
| 6 | 0 | 5 | 8 | returns 5 |

**Time complexity:** O(n) calls, where `n` is the index. The two-call version of Problem 03 is exponential.

**Space complexity:** O(n) auxiliary for the waiting frames: Node does not turn the last call into a loop. It is still much better than the two-call version's exponential time.

**Edge cases:** `n = 0` returns `previous`, which is 0. For `n` above 78 the results exceed the exact integers JavaScript numbers can hold, which is why the constraint stops at 70.

**Additional test:** `fibCarry(25)` makes exactly 26 calls (asserted above), against 242,785 for the two-call version.

### Solution 33: Translate a Branching Loop

```js
const assert = require('node:assert/strict');

function collatzStepsLoop(start) {
  let value = start;
  let steps = 0;
  while (value !== 1) {
    if (value % 2 === 0) {
      value = value / 2;
    } else {
      value = 3 * value + 1;
    }
    steps = steps + 1;
  }
  return steps;
}

function collatzSteps(value, steps = 0) {
  if (value === 1) {
    return steps; // the loop test turned around
  }
  const next = value % 2 === 0 ? value / 2 : 3 * value + 1;
  return collatzSteps(next, steps + 1);
}

assert.equal(collatzSteps(6), 8);
assert.equal(collatzSteps(1), 0);
assert.equal(collatzSteps(27), 111);
for (let start = 1; start <= 30; start++) {
  assert.equal(collatzSteps(start), collatzStepsLoop(start)); // additional test: both agree
}
console.log('Solution 33: all tests passed');
```

**Approach:** The loop has two variables that change, `value` and `steps`, so the recursion has two parameters. The loop runs while `value !== 1`, so the recursion stops when `value === 1` and returns `steps`, as the loop does after its last pass. The branch inside the loop chooses the new `value`, so the recursion chooses `next` the same way, and passes it with `steps + 1` to the next call. Every pass of the loop is one call.

**Dry run (call `collatzSteps(6)`):**

| Step | `value` | `steps` | `value === 1`? | `next` |
|---|---|---|---|---|
| 1 | 6 | 0 | no | 3 |
| 2 | 3 | 1 | no | 10 |
| 3 | 10 | 2 | no | 5 |
| 4 | 5 | 3 | no | 16 |
| 5 | 16 | 4 | no | 8 |
| 6 | 8 | 5 | no | 4 |
| 7 | 4 | 6 | no | 2 |
| 8 | 2 | 7 | no | 1 |
| 9 | 1 | 8 | yes | returns 8 |

**Time complexity:** O(s) calls, where `s` is the number of steps to reach 1 (at most about 260 for starting values up to 10,000).

**Space complexity:** O(s) auxiliary for the waiting frames. The loop needs O(1).

**Edge cases:** A start of 1 returns 0 at once. The sequence always reaches 1 for the allowed starting values.

**Additional test:** `collatzSteps(27)` is `111`, and the recursion agrees with the loop for every start from 1 to 30 (asserted above).

### Solution 34: Count Above Both Ways

```js
const assert = require('node:assert/strict');

function countAboveCarry(numbers, limit, index = 0, count = 0) {
  if (index === numbers.length) {
    return count; // the answer was built on the way down
  }
  const next = numbers[index] > limit ? count + 1 : count;
  return countAboveCarry(numbers, limit, index + 1, next);
}

function countAboveLoop(numbers, limit) {
  let index = 0;
  let count = 0;
  while (index !== numbers.length) {
    if (numbers[index] > limit) {
      count = count + 1;
    }
    index = index + 1;
  }
  return count;
}

assert.equal(countAboveCarry([3, 9, 5, 12], 5), 2);
assert.equal(countAboveLoop([3, 9, 5, 12], 5), 2);
assert.equal(countAboveCarry([], 5), 0);
assert.equal(countAboveLoop([], 5), 0);
assert.equal(countAboveCarry([7, 8, 9], 0), 3); // additional test: every item counts
assert.equal(countAboveLoop([7, 8, 9], 0), 3);
assert.equal(countAboveCarry([1, 2], 5), 0);
console.log('Solution 34: all tests passed');
```

**Approach:** The recursion carries two things down: the position `index` and the number found so far, `count`. The base case, `index === numbers.length`, returns `count`. For the loop, apply the recipe: `index` and `count` become variables with the starting values the defaults supplied (0 and 0), the loop runs `while (index !== numbers.length)`, which is the base-case test turned around, and the arguments of the recursive call become two assignments. The loop's `if` is the recursion's choice of `count + 1` or `count`.

**Dry run (call `countAboveCarry([3, 9, 5, 12], 5)`; the loop variables after the matching pass are the same):**

| Step | `index` | `numbers[index]` | Above 5? | `count` passed on |
|---|---|---|---|---|
| 1 | 0 | 3 | no | 0 |
| 2 | 1 | 9 | yes | 1 |
| 3 | 2 | 5 | no | 1 |
| 4 | 3 | 12 | yes | 2 |
| 5 | 4 | past the end | | returns 2 |

**Time complexity:** O(n) for both, where `n` is the length of the list.

**Space complexity:** O(n) auxiliary for the recursion's waiting frames; O(1) for the loop.

**Edge cases:** An empty list gives 0 in both versions. An item equal to the limit is not counted.

**Additional test:** `[7, 8, 9]` with limit 0 gives 3 in both versions (asserted above).

### Solution 35: Range Sum with an Explicit Stack

```js
const assert = require('node:assert/strict');

function rangeSumHalves(low, high) {
  if (low === high) {
    return low;
  }
  const middle = Math.floor((low + high) / 2);
  return rangeSumHalves(low, middle) + rangeSumHalves(middle + 1, high);
}

function rangeSumWithStack(low, high) {
  const pending = [[low, high]]; // the calls that have not started yet
  let total = 0;
  while (pending.length > 0) {
    const range = pending.pop();
    const rangeLow = range[0];
    const rangeHigh = range[1];
    if (rangeLow === rangeHigh) {
      total = total + rangeLow;
    } else {
      const middle = Math.floor((rangeLow + rangeHigh) / 2);
      pending.push([middle + 1, rangeHigh]); // pushed first, so it is taken last
      pending.push([rangeLow, middle]);
    }
  }
  return total;
}

assert.equal(rangeSumHalves(1, 10), 55);
assert.equal(rangeSumWithStack(1, 10), 55);
assert.equal(rangeSumHalves(5, 5), 5);
assert.equal(rangeSumWithStack(5, 5), 5);
assert.equal(rangeSumHalves(1, 100000), 5000050000); // additional test: the largest range
assert.equal(rangeSumWithStack(1, 100000), 5000050000);
console.log('Solution 35: all tests passed');
```

**Approach:** The recursion splits at `middle` and adds the two halves. In the stack version each pending call is an entry `[low, high]`. Each turn pops the last entry, which plays "start the next call". A one-number range goes into `total`. A longer range would make two calls, so two entries are pushed, the right half first so the left half is on top and is taken next, as in the recursion. Addition does not care about the order, so the sum is the same.

**Dry run (call `rangeSumWithStack(1, 4)`):**

| Step | Popped | What happens | `pending` after | `total` |
|---|---|---|---|---|
| start | | | `[[1, 4]]` | 0 |
| 1 | `[1, 4]` | split at 2: push `[3, 4]`, then `[1, 2]` | `[[3, 4], [1, 2]]` | 0 |
| 2 | `[1, 2]` | split at 1: push `[2, 2]`, then `[1, 1]` | `[[3, 4], [2, 2], [1, 1]]` | 0 |
| 3 | `[1, 1]` | one number: add 1 | `[[3, 4], [2, 2]]` | 1 |
| 4 | `[2, 2]` | add 2 | `[[3, 4]]` | 3 |
| 5 | `[3, 4]` | split at 3: push `[4, 4]`, then `[3, 3]` | `[[4, 4], [3, 3]]` | 3 |
| 6 | `[3, 3]` | add 3 | `[[4, 4]]` | 6 |
| 7 | `[4, 4]` | add 4 | `[]` | 10 |

**Time complexity:** O(n) turns or calls, where `n = high - low + 1` is the number of integers: `2n - 1` ranges are handled in both versions.

**Space complexity:** The recursion uses O(log n) frames. The stack version holds at most about `log2(n) + 1` pending ranges at once, so it is also O(log n).

**Edge cases:** A single-number range adds it and stops. A range of two numbers splits into two single-number ranges.

**Additional test:** Both versions give `5000050000` for the range 1 to 100,000 (asserted above).

### Solution 36: Alternating Total with a Stack

```js
const assert = require('node:assert/strict');

function alternatingTotal(n) {
  if (n === 0) {
    return 0;
  }
  return n - alternatingTotal(n - 1); // the subtraction waits for the inner call
}

function alternatingTotalWithStack(n) {
  const pending = [];
  for (let number = n; number >= 1; number--) {
    pending.push(number); // n goes in first, so 1 ends up on top
  }
  let value = 0; // the base case's answer
  while (pending.length > 0) {
    const number = pending.pop();
    value = number - value;
  }
  return value;
}

assert.equal(alternatingTotal(4), 2);
assert.equal(alternatingTotalWithStack(5), 3);
assert.equal(alternatingTotal(0), 0);
assert.equal(alternatingTotalWithStack(0), 0);
assert.equal(alternatingTotal(1000), 500);
assert.equal(alternatingTotalWithStack(1000), 500);
assert.equal(alternatingTotalWithStack(1000000), 500000); // additional test: far deeper than the call stack allows
assert.throws(() => alternatingTotal(1000000), RangeError);
console.log('Solution 36: all tests passed');
```

**Approach:** In the recursion the subtraction `n - (answer)` happens **after** the inner call returns, so each waiting call has to remember its own `n`. That is what a call stack is for. The loop version keeps those numbers in its own array. It pushes `n` down to 1, so 1 is on top, then pops one number at a time: the first pop is 1, which is the deepest call finishing first. `value` starts as the base case's answer, 0, and each pop does what the waiting call would have done: `value = number - value`. The array lives in a much larger area of memory than the call stack, so it handles a million numbers.

**Dry run (call `alternatingTotalWithStack(3)`):**

| Step | Popped `number` | `value` before | `value = number - value` | `pending` after |
|---|---|---|---|---|
| start | | 0 | | `[3, 2, 1]` |
| 1 | 1 | 0 | `1 - 0 = 1` | `[3, 2]` |
| 2 | 2 | 1 | `2 - 1 = 1` | `[3]` |
| 3 | 3 | 1 | `3 - 1 = 2` | `[]` |

The result is 2, the same as the recursion: `3 - (2 - (1 - 0))`.

**Time complexity:** O(n) for both, where `n` is the argument.

**Space complexity:** The recursion uses O(n) frames and overflows near ten thousand. The stack version uses O(n) memory for the array, but that memory is far larger than the call stack.

**Edge cases:** `n = 0` pushes nothing and returns the starting value 0. The results are `ceil(n / 2)`, which the assertions confirm for 1000.

**Additional test:** The stack version handles `n = 1000000`, where the recursion throws a `RangeError` (both asserted above).

### Solution 37: Repeated Work in fib

```js
const assert = require('node:assert/strict');

function timesComputed(n, target) {
  const mine = n === target ? 1 : 0; // does this call have the argument we are counting?
  if (n < 2) {
    return mine;
  }
  return mine + timesComputed(n - 1, target) + timesComputed(n - 2, target);
}

assert.equal(timesComputed(4, 2), 2);
assert.equal(timesComputed(4, 1), 3);
assert.equal(timesComputed(4, 4), 1);
assert.equal(timesComputed(4, 5), 0);
assert.equal(timesComputed(10, 1), 55); // additional test: fib(1) is computed 55 times inside fib(10)
assert.equal(timesComputed(10, 5), 8);
console.log('Solution 37: all tests passed');
```

**Approach:** Walk the same tree as `fib` and count only the boxes whose argument is `target`. This call adds `mine`, which is 1 or 0. A base-case call has no children, so its count is just `mine`. Any other call adds the counts of its two children. The numbers show how much work is repeated: `fib(1)` is computed 55 times inside `fib(10)`, though its answer is always 1. Remembering answers instead of recomputing them is the idea of a later topic on memoization.

**Dry run (call `timesComputed(4, 2)`):**

| Step | Call | `mine` | Returns |
|---|---|---|---|
| 1 | `timesComputed(4, 2)` | 0 | `0 + (3) + (2)`, waits |
| 2 | `timesComputed(3, 2)` | 0 | `0 + (2) + (1)`, waits |
| 3 | `timesComputed(2, 2)` | 1 | `1 + (1) + (0)` = `1 + 0 + 0` = 1 |
| 4 | `timesComputed(1, 2)` | 0 | 0 |
| 5 | back in `(3, 2)` | | `0 + 1 + 0 = 1` |
| 6 | `timesComputed(2, 2)` | 1 | `1 + 0 + 0 = 1` |
| 7 | back in `(4, 2)` | | `0 + 1 + 1 = 2` |

**Time complexity:** Exponential in `n`, the argument: the function visits every box of the tree.

**Space complexity:** O(n) auxiliary: the maximum depth is `n` frames.

**Edge cases:** A `target` above `n` never matches, so the answer is 0. A `target` equal to `n` matches only the first call.

**Additional test:** `timesComputed(10, 1)` is `55` (asserted above).

### Solution 38: Deepest Nesting of Parentheses

```js
const assert = require('node:assert/strict');

function deepestNesting(text, index = 0, open = 0, deepest = 0) {
  if (index === text.length) {
    return open === 0 ? deepest : -1; // anything still open is a mismatch
  }
  const letter = text[index];
  if (letter === '(') {
    const nowOpen = open + 1;
    const newDeepest = nowOpen > deepest ? nowOpen : deepest;
    return deepestNesting(text, index + 1, nowOpen, newDeepest);
  }
  if (letter === ')') {
    if (open === 0) {
      return -1; // a ) with nothing to close
    }
    return deepestNesting(text, index + 1, open - 1, deepest);
  }
  return deepestNesting(text, index + 1, open, deepest);
}

assert.equal(deepestNesting('(a(b)c)'), 2);
assert.equal(deepestNesting('()()'), 1);
assert.equal(deepestNesting('abc'), 0);
assert.equal(deepestNesting('(()'), -1);
assert.equal(deepestNesting(')('), -1);
assert.equal(deepestNesting(''), 0);
assert.equal(deepestNesting('(a)(b(c))((()))'), 3); // additional test
console.log('Solution 38: all tests passed');
```

**Approach:** Two facts must be remembered while moving along the text: how many parentheses are open **now** (`open`) and the highest that number has been (`deepest`). Both are accumulators, passed to the next call. A `(` raises `open` and may raise `deepest`. A `)` lowers `open`, but a `)` when `open` is already 0 can never match, so the function stops at once with `-1`. At the end, `open` must be 0, otherwise some `(` was never closed. The text is never copied.

**Dry run (an unbalanced text of two opening and one closing parenthesis):**

| Step | `index` | Character | `open` after | `deepest` after | Next |
|---|---|---|---|---|---|
| 1 | 0 | `(` | 1 | 1 | call for index 1 |
| 2 | 1 | `(` | 2 | 2 | call for index 2 |
| 3 | 2 | `)` | 1 | 2 | call for index 3 |
| 4 | 3 | (past the end) | 1 | 2 | `open` is not 0: returns -1 |

**Time complexity:** O(n) calls, where `n` is the length of the text.

**Space complexity:** O(n) auxiliary for the waiting frames.

**Edge cases:** `''` and a text with no parentheses return 0. `')('` fails at the first character. Deeper nesting than the text length is impossible.

**Additional test:** `'(a)(b(c))((()))'` returns `3` (also asserted above).

### Solution 39: Linear or Halving Depth

```js
const assert = require('node:assert/strict');

function linearDepth(n, depth = 1) {
  if (n === 0) {
    return depth; // the deepest call of the one-call version
  }
  return linearDepth(n - 1, depth + 1);
}

function halvingDepth(low, high, depth = 1) {
  if (low === high) {
    return depth;
  }
  const middle = Math.floor((low + high) / 2);
  const leftDepth = halvingDepth(low, middle, depth + 1);
  const rightDepth = halvingDepth(middle + 1, high, depth + 1);
  return Math.max(leftDepth, rightDepth);
}

function compareDepths(n) {
  return { linear: linearDepth(n), halving: halvingDepth(1, n) };
}

assert.deepEqual(compareDepths(8), { linear: 9, halving: 4 });
assert.deepEqual(compareDepths(1), { linear: 2, halving: 1 });
assert.deepEqual(compareDepths(1000), { linear: 1001, halving: 11 });
assert.deepEqual(compareDepths(5000), { linear: 5001, halving: 14 }); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** Each function passes `depth + 1` to the calls it makes, because a callee's frame sits on top of its caller's. The one-call version has a single path, so its answer is the depth of the call for 0, which is `n + 1`. The halving version has two children, and the stack only ever holds one path at a time, so its answer is the larger of the two children's depths. Halving a range of `n` numbers needs about `log2(n) + 1` frames, so doubling `n` adds just one frame, while the one-call version doubles its frames.

**Dry run (call `compareDepths(4)`):**

| Version | Calls in the deepest path | Depth |
|---|---|---|
| `linearDepth(4)` | `(4)` at depth 1, `(3)` 2, `(2)` 3, `(1)` 4, `(0)` 5 | 5 |
| `halvingDepth(1, 4)` | range 1..4 at depth 1, 1..2 at depth 2, 1..1 at depth 3 | 3 |

The halving version's other paths (the ranges 3..4, 3..3 and 4..4) also stop at depth 3, so the larger of each pair is 3.

**Time complexity:** `linearDepth` makes O(n) calls. `halvingDepth` makes `2n - 1` calls, which is also O(n), where `n` is the argument.

**Space complexity:** O(n) auxiliary for `linearDepth` and O(log n) for `halvingDepth`.

**Edge cases:** `n = 1` gives 2 for the linear version (the calls for 1 and for 0) and 1 for the halving version.

**Additional test:** `compareDepths(5000)` gives `{ linear: 5001, halving: 14 }` (asserted above).

### Solution 40: Calls per Level

```js
const assert = require('node:assert/strict');

function addCallsFrom(n, level, tally) {
  if (tally[level] === undefined) {
    tally[level] = 0; // the first call on this level starts its count
  }
  tally[level] = tally[level] + 1;
  if (n < 2) {
    return;
  }
  addCallsFrom(n - 1, level + 1, tally);
  addCallsFrom(n - 2, level + 1, tally);
}

function callsPerLevel(n) {
  const tally = [];
  addCallsFrom(n, 0, tally);
  return tally;
}

assert.deepEqual(callsPerLevel(4), [1, 2, 4, 2]);
assert.deepEqual(callsPerLevel(1), [1]);
assert.deepEqual(callsPerLevel(0), [1]);
assert.deepEqual(callsPerLevel(5), [1, 2, 4, 6, 2]);
assert.equal(callsPerLevel(10).length, 10); // additional test: the tree is 10 levels tall
assert.equal(callsPerLevel(10).reduce((sum, count) => sum + count, 0), 177); // all calls
console.log('Solution 40: all tests passed');
```

**Approach:** One array, `tally`, is made by the wrapper and passed down to every call, so all the calls change the same array. A call adds 1 at its own `level`. A level is first reached by a call from the level above, so the levels appear in order and the array has no gaps. The call that arrives first starts the level at 0 before adding 1. Then, if the call is not a base case, it makes its two calls one level deeper. The array length at the end is the maximum depth, and its items add up to the total number of calls.

**Dry run (call `callsPerLevel(3)`):**

| Step | Call (`n`, `level`) | `tally` after the call adds its 1 |
|---|---|---|
| 1 | `(3, 0)` | `[1]` |
| 2 | `(2, 1)` | `[1, 1]` |
| 3 | `(1, 2)` | `[1, 1, 1]` |
| 4 | `(0, 2)` | `[1, 1, 2]` |
| 5 | `(1, 1)` | `[1, 2, 2]` |

**Time complexity:** Exponential in `n`, the argument: one step per box of the tree.

**Space complexity:** O(n) auxiliary for the waiting frames, and O(n) for the tally, which holds one number per level.

**Edge cases:** `n = 0` and `n = 1` give `[1]`. The helper returns nothing: it works by changing the shared array.

**Additional test:** For `n = 10` the tally has 10 levels and sums to 177 calls (asserted above).

### Solution 41: Hanoi Move List

```js
const assert = require('node:assert/strict');

function hanoiMoveList(disks, from, to, spare) {
  if (disks === 0) {
    return [];
  }
  const firstPart = hanoiMoveList(disks - 1, from, spare, to); // clear the way
  const biggestMove = from + '->' + to;
  const lastPart = hanoiMoveList(disks - 1, spare, to, from); // restack on top
  return [...firstPart, biggestMove, ...lastPart];
}

assert.deepEqual(hanoiMoveList(1, 'A', 'C', 'B'), ['A->C']);
assert.deepEqual(hanoiMoveList(2, 'A', 'C', 'B'), ['A->B', 'A->C', 'B->C']);
assert.deepEqual(hanoiMoveList(0, 'A', 'C', 'B'), []);
assert.deepEqual(hanoiMoveList(3, 'A', 'C', 'B'), ['A->C', 'A->B', 'C->B', 'A->C', 'B->A', 'B->C', 'A->C']);

// additional test: play 5 disks and check that every move is legal
const pegs = { A: [5, 4, 3, 2, 1], B: [], C: [] }; // the last item of a peg is its top disk
const moves = hanoiMoveList(5, 'A', 'C', 'B');
for (const move of moves) {
  const source = pegs[move[0]];
  const target = pegs[move[3]];
  const disk = source.pop();
  assert.ok(target.length === 0 || target[target.length - 1] > disk);
  target.push(disk);
}
assert.equal(moves.length, 31);
assert.deepEqual(pegs.C, [5, 4, 3, 2, 1]);
console.log('Solution 41: all tests passed');
```

**Approach:** To move `disks` disks, the `disks - 1` smaller disks first go out of the way, from `from` to `spare` (with `to` as the helper). Then the biggest disk makes its one move. Then the smaller disks go from `spare` to `to` (with `from` as the helper). The two calls have **different** arguments because the pegs swap roles, so neither answer can be reused. With 0 disks there is nothing to move. The extra test replays the moves on three arrays and checks that no bigger disk lands on a smaller one.

**Dry run (call `hanoiMoveList(2, 'A', 'C', 'B')`):**

| Step | Call | Returns |
|---|---|---|
| 1 | `hanoiMoveList(2, 'A', 'C', 'B')` | waits for its first part |
| 2 | `hanoiMoveList(1, 'A', 'B', 'C')` | waits for its first part |
| 3 | `hanoiMoveList(0, ...)` | `[]` |
| 4 | back in step 2 | `[...[], 'A->B', ...(the last part, also [])]` = `['A->B']` |
| 5 | back in step 1: biggest move | `'A->C'` |
| 6 | `hanoiMoveList(1, 'B', 'C', 'A')` | `['B->C']` (its two inner calls have 0 disks) |
| 7 | back in step 1 | `['A->B', 'A->C', 'B->C']` |

**Time complexity:** O(2^n) moves, where `n` is `disks`: the result has `2^n - 1` moves, and there are `2^(n + 1) - 1` calls, counting the calls for 0 disks. Spread copies the parts, which keeps the total at O(2^n).

**Space complexity:** O(n) auxiliary for the waiting frames (the maximum depth is `n + 1`), plus the O(2^n) result.

**Edge cases:** 0 disks return `[]`. 1 disk returns the single move `from->to`.

**Additional test:** For 5 disks the 31 moves are all legal and end with every disk on peg `C` (asserted above).

### Solution 42: Ackermann Small Values

```js
const assert = require('node:assert/strict');

function ackermann(m, n) {
  if (m === 0) {
    return n + 1;
  }
  if (n === 0) {
    return ackermann(m - 1, 1);
  }
  return ackermann(m - 1, ackermann(m, n - 1)); // the inner call finishes first
}

assert.equal(ackermann(0, 5), 6);
assert.equal(ackermann(1, 2), 4);
assert.equal(ackermann(2, 3), 9);
assert.equal(ackermann(3, 3), 61);
assert.equal(ackermann(2, 0), 3);
assert.equal(ackermann(3, 6), 509); // additional test: 172,233 calls and about 511 frames deep
console.log('Solution 42: all tests passed');
```

**Approach:** The three rules become three cases, ordered so that none is left uncovered: `m === 0`, then `n === 0`, then the general rule. The last case has a call **inside the argument** of another call. JavaScript evaluates arguments first, so the inner `ackermann(m, n - 1)` runs to the end, and its answer becomes the second argument of the outer call. Each step lowers `m`, or keeps `m` and lowers `n`, so the arguments reach `m === 0`, but the calls and the depth grow very quickly.

**Dry run (call `ackermann(1, 2)`):**

| Step | Call | Rule used | Result |
|---|---|---|---|
| 1 | `ackermann(1, 2)` | third: needs `ackermann(1, 1)` first | waits |
| 2 | `ackermann(1, 1)` | third: needs `ackermann(1, 0)` first | waits |
| 3 | `ackermann(1, 0)` | second: `ackermann(0, 1)` | |
| 4 | `ackermann(0, 1)` | first: `1 + 1` | 2, so step 3 returns 2 |
| 5 | `ackermann(0, 2)` (the outer call of step 2) | first: `2 + 1` | 3, so step 2 returns 3 |
| 6 | `ackermann(0, 3)` (the outer call of step 1) | first: `3 + 1` | 4, so step 1 returns 4 |

**Time complexity:** The number of calls grows extremely fast in `m`. For `m = 3` it is about four times larger for each step of `n`: 2,432 calls for `ackermann(3, 3)` and 172,233 for `ackermann(3, 6)`.

**Space complexity:** The maximum depth is about the size of the result plus two frames: about 511 for `ackermann(3, 6)`. That is why the inputs are limited.

**Edge cases:** `ackermann(0, n)` makes one call. `ackermann(m, 0)` skips the inner call and makes one call with `m - 1`.

**Additional test:** `ackermann(3, 6)` is `509` (asserted above).

### Solution 43: Halving Search Calls

```js
const assert = require('node:assert/strict');

function halvingSearchCalls(sorted, target, low = 0, high = sorted.length - 1) {
  if (low > high) {
    return 1; // empty range: this call stops the search
  }
  const middle = Math.floor((low + high) / 2);
  if (sorted[middle] === target) {
    return 1; // found: this call stops the search
  }
  if (target < sorted[middle]) {
    return 1 + halvingSearchCalls(sorted, target, low, middle - 1);
  }
  return 1 + halvingSearchCalls(sorted, target, middle + 1, high);
}

const seven = [1, 3, 5, 7, 9, 11, 13];
assert.equal(halvingSearchCalls(seven, 7), 1);
assert.equal(halvingSearchCalls(seven, 1), 3);
assert.equal(halvingSearchCalls(seven, 4), 4);
assert.equal(halvingSearchCalls([], 5), 1);

const thousand = [];
for (let i = 0; i < 1000; i++) {
  thousand.push(i * 2); // 0, 2, 4, ..., 1998
}
let mostCalls = 0;
for (let target = -1; target <= 2001; target++) {
  mostCalls = Math.max(mostCalls, halvingSearchCalls(thousand, target));
}
assert.equal(mostCalls, 11); // additional test: at most 11 calls for 1000 items, found or not
console.log('Solution 43: all tests passed');
```

**Approach:** Each call looks at one item, the middle, and then either stops or hands **half** of the range to one more call. Both stopping cases return 1, because they make no further call. Any other call returns `1 + ` the count of the single call it makes. Only one of the two halves is searched, so this recursion makes one call per level, and the range halves at every level. A range of 1000 items runs out after about 10 halvings, which is why the most calls over every possible target is 11.

**Dry run (call `halvingSearchCalls([1, 3, 5, 7, 9, 11, 13], 4)`):**

| Step | `low`, `high` | `middle` | Item | Decision |
|---|---|---|---|---|
| 1 | 0, 6 | 3 | 7 | 4 < 7: search 0 to 2 |
| 2 | 0, 2 | 1 | 3 | 4 > 3: search 2 to 2 |
| 3 | 2, 2 | 2 | 5 | 4 < 5: search 2 to 1 |
| 4 | 2, 1 | | | `low > high`: returns 1 |

The returns add up as `1 + 1 + 1 + 1 = 4`.

**Time complexity:** O(log n) calls, where `n` is the length of the array.

**Space complexity:** O(log n) auxiliary: the maximum depth equals the number of calls.

**Edge cases:** An empty array returns 1 from the first call. A target in the first middle position returns 1.

**Additional test:** For 1000 items the most calls over all targets, present or not, is 11 (asserted above).

### Solution 44: Stack Movie

```js
const assert = require('node:assert/strict');

function movieFrom(n, below) {
  const here = below === '' ? 'f(' + n + ')' : below + ' > f(' + n + ')';
  const after = below === '' ? '(empty)' : below;
  if (n === 0) {
    return [here, after]; // pushed, then popped at once
  }
  return [here, ...movieFrom(n - 1, here), after];
}

function stackMovie(n) {
  return movieFrom(n, '');
}

assert.deepEqual(stackMovie(1), ['f(1)', 'f(1) > f(0)', 'f(1)', '(empty)']);
assert.deepEqual(stackMovie(0), ['f(0)', '(empty)']);
assert.deepEqual(stackMovie(2), ['f(2)', 'f(2) > f(1)', 'f(2) > f(1) > f(0)', 'f(2) > f(1)', 'f(2)', '(empty)']);
assert.equal(stackMovie(200).length, 402); // additional test: two snapshots per call
assert.equal(stackMovie(3)[3], 'f(3) > f(2) > f(1) > f(0)'); // the tallest moment
console.log('Solution 44: all tests passed');
```

**Approach:** `below` is the stack just before this call starts, passed **down** as text. This call's push snapshot is `below` with `f(n)` added on top (or just `f(n)`), and its pop snapshot is `below` again (or `'(empty)'`). Between them, the calls this call makes play out in the movie of the call for `n - 1`, which receives `here` as its own `below`. The call for 0 makes no further calls, so its movie is its push and its pop.

**Dry run (call `stackMovie(1)`):**

| Step | Call | `below` | `here` | `after` | Returns |
|---|---|---|---|---|---|
| 1 | `movieFrom(1, '')` | `''` | `'f(1)'` | `'(empty)'` | waits |
| 2 | `movieFrom(0, 'f(1)')` | `'f(1)'` | `'f(1) > f(0)'` | `'f(1)'` | `['f(1) > f(0)', 'f(1)']` |
| 3 | back in step 1 | | | | `['f(1)', 'f(1) > f(0)', 'f(1)', '(empty)']` |

**Time complexity:** O(n) calls, where `n` is the argument, but each snapshot is a text of up to O(n) characters, so counted in characters the work is O(n²).

**Space complexity:** O(n) auxiliary for the waiting frames, plus the result: about `2n` snapshots of up to O(n) characters each, O(n²) in all.

**Edge cases:** `n = 0` gives two snapshots. The tallest snapshot is in the middle of the movie and has `n + 1` frames.

**Additional test:** `stackMovie(200)` has 402 snapshots (asserted above).

### Solution 45: Wildcard Match

```js
const assert = require('node:assert/strict');

function wildcardMatch(text, pattern) {
  return matchesFrom(text, pattern, 0, 0);
}

function matchesFrom(text, pattern, textIndex, patternIndex) {
  if (patternIndex === pattern.length) {
    return textIndex === text.length; // the pattern is used up: the text must be too
  }
  const patternLetter = pattern[patternIndex];
  if (patternLetter === '*') {
    const matchesNothing = matchesFrom(text, pattern, textIndex, patternIndex + 1);
    if (matchesNothing) {
      return true;
    }
    return textIndex < text.length && matchesFrom(text, pattern, textIndex + 1, patternIndex);
  }
  if (textIndex < text.length && (patternLetter === '?' || patternLetter === text[textIndex])) {
    return matchesFrom(text, pattern, textIndex + 1, patternIndex + 1);
  }
  return false;
}

assert.equal(wildcardMatch('abc', 'a?c'), true);
assert.equal(wildcardMatch('abc', 'a*'), true);
assert.equal(wildcardMatch('abc', 'ab'), false);
assert.equal(wildcardMatch('', '*'), true);
assert.equal(wildcardMatch('', ''), true);
assert.equal(wildcardMatch('', '?'), false);
assert.equal(wildcardMatch('mississippi', 'm*iss*pi'), true); // additional test: two stars
assert.equal(wildcardMatch('abcd', 'a*c'), false);
console.log('Solution 45: all tests passed');
```

**Approach:** Two indexes say how far the text and the pattern have been matched. If the pattern is used up, the text must be used up too. A normal character or `?` consumes one letter of each. A `*` makes **two** possible calls: match nothing (move on in the pattern only), or swallow one more letter (move on in the text, staying on the `*` so it can swallow more). The answer is true if either works. With many stars the call tree grows large, so the inputs are small.

**Dry run (call `wildcardMatch('ab', 'a*')`):**

| Step | `textIndex`, `patternIndex` | Pattern letter | What happens |
|---|---|---|---|
| 1 | 0, 0 | `a` | matches `'a'`: call `(1, 1)` |
| 2 | 1, 1 | `*` | first choice: match nothing, call `(1, 2)` |
| 3 | 1, 2 | (pattern used up) | text index 1 is not 2: `false` |
| 4 | 1, 1 | `*` | second choice: swallow `'b'`, call `(2, 1)` |
| 5 | 2, 1 | `*` | first choice: match nothing, call `(2, 2)` |
| 6 | 2, 2 | (pattern used up) | text index 2 equals 2: `true` |

**Time complexity:** In the worst case exponential in the number of `*` characters: each star can make two calls. For this reason the inputs are small.

**Space complexity:** O(t + p) auxiliary, where `t` and `p` are the lengths of the text and pattern: every call moves at least one index forward, so the depth is at most `t + p`.

**Edge cases:** The empty text matches `''` and any run of `*`, never `?`. A `*` at the end swallows whatever text is left.

**Additional test:** `wildcardMatch('mississippi', 'm*iss*pi')` is `true` (asserted above).

### Solution 46: Sum Pyramid

```js
const assert = require('node:assert/strict');

function neighbourSums(numbers, index = 0) {
  if (index + 1 >= numbers.length) {
    return []; // no second item for a pair
  }
  return [numbers[index] + numbers[index + 1], ...neighbourSums(numbers, index + 1)];
}

function pyramidTop(numbers) {
  if (numbers.length === 1) {
    return numbers[0];
  }
  return pyramidTop(neighbourSums(numbers));
}

assert.deepEqual(neighbourSums([1, 2, 3, 4]), [3, 5, 7]);
assert.deepEqual(neighbourSums([9]), []);
assert.equal(pyramidTop([1, 2, 3, 4]), 20);
assert.equal(pyramidTop([5]), 5);
assert.equal(pyramidTop([2, 3]), 5);
assert.equal(pyramidTop([1, 1, 1, 1, 1]), 16); // additional test: 1 + 4 + 6 + 4 + 1
console.log('Solution 46: all tests passed');
```

**Approach:** There are two recursions, one inside the other. `neighbourSums` builds one row from the row below, using an index: the pair at `index` is added, and the rest of the pairs come from the call for `index + 1`. `pyramidTop` calls it once per row and recurses on the shorter row. The helper finishes completely before `pyramidTop` recurses, so its frames are gone by then. The stack therefore holds the waiting `pyramidTop` calls plus one chain of helper calls at a time: about `2n` frames at most, not `n` squared.

**Dry run (call `pyramidTop([1, 2, 3])`):**

| Step | Call | What happens |
|---|---|---|
| 1 | `pyramidTop([1, 2, 3])` | 3 items: asks `neighbourSums([1, 2, 3])` |
| 2 | `neighbourSums(..., 0)`, then `(..., 1)`, then `(..., 2)` | the pairs 1 + 2 and 2 + 3, then no pair left: `[3, 5]` |
| 3 | `pyramidTop([3, 5])` | 2 items: asks `neighbourSums([3, 5])`, which returns `[8]` |
| 4 | `pyramidTop([8])` | one item: returns 8 |
| 5 | the calls above | each returns 8 unchanged |

**Time complexity:** O(n²) additions and calls, where `n` is the length of the list: the rows have `n - 1`, `n - 2`, ... items. Each spread copies the rest of its row, which adds up to O(n³) item copies for a long list in the worst case.

**Space complexity:** O(n) frames at once (about `2n` at the deepest moment), plus the rows built.

**Edge cases:** A one-number row is its own top. `neighbourSums` of a one-item or empty row is `[]`.

**Additional test:** `pyramidTop([1, 1, 1, 1, 1])` is `16`, because the numbers get the weights 1, 4, 6, 4 and 1 (asserted above).

### Solution 47: Quadrant Sum

```js
const assert = require('node:assert/strict');

function gridSum(grid) {
  if (grid.length === 0 || grid[0].length === 0) {
    return 0;
  }
  return quadrantSum(grid, 0, grid.length - 1, 0, grid[0].length - 1);
}

function quadrantSum(grid, top, bottom, left, right) {
  if (top > bottom || left > right) {
    return 0; // an empty rectangle
  }
  if (top === bottom && left === right) {
    return grid[top][left]; // a single cell
  }
  const middleRow = Math.floor((top + bottom) / 2);
  const middleColumn = Math.floor((left + right) / 2);
  const topLeft = quadrantSum(grid, top, middleRow, left, middleColumn);
  const topRight = quadrantSum(grid, top, middleRow, middleColumn + 1, right);
  const bottomLeft = quadrantSum(grid, middleRow + 1, bottom, left, middleColumn);
  const bottomRight = quadrantSum(grid, middleRow + 1, bottom, middleColumn + 1, right);
  return topLeft + topRight + bottomLeft + bottomRight;
}

assert.equal(gridSum([[1, 2], [3, 4]]), 10);
assert.equal(gridSum([[7]]), 7);
assert.equal(gridSum([]), 0);
assert.equal(gridSum([[]]), 0);
assert.equal(gridSum([[1, 2, 3], [4, 5, 6]]), 21);
assert.equal(gridSum([[1, 2, 3, 4, 5]]), 15); // additional test: a single row
assert.equal(gridSum([[1], [2], [3]]), 6); // and a single column
const big = [];
for (let row = 0; row < 100; row++) {
  const cells = [];
  for (let column = 0; column < 100; column++) {
    cells.push(1);
  }
  big.push(cells);
}
assert.equal(gridSum(big), 10000);
console.log('Solution 47: all tests passed');
```

**Approach:** The rectangle is split at the middle of its rows and of its columns into four rectangles that cover every cell exactly once. Each is summed by a call to the same function, and the four answers are added. A single cell is the base case. A rectangle with one row has `middleRow` equal to `top`, so its bottom quadrants are empty, and the first base case turns them into 0. The same holds for one column. Each call has a smaller rectangle than its caller, so the calls end.

**Dry run (call `gridSum([[1, 2], [3, 4]])`):**

| Step | Rectangle (`top`, `bottom`, `left`, `right`) | Result |
|---|---|---|
| 1 | (0, 1, 0, 1): `middleRow` 0, `middleColumn` 0 | splits into four calls |
| 2 | top left (0, 0, 0, 0) | the cell 1 |
| 3 | top right (0, 0, 1, 1) | the cell 2 |
| 4 | bottom left (1, 1, 0, 0) | the cell 3 |
| 5 | bottom right (1, 1, 1, 1) | the cell 4 |
| 6 | back in step 1 | `1 + 2 + 3 + 4 = 10` |

**Time complexity:** O(r * c) calls, where `r` is the number of rows and `c` the number of columns: every cell is reached once, and the empty rectangles add only a constant factor.

**Space complexity:** O(log r + log c) auxiliary: each call halves the rows or the columns, so the maximum depth is about `log2(max(r, c)) + 1`.

**Edge cases:** `[]` and `[[]]` return 0 in the wrapper. A single row or single column works through the empty-rectangle case.

**Additional test:** A 100 by 100 grid of ones sums to `10000` (asserted above), with a stack only about 8 frames deep.

### Solution 48: Settle the Smallest First

```js
const assert = require('node:assert/strict');

function positionOfSmallest(items, index, bestIndex) {
  if (index === items.length) {
    return bestIndex;
  }
  const chosen = items[index] < items[bestIndex] ? index : bestIndex;
  return positionOfSmallest(items, index + 1, chosen);
}

function settleSmallestFirst(items, start = 0) {
  if (start >= items.length - 1) {
    return items; // zero or one unsettled item: already in place
  }
  const smallest = positionOfSmallest(items, start + 1, start);
  const spare = items[start];
  items[start] = items[smallest];
  items[smallest] = spare;
  return settleSmallestFirst(items, start + 1);
}

const items = [4, 1, 3, 2];
assert.equal(settleSmallestFirst(items), items); // the same array comes back
assert.deepEqual(items, [1, 2, 3, 4]);
assert.deepEqual(settleSmallestFirst([]), []);
assert.deepEqual(settleSmallestFirst([5]), [5]);
assert.deepEqual(settleSmallestFirst([3, 1, 3, 1]), [1, 1, 3, 3]); // additional test: duplicates
const descending = [];
for (let value = 100; value >= 1; value--) {
  descending.push(value);
}
const sorted = settleSmallestFirst(descending);
assert.equal(sorted[0], 1);
assert.equal(sorted[99], 100);
console.log('Solution 48: all tests passed');
```

**Approach:** There are two recursions. The helper `positionOfSmallest` is Problem 20's idea: it carries down the position of the smallest item seen so far. Using `<` and not `<=` means the first of equal items wins. `settleSmallestFirst` calls the helper, swaps the smallest item into position `start`, and then calls itself for `start + 1`, because position `start` is now settled for good. It stops when at most one position is unsettled. The helper finishes before the next level starts, so the stack holds at most the `n` waiting calls of `settleSmallestFirst` plus one chain of up to `n` helper calls at once.

**Dry run (call `settleSmallestFirst([4, 1, 3, 2])`):**

| Step | `start` | Smallest position (from `start`) | Swap | Array after |
|---|---|---|---|---|
| 1 | 0 | 1 (the item 1) | positions 0 and 1 | `[1, 4, 3, 2]` |
| 2 | 1 | 3 (the item 2) | positions 1 and 3 | `[1, 2, 3, 4]` |
| 3 | 2 | 2 (the item 3 itself) | positions 2 and 2 | `[1, 2, 3, 4]` |
| 4 | 3 | | `start >= length - 1`: stop | `[1, 2, 3, 4]` |

**Time complexity:** O(n²) comparisons, where `n` is the number of items: the helper looks at `n - start - 1` items at level `start`.

**Space complexity:** O(n) auxiliary for the waiting frames (at most about `2n` at the deepest moment). No new array is made.

**Edge cases:** An empty array and a one-item array stop immediately. An already sorted array swaps each item with itself.

**Additional test:** `[3, 1, 3, 1]` becomes `[1, 1, 3, 3]`, and a 100-item descending array comes out ascending (asserted above).

### Solution 49: Hofstadter Pair

```js
const assert = require('node:assert/strict');

function femaleNumber(n) {
  if (n === 0) {
    return 1;
  }
  return n - maleNumber(femaleNumber(n - 1)); // the inner call finishes first
}

function maleNumber(n) {
  if (n === 0) {
    return 0;
  }
  return n - femaleNumber(maleNumber(n - 1));
}

const expectedFemale = [1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 6, 7, 8, 8, 9, 9];
const expectedMale = [0, 0, 1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 7, 8, 9, 9];
const actualFemale = [];
const actualMale = [];
for (let n = 0; n < 16; n++) {
  actualFemale.push(femaleNumber(n));
  actualMale.push(maleNumber(n));
}
assert.deepEqual(actualFemale, expectedFemale);
assert.deepEqual(actualMale, expectedMale);
assert.equal(femaleNumber(5), 3);
assert.equal(maleNumber(7), 4);
assert.equal(femaleNumber(30), 19); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** This is **mutual recursion** with calls nested in arguments. In `n - maleNumber(femaleNumber(n - 1))`, the inner `femaleNumber(n - 1)` runs first, and its answer is the argument of `maleNumber`. Each function has its own base case at 0. The recursion ends because the argument of every inner call is smaller than `n`: `F(n - 1)` is at most `n - 1`, and the same holds for `M`. Function declarations are available before the program runs, so each function may call the other even though one is written below the other.

**Dry run (call `femaleNumber(1)`):**

| Step | Call | What happens |
|---|---|---|
| 1 | `femaleNumber(1)` | needs `maleNumber(femaleNumber(0))`: first `femaleNumber(0)` |
| 2 | `femaleNumber(0)` | base case: 1 |
| 3 | `maleNumber(1)` | needs `femaleNumber(maleNumber(0))`: first `maleNumber(0)` |
| 4 | `maleNumber(0)` | base case: 0 |
| 5 | `femaleNumber(0)` | base case: 1, so `maleNumber(1)` is `1 - 1 = 0` |
| 6 | back in `femaleNumber(1)` | `1 - 0 = 1` |

**Time complexity:** Far fewer calls than `fib`: about 179 calls for `femaleNumber(10)` and 8,187 for `femaleNumber(30)`. The growth is faster than linear in `n`, the index, but nowhere near exponential.

**Space complexity:** O(n) auxiliary: the frames of the two functions alternate on the stack, and the depth is at most about `n`.

**Edge cases:** Index 0 gives 1 for the female sequence and 0 for the male sequence.

**Additional test:** `femaleNumber(30)` is `19` (asserted above).

### Solution 50: Hanoi with an Explicit Stack

```js
const assert = require('node:assert/strict');

function hanoiAppendMoves(disks, from, to, spare, moves) {
  if (disks === 0) {
    return;
  }
  hanoiAppendMoves(disks - 1, from, spare, to, moves);
  moves.push(from + '->' + to);
  hanoiAppendMoves(disks - 1, spare, to, from, moves);
}

function hanoiWithStack(disks, from, to, spare) {
  const moves = [];
  const pending = [{ kind: 'solve', disks: disks, from: from, to: to, spare: spare }];
  while (pending.length > 0) {
    const task = pending.pop();
    if (task.kind === 'move') {
      moves.push(task.from + '->' + task.to);
    } else if (task.disks > 0) {
      // pushed in reverse: the second half last-to-run, the first half next-to-run
      pending.push({ kind: 'solve', disks: task.disks - 1, from: task.spare, to: task.to, spare: task.from });
      pending.push({ kind: 'move', from: task.from, to: task.to });
      pending.push({ kind: 'solve', disks: task.disks - 1, from: task.from, to: task.spare, spare: task.to });
    }
  }
  return moves;
}

assert.deepEqual(hanoiWithStack(2, 'A', 'C', 'B'), ['A->B', 'A->C', 'B->C']);
assert.deepEqual(hanoiWithStack(0, 'A', 'C', 'B'), []);
const recorded = [];
hanoiAppendMoves(2, 'A', 'C', 'B', recorded);
assert.deepEqual(recorded, ['A->B', 'A->C', 'B->C']);
for (let disks = 0; disks <= 10; disks++) { // additional test: both versions agree
  const viaRecursion = [];
  hanoiAppendMoves(disks, 'A', 'C', 'B', viaRecursion);
  assert.deepEqual(hanoiWithStack(disks, 'A', 'C', 'B'), viaRecursion);
}
console.log('Solution 50: all tests passed');
```

**Approach:** The recursion does three things for `disks` disks: a call, a move, a call. The move **between** the calls cannot be written as a call, so the stack holds two kinds of tasks: `solve` (a call still to make) and `move` (a move still to record). Each turn pops one task. A `move` is recorded. A `solve` with disks is replaced by its three parts, pushed in the reverse of the order they must run (second `solve`, `move`, first `solve`), so the first `solve` is popped next, as in the recursion.

**Dry run (call `hanoiWithStack(2, 'A', 'C', 'B')`):** `S(d, a>b)` means a `solve` task for `d` disks from `a` to `b`, and `M(a>b)` a `move` task. The top of `pending` is on the right.

| Step | Popped | Pushed | `moves` after |
|---|---|---|---|
| start | | `pending = [S(2, A>C)]` | `[]` |
| 1 | `S(2, A>C)` | `S(1, B>C)`, `M(A>C)`, `S(1, A>B)` | `[]` |
| 2 | `S(1, A>B)` | `S(0, C>B)`, `M(A>B)`, `S(0, A>C)` | `[]` |
| 3 | `S(0, A>C)` | nothing (0 disks) | `[]` |
| 4 | `M(A>B)` | | `['A->B']` |
| 5 | `S(0, C>B)` | nothing | `['A->B']` |
| 6 | `M(A>C)` | | `['A->B', 'A->C']` |
| 7 | `S(1, B>C)` | `S(0, ...)`, `M(B>C)`, `S(0, ...)`: the two zero-disk tasks do nothing, and `M(B>C)` is popped next | `['A->B', 'A->C', 'B->C']` |

**Time complexity:** O(2^n) for both, where `n` is `disks`: `2^n - 1` moves are produced and a constant number of tasks or calls is handled for each.

**Space complexity:** The recursion keeps about `n + 1` frames. The stack version holds at most about `2n + 1` tasks at once, which is also O(n), in a larger area of memory. Both also build the O(2^n) list of moves.

**Edge cases:** 0 disks pushes one `solve` task that does nothing and returns `[]`.

**Additional test:** For every number of disks from 0 to 10, the two versions return exactly the same list (asserted above).

