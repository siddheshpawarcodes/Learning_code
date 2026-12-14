# Recursion and Backtracking: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Binary Search on the Answer Space](../06-binary-search-on-answer-space/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Write the **choose, explore, un-choose** loop for subsets, combinations and permutations, and restore every shared change after each branch.
- Answer the three design questions for a new problem: what is one choice, when is the path complete, when is it hopeless.
- Store a **copy** of the path, and say why the shared array would otherwise corrupt the results.
- Add a **safe prune** (a sum that is too big, an attacked square, a wall, a running count that is too high) and measure what it saves by counting calls.
- Skip duplicate values at one level, and turn a listing function into a counting function or a find-one function with an early exit.
- Search grids and boards: mark a cell, explore its neighbours, unmark it.
- Estimate the size of a search tree (`2^n`, `n!`, `n choose k`) and know when a formula or a counting trick replaces the search.

## The concept in brief

**Backtracking** is a depth-first walk over a tree of decisions. At each call the function loops over the possible choices; for each one it **chooses** (changes the shared path), **explores** (a recursive call for the next decision) and **un-chooses** (restores the path). A **prune** is a test before the recursive call that cuts off a branch which cannot succeed.

| Family | A choice is | Extra state | Leaves |
|---|---|---|---|
| Subsets | take the item at `index >= start` | `start` | `2^n` |
| Combinations | same, until `k` are chosen | `start` | `n choose k` |
| Permutations | any item not used yet | `used` flags | `n!` |
| Constraint search | a letter, a queen, a step | cells or rows taken | what survives the prunes |

The return value decides the question: nothing (list, best), a number (count), or a boolean (find one, stop at the first `true`).

## Syntax and important rules

No new syntax: functions, arrays, loops, recursion and an inner `explore` function that shares `results` and `path`.

```text
explore(state):
    if the path is complete:  record a COPY (or count it, or return true); return
    for each choice:
        if the choice is hopeless: skip it (continue) or stop the loop (break, when sorted)
        choose;  explore(next state);  un-choose
```

1. Write the three design questions as a comment first.
2. Undo, right after the recursive call, every change made right before it.
3. Push `[...path]`, never `path`. A string built with `text + letter` needs no undo because strings are never changed in place.
4. Prune **before** the recursive call. `break` is only correct when the choices are sorted.
5. For duplicates: sort, then skip `items[index]` when `index > start` and it equals `items[index - 1]`.
6. Complexity: say what `n` is. Time is the number of calls times the work per call (a copy costs up to `n`). Auxiliary space is the recursion depth, plus `used` or `visited`; the output is extra.
7. Keep inputs small, as the constraints say. Several problems let you count calls so that you can see the tree.

## Worked examples

### Worked Example 1: Choose Two Flavours

**Task.** A shop has several ice-cream flavours. List every pair of **different** flavours as `'a + b'`, where a pair is the same in either order, so `mint + lime` appears and `lime + mint` does not. An input with fewer than two flavours gives an empty list.

**By hand.** For `mint, lime, plum`: mint with lime, mint with plum, lime with plum. After choosing mint, the partner comes only from the flavours **after** it. That is the `start` index.

**Pseudocode.**

```text
explore(start):
    if the path has 2 flavours: record it and return
    for index from start to the end: choose, explore(index + 1), un-choose
```

```js
function chooseTwoFlavours(flavours) {
  const results = [];
  const path = [];
  function explore(start) {
    if (path.length === 2) {
      results.push(path.join(' + '));
      return;
    }
    for (let index = start; index < flavours.length; index += 1) {
      path.push(flavours[index]);
      explore(index + 1);
      path.pop();
    }
  }
  explore(0);
  return results;
}

console.log(chooseTwoFlavours(['mint', 'lime', 'plum']).join(' | '));
console.log(chooseTwoFlavours(['mint']).length);
```

```output
mint + lime | mint + plum | lime + plum
0
```

`path.join(' + ')` already makes a new string, so no extra copy is needed. With one flavour the loop never finds a second one and nothing is recorded.

### Worked Example 2: Neighbouring Letters Differ

**Task.** List all strings of a given length using the letters `A`, `B` and `C` in which **no two neighbouring letters are equal**. Also count the calls to see what the prune saves.

**By hand.** Length 2: `AB AC BA BC CA CB` (6 strings; not `AA`). Each new letter has 3 choices, minus the one equal to the last letter, so 2 choices after the first. For length 3 that is `3 × 2 × 2 = 12`.

**Pseudocode.**

```text
explore(text):
    count this call
    if text has the full length: record it and return
    for each letter: if it equals the last letter of text, skip it; else explore(text + letter)
```

```js
function differentNeighbours(length) {
  const letters = ['A', 'B', 'C'];
  const results = [];
  let calls = 0;
  function explore(text) {
    calls += 1;
    if (text.length === length) {
      results.push(text);
      return;
    }
    for (const letter of letters) {
      if (text.length > 0 && text[text.length - 1] === letter) {
        continue;
      }
      explore(text + letter);
    }
  }
  explore('');
  return { results, calls };
}

const answer = differentNeighbours(3);
console.log(answer.results.join(' '));
console.log(answer.results.length, 'strings,', answer.calls, 'calls');
```

```output
ABA ABC ACA ACB BAB BAC BCA BCB CAB CAC CBA CBC
12 strings, 22 calls
```

Without the prune the tree has `1 + 3 + 9 + 27 = 40` calls; with it `1 + 3 + 6 + 12 = 22`. The check `text[text.length - 1] === letter` is the "hopeless" rule, and `continue` skips only that letter, not the whole loop, because the letters are not ordered.

## How to use this file

1. **Pick the next problem in order.** Each adds a small idea to the ones before it.
2. **Read the statement twice**, and check the `Example` block.
3. **Answer the three design questions** in a comment before you write code.
4. **Draw the tree** for the smallest example (two or three items). It shows what the answer must look like.
5. **Open hints one at a time.** Hint 3 gives the idea, never the finished code.
6. **Write your code in a separate file**, test it on the examples, and tick the practice boxes.
7. **Then read the solution**, and compare its tree size and dry run with your own.

Difficulty bands: 1 to 20 are **Beginner**, 21 to 30 **Basic**, 31 to 40 **Intermediate**, 41 to 50 **Medium**. Unless a problem says otherwise, results may be compared in the **order the example shows**: the loops try items left to right.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Binary Strings of Length n | Beginner | two choices per position, strings need no undo |
| 2 | Size of the Choice Tree | Beginner | counting calls and leaves of a decision tree |
| 3 | Skip or Take Subsets | Beginner | include/exclude, a copy of the path |
| 4 | Count Subsets With a Total | Beginner | counting by returning numbers |
| 5 | Can the Total Be Reached | Beginner | find one, stop at the first `true` |
| 6 | Trace the Choices | Beginner | choose and un-choose as written lines |
| 7 | All Orderings of a List | Beginner | `used` flags, record at the end |
| 8 | Calls in the Orderings Tree | Beginner | recursion tree analysis for permutations |
| 9 | Choose k Items | Beginner | combinations with a `start` index |
| 10 | Words With Repeats Allowed | Beginner | every level may pick any item |
| 11 | Fix the Shared Pair List | Beginner | the bug of storing `path` itself |
| 12 | Fix the Stuck Flags | Beginner | the bug of a missing un-choose |
| 13 | Phone Letter Combinations | Beginner | one level per digit, several choices each |
| 14 | Climbing Paths | Beginner | steps of 1 or 2, listing the routes |
| 15 | No Two Ones Together | Beginner | the first prune, based on the last choice |
| 16 | Best Total Within a Limit | Beginner | keeping the best answer in a shared variable |
| 17 | Right and Down Paths | Beginner | grid moves as choices |
| 18 | Fill the Question Marks | Beginner | choices only at some positions |
| 19 | Total of All Subset Totals | Beginner | counting and summing without a results list |
| 20 | Binary Strings With k Ones | Beginner | pruning on a running count |
| 21 | Generate Balanced Parentheses | Basic | two counters decide the legal choices |
| 22 | Combination Sum With Reuse | Basic | `start` index kept, sorted `break` prune |
| 23 | Queen Conflict Check | Basic | the safety test used by N-Queens |
| 24 | Letter Case Variants | Basic | a choice only at letters |
| 25 | Count Sign Choices | Basic | plus or minus, counting, early shape of a target sum |
| 26 | Calls With and Without a Prune | Basic | measuring what a prune saves |
| 27 | Dice Sequences | Basic | pruning by what remains |
| 28 | Walk Through the Grid | Basic | four directions and a visited grid |
| 29 | Down-Right Paths With Walls | Basic | counting paths around blocked cells |
| 30 | Pick k Digits That Sum | Basic | size limit and total together |
| 31 | Subsets With Repeated Values | Intermediate | skipping equal neighbours at one level |
| 32 | Orderings With Repeated Values | Intermediate | duplicate rule with `used` flags |
| 33 | Combination Sum Using Each Once | Intermediate | duplicates plus a one-use rule |
| 34 | Palindrome Cuts | Intermediate | choosing where to cut a string |
| 35 | Count the Queens Layouts | Intermediate | N-Queens counting with column and diagonal prunes |
| 36 | Word Path in the Grid | Intermediate | returning the path found, with undo |
| 37 | Restore IP Addresses | Intermediate | segment limits as prunes |
| 38 | Count Tile Sequences | Intermediate | counting distinct sequences from a multiset |
| 39 | Split Into Dictionary Words | Intermediate | listing every way to cut text into words |
| 40 | Walk Every Open Cell | Intermediate | a Hamiltonian-style walk on a grid |
| 41 | First Queens Layout | Medium | find one and stop, returning the board |
| 42 | Equal Sum Groups | Medium | assigning items to buckets with pruning |
| 43 | Most Unique Pieces | Medium | best answer with a set of used pieces |
| 44 | Beautiful Arrangements | Medium | pruning a permutation by a rule |
| 45 | Digits to Target Expressions | Medium | operators between digits, carrying the last term |
| 46 | The k-th Ordering Without Listing | Medium | skipping whole branches by counting them |
| 47 | Color the Map | Medium | constraint search on a graph |
| 48 | Count Room Tours | Medium | visiting every node exactly once |
| 49 | Longest Unique Concatenation | Medium | take or skip words under a constraint |
| 50 | Maze Path With Backtracking | Medium | a path built, undone and returned |

## Problems

### Problem 01: Binary Strings of Length n

- **Difficulty:** Beginner
- **Concepts:** two choices per position, base case on length, strings need no undo
- **Problem description:** A string of `0` and `1` characters is a **binary string**. Write `binaryStringsOfLength(n)` that returns every binary string of length `n`, in the order that tries `'0'` before `'1'` at each position. Use recursion: each call extends the text by one character.
- **Input:** `n`, the length.
- **Output:** An array of strings. For `n = 0` the only string is the empty string.
- **Constraints:** `0 <= n <= 10`.
- **Example:**

  ```text
  Input:  binaryStringsOfLength(2)
  Output: ['00', '01', '10', '11']
  Input:  binaryStringsOfLength(0)
  Output: ['']
  ```

- **Explanation:** Each of the two positions has two choices, so `2 × 2 = 4` strings. Trying `'0'` first at the first position gives `00` and `01` before `10` and `11`.
- **Hints:**
  - **Hint 1:** When is a string finished? What should the function do at that moment?
  - **Hint 2:** Pass the text built so far as a parameter. A call makes two recursive calls, one with `'0'` added and one with `'1'` added.
  - **Hint 3:** `explore(text)`: if `text.length === n`, push `text` into `results` and return. Otherwise call `explore(text + '0')` and then `explore(text + '1')`.
- **Starter code:**

  ```js
  function binaryStringsOfLength(n) {
    // TODO: build every string of n characters, trying '0' before '1'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Size of the Choice Tree

- **Difficulty:** Beginner
- **Concepts:** recursion tree, calls, leaves, depth
- **Problem description:** Imagine a recursion where every call below depth `n` makes two more calls (one for each of two choices), and the calls at depth `n` stop. Write `choiceTreeSize(n)` that really runs this recursion and returns an object with the total number of **calls** (the root counts) and the number of **leaves** (calls that stop). Do not use a formula; count inside the recursion.
- **Input:** `n`, the depth, a whole number.
- **Output:** `{ calls, leaves }`.
- **Constraints:** `0 <= n <= 15`.
- **Example:**

  ```text
  Input:  choiceTreeSize(2)
  Output: { calls: 7, leaves: 4 }
  Input:  choiceTreeSize(0)
  Output: { calls: 1, leaves: 1 }
  ```

- **Explanation:** For `n = 2` the levels hold 1, 2 and 4 calls, so 7 calls in all; the 4 calls on the last level are the leaves. With `n = 0` the root is itself a leaf.
- **Hints:**
  - **Hint 1:** Which line counts a call? It must run once per call, before any decision.
  - **Hint 2:** Pass `depth` as a parameter. Stop when it equals `n`.
  - **Hint 3:** `explore(depth)`: add 1 to `calls`. If `depth === n`, add 1 to `leaves` and return. Otherwise call `explore(depth + 1)` twice. Return both counters at the end.
- **Starter code:**

  ```js
  function choiceTreeSize(n) {
    // TODO: run the two-choice recursion and count calls and leaves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Skip or Take Subsets

- **Difficulty:** Beginner
- **Concepts:** include/exclude decision, copy of the path, choose and un-choose
- **Problem description:** Write `skipOrTakeSubsets(items)` that returns every subset of `items` (including the empty one) as an array of arrays. Decide the items **one position at a time**: at each position first **skip** the item, then **take** it. Record a subset when every position has been decided.
- **Input:** `items`, an array of different values.
- **Output:** An array of subsets, in the order produced by "skip before take".
- **Constraints:** `0 <= items.length <= 12`.
- **Example:**

  ```text
  Input:  skipOrTakeSubsets([1, 2])
  Output: [[], [2], [1], [1, 2]]
  Input:  skipOrTakeSubsets([])
  Output: [[]]
  ```

- **Explanation:** Skipping both gives `[]`. Skipping `1` and taking `2` gives `[2]`. Taking `1` and then skipping `2` gives `[1]`, and taking both gives `[1, 2]`.
- **Hints:**
  - **Hint 1:** The two branches at each position are "leave this item out" and "put this item in".
  - **Hint 2:** Keep one shared `path` array. After the "take" branch, remove the item again so the next branch is not affected.
  - **Hint 3:** `explore(index)`: if `index === items.length`, push a **copy** of `path` and return. Call `explore(index + 1)` (skip). Then `push` the item, call `explore(index + 1)` (take), and `pop` the item.
- **Starter code:**

  ```js
  function skipOrTakeSubsets(items) {
    // TODO: decide each position, skip first and take second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count Subsets With a Total

- **Difficulty:** Beginner
- **Concepts:** counting by returning numbers, base case on the index, no results list
- **Problem description:** Write `countSubsetsWithTotal(numbers, target)` that returns how many subsets of `numbers` add up to `target`. Subsets are chosen by **position**, so two equal values at different positions give different subsets. The empty subset adds up to 0. Do not build the subsets; let each call **return a count** and add the counts of its two branches.
- **Input:** `numbers`, an array of whole numbers (may include 0 and negatives); `target`, a whole number.
- **Output:** A number.
- **Constraints:** `0 <= numbers.length <= 16`.
- **Example:**

  ```text
  Input:  countSubsetsWithTotal([1, 2, 3], 3)
  Output: 2
  Input:  countSubsetsWithTotal([0, 0], 0)
  Output: 4
  ```

- **Explanation:** In `[1, 2, 3]` the subsets `[3]` and `[1, 2]` add up to 3. In `[0, 0]` all four subsets (`[]`, either 0, both) add up to 0.
- **Hints:**
  - **Hint 1:** What does one call know? The index of the next item and how much of the target is still needed.
  - **Hint 2:** At the end of the list the answer is 1 if exactly nothing is needed, else 0.
  - **Hint 3:** `count(index, remaining)`: if `index === numbers.length` return `remaining === 0 ? 1 : 0`. Otherwise return `count(index + 1, remaining)` (skip) plus `count(index + 1, remaining - numbers[index])` (take).
- **Starter code:**

  ```js
  function countSubsetsWithTotal(numbers, target) {
    // TODO: return how many subsets add up to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Can the Total Be Reached

- **Difficulty:** Beginner
- **Concepts:** find one, boolean result, early exit, a simple prune
- **Problem description:** Write `canReachTotal(prices, budget)` that says whether **some** subset of `prices` adds up to **exactly** `budget`. Stop searching as soon as one subset is found: when a recursive call returns `true`, return `true` straight away. All prices are positive, so a running total above the budget can be abandoned.
- **Input:** `prices`, an array of positive whole numbers; `budget`, a whole number `>= 0`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= prices.length <= 20`. The empty subset adds up to 0.
- **Example:**

  ```text
  Input:  canReachTotal([3, 34, 4, 12, 5, 2], 9)
  Output: true
  Input:  canReachTotal([2, 4], 5)
  Output: false
  ```

- **Explanation:** `4 + 5 = 9`, so the first example is `true`. Two even numbers can never add up to 5.
- **Hints:**
  - **Hint 1:** Each price is either in the subset or out of it. When is the search over with a yes?
  - **Hint 2:** Pass the remaining budget. A call with `remaining === 0` has found a subset.
  - **Hint 3:** `search(index, remaining)`: if `remaining === 0` return `true`; if `remaining < 0` or `index === prices.length` return `false`. Otherwise return the result of taking the price **or** skipping it, written with `||` so the second call is skipped when the first succeeds.
- **Starter code:**

  ```js
  function canReachTotal(prices, budget) {
    // TODO: return true as soon as one subset adds up to budget
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Trace the Choices

- **Difficulty:** Beginner
- **Concepts:** choose and un-choose written as lines, the `start` index
- **Problem description:** The best way to see backtracking is to watch it. Write `traceChoices(items)` that picks **two** items (like Worked Example 1) and returns a list of text lines showing every step: `choose X` when an item is added to the path, `record A,B` when the path holds two items, and `un-choose X` right after the recursive call for `X` returns.
- **Input:** `items`, an array of strings.
- **Output:** An array of lines, in the order the steps happen.
- **Constraints:** `0 <= items.length <= 6`.
- **Example:**

  ```text
  Input:  traceChoices(['x', 'y'])
  Output: ['choose x', 'choose y', 'record x,y', 'un-choose y', 'un-choose x', 'choose y', 'un-choose y']
  Input:  traceChoices([])
  Output: []
  ```

- **Explanation:** `x` is chosen, then `y` completes the pair, so the pair is recorded. Both are un-chosen in reverse order. Then `y` is chosen as the first item, but no item follows it, so nothing is recorded.
- **Hints:**
  - **Hint 1:** Every `push` onto the path should have a matching line, and so should every `pop`.
  - **Hint 2:** Use the `start` index from the combinations template so that a pair is never listed in both orders.
  - **Hint 3:** `explore(start)`: if `path.length === 2`, add the `record` line and return. For each `index` from `start`: push the item and add `choose`; `explore(index + 1)`; pop the item and add `un-choose`.
- **Starter code:**

  ```js
  function traceChoices(items) {
    // TODO: return the choose / record / un-choose lines for picking two items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: All Orderings of a List

- **Difficulty:** Beginner
- **Concepts:** permutations, `used` flags, record at the end
- **Problem description:** A **permutation** is one ordering of all the items. Write `orderings(items)` that returns every ordering of `items`. At each position try every item that has not been used yet, in list order.
- **Input:** `items`, an array of different values.
- **Output:** An array of arrays.
- **Constraints:** `0 <= items.length <= 7`.
- **Example:**

  ```text
  Input:  orderings([1, 2, 3])
  Output: [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
  Input:  orderings([])
  Output: [[]]
  ```

- **Explanation:** Three items give `3 × 2 × 1 = 6` orderings. The empty list has exactly one ordering, the empty one.
- **Hints:**
  - **Hint 1:** Unlike subsets, any unused item may come next, even one earlier in the list.
  - **Hint 2:** Keep an array of `true`/`false` flags, one per item, saying whether it is on the path.
  - **Hint 3:** `explore()`: if `path.length === items.length`, push a copy and return. For each `index`: if `used[index]` skip it; set it `true`, push the item, `explore()`, pop, set it `false`.
- **Starter code:**

  ```js
  function orderings(items) {
    // TODO: return every ordering of items
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Calls in the Orderings Tree

- **Difficulty:** Beginner
- **Concepts:** recursion tree analysis for permutations, counting calls
- **Problem description:** Write `orderingCalls(n)` that runs the orderings recursion for `n` different items and returns **how many calls** it makes (the root counts). Count inside the recursion; do not write a formula. Seeing the numbers shows why permutations stop being practical quickly.
- **Input:** `n`, the number of items.
- **Output:** The number of calls.
- **Constraints:** `0 <= n <= 8`.
- **Example:**

  ```text
  Input:  orderingCalls(2)
  Output: 5
  Input:  orderingCalls(3)
  Output: 16
  ```

- **Explanation:** For `n = 2` the levels hold 1, 2 and 2 calls. For `n = 3` they hold 1, 3, 6 and 6.
- **Hints:**
  - **Hint 1:** How many choices does the first position have? The second?
  - **Hint 2:** You do not need real items: only a `used` array and a `depth` number.
  - **Hint 3:** `explore(depth)`: add 1 to `calls`. If `depth === n` return. For each unused slot: mark it, `explore(depth + 1)`, unmark it.
- **Starter code:**

  ```js
  function orderingCalls(n) {
    // TODO: run the orderings recursion on n slots and count the calls
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Choose k Items

- **Difficulty:** Beginner
- **Concepts:** combinations, `start` index, stop at size `k`
- **Problem description:** A **combination** ignores order. Write `chooseK(items, k)` that returns every group of exactly `k` items. Items inside a group keep their list order.
- **Input:** `items`, an array of different values; `k`, a whole number.
- **Output:** An array of groups.
- **Constraints:** `0 <= k <= 8`, `0 <= items.length <= 10`. If `k` is larger than the list, the result is empty.
- **Example:**

  ```text
  Input:  chooseK([1, 2, 3, 4], 2)
  Output: [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
  Input:  chooseK([1, 2], 3)
  Output: []
  ```

- **Explanation:** Four items choose two in `4 × 3 / 2 = 6` ways. Two items can never fill a group of three.
- **Hints:**
  - **Hint 1:** What stops the recursion: the end of the list, or a full group?
  - **Hint 2:** After choosing the item at `index`, the next item must come from `index + 1` onwards.
  - **Hint 3:** `explore(start)`: if `path.length === k`, push a copy and return. For each `index` from `start`: push, `explore(index + 1)`, pop.
- **Starter code:**

  ```js
  function chooseK(items, k) {
    // TODO: return every group of k items, keeping list order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Words With Repeats Allowed

- **Difficulty:** Beginner
- **Concepts:** every level may pick any item, no `start`, no `used`
- **Problem description:** Write `wordsWithRepeats(letters, length)` that returns every word of the given length built from `letters`, where a letter may be used any number of times (a PIN code works this way). Try letters in list order at each position.
- **Input:** `letters`, an array of different one-character strings; `length`, the word length.
- **Output:** An array of strings.
- **Constraints:** `0 <= length <= 6`, `1 <= letters.length <= 4`.
- **Example:**

  ```text
  Input:  wordsWithRepeats(['a', 'b'], 2)
  Output: ['aa', 'ab', 'ba', 'bb']
  Input:  wordsWithRepeats(['x'], 0)
  Output: ['']
  ```

- **Explanation:** Two positions with two choices each give `2 × 2 = 4` words. A length of 0 gives the single empty word.
- **Hints:**
  - **Hint 1:** Compare with orderings: what changes if a letter can be used again?
  - **Hint 2:** Every call loops over **all** letters. No flags and no start index are needed.
  - **Hint 3:** `explore(text)`: if `text.length === length`, push `text` and return. For each letter: `explore(text + letter)`.
- **Starter code:**

  ```js
  function wordsWithRepeats(letters, length) {
    // TODO: return every word of the given length, letters may repeat
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Shared Pair List

- **Difficulty:** Beginner
- **Concepts:** the bug of storing `path` itself, copying
- **Problem description:** `pairsFromList(items)` should return every pair `[a, b]` of two different positions, earlier item first. The starter code runs without errors but returns a list of **empty** arrays. Find the bug and fix it.
- **Input:** `items`, an array.
- **Output:** An array of two-item arrays.
- **Constraints:** `0 <= items.length <= 10`.
- **Example:**

  ```text
  Input:  pairsFromList([1, 2, 3])
  Output: [[1, 2], [1, 3], [2, 3]]
  Input:  pairsFromList([5])
  Output: []
  ```

- **Explanation:** There are three pairs. Wrongly, the starter code returns `[[], [], []]`.
- **Hints:**
  - **Hint 1:** How many different arrays does `path` refer to during the whole run?
  - **Hint 2:** After the search ends, every `pop` has already emptied the one shared array.
  - **Hint 3:** Push a snapshot of the path (a new array with the same items) instead of the path.
- **Starter code:**

  ```js
  function pairsFromList(items) {
    const results = [];
    const path = [];
    function collectPairs(start) {
      if (path.length === 2) {
        results.push(path); // TODO: this line is the bug, fix it
        return;
      }
      for (let index = start; index < items.length; index += 1) {
        path.push(items[index]);
        collectPairs(index + 1);
        path.pop();
      }
    }
    collectPairs(0);
    return results;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Stuck Flags

- **Difficulty:** Beginner
- **Concepts:** the bug of a missing un-choose
- **Problem description:** `arrangeLetters(letters)` should return every arrangement of the letters as a string. The starter code returns only the **first** arrangement. Find the missing line and add it.
- **Input:** `letters`, an array of different one-character strings.
- **Output:** An array of strings, trying unused letters in list order.
- **Constraints:** `0 <= letters.length <= 6`.
- **Example:**

  ```text
  Input:  arrangeLetters(['a', 'b', 'c'])
  Output: ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
  Input:  arrangeLetters([])
  Output: ['']
  ```

- **Explanation:** Three letters give 6 arrangements. Without the fix, the flags stay `true` after the first branch finishes, so no other letter can ever be placed.
- **Hints:**
  - **Hint 1:** Look at what is changed before the recursive call. Is each change undone afterwards?
  - **Hint 2:** After `abc` is recorded, all three flags are still `true`, so the loop at the top level finds nothing to try.
  - **Hint 3:** Right after `placeLetter(...)` returns, set the flag of that letter back to `false`.
- **Starter code:**

  ```js
  function arrangeLetters(letters) {
    const results = [];
    const used = letters.map(() => false);
    function placeLetter(text) {
      if (text.length === letters.length) {
        results.push(text);
        return;
      }
      for (let index = 0; index < letters.length; index += 1) {
        if (used[index]) {
          continue;
        }
        used[index] = true;
        placeLetter(text + letters[index]);
        // TODO: one line is missing here
      }
    }
    placeLetter('');
    return results;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Phone Letter Combinations

- **Difficulty:** Beginner
- **Concepts:** one level per digit, several choices per level
- **Problem description:** On an old phone keypad, `2` shows `abc`, `3` shows `def`, `4` `ghi`, `5` `jkl`, `6` `mno`, `7` `pqrs`, `8` `tuv` and `9` `wxyz`. Write `phoneCombos(digits)` that returns every letter string the digit string could spell, one letter per digit, in keypad order.
- **Input:** `digits`, a string of the characters `2` to `9`.
- **Output:** An array of strings. An empty `digits` gives an empty array.
- **Constraints:** `0 <= digits.length <= 5`.
- **Example:**

  ```text
  Input:  phoneCombos('23')
  Output: ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']
  Input:  phoneCombos('')
  Output: []
  ```

- **Explanation:** `2` offers 3 letters and `3` offers 3 letters: `3 × 3 = 9` strings. With no digits there is nothing to spell, so the answer is an empty list (not a list holding an empty string).
- **Hints:**
  - **Hint 1:** What is one level of the tree here? It is one digit position.
  - **Hint 2:** Store the letters of each digit in an object, and loop over the letters of the current digit.
  - **Hint 3:** If `digits` is empty return `[]`. `explore(position, text)`: if `position === digits.length`, push `text` and return. For each letter of the current digit: `explore(position + 1, text + letter)`.
- **Starter code:**

  ```js
  function phoneCombos(digits) {
    const keypad = {
      2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl',
      6: 'mno', 7: 'pqrs', 8: 'tuv', 9: 'wxyz',
    };
    // TODO: return every letter string the digits could spell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Climbing Paths

- **Difficulty:** Beginner
- **Concepts:** steps of 1 or 2, listing routes, a bound on the choice
- **Problem description:** A staircase has `steps` steps. You climb 1 or 2 steps at a time. Write `climbRoutes(steps)` that returns every route as an array of step sizes that adds up to exactly `steps`. Try the 1-step move before the 2-step move.
- **Input:** `steps`, a whole number.
- **Output:** An array of routes.
- **Constraints:** `0 <= steps <= 10`. Zero steps has one route: the empty one.
- **Example:**

  ```text
  Input:  climbRoutes(3)
  Output: [[1, 1, 1], [1, 2], [2, 1]]
  Input:  climbRoutes(0)
  Output: [[]]
  ```

- **Explanation:** Three steps can be climbed as 1+1+1, 1+2 or 2+1. A move is only allowed if it does not go past the top.
- **Hints:**
  - **Hint 1:** A call knows how many steps are still left to climb.
  - **Hint 2:** A step size larger than what is left is hopeless, so skip it.
  - **Hint 3:** `explore(remaining)`: if `remaining === 0`, push a copy of the path and return. For each size in `[1, 2]`: skip it if it is larger than `remaining`; otherwise push it, `explore(remaining - size)`, pop.
- **Starter code:**

  ```js
  function climbRoutes(steps) {
    // TODO: return every route of 1- and 2-steps that adds up to steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: No Two Ones Together

- **Difficulty:** Beginner
- **Concepts:** the first prune, based on the last choice
- **Problem description:** Write `noTwoOnes(n)` that returns every binary string of length `n` in which two `1` characters are never next to each other. Add `'1'` only when the text does not already end with `'1'`, so bad strings are never built.
- **Input:** `n`, the length.
- **Output:** An array of strings, `'0'` tried before `'1'`.
- **Constraints:** `0 <= n <= 12`.
- **Example:**

  ```text
  Input:  noTwoOnes(3)
  Output: ['000', '001', '010', '100', '101']
  Input:  noTwoOnes(0)
  Output: ['']
  ```

- **Explanation:** The three strings `011`, `110` and `111` are missing because they contain `11`.
- **Hints:**
  - **Hint 1:** Which single check, made before adding a `'1'`, rules out every bad string?
  - **Hint 2:** Look at the last character of the text built so far (the empty text has none).
  - **Hint 3:** `explore(text)`: if `text.length === n`, push it and return. Always `explore(text + '0')`. Only if `text` does not end with `'1'`, also `explore(text + '1')`.
- **Starter code:**

  ```js
  function noTwoOnes(n) {
    // TODO: return the binary strings of length n with no two adjacent ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Best Total Within a Limit

- **Difficulty:** Beginner
- **Concepts:** keeping the best answer in a shared variable, pruning by a limit
- **Problem description:** A shopper has a spending `limit` and a list of `prices`. Write `bestTotalWithin(prices, limit)` that returns the **largest total** of any subset of prices that does not go over the limit. Keep the best total found so far in a variable shared by all calls, and never explore a subset that already exceeds the limit.
- **Input:** `prices`, an array of positive whole numbers; `limit`, a whole number `>= 0`.
- **Output:** The best total (0 if nothing fits).
- **Constraints:** `0 <= prices.length <= 18`.
- **Example:**

  ```text
  Input:  bestTotalWithin([4, 5, 7], 10)
  Output: 9
  Input:  bestTotalWithin([8, 9], 5)
  Output: 0
  ```

- **Explanation:** `4 + 5 = 9` is the best total that fits; `7` alone gives only 7, and `4 + 7 = 11` is over. Nothing fits in 5, so the empty subset (total 0) wins.
- **Hints:**
  - **Hint 1:** Every partial subset is itself a candidate answer, not only the finished ones.
  - **Hint 2:** Use a `start` index, and update `best` at the top of every call.
  - **Hint 3:** `explore(start, total)`: if `total > best`, set `best = total`. For each `index` from `start`: if `total + prices[index] <= limit`, call `explore(index + 1, total + prices[index])`. Return `best`.
- **Starter code:**

  ```js
  function bestTotalWithin(prices, limit) {
    // TODO: return the largest subset total that is at most limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Right and Down Paths

- **Difficulty:** Beginner
- **Concepts:** grid moves as choices, building a path string
- **Problem description:** A robot stands in the top-left cell of a grid with `rows` rows and `cols` columns and must reach the bottom-right cell, moving only **right** (`R`) or **down** (`D`). Write `rightDownPaths(rows, cols)` that returns every path as a string of moves, trying `R` before `D`.
- **Input:** `rows` and `cols`, whole numbers `>= 1`.
- **Output:** An array of strings. A one-cell grid has one path, the empty string.
- **Constraints:** `1 <= rows, cols <= 6`.
- **Example:**

  ```text
  Input:  rightDownPaths(2, 3)
  Output: ['RRD', 'RDR', 'DRR']
  Input:  rightDownPaths(1, 1)
  Output: ['']
  ```

- **Explanation:** A 2 by 3 grid needs two moves right and one move down, in any order: 3 paths.
- **Hints:**
  - **Hint 1:** The state is the robot's cell. When is the path complete?
  - **Hint 2:** A move is only possible if it stays inside the grid.
  - **Hint 3:** `walk(row, col, text)`: if the cell is the bottom-right one, push `text` and return. If `col + 1 < cols`, call `walk(row, col + 1, text + 'R')`. If `row + 1 < rows`, call `walk(row + 1, col, text + 'D')`.
- **Starter code:**

  ```js
  function rightDownPaths(rows, cols) {
    // TODO: return every R/D path from the top-left to the bottom-right cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Fill the Question Marks

- **Difficulty:** Beginner
- **Concepts:** choices only at some positions, other positions copied
- **Problem description:** A pattern is a string such as `'1?0?'`. Each `?` can be replaced by `'0'` or `'1'`; every other character stays as it is. Write `fillQuestionMarks(pattern)` that returns every string that can be made, trying `'0'` before `'1'`.
- **Input:** `pattern`, a string.
- **Output:** An array of strings.
- **Constraints:** `0 <= pattern.length <= 12`.
- **Example:**

  ```text
  Input:  fillQuestionMarks('1?0?')
  Output: ['1000', '1001', '1100', '1101']
  Input:  fillQuestionMarks('ab')
  Output: ['ab']
  ```

- **Explanation:** The two question marks give `2 × 2 = 4` strings. A pattern without question marks has exactly one result: itself.
- **Hints:**
  - **Hint 1:** At some positions there is nothing to decide.
  - **Hint 2:** The recursion walks the positions one by one; only a `?` makes two calls.
  - **Hint 3:** `explore(index, text)`: if `index === pattern.length`, push `text`. If `pattern[index]` is `'?'`, call `explore(index + 1, text + '0')` and then with `'1'`. Otherwise call `explore(index + 1, text + pattern[index])`.
- **Starter code:**

  ```js
  function fillQuestionMarks(pattern) {
    // TODO: return every string made by replacing each ? with 0 or 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Total of All Subset Totals

- **Difficulty:** Beginner
- **Concepts:** counting and summing without a results list, returning numbers
- **Problem description:** Write `sumOfSubsetTotals(numbers)` that adds up the total of **every** subset of `numbers` (the empty subset counts as 0). Do not build the subsets: carry the running total of the chosen items down the recursion, and let each call return the sum of what its two branches return.
- **Input:** `numbers`, an array of whole numbers (may be negative).
- **Output:** A number.
- **Constraints:** `0 <= numbers.length <= 16`.
- **Example:**

  ```text
  Input:  sumOfSubsetTotals([1, 2, 3])
  Output: 24
  Input:  sumOfSubsetTotals([])
  Output: 0
  ```

- **Explanation:** The eight subsets have totals `0, 1, 2, 3, 3, 4, 5, 6`, which add up to 24.
- **Hints:**
  - **Hint 1:** Each leaf of the skip-or-take tree is one subset, and its total is known there.
  - **Hint 2:** A leaf returns its total; a branching call returns the sum of its two children.
  - **Hint 3:** `explore(index, total)`: if `index === numbers.length`, return `total`. Otherwise return `explore(index + 1, total)` plus `explore(index + 1, total + numbers[index])`.
- **Starter code:**

  ```js
  function sumOfSubsetTotals(numbers) {
    // TODO: return the sum of the totals of all subsets
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Binary Strings With k Ones

- **Difficulty:** Beginner
- **Concepts:** pruning on a running count, remaining positions
- **Problem description:** Write `binaryWithKOnes(n, k)` that returns every binary string of length `n` with exactly `k` ones, `'0'` tried before `'1'`. Carry the number of ones so far, and stop a branch as soon as it has more than `k` ones, or cannot reach `k` ones even if every remaining position were `'1'`.
- **Input:** `n`, the length; `k`, the wanted number of ones.
- **Output:** An array of strings.
- **Constraints:** `0 <= n <= 12`, `0 <= k <= 12`.
- **Example:**

  ```text
  Input:  binaryWithKOnes(3, 2)
  Output: ['011', '101', '110']
  Input:  binaryWithKOnes(2, 3)
  Output: []
  ```

- **Explanation:** Three positions can hold two ones in 3 ways. Two positions can never hold three ones.
- **Hints:**
  - **Hint 1:** What two facts make a half-built string hopeless?
  - **Hint 2:** The number of positions still free is `n - text.length`.
  - **Hint 3:** `explore(text, ones)`: if `ones > k` or `ones + (n - text.length) < k`, return. If `text.length === n`, push `text` and return. Then `explore(text + '0', ones)` and `explore(text + '1', ones + 1)`.
- **Starter code:**

  ```js
  function binaryWithKOnes(n, k) {
    // TODO: return the binary strings of length n with exactly k ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Generate Balanced Parentheses

- **Difficulty:** Basic
- **Concepts:** two counters decide which choices are legal
- **Problem description:** Write `balancedParens(pairs)` that returns every string made of `pairs` opening and `pairs` closing parentheses in which each `)` closes an earlier `(`. Try `'('` before `')'`. Track how many of each have been used, and only make a legal choice.
- **Input:** `pairs`, a whole number.
- **Output:** An array of strings. Zero pairs give `['']`.
- **Constraints:** `0 <= pairs <= 8`.
- **Example:**

  ```text
  Input:  balancedParens(2)
  Output: ['(())', '()()']
  Input:  balancedParens(0)
  Output: ['']
  ```

- **Explanation:** `)(()` is not allowed because its first `)` has nothing to close. Only two arrangements of two pairs are balanced.
- **Hints:**
  - **Hint 1:** When is it legal to add `'('`? When is it legal to add `')'`?
  - **Hint 2:** You may open while fewer than `pairs` are open in total, and close while fewer closes than opens have been used.
  - **Hint 3:** `explore(text, opens, closes)`: if `text.length === 2 * pairs`, push `text` and return. If `opens < pairs`, `explore(text + '(', opens + 1, closes)`. If `closes < opens`, `explore(text + ')', opens, closes + 1)`.
- **Starter code:**

  ```js
  function balancedParens(pairs) {
    // TODO: return every balanced string of the given number of pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Combination Sum With Reuse

- **Difficulty:** Basic
- **Concepts:** `start` index kept (not `+ 1`), sorted input, `break` prune
- **Problem description:** Write `combinationSumReuse(candidates, target)` that returns every list of candidates that adds up to `target`, where a candidate may be used any number of times. Lists are in non-decreasing order, and the same multiset is listed once. Sort the candidates first so that a candidate that is too big lets you stop the loop.
- **Input:** `candidates`, an array of different positive whole numbers; `target`, a whole number `>= 1`.
- **Output:** An array of lists, in the order the search finds them.
- **Constraints:** `1 <= candidates.length <= 8`, `1 <= target <= 30`.
- **Example:**

  ```text
  Input:  combinationSumReuse([2, 3, 6, 7], 7)
  Output: [[2, 2, 3], [7]]
  Input:  combinationSumReuse([2], 1)
  Output: []
  ```

- **Explanation:** `2 + 2 + 3 = 7` and `7` itself work. Nothing in `[2]` adds to 1.
- **Hints:**
  - **Hint 1:** Compare with combinations: after choosing a number, may it be chosen again?
  - **Hint 2:** Recurse with the **same** `index` (not `index + 1`), so reuse is allowed but earlier numbers are never revisited.
  - **Hint 3:** Sort a copy. `explore(start, remaining)`: if `remaining === 0`, push a copy. For each `index` from `start`: if the number is bigger than `remaining`, `break`. Otherwise push it, `explore(index, remaining - number)`, pop.
- **Starter code:**

  ```js
  function combinationSumReuse(candidates, target) {
    // TODO: return every list of candidates (reuse allowed) that adds up to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Queen Conflict Check

- **Difficulty:** Basic
- **Concepts:** the safety test used by N-Queens, recursion over rows
- **Problem description:** A chess queen attacks along its row, its column and both diagonals. Queens are placed one per row. `columns[r]` is the column of the queen in row `r`, for rows `0` to `columns.length - 1`. Write `isSafeQueen(columns, column)` that says whether a new queen put in the **next** row (row `columns.length`) at `column` is attacked by any queen already placed. Write the check as a recursion over the earlier rows.
- **Input:** `columns`, an array of whole numbers; `column`, the column of the new queen.
- **Output:** `true` if no queen attacks it, otherwise `false`.
- **Constraints:** `0 <= columns.length <= 8`.
- **Example:**

  ```text
  Input:  isSafeQueen([1, 3], 0)
  Output: true
  Input:  isSafeQueen([1, 3], 2)
  Output: false
  ```

- **Explanation:** The new queen is in row 2. At column 2 it is one row and one column away from the queen at row 1, column 3: a diagonal. At column 0 it is 2 rows and 1 column from the queen at row 0, and 1 row and 3 columns from the queen at row 1: no attack.
- **Hints:**
  - **Hint 1:** Rows differ for every pair, so only columns and diagonals need checking.
  - **Hint 2:** Two queens share a diagonal when their row difference equals their column difference (ignore the sign).
  - **Hint 3:** `check(row)`: if `row < 0` return `true`. Let `rowGap = columns.length - row` and `columnGap = Math.abs(columns[row] - column)`. If `columnGap === 0` or `columnGap === rowGap` return `false`. Otherwise return `check(row - 1)`.
- **Starter code:**

  ```js
  function isSafeQueen(columns, column) {
    // TODO: return true when a queen in the next row at this column is not attacked
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Letter Case Variants

- **Difficulty:** Basic
- **Concepts:** a choice only at letters, digits pass through
- **Problem description:** Write `caseVariants(text)` that returns every string made by writing each **letter** of `text` in lower case or upper case. Digits stay as they are. At each letter, lower case is tried first. The input contains only lower-case letters and digits.
- **Input:** `text`, a string of characters `a` to `z` and `0` to `9`.
- **Output:** An array of strings.
- **Constraints:** `0 <= text.length <= 12`.
- **Example:**

  ```text
  Input:  caseVariants('a1b')
  Output: ['a1b', 'a1B', 'A1b', 'A1B']
  Input:  caseVariants('42')
  Output: ['42']
  ```

- **Explanation:** Two letters give `2 × 2 = 4` variants; the digit `1` never changes. A text of only digits has just one variant.
- **Hints:**
  - **Hint 1:** Which positions really offer a choice?
  - **Hint 2:** A character is a letter when it lies between `'a'` and `'z'`. Use `toUpperCase()` for the second choice.
  - **Hint 3:** `explore(index, built)`: if `index === text.length`, push `built`. If `text[index]` is a letter, call `explore(index + 1, built + text[index])` and `explore(index + 1, built + text[index].toUpperCase())`. Otherwise one call with the digit added.
- **Starter code:**

  ```js
  function caseVariants(text) {
    // TODO: return every lower/upper case variant of the letters in text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Count Sign Choices

- **Difficulty:** Basic
- **Concepts:** plus or minus per item, counting, running total
- **Problem description:** Write `countSignChoices(numbers, target)` that puts a `+` or a `-` in front of every number and counts how many of the `2^n` sign choices make the total equal `target`. Return the count. Do not list the choices.
- **Input:** `numbers`, an array of whole numbers `>= 0`; `target`, a whole number.
- **Output:** A number.
- **Constraints:** `0 <= numbers.length <= 16`.
- **Example:**

  ```text
  Input:  countSignChoices([1, 1, 1, 1, 1], 3)
  Output: 5
  Input:  countSignChoices([1], 2)
  Output: 0
  ```

- **Explanation:** To reach 3, exactly one of the five 1s must be negative (`4 - 1 = 3`), and there are 5 positions for it. A single `1` can only give `+1` or `-1`.
- **Hints:**
  - **Hint 1:** Each item has exactly two branches, and both always happen.
  - **Hint 2:** Pass the running total instead of the remaining amount, or the remaining amount; both work.
  - **Hint 3:** `count(index, total)`: if `index === numbers.length`, return `total === target ? 1 : 0`. Otherwise return `count(index + 1, total + numbers[index])` plus `count(index + 1, total - numbers[index])`.
- **Starter code:**

  ```js
  function countSignChoices(numbers, target) {
    // TODO: count the + / - choices whose total equals target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Calls With and Without a Prune

- **Difficulty:** Basic
- **Concepts:** measuring what a prune saves, comparing two versions
- **Problem description:** Take the skip-or-take recursion over `prices`, carrying the total of the taken items. Write `pruneSavings(prices, limit)` that runs it twice and returns how many calls it makes **without** a prune and **with** a prune. The prune: do not take a price if it would push the total above `limit`. Count every call, root included. Both versions walk the prices in the same way; only the prune differs.
- **Input:** `prices`, an array of positive whole numbers; `limit`, a whole number `>= 0`.
- **Output:** `{ withoutPrune, withPrune }`.
- **Constraints:** `0 <= prices.length <= 14`.
- **Example:**

  ```text
  Input:  pruneSavings([5, 6, 7], 8)
  Output: { withoutPrune: 15, withPrune: 10 }
  Input:  pruneSavings([], 5)
  Output: { withoutPrune: 1, withPrune: 1 }
  ```

- **Explanation:** Three prices make a full tree of `1 + 2 + 4 + 8 = 15` calls. With a limit of 8, taking `5` and then `6` (11) is cut off, and so are other branches, leaving 10 calls.
- **Hints:**
  - **Hint 1:** Write one counting function that takes a flag saying whether to prune.
  - **Hint 2:** Increase the counter on the first line of every call, then decide about the branches.
  - **Hint 3:** `explore(index, total)`: `calls += 1`; if `index === prices.length` return. Always call `explore(index + 1, total)`. For the take branch, skip it when `usePrune` is true and `total + prices[index] > limit`.
- **Starter code:**

  ```js
  function pruneSavings(prices, limit) {
    // TODO: return the call counts without and with the prune
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Dice Sequences

- **Difficulty:** Basic
- **Concepts:** pruning by what remains, early rejection
- **Problem description:** You throw a die `rolls` times (faces 1 to 6). Write `diceSequences(rolls, target)` that returns every sequence of throws whose faces add up to `target`, in increasing order (a `1` is tried before a `2`). Reject a branch at once when the amount still needed cannot be made with the throws left: it must be between `1 × left` and `6 × left`.
- **Input:** `rolls`, the number of throws; `target`, the wanted total.
- **Output:** An array of arrays.
- **Constraints:** `0 <= rolls <= 5`, `0 <= target <= 40`.
- **Example:**

  ```text
  Input:  diceSequences(2, 7)
  Output: [[1, 6], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1]]
  Input:  diceSequences(1, 7)
  Output: []
  ```

- **Explanation:** Two dice can make 7 in six ordered ways. One die never shows 7.
- **Hints:**
  - **Hint 1:** After a few throws, what does a call know about the future?
  - **Hint 2:** With `left` throws to go and `remaining` still needed, the case `remaining < left` or `remaining > 6 * left` can never succeed.
  - **Hint 3:** `explore(left, remaining)`: if `remaining < left` or `remaining > 6 * left` return (for `left = 0` this means `remaining` must be 0). If `left === 0`, push a copy and return. For each face 1 to 6: push, `explore(left - 1, remaining - face)`, pop.
- **Starter code:**

  ```js
  function diceSequences(rolls, target) {
    // TODO: return every sequence of rolls dice faces adding up to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Walk Through the Grid

- **Difficulty:** Basic
- **Concepts:** four directions, a visited grid, mark and unmark
- **Problem description:** A grid holds `0` for open cells and `1` for walls. A walker starts in the top-left cell and must reach the bottom-right cell, moving up, down, left or right, never entering a wall and never stepping on a cell it already used in the **current** path. Write `countGridWalks(grid)` that counts all such paths. If the start or the end is a wall the answer is 0.
- **Input:** `grid`, a non-empty rectangular array of rows of `0`/`1`.
- **Output:** The number of different paths.
- **Constraints:** At most 4 rows and 4 columns.
- **Example:**

  ```text
  Input:  countGridWalks([[0, 0], [0, 0]])
  Output: 2
  Input:  countGridWalks([[0, 1], [0, 0]])
  Output: 1
  ```

- **Explanation:** In a 2 by 2 grid the walker can go right then down, or down then right. In the second grid the wall blocks the top route.
- **Hints:**
  - **Hint 1:** A cell may be used again in a **different** path, so marks must be removed again.
  - **Hint 2:** Reject a cell that is outside the grid, a wall or already marked, before anything else.
  - **Hint 3:** `walk(row, col)`: if the cell is rejected return 0. If it is the bottom-right cell return 1. Mark it, add up `walk` for the four neighbours, unmark it, and return the sum.
- **Starter code:**

  ```js
  function countGridWalks(grid) {
    // TODO: count the paths from the top-left to the bottom-right cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Down-Right Paths With Walls

- **Difficulty:** Basic
- **Concepts:** counting paths around blocked cells, rejecting at the border
- **Problem description:** Like Problem 17, a robot goes from the top-left to the bottom-right of a grid moving only right or down, but now some cells are walls (`1`; open cells are `0`). Write `countPathsAroundWalls(grid)` that counts the paths. Use plain recursion that returns a number; do not list the paths.
- **Input:** `grid`, a non-empty rectangular array of rows of `0`/`1`.
- **Output:** The number of paths (0 if the start or end is a wall).
- **Constraints:** At most 8 rows and 8 columns.
- **Example:**

  ```text
  Input:  countPathsAroundWalls([[0, 0, 0], [0, 1, 0], [0, 0, 0]])
  Output: 2
  Input:  countPathsAroundWalls([[1]])
  Output: 0
  ```

- **Explanation:** With the centre blocked, the robot can only go around the border, the top-right way or the bottom-left way.
- **Hints:**
  - **Hint 1:** What does a call return when it lands outside the grid or on a wall?
  - **Hint 2:** Because moves only go right and down, no cell is revisited, so nothing needs to be marked.
  - **Hint 3:** `paths(row, col)`: if outside or a wall return 0. If bottom-right return 1. Otherwise return `paths(row + 1, col) + paths(row, col + 1)`.
- **Starter code:**

  ```js
  function countPathsAroundWalls(grid) {
    // TODO: count right/down paths that avoid the walls
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Pick k Digits That Sum

- **Difficulty:** Basic
- **Concepts:** size limit and total together, sorted `break` prune
- **Problem description:** Write `kDigitsThatSum(k, total)` that returns every group of exactly `k` **different** digits from 1 to 9 that adds up to `total`. Digits inside a group increase, and groups are listed in the order found by trying smaller digits first. Stop a loop when a digit is larger than what is still needed.
- **Input:** `k`, the group size; `total`, the wanted sum.
- **Output:** An array of groups.
- **Constraints:** `0 <= k <= 9`, `0 <= total <= 45`.
- **Example:**

  ```text
  Input:  kDigitsThatSum(3, 9)
  Output: [[1, 2, 6], [1, 3, 5], [2, 3, 4]]
  Input:  kDigitsThatSum(4, 1)
  Output: []
  ```

- **Explanation:** Three different digits adding to 9 are exactly those three groups. Four different digits add up to at least `1 + 2 + 3 + 4 = 10`.
- **Hints:**
  - **Hint 1:** This is a combination search over the digits `1..9`, with two stopping conditions.
  - **Hint 2:** The group is complete at size `k`; it counts only if nothing remains to be added.
  - **Hint 3:** `explore(start, remaining)`: if `path.length === k`, push a copy when `remaining === 0`, then return. For each digit from `start` to 9: if `digit > remaining`, `break`. Otherwise push it, `explore(digit + 1, remaining - digit)`, pop.
- **Starter code:**

  ```js
  function kDigitsThatSum(k, total) {
    // TODO: return the groups of k different digits (1 to 9) that add up to total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Subsets With Repeated Values

- **Difficulty:** Intermediate
- **Concepts:** skipping equal neighbours at one level, sort first
- **Problem description:** The list `items` may contain equal values. Write `uniqueSubsets(items)` that returns every subset **once** (two subsets with the same values count as the same). Sort a copy of the list first, then build the subsets with a `start` index, recording the path at the start of every call. Inside one loop, skip a value that equals the value just before it, unless it is the first item that loop looks at.
- **Input:** `items`, an array of whole numbers (repeats allowed).
- **Output:** An array of subsets, in non-decreasing order inside each subset, in the order the search finds them.
- **Constraints:** `0 <= items.length <= 12`.
- **Example:**

  ```text
  Input:  uniqueSubsets([1, 2, 2])
  Output: [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
  Input:  uniqueSubsets([2, 2])
  Output: [[], [2], [2, 2]]
  ```

- **Explanation:** Treating the two 2s as different would give `[2]` and `[2, 2]` twice. Skipping the second 2 at the same level removes the copies, but the second 2 is still allowed one level deeper (`[2, 2]`).
- **Hints:**
  - **Hint 1:** Where do the copies come from? From choosing a different equal value as the same position of the path.
  - **Hint 2:** The rule is about one loop: `index > start` and `sorted[index] === sorted[index - 1]`.
  - **Hint 3:** Sort a copy. `explore(start)`: push a copy of `path`. For each `index` from `start`: if `index > start` and the value equals the previous one, `continue`. Otherwise push, `explore(index + 1)`, pop.
- **Starter code:**

  ```js
  function uniqueSubsets(items) {
    // TODO: return each distinct subset once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Orderings With Repeated Values

- **Difficulty:** Intermediate
- **Concepts:** duplicate rule with `used` flags
- **Problem description:** Write `uniqueOrderings(items)` that returns every different ordering of a list that may contain equal values, each once. Sort a copy first. In the loop, skip an item when it equals the item before it in the sorted list **and that earlier item is not currently used** (otherwise equal items would take turns in the same position).
- **Input:** `items`, an array of whole numbers.
- **Output:** An array of orderings.
- **Constraints:** `0 <= items.length <= 8`.
- **Example:**

  ```text
  Input:  uniqueOrderings([1, 1, 2])
  Output: [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
  Input:  uniqueOrderings([])
  Output: [[]]
  ```

- **Explanation:** `1, 1, 2` has `3! = 6` orderings of positions, but the two 1s are interchangeable, so only `6 / 2 = 3` differ.
- **Hints:**
  - **Hint 1:** Copies appear when equal values can fill the same position in either order.
  - **Hint 2:** Force equal values to be used left to right: the second 1 may only be chosen once the first 1 is already on the path.
  - **Hint 3:** `explore()`: if the path is full, push a copy. For each `index`: skip if `used[index]`; skip if `index > 0`, `sorted[index] === sorted[index - 1]` and `!used[index - 1]`. Otherwise mark, push, `explore()`, pop, unmark.
- **Starter code:**

  ```js
  function uniqueOrderings(items) {
    // TODO: return each different ordering once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Combination Sum Using Each Once

- **Difficulty:** Intermediate
- **Concepts:** duplicates plus a one-use rule, sorted prune
- **Problem description:** Write `combinationSumOnce(numbers, target)` that returns every group of numbers that adds up to `target`, where each **position** of the list may be used at most once, but the list can hold equal values. The same group of values is listed once. Sort a copy, skip duplicate values at a level, and stop a loop when a number exceeds what remains.
- **Input:** `numbers`, an array of positive whole numbers; `target`, a whole number `>= 1`.
- **Output:** An array of groups in non-decreasing order, in the order found.
- **Constraints:** `1 <= numbers.length <= 14`.
- **Example:**

  ```text
  Input:  combinationSumOnce([10, 1, 2, 7, 6, 1, 5], 8)
  Output: [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
  Input:  combinationSumOnce([2, 5], 1)
  Output: []
  ```

- **Explanation:** The two 1s let `[1, 1, 6]` exist, but `[1, 7]` must appear only once even though either 1 could be used.
- **Hints:**
  - **Hint 1:** Combine two earlier ideas: no reuse (`index + 1`) and the duplicate rule at one level.
  - **Hint 2:** After sorting, equal values sit next to each other.
  - **Hint 3:** `explore(start, remaining)`: if `remaining === 0`, push a copy and return. For each `index` from `start`: skip if `index > start` and equal to the previous value; `break` if the value is bigger than `remaining`; otherwise push, `explore(index + 1, remaining - value)`, pop.
- **Starter code:**

  ```js
  function combinationSumOnce(numbers, target) {
    // TODO: return each group (each position used at most once) that adds up to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Palindrome Cuts

- **Difficulty:** Intermediate
- **Concepts:** choosing where to cut a string, checking pieces
- **Problem description:** A **palindrome** reads the same forwards and backwards. Write `palindromeCuts(text)` that returns every way to cut `text` into pieces so that **every piece is a palindrome**. Try shorter first pieces before longer ones. Write the palindrome check as a recursive helper that compares the outer two characters and moves inwards.
- **Input:** `text`, a string of lower-case letters.
- **Output:** An array of cuttings, each an array of strings.
- **Constraints:** `0 <= text.length <= 12`. The empty text has one cutting, the empty one.
- **Example:**

  ```text
  Input:  palindromeCuts('aab')
  Output: [['a', 'a', 'b'], ['aa', 'b']]
  Input:  palindromeCuts('')
  Output: [[]]
  ```

- **Explanation:** `a|a|b` and `aa|b` use only palindromes. `ab` is not a palindrome, so `a|ab` is not allowed.
- **Hints:**
  - **Hint 1:** One choice is "where does the next piece end".
  - **Hint 2:** Check the piece before recursing: a bad piece prunes everything that would follow it.
  - **Hint 3:** `explore(start)`: if `start === text.length`, push a copy of the pieces. For each `end` from `start + 1` to `text.length`: `piece = text.slice(start, end)`; if it is a palindrome, push it, `explore(end)`, pop.
- **Starter code:**

  ```js
  function palindromeCuts(text) {
    // TODO: return every way to cut text into palindromes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Count the Queens Layouts

- **Difficulty:** Intermediate
- **Concepts:** N-Queens counting, column and diagonal prunes
- **Problem description:** Place `n` queens on an `n` by `n` board so that no two attack each other (same row, column or diagonal). Write `countQueens(n)` that returns the number of different layouts. Place one queen per row, row by row, and remember which columns and which diagonals are taken, in sets, so that the safety check is a quick lookup.
- **Input:** `n`, the board size.
- **Output:** The number of layouts. The board of size 0 has one layout, the empty one.
- **Constraints:** `0 <= n <= 8`.
- **Example:**

  ```text
  Input:  countQueens(4)
  Output: 2
  Input:  countQueens(3)
  Output: 0
  ```

- **Explanation:** Four queens fit in exactly two layouts (mirror images). Three queens cannot be placed safely.
- **Hints:**
  - **Hint 1:** One choice is the column of the queen in the current row.
  - **Hint 2:** Cells on one diagonal share `row - column`; cells on the other share `row + column`.
  - **Hint 3:** `place(row)`: if `row === n` return 1. For each column: if the column, `row - column` or `row + column` is in its set, skip it. Otherwise add all three to the sets, add `place(row + 1)` to a total, then remove all three. Return the total.
- **Starter code:**

  ```js
  function countQueens(n) {
    // TODO: count the ways to place n non-attacking queens
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Word Path in the Grid

- **Difficulty:** Intermediate
- **Concepts:** returning the path found, mark and un-mark, early exit
- **Problem description:** A grid of letters is given as an array of strings. A word is **in the grid** if its letters can be read along a path of neighbouring cells (up, right, down or left), using each cell at most once. Write `findWordPath(grid, word)` that returns the path as an array of `[row, col]` pairs, one per letter, or `null` if the word is not in the grid. Try the start cells row by row, and the directions in the order up, right, down, left.
- **Input:** `grid`, an array of equal-length strings; `word`, a non-empty string.
- **Output:** An array of `[row, col]` pairs, or `null`.
- **Constraints:** Grid at most 5 by 5; `1 <= word.length <= 10`.
- **Example:**

  ```text
  Input:  findWordPath(['ABCE', 'SFCS', 'ADEE'], 'ABCCED')
  Output: [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2], [2, 1]]
  Input:  findWordPath(['AB'], 'ABA')
  Output: null
  ```

- **Explanation:** The first word follows A, B, C across the top row, down to the second C, then E and D. In the second example the only A next to B is already used.
- **Hints:**
  - **Hint 1:** The search state is the cell and how many letters are matched.
  - **Hint 2:** Return `true` as soon as the last letter matches, and leave the path as it is; undo the path only when a branch fails.
  - **Hint 3:** `search(row, col, index)`: reject if outside, visited, or the letter differs from `word[index]`. Mark, push the cell. If `index` is the last, return `true`. Try the four neighbours with `index + 1`; if one returns `true`, return `true`. Otherwise pop and unmark, and return `false`. Call it for every start cell.
- **Starter code:**

  ```js
  function findWordPath(grid, word) {
    // TODO: return the cells of a path spelling word, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Restore IP Addresses

- **Difficulty:** Intermediate
- **Concepts:** segment limits as prunes, cutting a string into exactly four parts
- **Problem description:** An IP address has four numbers separated by dots, each from 0 to 255 and written without leading zeros (`0` is fine, `01` is not). Write `restoreIps(digits)` that returns every valid address that can be made by putting three dots into the digit string (no digit is removed or reordered). Try shorter segments first.
- **Input:** `digits`, a string of the characters `0` to `9`.
- **Output:** An array of strings.
- **Constraints:** `0 <= digits.length <= 12`.
- **Example:**

  ```text
  Input:  restoreIps('25525511135')
  Output: ['255.255.11.135', '255.255.111.35']
  Input:  restoreIps('111')
  Output: []
  ```

- **Explanation:** Four segments need at least 4 digits. The first example has only two valid cuts: `255.255.111.35` and `255.255.11.135`; other cuts make a number above 255.
- **Hints:**
  - **Hint 1:** A choice is the length (1, 2 or 3) of the next segment.
  - **Hint 2:** Reject a segment with a leading zero (unless it is just `'0'`) or a value above 255.
  - **Hint 3:** `explore(start)`: if there are 4 segments, record the address only when `start` is the end of the text; return either way. For each length 1 to 3 that fits in the text: check the segment, push it, `explore(start + length)`, pop. Join the segments with `'.'`.
- **Starter code:**

  ```js
  function restoreIps(digits) {
    // TODO: return every valid IP address made from the digits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Count Tile Sequences

- **Difficulty:** Intermediate
- **Concepts:** counting distinct sequences from a multiset, letter counts as state
- **Problem description:** A game has letter tiles, some repeated. Write `countTileSequences(tiles)` that returns how many different **non-empty** sequences of letters can be made using each tile at most once (`'AAB'` can make `'AB'`, `'BA'`, `'AA'`, ...). Equal sequences count once, so do not list them; instead branch on the **letter** (not the tile), using a count of how many tiles of each letter remain.
- **Input:** `tiles`, a string of upper-case letters.
- **Output:** A number.
- **Constraints:** `0 <= tiles.length <= 9`.
- **Example:**

  ```text
  Input:  countTileSequences('AAB')
  Output: 8
  Input:  countTileSequences('')
  Output: 0
  ```

- **Explanation:** The sequences are `A, B, AA, AB, BA, AAB, ABA, BAA`: 8. No tiles make no sequence.
- **Hints:**
  - **Hint 1:** Every time a letter is appended, a new distinct sequence has been formed.
  - **Hint 2:** Store the number of tiles left for each letter in an object. Choosing a letter reduces its count; un-choosing restores it.
  - **Hint 3:** `explore()`: `total = 0`. For each letter whose count is above 0: decrease the count, `total += 1 + explore()`, increase the count. Return `total`.
- **Starter code:**

  ```js
  function countTileSequences(tiles) {
    // TODO: count the distinct non-empty sequences
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Split Into Dictionary Words

- **Difficulty:** Intermediate
- **Concepts:** listing every way to cut text into words, checking a prefix before recursing
- **Problem description:** Write `splitIntoWords(text, dictionary)` that returns every sentence made by cutting `text` into words that are all in `dictionary`, joined with single spaces. A word may be used more than once. Try shorter first words before longer ones.
- **Input:** `text`, a non-empty string; `dictionary`, an array of strings.
- **Output:** An array of sentences (empty if there is no way).
- **Constraints:** `1 <= text.length <= 20`.
- **Example:**

  ```text
  Input:  splitIntoWords('catsanddog', ['cat', 'cats', 'and', 'sand', 'dog'])
  Output: ['cat sand dog', 'cats and dog']
  Input:  splitIntoWords('ab', ['a'])
  Output: []
  ```

- **Explanation:** `cat|sand|dog` and `cats|and|dog` use only dictionary words. In the second example `b` is not a word, so the search always fails.
- **Hints:**
  - **Hint 1:** One choice is where the next word ends.
  - **Hint 2:** Check that the piece is in the dictionary before recursing. A `Set` makes the check quick.
  - **Hint 3:** `explore(start)`: if `start === text.length`, push the words joined with a space. For each `end` from `start + 1` to the length: `piece = text.slice(start, end)`; if the set has it, push it, `explore(end)`, pop.
- **Starter code:**

  ```js
  function splitIntoWords(text, dictionary) {
    // TODO: return every sentence made only of dictionary words
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Walk Every Open Cell

- **Difficulty:** Intermediate
- **Concepts:** a walk that visits every open cell exactly once, counting with undo
- **Problem description:** In `grid`, `1` marks the start, `2` the end, `0` an empty cell and `-1` an obstacle. Write `countFullWalks(grid)` that counts the walks from the start to the end moving up, down, left or right that step on **every** non-obstacle cell exactly once (the start and the end included). The walk must end on the end cell only after all other cells are used.
- **Input:** `grid`, a rectangular array with exactly one `1` and one `2`.
- **Output:** The number of such walks.
- **Constraints:** At most 4 rows and 4 columns.
- **Example:**

  ```text
  Input:  countFullWalks([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]])
  Output: 2
  Input:  countFullWalks([[0, 1], [2, 0]])
  Output: 0
  ```

- **Explanation:** In the second grid the start and the end touch only diagonally. A walk goes through the top-left cell or through the bottom-right cell, and either way leaves the other open cell unused.
- **Hints:**
  - **Hint 1:** First count the cells you must cover and find the start.
  - **Hint 2:** Reaching the end counts only when the number of cells visited equals the number to cover.
  - **Hint 3:** `walk(row, col, visitedCount)`: return 0 if outside, an obstacle or visited. If the cell is `2`, return 1 when `visitedCount + 1 === needed`, else 0. Mark it, add `walk` for the four neighbours with `visitedCount + 1`, unmark it, return the sum.
- **Starter code:**

  ```js
  function countFullWalks(grid) {
    // TODO: count the walks that cover every non-obstacle cell exactly once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: First Queens Layout

- **Difficulty:** Medium
- **Concepts:** find one and stop, returning the board
- **Problem description:** Write `firstQueens(n)` that returns the **first** safe placement of `n` queens found by placing one queen per row from row 0, trying columns from left to right. Return it as an array where item `r` is the column of the queen in row `r`, or `null` if no layout exists. The search must stop at the first complete layout, not count all of them.
- **Input:** `n`, the board size.
- **Output:** An array of `n` columns, or `null`.
- **Constraints:** `1 <= n <= 8`.
- **Example:**

  ```text
  Input:  firstQueens(4)
  Output: [1, 3, 0, 2]
  Input:  firstQueens(3)
  Output: null
  ```

- **Explanation:** `[1, 3, 0, 2]` is the first safe layout in column order, found after trying column 0 for row 0 and failing. Three queens have no safe layout.
- **Hints:**
  - **Hint 1:** Make the recursion return `true` or `false`, so success can travel up.
  - **Hint 2:** Keep the array of columns of the queens placed so far; its length is the current row.
  - **Hint 3:** `place(row)`: if `row === n` return `true`. For each column: if it is safe (no earlier queen shares the column or a diagonal), push it; if `place(row + 1)` returns `true`, return `true`; otherwise pop. Return `false` after the loop.
- **Starter code:**

  ```js
  function firstQueens(n) {
    // TODO: return the columns of the first safe layout, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Equal Sum Groups

- **Difficulty:** Medium
- **Concepts:** assigning items to buckets, pruning, symmetry
- **Problem description:** Write `canSplitEqualGroups(numbers, groups)` that says whether all the numbers can be divided into exactly `groups` groups (each number in exactly one group) so that every group has the same total. Place numbers one at a time into a bucket. To keep the search small: stop at once if the grand total does not divide evenly, never let a bucket go over the target, and try each **distinct** bucket total only once per number.
- **Input:** `numbers`, an array of positive whole numbers; `groups`, a whole number `>= 1`.
- **Output:** `true` or `false`.
- **Constraints:** `1 <= numbers.length <= 16`.
- **Example:**

  ```text
  Input:  canSplitEqualGroups([4, 3, 2, 3, 5, 2, 1], 4)
  Output: true
  Input:  canSplitEqualGroups([1, 2, 3, 4], 3)
  Output: false
  ```

- **Explanation:** The total 20 splits into four groups of 5: `[5]`, `[1, 4]`, `[2, 3]`, `[2, 3]`. In the second example 10 cannot be divided by 3.
- **Hints:**
  - **Hint 1:** Compute the target per group first; if it is not a whole number, answer `false`.
  - **Hint 2:** Sort the numbers from largest to smallest, so big numbers fail early. Two buckets with the same current total lead to the same future, so try only one of them.
  - **Hint 3:** `place(index)`: if `index === numbers.length` return `true`. For each bucket: skip it if adding the number exceeds the target, or if another bucket tried in this call has the same total. Add, `place(index + 1)` (return `true` if it does), subtract. Return `false`.
- **Starter code:**

  ```js
  function canSplitEqualGroups(numbers, groups) {
    // TODO: return true when the numbers split into equal-sum groups
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Most Unique Pieces

- **Difficulty:** Medium
- **Concepts:** best answer with a set of used pieces, pruning by the best so far
- **Problem description:** Write `maxUniqueSplit(text)` that cuts `text` into non-empty pieces, joined back in order, so that **all pieces are different**, and returns the largest possible number of pieces. Keep a `Set` of the pieces used on the current path, and a shared `best`. Abandon a branch when even making every remaining character its own piece could not beat `best`.
- **Input:** `text`, a non-empty string.
- **Output:** The largest number of different pieces.
- **Constraints:** `1 <= text.length <= 16`.
- **Example:**

  ```text
  Input:  maxUniqueSplit('ababccc')
  Output: 5
  Input:  maxUniqueSplit('aa')
  Output: 1
  ```

- **Explanation:** `a|b|ab|c|cc` has 5 different pieces. For `aa`, the split `a|a` repeats `a`, so only the whole text works.
- **Hints:**
  - **Hint 1:** One choice is where the current piece ends. A piece already in the set is not allowed.
  - **Hint 2:** After the cut, the best possible total is `count + (number of characters left)`.
  - **Hint 3:** `explore(start, count)`: if `count + (text.length - start) <= best` return. If `start === text.length`, set `best = count` and return. For each `end`: if the piece is not in the set, add it, `explore(end, count + 1)`, delete it.
- **Starter code:**

  ```js
  function maxUniqueSplit(text) {
    // TODO: return the largest number of pairwise different pieces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Beautiful Arrangements

- **Difficulty:** Medium
- **Concepts:** pruning a permutation by a rule, counting
- **Problem description:** An arrangement of the numbers `1` to `n` is **beautiful** if for every position `i` (counting from 1) the number placed there divides `i` or is divisible by `i`. Write `countBeautiful(n)` that counts the beautiful arrangements. Fill positions from 1 upwards, trying each unused number, and only place a number that obeys the rule.
- **Input:** `n`, a whole number.
- **Output:** The count.
- **Constraints:** `1 <= n <= 10`.
- **Example:**

  ```text
  Input:  countBeautiful(2)
  Output: 2
  Input:  countBeautiful(4)
  Output: 8
  ```

- **Explanation:** For `n = 2`, `[1, 2]` and `[2, 1]` both work (2 is divisible by 1, 2 divides 2, and 1 divides 2). Larger `n` cut many orderings with the rule.
- **Hints:**
  - **Hint 1:** This is the orderings template, with an extra test before choosing.
  - **Hint 2:** The test for number `value` at position `position` is `value % position === 0 || position % value === 0`.
  - **Hint 3:** `place(position)`: if `position > n` return 1. For each unused `value` from 1 to `n` that passes the test: mark it, add `place(position + 1)` to a total, unmark it. Return the total.
- **Starter code:**

  ```js
  function countBeautiful(n) {
    // TODO: count the arrangements where each number divides, or is divided by, its position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Digits to Target Expressions

- **Difficulty:** Medium
- **Concepts:** operators between digits, carrying the last term for multiplication
- **Problem description:** Given a string of digits, insert `+`, `-` or `*` between some digits (or none, to join digits into a longer number) so that the expression equals `target`. Write `expressionsToTarget(digits, target)` that returns every such expression as a string. Numbers may not have leading zeros (`'05'` is not allowed, `'0'` is). Multiplication binds tighter than `+` and `-`. Try shorter numbers first, and the operators in the order `+`, `-`, `*`.
- **Input:** `digits`, a non-empty string of digits; `target`, a whole number.
- **Output:** An array of expression strings.
- **Constraints:** `1 <= digits.length <= 6`.
- **Example:**

  ```text
  Input:  expressionsToTarget('123', 6)
  Output: ['1+2+3', '1*2*3']
  Input:  expressionsToTarget('105', 5)
  Output: ['1*0+5', '10-5']
  ```

- **Explanation:** Both of `1+2+3` and `1*2*3` equal 6. For `105`, `1*0+5` is 5 and `10-5` is 5; `1+05` is rejected because of the leading zero.
- **Hints:**
  - **Hint 1:** Evaluating the text afterwards is hard; keep the value as you go.
  - **Hint 2:** To apply `*`, undo the last term that was added and add the product instead: `value - last + last * number`.
  - **Hint 3:** `explore(start, text, value, last)`: if `start` is the end, record `text` when `value === target`. For each `end`: take the number; stop if it has a leading zero and more than one digit. The first number has no operator. Otherwise try `+` (`value + n`, `last = n`), `-` (`value - n`, `last = -n`) and `*` (`value - last + last * n`, `last = last * n`).
- **Starter code:**

  ```js
  function expressionsToTarget(digits, target) {
    // TODO: return every expression of the digits that evaluates to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: The k-th Ordering Without Listing

- **Difficulty:** Medium
- **Concepts:** skipping whole branches by counting them, factorials
- **Problem description:** The orderings of the numbers `1` to `n` can be listed in increasing order (`123`, `132`, `213`, ...). Write `kthOrdering(n, k)` that returns the `k`-th ordering (counting from 1) as a string of digits, **without** generating the others. At each position, count how many orderings start with each unused digit (that is `(remaining - 1)!`), skip whole digits whose block lies before `k`, and descend into the block that contains `k`.
- **Input:** `n`, the number of digits; `k`, the position in the list.
- **Output:** A string of `n` digits.
- **Constraints:** `1 <= n <= 8`, `1 <= k <= n!`.
- **Example:**

  ```text
  Input:  kthOrdering(3, 3)
  Output: '213'
  Input:  kthOrdering(4, 9)
  Output: '2314'
  ```

- **Explanation:** For `n = 3` each first digit owns `2! = 2` orderings: `1` owns the 1st and 2nd, `2` owns the 3rd and 4th, so the 3rd starts with `2`, and it is the first ordering of `1, 3` after that: `213`.
- **Hints:**
  - **Hint 1:** How many orderings start with a given digit once `m` digits are still free?
  - **Hint 2:** If `k` is larger than that block size, subtract the block size from `k` and try the next digit.
  - **Hint 3:** `build(text)`: if `text.length === n` return `text`. `block = factorial(n - text.length - 1)`. For each unused digit: if `k > block`, `k -= block` and continue. Otherwise mark it and return `build(text + digit)`. A recursive `factorial` is a good helper.
- **Starter code:**

  ```js
  function kthOrdering(n, k) {
    // TODO: return the k-th ordering of 1..n without listing the others
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Color the Map

- **Difficulty:** Medium
- **Concepts:** constraint search on a graph, assigning one choice per node
- **Problem description:** Regions of a map are numbered `0` to `n - 1`, and `neighbors[i]` lists the regions that share a border with region `i` (borders are two-way). Write `colorTheMap(neighbors, colors)` that gives every region one of `colors` colors (numbered `0` upwards) so that neighbouring regions never share a color. Assign regions in numeric order, trying colors from 0 upwards, and return the **first** coloring found as an array (item `i` is the color of region `i`), or `null` if none exists.
- **Input:** `neighbors`, an array of arrays of region numbers; `colors`, a whole number `>= 1`.
- **Output:** An array of colors, or `null`.
- **Constraints:** `0 <= neighbors.length <= 10`.
- **Example:**

  ```text
  Input:  colorTheMap([[1, 2], [0, 2], [0, 1]], 3)
  Output: [0, 1, 2]
  Input:  colorTheMap([[1, 2], [0, 2], [0, 1]], 2)
  Output: null
  ```

- **Explanation:** Three regions that all touch each other need three colors. With two colors, region 2 would share a color with region 0 or 1.
- **Hints:**
  - **Hint 1:** One level of the tree is one region; a choice is a color.
  - **Hint 2:** A color is allowed if none of the region's neighbours already has it. Use `-1` for "not colored yet".
  - **Hint 3:** `assign(region)`: if `region === neighbors.length` return `true`. For each color not used by a neighbour: set it, and if `assign(region + 1)` returns `true`, return `true`; otherwise reset it to `-1`. After the loop return `false`.
- **Starter code:**

  ```js
  function colorTheMap(neighbors, colors) {
    // TODO: return the first valid coloring, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Count Room Tours

- **Difficulty:** Medium
- **Concepts:** visiting every node exactly once, counting with undo
- **Problem description:** A museum has rooms `0` to `n - 1`, and `doors[i]` lists the rooms that room `i` has a door to (doors work both ways). A **tour** starts in any room and walks through doors so that every room is visited **exactly once**. Write `countRoomTours(doors)` that counts the tours. A tour and the same rooms in the reverse order are counted separately, and tours that start in different rooms are different.
- **Input:** `doors`, an array of arrays of room numbers.
- **Output:** The number of tours.
- **Constraints:** `0 <= doors.length <= 8`.
- **Example:**

  ```text
  Input:  countRoomTours([[1, 2], [0, 2], [0, 1]])
  Output: 6
  Input:  countRoomTours([[1], [0, 2], [1]])
  Output: 2
  ```

- **Explanation:** In a triangle of rooms, any order of the three rooms is a tour: `3! = 6`. In a corridor of three rooms only `0, 1, 2` and `2, 1, 0` work.
- **Hints:**
  - **Hint 1:** The state is the current room and how many rooms have been visited.
  - **Hint 2:** A tour is complete when the visited count equals the number of rooms.
  - **Hint 3:** `tour(room, count)`: if `count === n` return 1. `total = 0`. For each door to an unvisited room: mark it, `total += tour(next, count + 1)`, unmark it. Return `total`. Start from each room: mark it, add `tour(room, 1)`, unmark it. No rooms: 0.
- **Starter code:**

  ```js
  function countRoomTours(doors) {
    // TODO: count the walks that visit every room exactly once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Longest Unique Concatenation

- **Difficulty:** Medium
- **Concepts:** take or skip words under a constraint, a set of used letters
- **Problem description:** Choose some of the `words` (each at most once, in any subset) and join them. The joined text must not contain the same letter twice. Write `maxUniqueConcat(words)` that returns the **greatest possible length** of such a text. A word that repeats a letter inside itself can never be used.
- **Input:** `words`, an array of lower-case strings.
- **Output:** The greatest length (0 if no word can be used).
- **Constraints:** `0 <= words.length <= 16`.
- **Example:**

  ```text
  Input:  maxUniqueConcat(['un', 'iq', 'ue'])
  Output: 4
  Input:  maxUniqueConcat(['aa', 'bb'])
  Output: 0
  ```

- **Explanation:** `un` and `iq` together have four different letters; `ue` shares `u` with `un`, and with `iq` gives `ique`, also 4. In the second example both words repeat a letter.
- **Hints:**
  - **Hint 1:** Every word is either taken or skipped, like a subset.
  - **Hint 2:** A word can be taken only if its letters are different from each other and from the letters already used. Keep the used letters in a `Set` and remove them again after the branch.
  - **Hint 3:** `explore(index, length)`: if `index === words.length`, update `best` with `length` and return. Always `explore(index + 1, length)`. If the word can be taken: add its letters, `explore(index + 1, length + word.length)`, remove its letters.
- **Starter code:**

  ```js
  function maxUniqueConcat(words) {
    // TODO: return the greatest length of a joined text with no repeated letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Maze Path With Backtracking

- **Difficulty:** Medium
- **Concepts:** a path built, undone and returned, find one and stop
- **Problem description:** A maze is an array of strings: `S` is the start, `E` the exit, `.` an open cell and `#` a wall. Write `solveMaze(maze)` that returns a path from `S` to `E` as an array of `[row, col]` cells (start and exit included), or `null` if there is none. Move through open cells up, down, left or right, trying the directions in the order **down, right, up, left**. The path is not required to be the shortest; return the first one found. Add a cell to the path when you enter it and remove it when the cell turns out to be a dead end.
- **Input:** `maze`, a rectangular array of strings with exactly one `S` and one `E`.
- **Output:** An array of `[row, col]` pairs, or `null`.
- **Constraints:** At most 8 rows and 8 columns.
- **Example:**

  ```text
  Input:  solveMaze(['S...', '.##.', '..#E'])
  Output: [[0, 0], [0, 1], [0, 2], [0, 3], [1, 3], [2, 3]]
  Input:  solveMaze(['S#E'])
  Output: null
  ```

- **Explanation:** The search first goes down the left side, finds a dead end at the bottom, and removes those cells from the path before it goes right along the top. The wall blocks the second maze completely.
- **Hints:**
  - **Hint 1:** The recursion returns `true` when the exit is reached and `false` when a cell leads nowhere.
  - **Hint 2:** Mark a cell as visited when you enter it, so the search never walks in circles. For a find-one search the marks do **not** need to be removed: a cell that failed once will fail again.
  - **Hint 3:** `search(row, col)`: return `false` if outside, a wall or visited. Mark it and push it. If it is `E`, return `true`. For each direction, if `search` returns `true`, return `true`. Pop the cell and return `false`.
- **Starter code:**

  ```js
  function solveMaze(maze) {
    // TODO: return a path from S to E as [row, col] pairs, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can write the subsets, combinations and permutations templates, including the `start` index and the `used` flags.
- [ ] I can say what is chosen, when the path is complete and when it is hopeless, for a new problem.
- [ ] I can explain why results store a copy of the path and why every choice needs its un-choose.
- [ ] I can add a prune, say why it is safe, and show what it saves by counting calls.
- [ ] I can skip duplicate values at one level after sorting.
- [ ] I can change a listing function into a counting function and into a find-one function.
- [ ] I can mark and unmark cells while searching a grid.
- [ ] I can estimate `2^n`, `n!` and `n choose k` before running a search.
- [ ] I can dry-run a backtracking function on paper and match it to the code.

## Solutions and Explanations

### Solution 01: Binary Strings of Length n

```js
const assert = require('node:assert/strict');

function binaryStringsOfLength(n) {
  const results = [];

  function explore(text) {
    if (text.length === n) {
      results.push(text);
      return;
    }
    explore(text + '0');
    explore(text + '1');
  }

  explore('');
  return results;
}

assert.deepEqual(binaryStringsOfLength(2), ['00', '01', '10', '11']);
assert.deepEqual(binaryStringsOfLength(0), ['']);
assert.deepEqual(binaryStringsOfLength(1), ['0', '1']);
assert.equal(binaryStringsOfLength(4).length, 16); // additional test: 2^4
console.log('Solution 01: all tests passed');
```

**Approach:** A string is finished when it has `n` characters; until then, each call branches into "add `0`" and "add `1`". Trying `'0'` first makes the results come out in increasing order. Strings are never changed in place (`text + '0'` makes a new string), so there is nothing to undo.

**Dry run (n = 2):**

| Step | text | action |
|---|---|---|
| `explore('')` | empty | call with `'0'`, then with `'1'` |
| `explore('0')` | 0 | calls `'00'` and `'01'`, both recorded |
| back at the top | empty | call with `'1'` |
| `explore('1')` | 1 | calls `'10'` and `'11'`, both recorded |

**Time complexity:** O(n × 2^n). There are `2^n` strings and building each one copies up to `n` characters (n = length).

**Space complexity:** O(n) auxiliary: the recursion is `n` deep. The output holds `2^n` strings.

**Edge cases:** `n = 0` stops immediately and records the empty string.

**Additional test:** `n = 4` gives `2^4 = 16` strings.

### Solution 02: Size of the Choice Tree

```js
const assert = require('node:assert/strict');

function choiceTreeSize(n) {
  let calls = 0;
  let leaves = 0;

  function explore(depth) {
    calls += 1;
    if (depth === n) {
      leaves += 1;
      return;
    }
    explore(depth + 1);
    explore(depth + 1);
  }

  explore(0);
  return { calls, leaves };
}

assert.deepEqual(choiceTreeSize(2), { calls: 7, leaves: 4 });
assert.deepEqual(choiceTreeSize(0), { calls: 1, leaves: 1 });
assert.deepEqual(choiceTreeSize(1), { calls: 3, leaves: 2 });
assert.deepEqual(choiceTreeSize(10), { calls: 2047, leaves: 1024 }); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** The counters are shared by all calls, so they live outside `explore`. `calls` is increased on the first line, so every call (root and leaves too) is counted once. A call at depth `n` is a leaf. Level `d` has `2^d` calls, so the total is `2^0 + ... + 2^n = 2^(n+1) - 1`, about twice the number of leaves.

**Dry run (n = 1):**

| Step | depth | calls | leaves |
|---|---|---|---|
| root | 0 | 1 | 0 |
| first child | 1 | 2 | 1 |
| second child | 1 | 3 | 2 |

**Time complexity:** O(2^n) calls for depth `n`, each doing constant work.

**Space complexity:** O(n) auxiliary: the stack is at most `n + 1` frames deep.

**Edge cases:** `n = 0`: the root is both the only call and the only leaf.

**Additional test:** `n = 10` gives 2047 calls and 1024 leaves.

### Solution 03: Skip or Take Subsets

```js
const assert = require('node:assert/strict');

function skipOrTakeSubsets(items) {
  const results = [];
  const path = [];

  function explore(index) {
    if (index === items.length) {
      results.push([...path]);
      return;
    }
    explore(index + 1); // skip
    path.push(items[index]); // choose
    explore(index + 1); // take
    path.pop(); // un-choose
  }

  explore(0);
  return results;
}

assert.deepEqual(skipOrTakeSubsets([1, 2]), [[], [2], [1], [1, 2]]);
assert.deepEqual(skipOrTakeSubsets([]), [[]]);
assert.deepEqual(skipOrTakeSubsets(['a']), [[], ['a']]);
assert.equal(skipOrTakeSubsets([1, 2, 3, 4, 5]).length, 32); // additional test: 2^5
console.log('Solution 03: all tests passed');
```

**Approach:** Every position is decided once, and the two decisions are "leave out" and "put in". After `explore` returns from the take branch the item is popped, so the skip branch of a later call sees the path it expects. A **copy** is stored at the end, because the shared path keeps changing.

**Dry run (`[1, 2]`):**

| Step | index | path | action |
|---|---|---|---|
| skip 1, skip 2 | 2 | empty | record `[]` |
| take 2 | 2 | 2 | record `[2]`, then pop |
| back, take 1, skip 2 | 2 | 1 | record `[1]` |
| take 2 | 2 | 1, 2 | record `[1, 2]` |

**Time complexity:** O(n × 2^n) for n items: `2^n` leaves, each copying up to `n` items.

**Space complexity:** O(n) auxiliary: depth and path. The output holds `2^n` subsets.

**Edge cases:** The empty list has one subset, the empty one.

**Additional test:** Five items give `2^5 = 32` subsets.

### Solution 04: Count Subsets With a Total

```js
const assert = require('node:assert/strict');

function countSubsetsWithTotal(numbers, target) {
  function count(index, remaining) {
    if (index === numbers.length) {
      return remaining === 0 ? 1 : 0;
    }
    const skipped = count(index + 1, remaining);
    const taken = count(index + 1, remaining - numbers[index]);
    return skipped + taken;
  }

  return count(0, target);
}

assert.equal(countSubsetsWithTotal([1, 2, 3], 3), 2);
assert.equal(countSubsetsWithTotal([0, 0], 0), 4);
assert.equal(countSubsetsWithTotal([], 0), 1);
assert.equal(countSubsetsWithTotal([1, -1], 0), 2); // additional test: negatives work
console.log('Solution 04: all tests passed');
```

**Approach:** A call returns "how many ways can the items from `index` on make `remaining`". At the end of the list there is one way if nothing is still needed and none otherwise. Otherwise the answer is the sum of the skip branch and the take branch. No path or undo is needed because nothing shared is changed.

**Dry run (`[1, 2, 3]`, target 3, important calls):**

| Call | index | remaining | returns |
|---|---|---|---|
| root | 0 | 3 | 2 (sum of both branches) |
| skip 1, skip 2, take 3 | 3 | 0 | 1 (the subset `[3]`) |
| take 1, take 2, skip 3 | 3 | 0 | 1 (the subset `[1, 2]`) |
| every other leaf | 3 | not 0 | 0 |

**Time complexity:** O(2^n) calls for n numbers.

**Space complexity:** O(n) auxiliary: the recursion is `n + 1` frames deep.

**Edge cases:** An empty list with target 0 gives 1 (the empty subset). Negative numbers are fine because no prune is used.

**Additional test:** `countSubsetsWithTotal([1, -1], 0)` is `2`: the empty subset and the whole list.

### Solution 05: Can the Total Be Reached

```js
const assert = require('node:assert/strict');

function canReachTotal(prices, budget) {
  function search(index, remaining) {
    if (remaining === 0) {
      return true;
    }
    if (remaining < 0 || index === prices.length) {
      return false;
    }
    return search(index + 1, remaining - prices[index]) || search(index + 1, remaining);
  }

  return search(0, budget);
}

assert.equal(canReachTotal([3, 34, 4, 12, 5, 2], 9), true);
assert.equal(canReachTotal([2, 4], 5), false);
assert.equal(canReachTotal([], 0), true);
assert.equal(canReachTotal([7], 3), false); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** The function returns a boolean, so a `true` can travel up the call stack. The `||` operator does not evaluate its right side when the left side is `true`, so after the first success the other branches are never run. `remaining < 0` is a safe prune because all prices are positive and a total can never come back down.

**Dry run (`[2, 4]`, budget 5):**

| Call | index | remaining | returns |
|---|---|---|---|
| root | 0 | 5 | tries take 2, then skip 2 |
| take 2 | 1 | 3 | tries take 4, then skip 4 |
| take 4 | 2 | -1 | false (over budget) |
| skip 4 | 2 | 3 | false (list ended) |
| skip 2 | 1 | 5 | false after both its branches fail |

**Time complexity:** O(2^n) worst case for n prices (when the answer is `false`); it can be much faster when a subset is found early.

**Space complexity:** O(n) auxiliary depth.

**Edge cases:** Budget 0 is `true` at once (the empty subset). An empty list with a positive budget is `false`.

**Additional test:** `canReachTotal([7], 3)` is `false`.

### Solution 06: Trace the Choices

```js
const assert = require('node:assert/strict');

function traceChoices(items) {
  const lines = [];
  const path = [];

  function explore(start) {
    if (path.length === 2) {
      lines.push(`record ${path.join(',')}`);
      return;
    }
    for (let index = start; index < items.length; index += 1) {
      path.push(items[index]);
      lines.push(`choose ${items[index]}`);
      explore(index + 1);
      path.pop();
      lines.push(`un-choose ${items[index]}`);
    }
  }

  explore(0);
  return lines;
}

assert.deepEqual(traceChoices(['x', 'y']), [
  'choose x', 'choose y', 'record x,y', 'un-choose y', 'un-choose x', 'choose y', 'un-choose y',
]);
assert.deepEqual(traceChoices([]), []);
assert.deepEqual(traceChoices(['a']), ['choose a', 'un-choose a']);
assert.equal(traceChoices(['a', 'b', 'c']).length, 15); // additional test: 6 + 6 + 3 lines
console.log('Solution 06: all tests passed');
```

**Approach:** Each `push` is followed by a `choose` line and each `pop` by an `un-choose` line, so the log is a story of the path. The `record` line is written at the base case, when the path holds two items. The `start` index stops a pair from appearing in both orders.

**Dry run (items `['x', 'y']`):**

| Step | start | path | line added |
|---|---|---|---|
| top loop, index 0 | 0 | x | `choose x` |
| inner call, index 1 | 1 | x, y | `choose y` |
| path full | 2 | x, y | `record x,y` |
| back in inner loop | 2 | x | `un-choose y`, then `un-choose x` |
| top loop, index 1 | 2 | y | `choose y`, then `un-choose y` |

**Time complexity:** O(n²) lines for n items: each pair adds a constant number of lines, plus the choose lines of the first items.

**Space complexity:** O(n) auxiliary for the recursion and the path; the returned lines are the output.

**Edge cases:** An empty list or a single item records nothing.

**Additional test:** Three items give 15 lines: 6 `choose`, 6 `un-choose` and 3 `record` (asserted above).

### Solution 07: All Orderings of a List

```js
const assert = require('node:assert/strict');

function orderings(items) {
  const results = [];
  const path = [];
  const used = items.map(() => false);

  function explore() {
    if (path.length === items.length) {
      results.push([...path]);
      return;
    }
    for (let index = 0; index < items.length; index += 1) {
      if (used[index]) {
        continue;
      }
      used[index] = true;
      path.push(items[index]);
      explore();
      path.pop();
      used[index] = false;
    }
  }

  explore();
  return results;
}

assert.deepEqual(orderings([1, 2, 3]), [
  [1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1],
]);
assert.deepEqual(orderings([]), [[]]);
assert.deepEqual(orderings(['a']), [['a']]);
assert.equal(orderings([1, 2, 3, 4, 5]).length, 120); // additional test: 5!
console.log('Solution 07: all tests passed');
```

**Approach:** A position may take any item that is not already on the path. The `used` flags remember which ones are, and they must be cleared again after each branch, or later branches would see stale flags. The base case is a full path; the path is copied before it is stored.

**Dry run (items `[1, 2]`):**

| Step | path | used | note |
|---|---|---|---|
| choose 1 | 1 | T, F | |
| choose 2 | 1, 2 | T, T | full: record `[1, 2]` |
| un-choose 2, 1 | empty | F, F | |
| choose 2 | 2 | F, T | |
| choose 1 | 2, 1 | T, T | full: record `[2, 1]` |

**Time complexity:** O(n × n!). There are n! leaves and each stores a copy of up to n items (n = list length).

**Space complexity:** O(n) auxiliary: depth, path and flags. The output holds n! lists.

**Edge cases:** The empty list has one ordering, `[]`, because the base case is true at once.

**Additional test:** Five items give `5! = 120` orderings.

### Solution 08: Calls in the Orderings Tree

```js
const assert = require('node:assert/strict');

function orderingCalls(n) {
  const used = new Array(n).fill(false);
  let calls = 0;

  function explore(depth) {
    calls += 1;
    if (depth === n) {
      return;
    }
    for (let slot = 0; slot < n; slot += 1) {
      if (used[slot]) {
        continue;
      }
      used[slot] = true;
      explore(depth + 1);
      used[slot] = false;
    }
  }

  explore(0);
  return calls;
}

assert.equal(orderingCalls(2), 5);
assert.equal(orderingCalls(3), 16);
assert.equal(orderingCalls(0), 1);
assert.equal(orderingCalls(4), 65); // additional test: 1 + 4 + 12 + 24 + 24
console.log('Solution 08: all tests passed');
```

**Approach:** Count at the very top of the function so every call, including leaves, is counted once. Level `d` of the tree has `n × (n - 1) × ... × (n - d + 1)` calls, because each level has one fewer free slot. The total is the sum of the levels, a little more than `n!`.

**Dry run (n = 2):**

| Step | depth | calls | note |
|---|---|---|---|
| root | 0 | 1 | |
| choose slot 0 | 1 | 2 | |
| choose slot 1 | 2 | 3 | leaf |
| back, choose slot 1 | 1 | 4 | |
| choose slot 0 | 2 | 5 | leaf |

**Time complexity:** O(n × n!) for n slots: about e × n! calls, each looping over n slots.

**Space complexity:** O(n) auxiliary for the flags and the depth.

**Edge cases:** `n = 0` is one call (the root is a leaf).

**Additional test:** `n = 4` gives `1 + 4 + 12 + 24 + 24 = 65`.

### Solution 09: Choose k Items

```js
const assert = require('node:assert/strict');

function chooseK(items, k) {
  const results = [];
  const path = [];

  function explore(start) {
    if (path.length === k) {
      results.push([...path]);
      return;
    }
    for (let index = start; index < items.length; index += 1) {
      path.push(items[index]);
      explore(index + 1);
      path.pop();
    }
  }

  explore(0);
  return results;
}

assert.deepEqual(chooseK([1, 2, 3, 4], 2), [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]);
assert.deepEqual(chooseK([1, 2], 3), []);
assert.deepEqual(chooseK([1, 2], 0), [[]]);
assert.deepEqual(chooseK([1, 2, 3], 3), [[1, 2, 3]]); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** The group is complete when it has `k` items. Calling `explore(index + 1)` means later picks only come from items after the one just taken, so each group appears in one order only. When `k` is larger than the list the loops run dry before the path is full, and nothing is recorded.

**Dry run (`[1, 2, 3]`, k = 2):**

| Step | start | path | result |
|---|---|---|---|
| choose 1 | 1 | 1 | |
| choose 2 | 2 | 1, 2 | record `[1, 2]` |
| choose 3 | 3 | 1, 3 | record `[1, 3]` |
| choose 2 (top) | 2 | 2 | |
| choose 3 | 3 | 2, 3 | record `[2, 3]` |

**Time complexity:** O(k × C(n, k)) at least, because each stored group costs `k`; the tree also has dead ends, so the total is somewhat higher (n = list length).

**Space complexity:** O(k) auxiliary: depth and path.

**Edge cases:** `k = 0` records the empty group once; `k` above the length gives `[]`.

**Additional test:** `chooseK([1, 2, 3], 3)` is `[[1, 2, 3]]`.

### Solution 10: Words With Repeats Allowed

```js
const assert = require('node:assert/strict');

function wordsWithRepeats(letters, length) {
  const results = [];

  function explore(text) {
    if (text.length === length) {
      results.push(text);
      return;
    }
    for (const letter of letters) {
      explore(text + letter);
    }
  }

  explore('');
  return results;
}

assert.deepEqual(wordsWithRepeats(['a', 'b'], 2), ['aa', 'ab', 'ba', 'bb']);
assert.deepEqual(wordsWithRepeats(['x'], 0), ['']);
assert.deepEqual(wordsWithRepeats(['x', 'y'], 1), ['x', 'y']);
assert.equal(wordsWithRepeats(['a', 'b', 'c'], 4).length, 81); // additional test: 3^4
console.log('Solution 10: all tests passed');
```

**Approach:** Because letters can be reused, nothing needs remembering: no `start`, no flags. Every call tries every letter. The text is a string, so `text + letter` creates a new value and needs no undo. The tree has `letters.length` branches per level and `length` levels.

**Dry run (`['a', 'b']`, length 2):**

| Step | text | action |
|---|---|---|
| `explore('')` | empty | try `'a'` |
| `explore('a')` | a | try `'a'` |
| `explore('aa')` | aa | full: record `aa` |
| back in `explore('a')` | a | try `'b'`: record `ab` |
| back at top | empty | try `'b'`: records `ba`, `bb` |

**Time complexity:** O(L × m^L) for m letters and length L: m^L words, each built with strings of up to L characters.

**Space complexity:** O(L) auxiliary for the recursion depth; the output holds m^L strings.

**Edge cases:** Length 0 returns `['']`.

**Additional test:** Three letters and length 4 give `3^4 = 81` words.

### Solution 11: Fix the Shared Pair List

```js
const assert = require('node:assert/strict');

function pairsFromList(items) {
  const results = [];
  const path = [];
  function collectPairs(start) {
    if (path.length === 2) {
      results.push([...path]); // a snapshot, not the shared array
      return;
    }
    for (let index = start; index < items.length; index += 1) {
      path.push(items[index]);
      collectPairs(index + 1);
      path.pop();
    }
  }
  collectPairs(0);
  return results;
}

assert.deepEqual(pairsFromList([1, 2, 3]), [[1, 2], [1, 3], [2, 3]]);
assert.deepEqual(pairsFromList([5]), []);
assert.deepEqual(pairsFromList([]), []);
assert.deepEqual(pairsFromList(['a', 'b']), [['a', 'b']]); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** `results.push(path)` stores a reference to the one array that the whole search keeps changing. By the end all the `pop` calls have emptied it, so every stored entry looks empty. `[...path]` creates a new array holding the current items, and that array is never touched again.

**Dry run (`[1, 2, 3]`):**

| Step | path | `results` (buggy) | `results` (fixed) |
|---|---|---|---|
| record 1,2 | 1, 2 | one reference to `path` | `[1, 2]` |
| record 1,3 | 1, 3 | two references to `path` | `[1, 2]`, `[1, 3]` |
| record 2,3 | 2, 3 | three references to `path` | adds `[2, 3]` |
| search ends | empty | all three show `[]` | unchanged |

**Time complexity:** O(n²) for n items: about n²/2 pairs, each copied in constant time.

**Space complexity:** O(n) auxiliary; the output holds the pairs.

**Edge cases:** Fewer than two items give `[]`.

**Additional test:** `pairsFromList(['a', 'b'])` is `[['a', 'b']]`.

### Solution 12: Fix the Stuck Flags

```js
const assert = require('node:assert/strict');

function arrangeLetters(letters) {
  const results = [];
  const used = letters.map(() => false);
  function placeLetter(text) {
    if (text.length === letters.length) {
      results.push(text);
      return;
    }
    for (let index = 0; index < letters.length; index += 1) {
      if (used[index]) {
        continue;
      }
      used[index] = true;
      placeLetter(text + letters[index]);
      used[index] = false; // the missing un-choose
    }
  }
  placeLetter('');
  return results;
}

assert.deepEqual(arrangeLetters(['a', 'b', 'c']), ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']);
assert.deepEqual(arrangeLetters([]), ['']);
assert.deepEqual(arrangeLetters(['x', 'y']), ['xy', 'yx']);
assert.equal(arrangeLetters(['a', 'b', 'c', 'd']).length, 24); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** `used[index] = true` is the **choose**; the recursive call is the **explore**; the missing line is the **un-choose**. Without it, the flag of `'a'` stays `true` after `abc` is found, the loop at the top sees all flags set, and the search ends with one result. The string `text` needs no undo, but the shared `used` array does.

**Dry run (`['a', 'b']`):**

| Step | text | used | note |
|---|---|---|---|
| choose a | a | T, F | |
| choose b | ab | T, T | record `ab` |
| un-choose b | a | T, F | the fix restores the flag |
| un-choose a | empty | F, F | |
| choose b, then a | ba | T, T | record `ba` |

**Time complexity:** O(n × n!) for n letters.

**Space complexity:** O(n) auxiliary: flags and depth.

**Edge cases:** No letters give `['']`.

**Additional test:** Four letters give `24` arrangements.

### Solution 13: Phone Letter Combinations

```js
const assert = require('node:assert/strict');

function phoneCombos(digits) {
  const keypad = {
    2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl',
    6: 'mno', 7: 'pqrs', 8: 'tuv', 9: 'wxyz',
  };
  if (digits.length === 0) {
    return [];
  }
  const results = [];

  function explore(position, text) {
    if (position === digits.length) {
      results.push(text);
      return;
    }
    for (const letter of keypad[digits[position]]) {
      explore(position + 1, text + letter);
    }
  }

  explore(0, '');
  return results;
}

assert.deepEqual(phoneCombos('23'), ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']);
assert.deepEqual(phoneCombos(''), []);
assert.deepEqual(phoneCombos('7'), ['p', 'q', 'r', 's']);
assert.equal(phoneCombos('79').length, 16); // additional test: 4 * 4
console.log('Solution 13: all tests passed');
```

**Approach:** Level `position` of the tree decides the letter for `digits[position]`, and the number of branches equals the number of letters on that key. The empty input is handled before the search, because the search would otherwise record one empty string.

**Dry run (`'23'`, first branches):**

| Step | position | text | action |
|---|---|---|---|
| root | 0 | empty | digit 2: try `a` |
| call | 1 | a | digit 3: try `d` |
| call | 2 | ad | full: record `ad` |
| back | 1 | a | try `e`, then `f`: records `ae`, `af` |
| back at root | 0 | empty | try `b`, then `c` |

**Time complexity:** O(4^n × n) in the worst case for n digits (each key has at most 4 letters).

**Space complexity:** O(n) auxiliary depth; the output holds up to 4^n strings.

**Edge cases:** `''` returns `[]`; a digit with four letters (`7`, `9`) works the same way.

**Additional test:** `phoneCombos('79')` has `4 × 4 = 16` strings.

### Solution 14: Climbing Paths

```js
const assert = require('node:assert/strict');

function climbRoutes(steps) {
  const results = [];
  const path = [];

  function explore(remaining) {
    if (remaining === 0) {
      results.push([...path]);
      return;
    }
    for (const size of [1, 2]) {
      if (size > remaining) {
        continue;
      }
      path.push(size);
      explore(remaining - size);
      path.pop();
    }
  }

  explore(steps);
  return results;
}

assert.deepEqual(climbRoutes(3), [[1, 1, 1], [1, 2], [2, 1]]);
assert.deepEqual(climbRoutes(0), [[]]);
assert.deepEqual(climbRoutes(1), [[1]]);
assert.deepEqual(climbRoutes(4), [[1, 1, 1, 1], [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 2]]); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** The state is the number of steps still to climb. A move that is bigger than `remaining` would overshoot, so it is skipped before the recursive call. Reaching exactly 0 means the route is complete. The number of routes follows the Fibonacci pattern (1, 1, 2, 3, 5, ...).

**Dry run (`steps = 3`):**

| Step | remaining | path | note |
|---|---|---|---|
| choose 1 | 2 | 1 | |
| choose 1 | 1 | 1, 1 | |
| choose 1 | 0 | 1, 1, 1 | record |
| back to remaining 2, choose 2 | 0 | 1, 2 | record |
| top, choose 2 | 1 | 2 | then choose 1: record `[2, 1]` |

**Time complexity:** O(n × F) where n is the number of steps and F the number of routes (about 1.6^n), since each route is copied.

**Space complexity:** O(n) auxiliary: depth and path.

**Edge cases:** 0 steps returns `[[]]`; 1 step returns `[[1]]` because the size 2 is skipped.

**Additional test:** `climbRoutes(4)` has 5 routes (asserted).

### Solution 15: No Two Ones Together

```js
const assert = require('node:assert/strict');

function noTwoOnes(n) {
  const results = [];

  function explore(text) {
    if (text.length === n) {
      results.push(text);
      return;
    }
    explore(text + '0');
    if (!text.endsWith('1')) {
      explore(text + '1');
    }
  }

  explore('');
  return results;
}

assert.deepEqual(noTwoOnes(3), ['000', '001', '010', '100', '101']);
assert.deepEqual(noTwoOnes(0), ['']);
assert.deepEqual(noTwoOnes(2), ['00', '01', '10']);
assert.equal(noTwoOnes(5).length, 13); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** A `'1'` is only added when the text does not end with `'1'`. Every string built this way is already valid, so no bad string is ever finished and no check is needed at the end. This is the pattern of a prune: look at the choice before making it. (`endsWith` is true for a string that ends with the given text, and false for the empty string.)

**Dry run (n = 3, first branches):**

| Step | text | action |
|---|---|---|
| root | empty | add `0` |
| call | 0 | add `0`, and add `1` (it does not end with 1) |
| call | 00 | records `000` and `001` |
| call | 01 | add `0` only: records `010` (`011` is never built) |
| root | empty | add `1`: continues as `10`, `100`, `101` |

**Time complexity:** O(F × n) where F is the number of valid strings (the Fibonacci numbers, about 1.6^n) and n the length.

**Space complexity:** O(n) auxiliary depth.

**Edge cases:** `n = 0` gives `['']`; `n = 1` gives `['0', '1']`.

**Additional test:** `noTwoOnes(5)` has 13 strings.

### Solution 16: Best Total Within a Limit

```js
const assert = require('node:assert/strict');

function bestTotalWithin(prices, limit) {
  let best = 0;

  function explore(start, total) {
    if (total > best) {
      best = total;
    }
    for (let index = start; index < prices.length; index += 1) {
      if (total + prices[index] <= limit) {
        explore(index + 1, total + prices[index]);
      }
    }
  }

  explore(0, 0);
  return best;
}

assert.equal(bestTotalWithin([4, 5, 7], 10), 9);
assert.equal(bestTotalWithin([8, 9], 5), 0);
assert.equal(bestTotalWithin([], 10), 0);
assert.equal(bestTotalWithin([3, 3, 3], 6), 6); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** Every partial subset is a legal answer as long as it fits, so `best` is updated at the top of each call, not only at a leaf. The variable lives outside `explore`, so all branches compare against the same record. The check `total + price <= limit` runs before the recursive call: since prices are positive, a subset that is over the limit can only get worse.

**Dry run (`[4, 5, 7]`, limit 10):**

| Step | start | total | best |
|---|---|---|---|
| root | 0 | 0 | 0 |
| take 4 | 1 | 4 | 4 |
| take 5 (from 4) | 2 | 9 | 9 |
| 9 + 7 = 16 is over the limit: skipped | 2 | 9 | 9 |
| top level, take 7 | 3 | 7 | 9 |

**Time complexity:** O(2^n) in the worst case for n prices (every subset fits); the prune removes branches when the limit is tight.

**Space complexity:** O(n) auxiliary: depth only.

**Edge cases:** Nothing fits, or no prices: the answer is 0, from the root call.

**Additional test:** `[3, 3, 3]` with limit 6 gives 6.

### Solution 17: Right and Down Paths

```js
const assert = require('node:assert/strict');

function rightDownPaths(rows, cols) {
  const results = [];

  function walk(row, col, text) {
    if (row === rows - 1 && col === cols - 1) {
      results.push(text);
      return;
    }
    if (col + 1 < cols) {
      walk(row, col + 1, text + 'R');
    }
    if (row + 1 < rows) {
      walk(row + 1, col, text + 'D');
    }
  }

  walk(0, 0, '');
  return results;
}

assert.deepEqual(rightDownPaths(2, 3), ['RRD', 'RDR', 'DRR']);
assert.deepEqual(rightDownPaths(1, 1), ['']);
assert.deepEqual(rightDownPaths(2, 2), ['RD', 'DR']);
assert.equal(rightDownPaths(4, 4).length, 20); // additional test: C(6, 3)
console.log('Solution 17: all tests passed');
```

**Approach:** The cell is the state and a move is a choice, allowed only when it stays inside the grid. Moves only go right or down, so no cell can be visited twice and no visited marks are needed. The path is a string, so there is nothing to undo.

**Dry run (2 rows, 3 columns, first path):**

| Step | row | col | text |
|---|---|---|---|
| start | 0 | 0 | empty |
| R | 0 | 1 | R |
| R | 0 | 2 | RR |
| R not allowed, D | 1 | 2 | RRD (bottom-right: record) |
| back up, then D from (0, 1) | 1 | 1 | RD, then R: record `RDR` |

**Time complexity:** O(C(r + c - 2, r - 1) × (r + c)) for r rows and c columns: that many paths, each of length `r + c - 2`.

**Space complexity:** O(r + c) auxiliary depth.

**Edge cases:** A single row or column has exactly one path; one cell has the empty path.

**Additional test:** A 4 by 4 grid has `C(6, 3) = 20` paths.

### Solution 18: Fill the Question Marks

```js
const assert = require('node:assert/strict');

function fillQuestionMarks(pattern) {
  const results = [];

  function explore(index, text) {
    if (index === pattern.length) {
      results.push(text);
      return;
    }
    if (pattern[index] === '?') {
      explore(index + 1, text + '0');
      explore(index + 1, text + '1');
    } else {
      explore(index + 1, text + pattern[index]);
    }
  }

  explore(0, '');
  return results;
}

assert.deepEqual(fillQuestionMarks('1?0?'), ['1000', '1001', '1100', '1101']);
assert.deepEqual(fillQuestionMarks('ab'), ['ab']);
assert.deepEqual(fillQuestionMarks(''), ['']);
assert.deepEqual(fillQuestionMarks('??'), ['00', '01', '10', '11']); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** One level per character. A fixed character makes one call (a tree with a single branch), a `?` makes two. The number of results is `2^q` for `q` question marks, however long the pattern is.

**Dry run (`'1?0?'`, first leaves):**

| Step | index | text | action |
|---|---|---|---|
| fixed `1` | 1 | 1 | one call |
| `?` tries `0` | 2 | 10 | then fixed `0` gives `100` |
| last `?` tries `0` | 4 | 1000 | record |
| last `?` tries `1` | 4 | 1001 | record |
| back to the first `?`, tries `1` | 2 | 11 | leads to `1100`, `1101` |

**Time complexity:** O(n × 2^q) for a pattern of length n with q question marks.

**Space complexity:** O(n) auxiliary depth.

**Edge cases:** `''` gives `['']`; no question marks gives the pattern itself.

**Additional test:** `'??'` gives the four strings of length 2.

### Solution 19: Total of All Subset Totals

```js
const assert = require('node:assert/strict');

function sumOfSubsetTotals(numbers) {
  function explore(index, total) {
    if (index === numbers.length) {
      return total;
    }
    return explore(index + 1, total) + explore(index + 1, total + numbers[index]);
  }

  return explore(0, 0);
}

assert.equal(sumOfSubsetTotals([1, 2, 3]), 24);
assert.equal(sumOfSubsetTotals([]), 0);
assert.equal(sumOfSubsetTotals([5]), 5);
assert.equal(sumOfSubsetTotals([-1, 1]), 0); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** Each leaf of the skip-or-take tree is one subset and knows its total. Returning the total from a leaf and adding the two return values in each parent adds all leaves without storing any subset. The result also equals `2^(n-1)` times the sum of the numbers (every number is in half of the subsets): `4 × 6 = 24`.

**Dry run (`[1, 2]`):**

| Leaf (skip/take) | total returned |
|---|---|
| skip 1, skip 2 | 0 |
| skip 1, take 2 | 2 |
| take 1, skip 2 | 1 |
| take 1, take 2 | 3 |
| sum at the root | 6 |

**Time complexity:** O(2^n) calls for n numbers.

**Space complexity:** O(n) auxiliary depth; no subsets are stored.

**Edge cases:** An empty list returns 0 (one subset, total 0).

**Additional test:** `[-1, 1]` gives 0: totals `0, 1, -1, 0`.

### Solution 20: Binary Strings With k Ones

```js
const assert = require('node:assert/strict');

function binaryWithKOnes(n, k) {
  const results = [];

  function explore(text, ones) {
    if (ones > k || ones + (n - text.length) < k) {
      return;
    }
    if (text.length === n) {
      results.push(text);
      return;
    }
    explore(text + '0', ones);
    explore(text + '1', ones + 1);
  }

  explore('', 0);
  return results;
}

assert.deepEqual(binaryWithKOnes(3, 2), ['011', '101', '110']);
assert.deepEqual(binaryWithKOnes(2, 3), []);
assert.deepEqual(binaryWithKOnes(0, 0), ['']);
assert.deepEqual(binaryWithKOnes(3, 1), ['001', '010', '100']); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Two prunes sit at the top of the function. Too many ones can never be repaired. Too few ones, when even filling all free positions with `1` falls short, can never be repaired either. After both tests, a text of full length has exactly `k` ones, so it is recorded without further checking.

**Dry run (n = 3, k = 2):**

| Step | text | ones | outcome |
|---|---|---|---|
| root | empty | 0 | 0 + 3 >= 2, continue |
| add `0` | 0 | 0 | continue |
| add `0` again | 00 | 0 | 0 + 1 < 2: pruned |
| add `1` | 01 | 1 | continue; `011` recorded, `010` pruned |
| add `1` at the root | 1 | 1 | gives `101` and `110` |

**Time complexity:** O(C(n, k) × n) leaves times copy cost, plus the pruned branches, at most about n times the number of valid strings (n = length).

**Space complexity:** O(n) auxiliary depth.

**Edge cases:** `k > n` is pruned at the root (`0 + n < k`); `n = k = 0` gives `['']`.

**Additional test:** `binaryWithKOnes(3, 1)` gives three strings.

### Solution 21: Generate Balanced Parentheses

```js
const assert = require('node:assert/strict');

function balancedParens(pairs) {
  const results = [];

  function explore(text, opens, closes) {
    if (text.length === 2 * pairs) {
      results.push(text);
      return;
    }
    if (opens < pairs) {
      explore(text + '(', opens + 1, closes);
    }
    if (closes < opens) {
      explore(text + ')', opens, closes + 1);
    }
  }

  explore('', 0, 0);
  return results;
}

assert.deepEqual(balancedParens(2), ['(())', '()()']);
assert.deepEqual(balancedParens(0), ['']);
assert.deepEqual(balancedParens(1), ['()']);
assert.deepEqual(balancedParens(3), ['((()))', '(()())', '(())()', '()(())', '()()()']); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Opening is legal while there are unused opens. Closing is legal only while some open is still waiting for its partner (`closes < opens`). Because every choice is legal when made, every finished string is balanced, and none is built and thrown away. The number of results is the Catalan number: 1, 1, 2, 5, 14.

**Dry run (`pairs = 2`, first path):**

| Step | text | opens | closes |
|---|---|---|---|
| open | ( | 1 | 0 |
| open | (( | 2 | 0 |
| close (opens used up) | (() | 2 | 1 |
| close | (()) | 2 | 2 (record) |
| back to `(`, close | () | 1 | 1 |

**Time complexity:** O(4^n / sqrt(n)) for n pairs: proportional to the number of results (Catalan), times the string length.

**Space complexity:** O(n) auxiliary depth.

**Edge cases:** Zero pairs gives `['']`; one pair gives `['()']`.

**Additional test:** Three pairs give 5 strings.

### Solution 22: Combination Sum With Reuse

```js
const assert = require('node:assert/strict');

function combinationSumReuse(candidates, target) {
  const sorted = [...candidates].sort((a, b) => a - b);
  const results = [];
  const path = [];

  function explore(start, remaining) {
    if (remaining === 0) {
      results.push([...path]);
      return;
    }
    for (let index = start; index < sorted.length; index += 1) {
      if (sorted[index] > remaining) {
        break; // sorted, so every later number is too big as well
      }
      path.push(sorted[index]);
      explore(index, remaining - sorted[index]);
      path.pop();
    }
  }

  explore(0, target);
  return results;
}

assert.deepEqual(combinationSumReuse([2, 3, 6, 7], 7), [[2, 2, 3], [7]]);
assert.deepEqual(combinationSumReuse([2], 1), []);
assert.deepEqual(combinationSumReuse([2], 4), [[2, 2]]);
assert.deepEqual(combinationSumReuse([3, 2], 6), [[2, 2, 2], [3, 3]]); // additional test: unsorted input
console.log('Solution 22: all tests passed');
```

**Approach:** Recursing with `index` instead of `index + 1` allows reuse, while never looking back at smaller indexes keeps lists in non-decreasing order, so `[2, 3]` and `[3, 2]` are not both produced. Sorting makes the `break` safe. Termination is guaranteed because every number is positive, so `remaining` shrinks.

**Dry run (`[2, 3, 6, 7]`, target 7, first results):**

| Step | start | remaining | path |
|---|---|---|---|
| take 2 | 0 | 5 | 2 |
| take 2 | 0 | 3 | 2, 2 |
| take 2 | 0 | 1 | 2, 2, 2 (then 2, 3, 6, 7 all exceed 1: break) |
| back, take 3 | 1 | 0 | 2, 2, 3 (record) |
| top level, take 7 | 3 | 0 | 7 (record) |

**Time complexity:** Exponential: the search tree has at most about `n^(target / smallest)` nodes for n candidates; the prune cuts most of it.

**Space complexity:** O(target / smallest) auxiliary: depth and path.

**Edge cases:** No combination gives `[]`; unsorted input is handled by the copy that is sorted.

**Additional test:** `[3, 2]` with target 6 gives `[[2, 2, 2], [3, 3]]`.

### Solution 23: Queen Conflict Check

```js
const assert = require('node:assert/strict');

function isSafeQueen(columns, column) {
  function check(row) {
    if (row < 0) {
      return true;
    }
    const rowGap = columns.length - row;
    const columnGap = Math.abs(columns[row] - column);
    if (columnGap === 0 || columnGap === rowGap) {
      return false;
    }
    return check(row - 1);
  }

  return check(columns.length - 1);
}

assert.equal(isSafeQueen([1, 3], 0), true);
assert.equal(isSafeQueen([1, 3], 2), false);
assert.equal(isSafeQueen([], 5), true);
assert.equal(isSafeQueen([1, 3], 1), false); // additional test: same column as row 0
assert.equal(isSafeQueen([0], 1), false); // diagonal
console.log('Solution 23: all tests passed');
```

**Approach:** The new queen's row is `columns.length`. For an earlier queen in row `row`, the vertical distance is `rowGap`. It attacks along the column when `columnGap` is 0, and along a diagonal when `columnGap` equals `rowGap`. `check` walks from the last placed row to row 0 and stops at the first attack. This is the test inside every N-Queens solution.

**Dry run (`columns = [1, 3]`, `column = 2`):**

| Step | row | rowGap | columnGap | outcome |
|---|---|---|---|---|
| check(1) | 1 | 1 | 1 | equal gaps: diagonal, return `false` |

For `column = 0` the checks give `rowGap 1, columnGap 3`, then `rowGap 2, columnGap 1`; no attack, so `true`.

**Time complexity:** O(r) for r placed queens: one call per earlier row.

**Space complexity:** O(r) auxiliary stack.

**Edge cases:** No queens placed: always safe.

**Additional test:** `isSafeQueen([1, 3], 1)` is `false` (same column as row 0).

### Solution 24: Letter Case Variants

```js
const assert = require('node:assert/strict');

function caseVariants(text) {
  const results = [];

  function explore(index, built) {
    if (index === text.length) {
      results.push(built);
      return;
    }
    const character = text[index];
    if (character >= 'a' && character <= 'z') {
      explore(index + 1, built + character);
      explore(index + 1, built + character.toUpperCase());
    } else {
      explore(index + 1, built + character);
    }
  }

  explore(0, '');
  return results;
}

assert.deepEqual(caseVariants('a1b'), ['a1b', 'a1B', 'A1b', 'A1B']);
assert.deepEqual(caseVariants('42'), ['42']);
assert.deepEqual(caseVariants(''), ['']);
assert.deepEqual(caseVariants('ab'), ['ab', 'aB', 'Ab', 'AB']); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** The recursion walks the string by index. Letters have two branches, digits one. Strings are new values at every step, so there is no undo. The count of results is `2^letters`, regardless of the digits.

**Dry run (`'a1b'`):**

| Step | index | built | action |
|---|---|---|---|
| letter `a` | 1 | a | lower case first |
| digit `1` | 2 | a1 | one call |
| letter `b` | 3 | a1b | record |
| back, upper `B` | 3 | a1B | record |
| back to the top, upper `A` | 1 | A | gives `A1b`, `A1B` |

**Time complexity:** O(n × 2^L) for n characters and L letters.

**Space complexity:** O(n) auxiliary depth.

**Edge cases:** Digits only or empty text give a single result.

**Additional test:** `'ab'` gives four variants.

### Solution 25: Count Sign Choices

```js
const assert = require('node:assert/strict');

function countSignChoices(numbers, target) {
  function count(index, total) {
    if (index === numbers.length) {
      return total === target ? 1 : 0;
    }
    const plus = count(index + 1, total + numbers[index]);
    const minus = count(index + 1, total - numbers[index]);
    return plus + minus;
  }

  return count(0, 0);
}

assert.equal(countSignChoices([1, 1, 1, 1, 1], 3), 5);
assert.equal(countSignChoices([1], 2), 0);
assert.equal(countSignChoices([], 0), 1);
assert.equal(countSignChoices([1, 2], 1), 1); // additional test: -1 + 2
console.log('Solution 25: all tests passed');
```

**Approach:** Each number must receive a sign, so both branches always happen. The running total travels down, and each leaf answers 1 or 0. Adding the answers gives the count. A leaf is reached after all `n` numbers have a sign, so every one of the `2^n` sign choices is tested exactly once.

**Dry run (`[1, 2]`, target 1):**

| Signs | total at the leaf | returns |
|---|---|---|
| `+1 +2` | 3 | 0 |
| `+1 -2` | -1 | 0 |
| `-1 +2` | 1 | 1 |
| `-1 -2` | -3 | 0 |
| root | | 1 |

**Time complexity:** O(2^n) calls for n numbers.

**Space complexity:** O(n) auxiliary depth.

**Edge cases:** An empty list has one choice (no signs) and total 0. Zeros double the count, since `+0` and `-0` are different choices.

**Additional test:** `[1, 2]` with target 1 gives 1.

### Solution 26: Calls With and Without a Prune

```js
const assert = require('node:assert/strict');

function pruneSavings(prices, limit) {
  function countCalls(usePrune) {
    let calls = 0;
    function explore(index, total) {
      calls += 1;
      if (index === prices.length) {
        return;
      }
      explore(index + 1, total); // skip
      if (usePrune && total + prices[index] > limit) {
        return; // taking it would go over the limit
      }
      explore(index + 1, total + prices[index]); // take
    }
    explore(0, 0);
    return calls;
  }

  return { withoutPrune: countCalls(false), withPrune: countCalls(true) };
}

assert.deepEqual(pruneSavings([5, 6, 7], 8), { withoutPrune: 15, withPrune: 10 });
assert.deepEqual(pruneSavings([], 5), { withoutPrune: 1, withPrune: 1 });
assert.deepEqual(pruneSavings([9], 5), { withoutPrune: 3, withPrune: 2 });
assert.deepEqual(pruneSavings([1, 1, 1], 100), { withoutPrune: 15, withPrune: 15 }); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** The counter is increased on the first line of `explore`, before any decision, so each version counts every call. The only difference is one `if`. A prune is **safe** here because prices are positive: a total over the limit can never come back under it. A prune never changes the answer, only the number of calls. With a loose limit it saves nothing.

**Dry run (`[5, 6, 7]`, limit 8, calls per depth):**

| Depth | calls without prune | calls with prune |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 2 | 2 |
| 2 | 4 | 3 (`5 + 6 = 11` is cut) |
| 3 | 8 | 4 (only totals 0, 7, 6, 5 survive) |
| total | 15 | 10 |

**Time complexity:** O(2^n) for n prices without the prune; with it, no worse, and often far less.

**Space complexity:** O(n) auxiliary depth.

**Edge cases:** No prices: one call in both versions. A limit that never binds: equal counts.

**Additional test:** `[1, 1, 1]` with limit 100 shows 15 and 15.

### Solution 27: Dice Sequences

```js
const assert = require('node:assert/strict');

function diceSequences(rolls, target) {
  const results = [];
  const path = [];

  function explore(left, remaining) {
    if (remaining < left || remaining > 6 * left) {
      return; // the throws left cannot make exactly this much
    }
    if (left === 0) {
      results.push([...path]);
      return;
    }
    for (let face = 1; face <= 6; face += 1) {
      path.push(face);
      explore(left - 1, remaining - face);
      path.pop();
    }
  }

  explore(rolls, target);
  return results;
}

assert.deepEqual(diceSequences(2, 7), [[1, 6], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1]]);
assert.deepEqual(diceSequences(1, 7), []);
assert.deepEqual(diceSequences(0, 0), [[]]);
assert.deepEqual(diceSequences(3, 4), [[1, 1, 2], [1, 2, 1], [2, 1, 1]]); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** With `left` throws to go, the smallest possible total is `left` and the largest is `6 × left`. If `remaining` lies outside that range, no continuation can work, so the call returns immediately. For `left = 0` the range collapses to `remaining === 0`, so the leaf test needs no extra check: a call that passes the prune with `left === 0` is a success.

**Dry run (`rolls = 2`, target 7, start):**

| Step | left | remaining | outcome |
|---|---|---|---|
| root | 2 | 7 | in range 2 to 12 |
| face 1 | 1 | 6 | in range 1 to 6 |
| face 6 | 0 | 0 | record `[1, 6]` |
| back, faces 1 to 5 from `[1]` | 0 | 5 to 1 | each rejected (`remaining > 0`) |
| top, face 2 | 1 | 5 | later gives `[2, 5]` |

**Time complexity:** O(6^r) worst case for r throws, much less with the prune because most branches are cut at the last level.

**Space complexity:** O(r) auxiliary depth.

**Edge cases:** `rolls = 0` works only for target 0; targets above `6 × rolls` are rejected at the root.

**Additional test:** `diceSequences(3, 4)` gives the three sequences with one 2.

### Solution 28: Walk Through the Grid

```js
const assert = require('node:assert/strict');

function countGridWalks(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const visited = grid.map((row) => row.map(() => false));
  const moves = [[-1, 0], [0, 1], [1, 0], [0, -1]];

  function walk(row, col) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return 0;
    }
    if (grid[row][col] === 1 || visited[row][col]) {
      return 0;
    }
    if (row === rows - 1 && col === cols - 1) {
      return 1;
    }
    visited[row][col] = true; // choose
    let total = 0;
    for (const [rowStep, colStep] of moves) {
      total += walk(row + rowStep, col + colStep);
    }
    visited[row][col] = false; // un-choose
    return total;
  }

  return walk(0, 0);
}

assert.equal(countGridWalks([[0, 0], [0, 0]]), 2);
assert.equal(countGridWalks([[0, 1], [0, 0]]), 1);
assert.equal(countGridWalks([[1, 0], [0, 0]]), 0);
assert.equal(countGridWalks([[0]]), 1);
assert.equal(countGridWalks([[0, 0, 0], [0, 0, 0], [0, 0, 0]]), 12); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** The checks at the top reject any cell the walker may not enter: outside, a wall, or already on the current path. The end cell returns 1 before it is marked. Every other cell is marked, its four neighbours explored, and the mark removed, so the same cell can appear in a different path. Without the un-mark, the count would be far too low.

**Dry run (2 by 2, no walls):**

| Step | cell | visited | returns |
|---|---|---|---|
| walk(0,0) | (0,0) | (0,0) | up and left are outside; right next |
| walk(0,1) | (0,1) | (0,0), (0,1) | down reaches (1,1): returns 1 |
| back at (0,0), down | (1,0) | (0,0), (1,0) | right reaches (1,1): returns 1 |
| un-mark and total | | none | 2 |

**Time complexity:** Exponential in the number of cells (at most 3 choices per step); fine for the 4 by 4 limit.

**Space complexity:** O(rows × cols) for the visited grid, plus depth at most that many frames.

**Edge cases:** A wall at the start returns 0 at once; a one-cell grid returns 1.

**Additional test:** A 3 by 3 open grid has 12 paths.

### Solution 29: Down-Right Paths With Walls

```js
const assert = require('node:assert/strict');

function countPathsAroundWalls(grid) {
  const rows = grid.length;
  const cols = grid[0].length;

  function paths(row, col) {
    if (row >= rows || col >= cols || grid[row][col] === 1) {
      return 0;
    }
    if (row === rows - 1 && col === cols - 1) {
      return 1;
    }
    return paths(row + 1, col) + paths(row, col + 1);
  }

  return paths(0, 0);
}

assert.equal(countPathsAroundWalls([[0, 0, 0], [0, 1, 0], [0, 0, 0]]), 2);
assert.equal(countPathsAroundWalls([[1]]), 0);
assert.equal(countPathsAroundWalls([[0]]), 1);
assert.equal(countPathsAroundWalls([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]), 20); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** Row and column only grow, so one path never revisits a cell and there is nothing to mark or restore. A call that leaves the grid or lands on a wall returns 0, the end returns 1, and every other call adds the counts of its two moves. Rows and columns never go below 0, so only the upper bounds are checked.

**Dry run (centre blocked, 3 by 3):**

| Call | returns |
|---|---|
| paths(0,0) | sum of (1,0) and (0,1) |
| paths(1,0) | paths(2,0) + paths(1,1); the centre (1,1) is a wall: 0 |
| paths(2,0) | paths(2,1) = paths(2,2) = 1 |
| paths(0,1) | symmetric: 1 |
| total | 2 |

**Time complexity:** O(2^(r + c)) worst case for an r by c grid: the same cell can be reached by many routes, and each route is walked again.

**Space complexity:** O(r + c) auxiliary depth.

**Edge cases:** A wall at the start returns 0; a one-cell open grid returns 1.

**Additional test:** An open 4 by 4 grid has `C(6, 3) = 20` paths.

### Solution 30: Pick k Digits That Sum

```js
const assert = require('node:assert/strict');

function kDigitsThatSum(k, total) {
  const results = [];
  const path = [];

  function explore(start, remaining) {
    if (path.length === k) {
      if (remaining === 0) {
        results.push([...path]);
      }
      return;
    }
    for (let digit = start; digit <= 9; digit += 1) {
      if (digit > remaining) {
        break; // digits only get bigger
      }
      path.push(digit);
      explore(digit + 1, remaining - digit);
      path.pop();
    }
  }

  explore(1, total);
  return results;
}

assert.deepEqual(kDigitsThatSum(3, 9), [[1, 2, 6], [1, 3, 5], [2, 3, 4]]);
assert.deepEqual(kDigitsThatSum(4, 1), []);
assert.deepEqual(kDigitsThatSum(0, 0), [[]]);
assert.deepEqual(kDigitsThatSum(2, 17), [[8, 9]]); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** This is the combinations template over the digits 1 to 9. The size limit decides when a group is complete, and the total decides whether it counts. The `break` prune is safe because the digits ascend: once one is bigger than `remaining`, all later ones are too.

**Dry run (`k = 3`, total 9, first group):**

| Step | start | remaining | path |
|---|---|---|---|
| take 1 | 2 | 8 | 1 |
| take 2 | 3 | 6 | 1, 2 |
| take 3 | 4 | 3 | 1, 2, 3 (full, 3 left over: not recorded) |
| take 4 (from 1, 2) | 5 | 2 | full with remaining 2: not recorded; later `6` gives remaining 0: record `[1, 2, 6]` |

**Time complexity:** O(C(9, k) × k): at most C(9, k) groups are visited.

**Space complexity:** O(k) auxiliary.

**Edge cases:** `k = 0, total = 0` gives `[[]]`; `k = 0` with a positive total gives `[]`; totals that are too small or too large give `[]`.

**Additional test:** `kDigitsThatSum(2, 17)` is `[[8, 9]]`.

### Solution 31: Subsets With Repeated Values

```js
const assert = require('node:assert/strict');

function uniqueSubsets(items) {
  const sorted = [...items].sort((a, b) => a - b);
  const results = [];
  const path = [];

  function explore(start) {
    results.push([...path]);
    for (let index = start; index < sorted.length; index += 1) {
      if (index > start && sorted[index] === sorted[index - 1]) {
        continue; // an equal value was already tried at this level
      }
      path.push(sorted[index]);
      explore(index + 1);
      path.pop();
    }
  }

  explore(0);
  return results;
}

assert.deepEqual(uniqueSubsets([1, 2, 2]), [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]);
assert.deepEqual(uniqueSubsets([2, 2]), [[], [2], [2, 2]]);
assert.deepEqual(uniqueSubsets([]), [[]]);
assert.deepEqual(uniqueSubsets([2, 1, 2]), [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** After sorting, equal values are neighbours. At one level of the tree (one `for` loop), choosing the first 2 or the second 2 gives the same subsets below it, so only the first is used: skip an index when `index > start` and the value equals the previous one. The condition `index > start` keeps the second 2 usable at the next level, where it follows the first 2 on the path. Every call records the path, so each prefix is a subset.

**Dry run (`[1, 2, 2]`):**

| Step | start | path | note |
|---|---|---|---|
| root | 0 | empty | record `[]` |
| take 1, then first 2, then second 2 | 3 | 1, 2, 2 | records `[1]`, `[1, 2]`, `[1, 2, 2]` |
| at start 1: index 2 | 1 | 1 | second 2 skipped (`index > start`, equals the previous) |
| top level, take first 2, then second 2 | 3 | 2, 2 | records `[2]`, `[2, 2]` |
| top level, index 2 | 0 | empty | skipped as a duplicate |

**Time complexity:** O(n × 2^n) worst case for n items (all distinct); sorting adds O(n log n).

**Space complexity:** O(n) auxiliary: the sorted copy, path and depth.

**Edge cases:** All equal values give `n + 1` subsets; the empty list gives `[[]]`.

**Additional test:** Unsorted `[2, 1, 2]` gives the same answer as `[1, 2, 2]`.

### Solution 32: Orderings With Repeated Values

```js
const assert = require('node:assert/strict');

function uniqueOrderings(items) {
  const sorted = [...items].sort((a, b) => a - b);
  const used = sorted.map(() => false);
  const results = [];
  const path = [];

  function explore() {
    if (path.length === sorted.length) {
      results.push([...path]);
      return;
    }
    for (let index = 0; index < sorted.length; index += 1) {
      if (used[index]) {
        continue;
      }
      if (index > 0 && sorted[index] === sorted[index - 1] && !used[index - 1]) {
        continue; // equal values must be used left to right
      }
      used[index] = true;
      path.push(sorted[index]);
      explore();
      path.pop();
      used[index] = false;
    }
  }

  explore();
  return results;
}

assert.deepEqual(uniqueOrderings([1, 1, 2]), [[1, 1, 2], [1, 2, 1], [2, 1, 1]]);
assert.deepEqual(uniqueOrderings([]), [[]]);
assert.deepEqual(uniqueOrderings([1, 1]), [[1, 1]]);
assert.equal(uniqueOrderings([2, 1, 2, 1]).length, 6); // additional test: 4! / (2! * 2!)
console.log('Solution 32: all tests passed');
```

**Approach:** Copies appear when the second 1 is placed before the first 1: the two orders look identical. The rule "an equal value may only be used if the one before it is already on the path" lets the 1s be placed only left to right, which gives each distinct ordering exactly one way to be built. The flag `used[index - 1]` is `false` exactly when the earlier equal value is not on the path.

**Dry run (`[1, 1, 2]`, first level):**

| Step | index tried | decision |
|---|---|---|
| position 1 | 0 (value 1) | allowed: earlier equal value does not exist |
| position 1 | 1 (value 1) | skipped: equal to index 0, which is not used |
| position 1 | 2 (value 2) | allowed: starts the orderings `2, 1, 1` |
| position 2 after 1 | 1 (value 1) | allowed: index 0 is used |
| result order | | `[1, 1, 2]`, `[1, 2, 1]`, `[2, 1, 1]` |

**Time complexity:** O(n × n!) worst case for n items (all distinct).

**Space complexity:** O(n) auxiliary: flags, path, depth.

**Edge cases:** All equal gives one ordering; the empty list gives `[[]]`.

**Additional test:** `[2, 1, 2, 1]` has `4! / (2! × 2!) = 6` orderings.

### Solution 33: Combination Sum Using Each Once

```js
const assert = require('node:assert/strict');

function combinationSumOnce(numbers, target) {
  const sorted = [...numbers].sort((a, b) => a - b);
  const results = [];
  const path = [];

  function explore(start, remaining) {
    if (remaining === 0) {
      results.push([...path]);
      return;
    }
    for (let index = start; index < sorted.length; index += 1) {
      if (index > start && sorted[index] === sorted[index - 1]) {
        continue; // same value already tried at this level
      }
      if (sorted[index] > remaining) {
        break; // sorted, so the rest are too big too
      }
      path.push(sorted[index]);
      explore(index + 1, remaining - sorted[index]);
      path.pop();
    }
  }

  explore(0, target);
  return results;
}

assert.deepEqual(combinationSumOnce([10, 1, 2, 7, 6, 1, 5], 8), [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]);
assert.deepEqual(combinationSumOnce([2, 5], 1), []);
assert.deepEqual(combinationSumOnce([2, 5, 2, 1, 2], 5), [[1, 2, 2], [5]]);
assert.deepEqual(combinationSumOnce([3, 3, 3], 6), [[3, 3]]); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** The recursion uses `index + 1`, so a position is used at most once. The duplicate rule from Problem 31 prevents the same group from being found through different equal values. Sorting makes both the duplicate rule and the `break` prune work. The prune comes after the duplicate check, so a skipped duplicate never needs the `break` test.

**Dry run (sorted `[1, 1, 2, 5, 6, 7, 10]`, target 8, first results):**

| Step | start | remaining | path |
|---|---|---|---|
| take 1 | 1 | 7 | 1 |
| take second 1 (index 1 = start) | 2 | 6 | 1, 1 |
| take 6 later | | 0 | 1, 1, 6 (record) |
| at start 1: second 1 is index 1 = start | | | allowed (not a duplicate at this level) |
| top level, index 1 | 0 | | skipped: equals index 0 |

**Time complexity:** O(2^n) worst case for n numbers; the prunes cut a lot.

**Space complexity:** O(n) auxiliary.

**Edge cases:** A target nobody reaches gives `[]`; equal values can combine, such as `[3, 3]`.

**Additional test:** `[3, 3, 3]` with target 6 gives one group, `[3, 3]`.

### Solution 34: Palindrome Cuts

```js
const assert = require('node:assert/strict');

function isPalindrome(text, left, right) {
  if (left >= right) {
    return true;
  }
  if (text[left] !== text[right]) {
    return false;
  }
  return isPalindrome(text, left + 1, right - 1);
}

function palindromeCuts(text) {
  const results = [];
  const pieces = [];

  function explore(start) {
    if (start === text.length) {
      results.push([...pieces]);
      return;
    }
    for (let end = start + 1; end <= text.length; end += 1) {
      if (isPalindrome(text, start, end - 1)) {
        pieces.push(text.slice(start, end));
        explore(end);
        pieces.pop();
      }
    }
  }

  explore(0);
  return results;
}

assert.deepEqual(palindromeCuts('aab'), [['a', 'a', 'b'], ['aa', 'b']]);
assert.deepEqual(palindromeCuts(''), [[]]);
assert.deepEqual(palindromeCuts('a'), [['a']]);
assert.deepEqual(palindromeCuts('aba'), [['a', 'b', 'a'], ['aba']]); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** A choice is the end of the next piece, which runs from `start` up to `end - 1`. The palindrome check happens **before** recursing, so a bad piece cuts off every cutting that would contain it. The cutting is complete when `start` reaches the end of the text. `isPalindrome` compares the outer characters and recurses inwards; it is true when the pointers meet or cross.

**Dry run (`'aab'`):**

| Step | start | piece | pieces |
|---|---|---|---|
| piece `a` | 1 | a | a |
| piece `a` | 2 | a | a, a |
| piece `b` | 3 | b | a, a, b (record) |
| from start 1: piece `ab` | | not a palindrome | skipped |
| top level, piece `aa` | 2 | aa | then `b`: record `[aa, b]` |

**Time complexity:** O(n × 2^n) worst case for a text of n characters (such as all equal letters): up to `2^(n-1)` cuttings, each costing O(n) to copy and check.

**Space complexity:** O(n) auxiliary.

**Edge cases:** The empty text has one cutting (no pieces); a single letter has one.

**Additional test:** `'aba'` gives `a|b|a` and `aba`.

### Solution 35: Count the Queens Layouts

```js
const assert = require('node:assert/strict');

function countQueens(n) {
  const columns = new Set();
  const slashes = new Set(); // row - column is constant on one diagonal
  const backslashes = new Set(); // row + column is constant on the other

  function place(row) {
    if (row === n) {
      return 1;
    }
    let total = 0;
    for (let column = 0; column < n; column += 1) {
      if (columns.has(column) || slashes.has(row - column) || backslashes.has(row + column)) {
        continue;
      }
      columns.add(column);
      slashes.add(row - column);
      backslashes.add(row + column);
      total += place(row + 1);
      columns.delete(column);
      slashes.delete(row - column);
      backslashes.delete(row + column);
    }
    return total;
  }

  return place(0);
}

assert.equal(countQueens(4), 2);
assert.equal(countQueens(3), 0);
assert.equal(countQueens(1), 1);
assert.equal(countQueens(0), 1);
assert.equal(countQueens(6), 4); // additional test
assert.equal(countQueens(8), 92);
console.log('Solution 35: all tests passed');
```

**Approach:** One queen per row means rows never clash. For the columns and the two diagonals, three sets answer "is it taken" in constant time. A square that is attacked is skipped before recursing, which cuts away all layouts that contain it. The choice (three `add` calls) is undone with three `delete` calls after the recursive call.

**Dry run (`n = 4`, one failed branch):**

| Step | row | columns taken | note |
|---|---|---|---|
| queen at column 0 | 1 | 0 | |
| row 1: columns 0 and 1 attacked, column 2 free | 2 | 0, 2 | |
| row 2: columns 0, 1, 2, 3 all attacked | 2 | 0, 2 | returns 0, un-choose |
| later layouts | | | `[1, 3, 0, 2]` and `[2, 0, 3, 1]` reach row 4 |

**Time complexity:** Exponential: between `n!` (no pruning) and far less; about 2000 calls for `n = 8`.

**Space complexity:** O(n) auxiliary: the three sets and the depth.

**Edge cases:** `n = 0` and `n = 1` give 1; `n = 2` and `n = 3` give 0.

**Additional test:** `countQueens(6)` is 4, `countQueens(8)` is 92.

### Solution 36: Word Path in the Grid

```js
const assert = require('node:assert/strict');

function findWordPath(grid, word) {
  const rows = grid.length;
  const cols = grid[0].length;
  const visited = grid.map((line) => line.split('').map(() => false));
  const path = [];
  const moves = [[-1, 0], [0, 1], [1, 0], [0, -1]];

  function search(row, col, index) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return false;
    }
    if (visited[row][col] || grid[row][col] !== word[index]) {
      return false;
    }
    visited[row][col] = true; // choose
    path.push([row, col]);
    if (index === word.length - 1) {
      return true;
    }
    for (const [rowStep, colStep] of moves) {
      if (search(row + rowStep, col + colStep, index + 1)) {
        return true;
      }
    }
    path.pop(); // un-choose, because this branch failed
    visited[row][col] = false;
    return false;
  }

  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (search(row, col, 0)) {
        return path;
      }
    }
  }
  return null;
}

assert.deepEqual(findWordPath(['ABCE', 'SFCS', 'ADEE'], 'ABCCED'), [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2], [2, 1]]);
assert.equal(findWordPath(['AB'], 'ABA'), null);
assert.deepEqual(findWordPath(['AB'], 'BA'), [[0, 1], [0, 0]]);
assert.equal(findWordPath(['A'], 'AA'), null); // additional test: a cell is used once
console.log('Solution 36: all tests passed');
```

**Approach:** A call matches one letter at one cell. Wrong letters, used cells and cells outside the grid are rejected first. On success the function returns `true` all the way up and leaves the path untouched, so the path is the answer. On failure the cell is popped and unmarked, so another route can use it. A failed start cell leaves the path and marks exactly as they were.

**Dry run (`['AB']`, word `'BA'`):**

| Step | cell | index | path |
|---|---|---|---|
| start (0,0) | A, needs B | 0 | rejected, path empty |
| start (0,1) | B matches | 0 | [0,1] |
| up, right, down: outside; left (0,0) | A matches | 1 | [0,1], [0,0] |
| last letter | | 1 | return `true` |

**Time complexity:** O(R × C × 3^L) worst case for an R by C grid and a word of L letters: each start can branch into at most 3 new cells per step.

**Space complexity:** O(R × C) for the visited grid; depth and path are at most L.

**Edge cases:** A word longer than the number of cells returns `null`; a one-letter word returns the first matching cell.

**Additional test:** `['A']` cannot spell `'AA'`.

### Solution 37: Restore IP Addresses

```js
const assert = require('node:assert/strict');

function restoreIps(digits) {
  const results = [];
  const segments = [];

  function explore(start) {
    if (segments.length === 4) {
      if (start === digits.length) {
        results.push(segments.join('.'));
      }
      return;
    }
    for (let length = 1; length <= 3; length += 1) {
      if (start + length > digits.length) {
        break;
      }
      const segment = digits.slice(start, start + length);
      if (length > 1 && segment[0] === '0') {
        break; // leading zero: longer segments start the same way
      }
      if (Number(segment) > 255) {
        continue;
      }
      segments.push(segment);
      explore(start + length);
      segments.pop();
    }
  }

  explore(0);
  return results;
}

assert.deepEqual(restoreIps('25525511135'), ['255.255.11.135', '255.255.111.35']);
assert.deepEqual(restoreIps('111'), []);
assert.deepEqual(restoreIps('0000'), ['0.0.0.0']);
assert.deepEqual(restoreIps('101023'), ['1.0.10.23', '1.0.102.3', '10.1.0.23', '10.10.2.3', '101.0.2.3']); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** Four levels, each choosing a segment of 1 to 3 digits. A segment is rejected if it would run past the text, if it has a leading zero with more than one digit (then `break`: all longer segments start with the same zero), or if its value exceeds 255 (it is skipped). Four segments only count if they used every digit.

**Dry run (`'0000'`):**

| Step | start | segments | note |
|---|---|---|---|
| length 1 | 1 | 0 | `'0'` is valid |
| length 1 | 2 | 0, 0 | |
| length 1 | 3 | 0, 0, 0 | |
| length 1 | 4 | 0, 0, 0, 0 | 4 segments, `start` is the end: record `0.0.0.0` |
| other lengths | | | `'00'` has a leading zero: break |

**Time complexity:** O(1) in practice: at most `3^4 = 81` leaves, since there are four segments of at most three digits.

**Space complexity:** O(1) auxiliary besides the output: depth 4.

**Edge cases:** Fewer than 4 or more than 12 digits give `[]`; zeros are allowed only alone.

**Additional test:** `'101023'` gives five addresses.

### Solution 38: Count Tile Sequences

```js
const assert = require('node:assert/strict');

function countTileSequences(tiles) {
  const remaining = {};
  for (const letter of tiles) {
    remaining[letter] = (remaining[letter] || 0) + 1;
  }

  function explore() {
    let total = 0;
    for (const letter of Object.keys(remaining)) {
      if (remaining[letter] === 0) {
        continue;
      }
      remaining[letter] -= 1; // choose
      total += 1 + explore(); // this sequence, plus every longer one
      remaining[letter] += 1; // un-choose
    }
    return total;
  }

  return explore();
}

assert.equal(countTileSequences('AAB'), 8);
assert.equal(countTileSequences(''), 0);
assert.equal(countTileSequences('V'), 1);
assert.equal(countTileSequences('ABC'), 15); // additional test: 3 + 6 + 6
assert.equal(countTileSequences('AAABBC'), 188);
console.log('Solution 38: all tests passed');
```

**Approach:** Branching on the **letter** instead of the tile means two equal tiles cannot produce the same sequence twice, so no duplicate check is needed. Each choice creates a new distinct sequence (the `1`), and `explore()` counts all of its extensions. The counts are changed before the recursive call and restored after it.

**Dry run (`'AAB'`, counts A: 2, B: 1):**

| Step | sequence | counted |
|---|---|---|
| choose A | A | 1, plus extensions |
| choose A | AA | 1, plus `AAB` |
| choose B after A | AB | 1, plus `ABA` |
| top level, choose B | B | 1, plus `BA`, `BAA` |
| total | | 8 |

**Time complexity:** O(S × k) where S is the number of sequences (the answer) and k the number of different letters.

**Space complexity:** O(n) auxiliary depth for n tiles, plus the count object.

**Edge cases:** No tiles give 0 (empty sequences are not counted).

**Additional test:** `'ABC'` gives `3 + 6 + 6 = 15`.

### Solution 39: Split Into Dictionary Words

```js
const assert = require('node:assert/strict');

function splitIntoWords(text, dictionary) {
  const words = new Set(dictionary);
  const results = [];
  const chosen = [];

  function explore(start) {
    if (start === text.length) {
      results.push(chosen.join(' '));
      return;
    }
    for (let end = start + 1; end <= text.length; end += 1) {
      const piece = text.slice(start, end);
      if (words.has(piece)) {
        chosen.push(piece);
        explore(end);
        chosen.pop();
      }
    }
  }

  explore(0);
  return results;
}

assert.deepEqual(splitIntoWords('catsanddog', ['cat', 'cats', 'and', 'sand', 'dog']), ['cat sand dog', 'cats and dog']);
assert.deepEqual(splitIntoWords('ab', ['a']), []);
assert.deepEqual(splitIntoWords('aaa', ['a', 'aa']), ['a a a', 'a aa', 'aa a']);
assert.deepEqual(splitIntoWords('x', ['x']), ['x']); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** From `start`, every possible next word is a prefix of the remaining text. Only prefixes found in the set are explored, so dead ends are cut as soon as a piece is not a word. The sentence is complete when `start` reaches the end of the text. The words are joined into a string at that moment, so the shared `chosen` array can keep changing afterwards.

**Dry run (`'catsanddog'`, first sentence):**

| Step | start | piece | chosen |
|---|---|---|---|
| `cat` is a word | 3 | cat | cat |
| `sand` is a word (`s`, `sa`, `san` are not) | 7 | sand | cat, sand |
| `dog` is a word | 10 | dog | cat, sand, dog: record |
| back at start 0 | 0 | cats | then `and`, `dog`: record `cats and dog` |

**Time complexity:** Exponential in the worst case (`aaaa...` with `a` and `aa` gives Fibonacci-many sentences); each prefix check also costs O(n).

**Space complexity:** O(n) auxiliary: depth, chosen words, the set.

**Edge cases:** No valid split gives `[]`; a word may be reused.

**Additional test:** `'x'` with `['x']` gives `['x']`.

### Solution 40: Walk Every Open Cell

```js
const assert = require('node:assert/strict');

function countFullWalks(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const visited = grid.map((row) => row.map(() => false));
  const moves = [[-1, 0], [0, 1], [1, 0], [0, -1]];
  let needed = 0;
  let startRow = 0;
  let startCol = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (grid[row][col] !== -1) {
        needed += 1;
      }
      if (grid[row][col] === 1) {
        startRow = row;
        startCol = col;
      }
    }
  }

  function walk(row, col, visitedCount) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return 0;
    }
    if (grid[row][col] === -1 || visited[row][col]) {
      return 0;
    }
    if (grid[row][col] === 2) {
      return visitedCount + 1 === needed ? 1 : 0;
    }
    visited[row][col] = true;
    let total = 0;
    for (const [rowStep, colStep] of moves) {
      total += walk(row + rowStep, col + colStep, visitedCount + 1);
    }
    visited[row][col] = false;
    return total;
  }

  return walk(startRow, startCol, 0);
}

assert.equal(countFullWalks([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]), 2);
assert.equal(countFullWalks([[0, 1], [2, 0]]), 0);
assert.equal(countFullWalks([[1, 2]]), 1);
assert.equal(countFullWalks([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]]), 4); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** First count the cells that must be covered (everything but obstacles) and find the start. A walk that reaches the `2` cell is valid only if it has already visited `needed - 1` other cells, so the end counts only when every cell has been used. Every other cell is marked, explored in four directions, and unmarked. The end cell stops the walk at once, so a route that reaches it too early is worth 0.

**Dry run (`[[1, 2]]`):**

| Step | cell | visitedCount | returns |
|---|---|---|---|
| needed | | | 2 cells |
| walk(0,0,0) | start | 0 | mark, try the four neighbours |
| up, down, left | outside | | 0 each |
| right: walk(0,1,1) | end cell | 1 | `1 + 1 === 2`: returns 1 |

**Time complexity:** Exponential in the number of cells; at most 3 choices per step, so about 3^(R×C) in the worst case.

**Space complexity:** O(R × C) for the visited grid; depth up to R × C.

**Edge cases:** A neighbour pair with a hole (as in the second example) gives 0; the end adjacent to the start with nothing else gives 1.

**Additional test:** The open 3 by 4 grid gives 4 walks.

### Solution 41: First Queens Layout

```js
const assert = require('node:assert/strict');

function firstQueens(n) {
  const columns = [];

  function isSafe(column) {
    const row = columns.length;
    for (let earlier = 0; earlier < row; earlier += 1) {
      const gap = Math.abs(columns[earlier] - column);
      if (gap === 0 || gap === row - earlier) {
        return false;
      }
    }
    return true;
  }

  function place(row) {
    if (row === n) {
      return true;
    }
    for (let column = 0; column < n; column += 1) {
      if (!isSafe(column)) {
        continue;
      }
      columns.push(column);
      if (place(row + 1)) {
        return true;
      }
      columns.pop();
    }
    return false;
  }

  return place(0) ? columns : null;
}

assert.deepEqual(firstQueens(4), [1, 3, 0, 2]);
assert.equal(firstQueens(3), null);
assert.deepEqual(firstQueens(1), [0]);
assert.deepEqual(firstQueens(6), [1, 3, 5, 0, 2, 4]); // additional test
assert.deepEqual(firstQueens(8), [0, 4, 7, 5, 2, 6, 1, 3]);
console.log('Solution 41: all tests passed');
```

**Approach:** `place` returns a boolean, so the first complete layout makes `true` travel up and stops the search; the board is left in `columns` untouched. A failed row (every column attacked) returns `false`, and the caller removes its queen and tries its next column. The safety test compares columns and diagonals with each earlier queen.

**Dry run (`n = 4`):**

| Step | row | columns | note |
|---|---|---|---|
| col 0 | 1 | 0 | row 1 gets column 2, row 2 has no safe column |
| backtrack | | | row 1 tries column 3, row 2 gets column 1, row 3 has none |
| back to row 0 | 0 | empty | the first queen moves to column 1 |
| col 1, 3, 0, 2 | 4 | 1, 3, 0, 2 | row 4 reached: `true` |

**Time complexity:** Exponential in n; far less than `n^n` thanks to the safety test. Fine for n up to 8.

**Space complexity:** O(n) auxiliary: the columns array and the depth.

**Edge cases:** `n = 2` and `n = 3` return `null`; `n = 1` returns `[0]`.

**Additional test:** `firstQueens(6)` is `[1, 3, 5, 0, 2, 4]`.

### Solution 42: Equal Sum Groups

```js
const assert = require('node:assert/strict');

function canSplitEqualGroups(numbers, groups) {
  const total = numbers.reduce((sum, value) => sum + value, 0);
  if (total % groups !== 0) {
    return false;
  }
  const target = total / groups;
  const sorted = [...numbers].sort((a, b) => b - a);
  if (sorted[0] > target) {
    return false;
  }
  const buckets = new Array(groups).fill(0);

  function place(index) {
    if (index === sorted.length) {
      return true; // every bucket is exactly full, because the total matches
    }
    const triedTotals = new Set();
    for (let bucket = 0; bucket < groups; bucket += 1) {
      if (buckets[bucket] + sorted[index] > target || triedTotals.has(buckets[bucket])) {
        continue;
      }
      triedTotals.add(buckets[bucket]);
      buckets[bucket] += sorted[index];
      if (place(index + 1)) {
        return true;
      }
      buckets[bucket] -= sorted[index];
    }
    return false;
  }

  return place(0);
}

assert.equal(canSplitEqualGroups([4, 3, 2, 3, 5, 2, 1], 4), true);
assert.equal(canSplitEqualGroups([1, 2, 3, 4], 3), false);
assert.equal(canSplitEqualGroups([7], 1), true);
assert.equal(canSplitEqualGroups([2, 2, 2, 2, 3, 4, 5], 4), false); // additional test
console.log('Solution 42: all tests passed');
```

**Approach:** If the numbers fit into buckets that never exceed the target and the grand total is `groups × target`, then once all numbers are placed every bucket must be exactly full. So the base case needs no check. Three prunes keep it small: the divisibility test, the over-target skip, and trying one bucket per distinct current total (empty buckets are interchangeable). Big numbers first make failures show up early.

**Dry run (`[4, 3, 2, 3, 5, 2, 1]`, 4 groups, target 5; sorted `5 4 3 3 2 2 1`):**

| Step | number | buckets after | note |
|---|---|---|---|
| 5 | 5 | 5, 0, 0, 0 | |
| 4 | 4 | 5, 4, 0, 0 | bucket 0 is full: skipped |
| 3 | 3 | 5, 4, 3, 0 | bucket 1 would reach 7 |
| 3 | 3 | 5, 4, 3, 3 | |
| 2, 2, 1 | | 5, 5, 5, 5 | `2` into bucket 2, `2` into bucket 3, `1` into bucket 1 |

**Time complexity:** Exponential: at most `groups^n` placements for n numbers, far fewer with the prunes.

**Space complexity:** O(n) auxiliary: depth, buckets, one small set per call.

**Edge cases:** A number larger than the target gives `false`; one group is always `true`.

**Additional test:** `[2, 2, 2, 2, 3, 4, 5]` has total 20 and target 5, but no split exists.

### Solution 43: Most Unique Pieces

```js
const assert = require('node:assert/strict');

function maxUniqueSplit(text) {
  const used = new Set();
  let best = 0;

  function explore(start, count) {
    if (count + (text.length - start) <= best) {
      return; // even one-letter pieces for the rest could not beat best
    }
    if (start === text.length) {
      best = count;
      return;
    }
    for (let end = start + 1; end <= text.length; end += 1) {
      const piece = text.slice(start, end);
      if (used.has(piece)) {
        continue;
      }
      used.add(piece);
      explore(end, count + 1);
      used.delete(piece);
    }
  }

  explore(0, 0);
  return best;
}

assert.equal(maxUniqueSplit('ababccc'), 5);
assert.equal(maxUniqueSplit('aa'), 1);
assert.equal(maxUniqueSplit('a'), 1);
assert.equal(maxUniqueSplit('abc'), 3); // additional test
assert.equal(maxUniqueSplit('wwwzfvedwfvhsww'), 11);
console.log('Solution 43: all tests passed');
```

**Approach:** The state is where the next piece starts and how many pieces exist. The set holds the pieces of the current path; a piece in the set is skipped and removed again after its branch. `best` is shared. The bound `count + remaining characters` is the most pieces a branch can still reach; if that does not exceed `best`, the branch is dropped. At the end of the text, the bound check has already passed, so `count > best`.

**Dry run (`'aa'`):**

| Step | start | count | note |
|---|---|---|---|
| root | 0 | 0 | bound 2 > 0, continue |
| piece `a` | 1 | 1 | bound 1 + 1 = 2 > 0, continue |
| piece `a` again | | | already in the set: skipped; loop ends |
| back at root, piece `aa` | 2 | 1 | end of text: `best = 1` |

**Time complexity:** Exponential: up to `2^(n-1)` cuttings of a text of n characters; the bound cuts many of them.

**Space complexity:** O(n) auxiliary: depth and the set of pieces.

**Edge cases:** A one-letter text gives 1; all equal letters such as `'aaa'` give 2 (`a` and `aa`).

**Additional test:** `'abc'` gives 3.

### Solution 44: Beautiful Arrangements

```js
const assert = require('node:assert/strict');

function countBeautiful(n) {
  const used = new Array(n + 1).fill(false);

  function place(position) {
    if (position > n) {
      return 1;
    }
    let total = 0;
    for (let value = 1; value <= n; value += 1) {
      if (used[value]) {
        continue;
      }
      if (value % position !== 0 && position % value !== 0) {
        continue; // breaks the rule at this position
      }
      used[value] = true;
      total += place(position + 1);
      used[value] = false;
    }
    return total;
  }

  return place(1);
}

assert.equal(countBeautiful(2), 2);
assert.equal(countBeautiful(4), 8);
assert.equal(countBeautiful(1), 1);
assert.equal(countBeautiful(3), 3);
assert.equal(countBeautiful(6), 36); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** This is the orderings template with a rule check before choosing. A number that breaks the rule at its position is never placed, so no arrangement that would have to be thrown away at the end is ever built. The `used` array is indexed by value (size `n + 1`, so index 0 is unused). The count is returned through the recursion; no arrangement is stored.

**Dry run (`n = 3`):**

| Position | numbers allowed | note |
|---|---|---|
| 1 | 1, 2, 3 | everything divides 1 |
| 2 (after 1) | 2 | 3 fails (`3 % 2` and `2 % 3` both nonzero) |
| 3 (after 1, 2) | 3 | one arrangement: 1, 2, 3 |
| 2 (after 2) | 1 | 3 fails; position 3 then takes 3: arrangement 2, 1, 3 |
| 1 = 3 | | 3, 2, 1 works: total 3 |

**Time complexity:** At most O(n!); much fewer in practice, since the rule rejects most numbers.

**Space complexity:** O(n) auxiliary: flags and depth.

**Edge cases:** `n = 1` gives 1.

**Additional test:** `countBeautiful(6)` is 36.

### Solution 45: Digits to Target Expressions

```js
const assert = require('node:assert/strict');

function expressionsToTarget(digits, target) {
  const results = [];

  function explore(start, text, value, last) {
    if (start === digits.length) {
      if (value === target) {
        results.push(text);
      }
      return;
    }
    for (let end = start + 1; end <= digits.length; end += 1) {
      const piece = digits.slice(start, end);
      if (piece.length > 1 && piece[0] === '0') {
        break; // no leading zeros
      }
      const number = Number(piece);
      if (start === 0) {
        explore(end, piece, number, number);
      } else {
        explore(end, `${text}+${piece}`, value + number, number);
        explore(end, `${text}-${piece}`, value - number, -number);
        explore(end, `${text}*${piece}`, value - last + last * number, last * number);
      }
    }
  }

  explore(0, '', 0, 0);
  return results;
}

assert.deepEqual(expressionsToTarget('123', 6), ['1+2+3', '1*2*3']);
assert.deepEqual(expressionsToTarget('105', 5), ['1*0+5', '10-5']);
assert.deepEqual(expressionsToTarget('00', 0), ['0+0', '0-0', '0*0']);
assert.deepEqual(expressionsToTarget('232', 8), ['2+3*2', '2*3+2']); // additional test
assert.deepEqual(expressionsToTarget('3456237490', 9191), []);
console.log('Solution 45: all tests passed');
```

**Approach:** `value` is the value of the text so far and `last` is the last term that was added or subtracted. For `+` and `-` the new value is simple. For `*` the last term must be multiplied, not the whole value, because multiplication binds tighter: take `last` back out of `value` and put `last * number` in. A piece with a leading zero ends the loop, since longer pieces start with the same zero. The text is a string, so nothing needs undoing.

**Dry run (`'232'`, target 8, the first hit):**

| Step | text | value | last |
|---|---|---|---|
| first number | 2 | 2 | 2 |
| `+3` | 2+3 | 5 | 3 |
| `*2` | 2+3*2 | 5 - 3 + 6 = 8 | 6 |
| end of digits, `8 === target` | | | record `2+3*2` |
| later: `2*3` then `+2` | 2*3+2 | 6 + 2 = 8 | 2 (record) |

**Time complexity:** O(4^n × n) for n digits: at each of the n - 1 gaps there are about four options (join, `+`, `-`, `*`), and each expression string costs O(n).

**Space complexity:** O(n) auxiliary depth; strings are built along the way.

**Edge cases:** Leading zeros are never produced; a single digit gives a result only if it equals the target.

**Additional test:** `'232'` with target 8 gives `2+3*2` and `2*3+2`.

### Solution 46: The k-th Ordering Without Listing

```js
const assert = require('node:assert/strict');

function factorial(number) {
  if (number <= 1) {
    return 1;
  }
  return number * factorial(number - 1);
}

function kthOrdering(n, k) {
  const used = new Array(n + 1).fill(false);
  let left = k; // position inside the block we are currently in

  function build(text) {
    if (text.length === n) {
      return text;
    }
    const blockSize = factorial(n - text.length - 1);
    for (let digit = 1; digit <= n; digit += 1) {
      if (used[digit]) {
        continue;
      }
      if (left > blockSize) {
        left -= blockSize; // skip every ordering that starts with this digit
        continue;
      }
      used[digit] = true;
      return build(text + digit);
    }
    return text; // never reached when 1 <= k <= n!
  }

  return build('');
}

assert.equal(kthOrdering(3, 3), '213');
assert.equal(kthOrdering(4, 9), '2314');
assert.equal(kthOrdering(1, 1), '1');
assert.equal(kthOrdering(3, 6), '321'); // additional test: the last one
assert.equal(kthOrdering(4, 1), '1234');
console.log('Solution 46: all tests passed');
```

**Approach:** With `m` digits free after the current choice, every unused digit owns a block of `m!` orderings. If `left` is bigger than the block, the answer is not in it, so the whole block is skipped by subtraction, which is a prune that skips thousands of leaves at once. Otherwise the answer is inside, so choose the digit and descend. Only one path is ever followed, so there is no un-choose.

**Dry run (`n = 4`, k = 9):**

| Step | text | blockSize | left | decision |
|---|---|---|---|---|
| position 1, digit 1 | empty | 6 | 9 | 9 > 6: skip, left 3 |
| digit 2 | empty | 6 | 3 | 3 <= 6: choose `2` |
| position 2, digit 1 | 2 | 2 | 3 | 3 > 2: skip, left 1 |
| digit 3 | 2 | 2 | 1 | choose `3` |
| the rest | 23 | 1 | 1 | digits `1` then `4`: `2314` |

**Time complexity:** O(n²): n positions, each scanning up to n digits (plus factorial calls of depth up to n).

**Space complexity:** O(n) auxiliary: depth and the flags.

**Edge cases:** `k = 1` gives the sorted digits; `k = n!` gives the reversed digits.

**Additional test:** `kthOrdering(3, 6)` is `'321'`.

### Solution 47: Color the Map

```js
const assert = require('node:assert/strict');

function colorTheMap(neighbors, colors) {
  const assigned = neighbors.map(() => -1);

  function isFree(region, color) {
    for (const other of neighbors[region]) {
      if (assigned[other] === color) {
        return false;
      }
    }
    return true;
  }

  function assign(region) {
    if (region === neighbors.length) {
      return true;
    }
    for (let color = 0; color < colors; color += 1) {
      if (!isFree(region, color)) {
        continue;
      }
      assigned[region] = color; // choose
      if (assign(region + 1)) {
        return true;
      }
      assigned[region] = -1; // un-choose
    }
    return false;
  }

  return assign(0) ? assigned : null;
}

const triangle = [[1, 2], [0, 2], [0, 1]];
assert.deepEqual(colorTheMap(triangle, 3), [0, 1, 2]);
assert.equal(colorTheMap(triangle, 2), null);
assert.deepEqual(colorTheMap([], 1), []);
assert.deepEqual(colorTheMap([[1, 3], [0, 2], [1, 3], [0, 2]], 2), [0, 1, 0, 1]); // additional test
assert.equal(colorTheMap([[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]], 2), null); // 5 in a ring
console.log('Solution 47: all tests passed');
```

**Approach:** Region by region, try every color and keep only those no neighbour has. A color that fits now might still make a later region impossible, so a failed `assign` makes the caller reset the region to `-1` and try its next color. Neighbours that are not colored yet have `-1`, which never equals a real color, so the check needs no special case.

**Dry run (triangle, 2 colors):**

| Step | region | assigned | note |
|---|---|---|---|
| region 0, color 0 | 1 | 0, -1, -1 | |
| region 1: color 0 blocked, color 1 | 2 | 0, 1, -1 | |
| region 2: colors 0 and 1 both blocked | 2 | 0, 1, -1 | returns `false` |
| back: region 1 has no other color | 1 | 0, -1, -1 | region 0 tries color 1, and the same failure repeats; `null` |

**Time complexity:** O(colors^n × d) worst case for n regions with d neighbours each; the free-color check cuts many branches.

**Space complexity:** O(n) auxiliary: the colors array and the depth.

**Edge cases:** No regions give `[]`; a region with no neighbours always gets color 0.

**Additional test:** A ring of four regions is colored `[0, 1, 0, 1]`; a ring of five cannot use two colors.

### Solution 48: Count Room Tours

```js
const assert = require('node:assert/strict');

function countRoomTours(doors) {
  const roomCount = doors.length;
  const visited = doors.map(() => false);

  function tour(room, count) {
    if (count === roomCount) {
      return 1;
    }
    let total = 0;
    for (const next of doors[room]) {
      if (visited[next]) {
        continue;
      }
      visited[next] = true;
      total += tour(next, count + 1);
      visited[next] = false;
    }
    return total;
  }

  let tours = 0;
  for (let start = 0; start < roomCount; start += 1) {
    visited[start] = true;
    tours += tour(start, 1);
    visited[start] = false;
  }
  return tours;
}

assert.equal(countRoomTours([[1, 2], [0, 2], [0, 1]]), 6);
assert.equal(countRoomTours([[1], [0, 2], [1]]), 2);
assert.equal(countRoomTours([[]]), 1);
assert.equal(countRoomTours([]), 0);
assert.equal(countRoomTours([[1, 2, 3], [0, 2, 3], [0, 1, 3], [0, 1, 2]]), 24); // additional test: K4
console.log('Solution 48: all tests passed');
```

**Approach:** Choosing a room means marking it; exploring means visiting its doors; un-choosing removes the mark so other tours can pass through. A tour is finished when `count` equals the number of rooms, which is also the only way every room was visited exactly once. The outer loop only picks the starting room; the recursion does the real work.

**Dry run (corridor `[[1], [0, 2], [1]]`):**

| Step | room | count | note |
|---|---|---|---|
| start 0 | 0 | 1 | |
| door to 1 | 1 | 2 | room 0 is visited, so only room 2 |
| door to 2 | 2 | 3 | `3 === 3`: returns 1 |
| start 1 | 1 | 1 | tries 0 then 2; each is a dead end (the other end is unreachable): 0 |
| start 2 | 2 | 1 | symmetric to start 0: 1; total 2 |

**Time complexity:** O(n × d^(n-1)) worst case for n rooms with at most d doors each; a complete graph gives about n!.

**Space complexity:** O(n) auxiliary: flags and depth.

**Edge cases:** No rooms give 0 (no tour starts); a single room gives 1.

**Additional test:** Four rooms that all connect give `4! = 24` tours.

### Solution 49: Longest Unique Concatenation

```js
const assert = require('node:assert/strict');

function maxUniqueConcat(words) {
  const used = new Set();
  let best = 0;

  function canTake(word) {
    const inWord = new Set();
    for (const letter of word) {
      if (used.has(letter) || inWord.has(letter)) {
        return false;
      }
      inWord.add(letter);
    }
    return true;
  }

  function explore(index, length) {
    if (index === words.length) {
      best = Math.max(best, length);
      return;
    }
    explore(index + 1, length); // skip
    if (canTake(words[index])) {
      for (const letter of words[index]) {
        used.add(letter);
      }
      explore(index + 1, length + words[index].length); // take
      for (const letter of words[index]) {
        used.delete(letter);
      }
    }
  }

  explore(0, 0);
  return best;
}

assert.equal(maxUniqueConcat(['un', 'iq', 'ue']), 4);
assert.equal(maxUniqueConcat(['aa', 'bb']), 0);
assert.equal(maxUniqueConcat([]), 0);
assert.equal(maxUniqueConcat(['cha', 'r', 'act', 'ers']), 6); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** This is skip-or-take with a condition on the take branch. `canTake` rejects a word that repeats a letter inside itself or shares a letter with the chosen words. On a take, its letters are added to the set, and after the recursive call they are removed, which is the un-choose. The length is carried as a number, and `best` is updated at the leaves.

**Dry run (`['un', 'iq', 'ue']`):**

| Step | index | used letters | length |
|---|---|---|---|
| skip, skip, skip | 3 | none | 0, best 0 |
| skip, skip, take `ue` | 3 | u, e | 2, best 2 |
| skip, take `iq`, take `ue` | 3 | i, q, u, e | 4, best 4 |
| take `un`, take `iq`; `ue` shares `u` | 3 | u, n, i, q | 4 |

**Time complexity:** O(2^n × L) for n words of at most L letters; the take branch is often rejected, which prunes.

**Space complexity:** O(n + 26) auxiliary: depth plus at most 26 used letters.

**Edge cases:** A word that repeats a letter is never taken; no words give 0.

**Additional test:** `['cha', 'r', 'act', 'ers']` gives 6: `cha` and `ers` together have six different letters.

### Solution 50: Maze Path With Backtracking

```js
const assert = require('node:assert/strict');

function solveMaze(maze) {
  const rows = maze.length;
  const cols = maze[0].length;
  const visited = maze.map((line) => line.split('').map(() => false));
  const path = [];
  const moves = [[1, 0], [0, 1], [-1, 0], [0, -1]]; // down, right, up, left
  let startRow = 0;
  let startCol = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (maze[row][col] === 'S') {
        startRow = row;
        startCol = col;
      }
    }
  }

  function search(row, col) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return false;
    }
    if (maze[row][col] === '#' || visited[row][col]) {
      return false;
    }
    visited[row][col] = true;
    path.push([row, col]);
    if (maze[row][col] === 'E') {
      return true;
    }
    for (const [rowStep, colStep] of moves) {
      if (search(row + rowStep, col + colStep)) {
        return true;
      }
    }
    path.pop(); // dead end: leave the path (the visited mark stays)
    return false;
  }

  return search(startRow, startCol) ? path : null;
}

assert.deepEqual(solveMaze(['S...', '.##.', '..#E']), [[0, 0], [0, 1], [0, 2], [0, 3], [1, 3], [2, 3]]);
assert.equal(solveMaze(['S#E']), null);
assert.deepEqual(solveMaze(['SE']), [[0, 0], [0, 1]]);
assert.deepEqual(solveMaze(['S.E', '.#.']), [[0, 0], [0, 1], [0, 2]]); // additional test: dead end undone
console.log('Solution 50: all tests passed');
```

**Approach:** Entering a cell marks it and adds it to the path. If the cell is `E` the function returns `true`, and `true` travels up through the calls with the path left as it is. If all four directions fail, the cell is removed from the path and `false` goes up. The visited mark is deliberately kept: unlike Problem 28, only one path is needed, and a cell that failed once cannot lead to the exit later, so the search visits each cell at most once.

**Dry run (`['S...', '.##.', '..#E']`, first steps):**

| Step | cell | path length | note |
|---|---|---|---|
| start | (0,0) | 1 | down first |
| down | (1,0) | 2 | down again |
| down | (2,0) | 3 | down is outside; right (2,1) |
| right | (2,1) | 4 | no way on: (2,2) is a wall; pop (2,1), (2,0), (1,0) |
| back at (0,0), right | (0,1) | 2 | then (0,2), (0,3), (1,3), (2,3) = `E` |

**Time complexity:** O(R × C) for an R by C maze: every cell is entered at most once because marks stay.

**Space complexity:** O(R × C) for the visited grid; the path and depth are at most R × C.

**Edge cases:** A wall between `S` and `E` gives `null`; `S` next to `E` gives a two-cell path.

**Additional test:** `['S.E', '.#.']` first tries the dead-end cell below `S`, then goes right.
