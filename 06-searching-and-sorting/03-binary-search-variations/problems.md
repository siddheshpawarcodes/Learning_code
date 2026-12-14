# Binary Search Variations and Boundary Handling: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 6** · **Level 3**
> **Prerequisites:** [Binary Search](../02-binary-search/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Write the border loop (`high = length`, `while (low < high)`, `low = mid + 1`, `high = mid`) from memory and say why each part is there.
- Find the lower bound and the upper bound of a value, and say which comparison (`<` or `<=`) gives which.
- Build the first position, last position, count, insertion point, floor, ceiling, strict neighbours and range counts from the two bounds, with the range and value checks that prevent wrong answers.
- Use the same loop on descending data, strings, records compared by a key, matrices read row by row, and yes/no questions that use the index.
- Search rotated arrays (with and without repeated values), find peaks, and compute integer square roots.
- Choose between the exact-match loop and the border loop, and between `mid + 1`, `mid` and `mid - 1`, with a reason.
- Test boundary code against a slow, certainly correct version on every small input.
- Combine searches: probing a big list, doubling to find a limit, and finding order statistics of two sorted arrays.

## The concept in brief

Many questions about a sorted list are really "where does the answer change from no to yes?". If the answers to a yes/no question read `no, no, no, yes, yes` (a **clean border**), then a binary search finds the first yes by looking at the middle: a **no** moves `low` past `mid`, a **yes** moves `high` to `mid`. Starting with `high = length` lets "nobody says yes" be an answer.

| Question about each item | Name | Result |
|---|---|---|
| is it at least the target? | lower bound | first position with `value >= target` (the number of smaller items) |
| is it greater than the target? | upper bound | first position with `value > target` |
| is it at most the last item? (rotated array) | rotated minimum | position of the smallest item |
| is the next item smaller? (mountain) | peak | position of the top |
| is `mid * mid` above the number? | integer square root | first such `mid`, minus one |

Everything else (first, last, count, floor, ceiling, closest, ranges) is one or two bounds plus a check.

## Syntax and important rules

```text
low = 0;  high = length;                  // one past the end is a legal answer
while (low < high):
    mid = low + Math.floor((high - low) / 2)
    if the answer at mid is "no":  low = mid + 1
    else:                          high = mid
return low                                // check low < length before reading items[low]
```

1. **Pair the moves with the loop condition.** `high = mid` goes with `while (low < high)`. `high = mid - 1` goes with `while (low <= high)` (the exact-match loop of the previous lesson).
2. **Lower bound uses `<`, upper bound uses `<=`** as the "no" test. That one `=` decides which side equal values fall on.
3. **A bound is a position, not proof.** Check the range (`index < length`, `index >= 0`) first, then the value.
4. **Say what "not found" returns:** `-1` for positions, `null` for values, never `undefined` by accident.
5. **Test the edges every time:** empty array, one item, below everything, above everything, duplicates, first and last item.
6. **Complexity:** a border search takes about log2(n) passes: O(log n) time, O(1) auxiliary space. Say what n is. Searching each row of a matrix, or each item of a list, multiplies by the number of searches.
7. **No shortcuts:** do not use `indexOf`, `includes`, `find` or `sort` to do the searching or ordering that a problem teaches.

## Worked examples

### Worked Example 1: Smallest Whole Number Whose Cube Reaches N

**Restate the task.** Given a whole number `target`, return the smallest whole number `c` such that `c * c * c >= target`.

**Inputs and outputs.** Input: `target` (integer, `0 <= target <= 1000000000000`). Output: an integer.

**Example by hand.** The cubes are 0, 1, 8, 27, 64, ... For `target = 30` the first cube that reaches 30 is 64 (`4 * 4 * 4`), so the answer is 4. For `target = 27` it is 3.

**Thinking about the search.** The cubes form a sorted list that we never write down. Ask each candidate `c` "is `c * c * c >= target`?". The answers read no, no, yes, yes, so the first yes is the answer. Candidates run from 0 to `target`: for `target >= 1` the number `target` itself works (`target * target * target >= target`), so the border is at most `target`, and `high = target` allows it as the answer.

**Pseudocode.**

```text
low = 0, high = target
while low < high:
    mid = middle of low and high
    if mid * mid * mid < target: low = mid + 1
    else: high = mid
return low
```

**Code, with a test and its verified output.**

```js
function cubeRootRoundedUp(target) {
  let low = 0;
  let high = target;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mid * mid * mid < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

console.log(cubeRootRoundedUp(30));
console.log(cubeRootRoundedUp(27));
console.log(cubeRootRoundedUp(0));
console.log(cubeRootRoundedUp(1));
console.log(cubeRootRoundedUp(1000000));
```

```output
4
3
0
1
100
```

**Why it works, by trace.** For 30: `low = 0`, `high = 30`, `mid = 15` (3375, not below 30) gives `high = 15`; `mid = 7` (343) gives `high = 7`; `mid = 3` (27 is below 30) gives `low = 4`; `mid = 5` (125) gives `high = 5`; `mid = 4` (64) gives `high = 4`. The answer is 4. Time O(log target), auxiliary space O(1).

### Worked Example 2: Count Strictly Between Two Values

**Restate the task.** In a sorted array, count the items `v` with `lowerLimit < v < upperLimit`, with both limits **excluded**. If `lowerLimit >= upperLimit` the answer is 0.

**Inputs and outputs.** Input: `sortedNumbers` (ascending, repeats allowed), `lowerLimit`, `upperLimit`. Output: a non-negative integer.

**Example by hand.** In `[1, 3, 3, 5, 8, 8, 8, 12]` with limits 3 and 8, only the 5 lies strictly between, so the answer is 1.

**Thinking about the search.** Items that are **at most** `lowerLimit` must be excluded, and there are `upperBound(lowerLimit)` of them. Items that are **below** `upperLimit` number `lowerBound(upperLimit)`. The items we want are in the second group but not in the first. The two bounds are different here (upper for the lower limit, lower for the upper limit), because both limits are excluded.

**Pseudocode.**

```text
if lowerLimit >= upperLimit: return 0
atMostLower = number of items <= lowerLimit
belowUpper  = number of items <  upperLimit
return belowUpper - atMostLower
```

**Code, with a test and its verified output.**

```js
function countBefore(sortedNumbers, limit, includeEqual) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const isNo = includeEqual ? sortedNumbers[mid] <= limit : sortedNumbers[mid] < limit;
    if (isNo) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function countStrictlyBetween(sortedNumbers, lowerLimit, upperLimit) {
  if (lowerLimit >= upperLimit) {
    return 0;
  }
  const atMostLower = countBefore(sortedNumbers, lowerLimit, true);
  const belowUpper = countBefore(sortedNumbers, upperLimit, false);
  return belowUpper - atMostLower;
}

const data = [1, 3, 3, 5, 8, 8, 8, 12];
console.log(countStrictlyBetween(data, 3, 8));
console.log(countStrictlyBetween(data, 2, 9));
console.log(countStrictlyBetween(data, 8, 8));
console.log(countStrictlyBetween(data, 8, 3));
console.log(countStrictlyBetween(data, 0, 100));
```

```output
1
6
0
0
8
```

**Why it works, by trace.** For limits 3 and 8: four items are below 8 is wrong, so check by counting: the items below 8 are 1, 3, 3, 5, which is 4. The items at most 3 are 1, 3, 3, which is 3. The answer is `4 - 3 = 1`. For limits 2 and 9: items below 9 are 7 and items at most 2 are 1, so the answer is `7 - 1 = 6`. The check `lowerLimit >= upperLimit` protects the subtraction when the limits are equal or inverted. Time O(log n), auxiliary space O(1).

## How to use this file

1. **Pick the next problem in order.** Each problem adds a small idea to the earlier ones.
2. **Say the yes/no question out loud** before you write any code. If you cannot say it, the loop is not ready.
3. **Try before you peek.** Open the hints one at a time: Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode (never the finished code).
4. **Dry run on paper.** Use a small input and a table with `low`, `high`, `mid` and the decision for each pass.
5. **Write the code in a separate file** (for example `problem-07.js`), call your function on the examples, and test the edges: empty array, one item, below and above everything.
6. **Only then read the solution.** Compare approaches, check the complexity notes, and run the solution file to see the assertions pass.

Difficulty bands: 1 to 20 are **Beginner** (1 to 10 are direct uses of one idea, 11 to 20 are variations and debugging), 21 to 30 are **Basic**, 31 to 40 are **Intermediate**, and 41 to 50 are **Medium** (interview-style combinations). In the examples, `null` means "nothing found", and when a problem says "in place" the function changes the array it receives.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Lower Bound Position | Beginner | The border loop with `<`: first item at least the target |
| 2 | Upper Bound Position | Beginner | The same loop with `<=`: first item greater than the target |
| 3 | First Occurrence of a Word | Beginner | Lower bound on strings, then a range check and a value check |
| 4 | Last Occurrence of a Value | Beginner | Upper bound minus one, with an index guard |
| 5 | Count a Value Quickly | Beginner | Upper bound minus lower bound, O(log n) |
| 6 | Largest Value Not Above | Beginner | Floor: the item before the upper bound, or `null` |
| 7 | Smallest Value Not Below | Beginner | Ceiling: the item at the lower bound, or `null` |
| 8 | Where Could It Go | Beginner | Both insertion points that keep the array sorted |
| 9 | Insert After Equals | Beginner | Insertion point after equal records, shifting to make room |
| 10 | Count in a Range | Beginner | Two bounds for an inclusive range, and an inverted range |
| 11 | Fix the Missing Last Slot | Beginner | Debugging `high = length - 1` in the border loop |
| 12 | Fix the Endless Search | Beginner | Debugging a `<=` loop condition that never ends |
| 13 | Strict Neighbours | Beginner | Largest smaller and smallest larger value, both strict |
| 14 | Descending Lower Bound | Beginner | Flipping the yes/no question for a descending array |
| 15 | Words With a Prefix | Beginner | A block of words found with two string bounds |
| 16 | Events in a Time Window | Beginner | Searching records by a key and slicing a half-open window |
| 17 | Write the Template Once | Beginner | The border loop over a yes/no function instead of an array |
| 18 | Pick the Tax Bracket | Beginner | Floor index on thresholds, read from a parallel array |
| 19 | Fix the Arbitrary Duplicate | Beginner | Why an early return finds the wrong copy; two fixes |
| 20 | Where Do You Stand | Beginner | Below, tied and above from two bounds |
| 21 | Closest in a Sorted List | Basic | Comparing the two neighbours of the lower bound |
| 22 | Nearest Perfect Square | Basic | Integer square root, then the closer of two squares |
| 23 | Next Greatest Letter | Basic | Upper bound with wrap-around |
| 24 | Last Cell Holding a Value | Basic | Upper bound over flat positions of a matrix |
| 25 | Oldest Entry in a Ring Buffer | Basic | Rotated minimum on records, compared by a key |
| 26 | Peak With a Flat Top | Basic | A `<` versus `<=` decision on a plateau |
| 27 | One Helper for Both Bounds | Basic | One boundary function with a flag, used twice |
| 28 | First Gap in a Run | Basic | A yes/no question that uses the index as well as the value |
| 29 | Index Equals Value | Basic | Finding where `value - index` changes sign |
| 30 | Count the Reads | Basic | Comparing array reads of the exact-match and border loops |
| 31 | Rotated Search in One Pass | Intermediate | Deciding which half is sorted at every step |
| 32 | Find Any Peak | Intermediate | Following the uphill side in an array with many hills |
| 33 | Count Negatives Row by Row | Intermediate | One boundary search per row of a matrix |
| 34 | Single Element in Sorted Pairs | Intermediate | A yes/no question based on index parity |
| 35 | Kth Missing Positive | Intermediate | Counting missing numbers before each item |
| 36 | Common Values by Probing | Intermediate | Searching a big array for each item of a small one |
| 37 | Search an Unknown-Length List | Intermediate | Doubling to find an upper limit, then a border search |
| 38 | Setting History Lookup | Intermediate | A class whose lookup is a floor search by time |
| 39 | Rotated Minimum With Duplicates | Intermediate | Equal items break the comparison; shrink by one |
| 40 | Rows and Columns Both Sorted | Intermediate | A search per row, compared with the staircase walk |
| 41 | Raffle Tickets | Medium | Prefix sums and an upper bound to find an owner |
| 42 | H-Index of a Sorted List | Medium | A yes/no question that compares value with remaining count |
| 43 | Next Meeting for Each Meeting | Medium | A lower bound on one field of many records |
| 44 | Count Smaller After Self | Medium | Lower bound as insertion point while building a sorted list |
| 45 | Patience Tails | Medium | Lower bound inside a longest-increasing-subsequence loop |
| 46 | Search in a Mountain | Medium | Peak first, then an ascending and a descending search |
| 47 | Rotated Search With Duplicates | Medium | Rotated search when equal items hide the sorted half |
| 48 | Exhaustive Boundary Check | Medium | Testing a function on every small sorted array |
| 49 | Kth Smallest in Two Sorted Arrays | Medium | Searching for how many items to take from the first array |
| 50 | Median of Two Sorted Arrays | Medium | Two order statistics from the partition search |

## Problems

### Problem 01: Lower Bound Position

- **Difficulty:** Beginner
- **Concepts:** border loop, `high = length`, lower bound, `<`
- **Problem description:** Write `lowerBound(sortedNumbers, target)` that returns the **lower bound** of `target`: the first position whose value is greater than or equal to `target`. If every value is smaller than `target`, return the array length (the position just after the last item). The array may contain equal values. Almost every problem in this file is built on this function, so write it with the loop from the lesson, where `high` starts at `sortedNumbers.length`.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer.
- **Output:** An integer from `0` to `sortedNumbers.length`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time, where n is the array length.
- **Example:**

  ```text
  Input:  lowerBound([10, 20, 20, 30, 40], 20)
  Output: 1
  Input:  lowerBound([10, 20, 20, 30, 40], 25)
  Output: 3
  Input:  lowerBound([10, 20, 20, 30, 40], 50)
  Output: 5
  Input:  lowerBound([], 7)
  Output: 0
  ```

- **Explanation:** The first 20 sits at index 1, so that is the first item that is at least 20. The value 25 is missing: the items below it are 10, 20, 20, so the border is at index 3. The value 50 is above everything, so the answer is the length, 5. An empty array has no items, so the answer is 0.
- **Hints:**
  - **Hint 1:** Ask "is this item at least the target?" about every item. What do the answers look like from left to right?
  - **Hint 2:** Keep `low = 0` and `high = sortedNumbers.length`. If the item at `mid` is smaller than the target, the border is after it. Otherwise that item might be the border itself.
  - **Hint 3:** While `low < high`: compute `mid = low + Math.floor((high - low) / 2)`. If `sortedNumbers[mid] < target` set `low = mid + 1`, else set `high = mid`. Return `low`.
- **Starter code:**

  ```js
  function lowerBound(sortedNumbers, target) {
    // TODO: border loop with low = 0 and high = sortedNumbers.length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Upper Bound Position

- **Difficulty:** Beginner
- **Concepts:** border loop, upper bound, `<=`, equal values on the "no" side
- **Problem description:** Write `upperBound(sortedNumbers, target)` that returns the **upper bound** of `target`: the first position whose value is strictly greater than `target`. If no value is greater, return the array length. The only difference from Problem 01 is what happens to items that are equal to `target`: here they count as "not yet past the target".
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer.
- **Output:** An integer from `0` to `sortedNumbers.length`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  upperBound([10, 20, 20, 30, 40], 20)
  Output: 3
  Input:  upperBound([10, 20, 20, 30, 40], 25)
  Output: 3
  Input:  upperBound([10, 20, 20, 30, 40], 40)
  Output: 5
  Input:  upperBound([10, 20, 20, 30, 40], 5)
  Output: 0
  ```

- **Explanation:** The two 20s sit at indexes 1 and 2, so the first item above 20 is the 30 at index 3. The value 25 is missing, and the first item above it is again the 30 at index 3. Nothing is greater than 40, so the answer is the length, 5. Every item is greater than 5, so the answer is 0.
- **Hints:**
  - **Hint 1:** Compare with Problem 01. Which items should now say "no": those smaller than the target, or those that are not larger?
  - **Hint 2:** Items equal to the target must say "no", so that the border lands after the run of equal values. Only one comparison changes.
  - **Hint 3:** Use the same loop as Problem 01. If `sortedNumbers[mid] <= target` set `low = mid + 1`, else set `high = mid`. Return `low`.
- **Starter code:**

  ```js
  function upperBound(sortedNumbers, target) {
    // TODO: the same border loop as lowerBound, but items equal to the target say "no"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: First Occurrence of a Word

- **Difficulty:** Beginner
- **Concepts:** lower bound on strings, range check before reading, returning `-1`
- **Problem description:** A dictionary file keeps its words in alphabetical order, and some words appear several times (once per meaning). Write `firstIndexOfWord(sortedWords, word)` that returns the position of the **first** copy of `word`, or `-1` if the word is not in the list. Do not stop at the first copy you happen to meet: the answer must be the leftmost one.
- **Input:** `sortedWords`, an array of lower-case words in dictionary order (equal words are next to each other); `word`, a string.
- **Output:** The index of the first copy of `word`, or `-1`.
- **Constraints:** `0 <= sortedWords.length <= 100000`. Use O(log n) time. Strings compare with `<` and `===` in dictionary order.
- **Example:**

  ```text
  Input:  firstIndexOfWord(['ant', 'bee', 'bee', 'bee', 'cat'], 'bee')
  Output: 1
  Input:  firstIndexOfWord(['ant', 'bee', 'bee', 'bee', 'cat'], 'cow')
  Output: -1
  Input:  firstIndexOfWord(['ant', 'bee', 'cat'], 'zebra')
  Output: -1
  Input:  firstIndexOfWord([], 'ant')
  Output: -1
  ```

- **Explanation:** The word `'bee'` appears at indexes 1, 2 and 3, and the first copy is at index 1. `'cow'` would sit between `'cat'` and the end, so it is missing. `'zebra'` is above every word, so the lower bound is the length, which is not a real position: the answer must be `-1`.
- **Hints:**
  - **Hint 1:** Which position would the lower bound of the word give? Is the word really there?
  - **Hint 2:** Strings compare with `<` in dictionary order, so the loop is the same as for numbers. After the loop you must still check that the position exists and holds the word.
  - **Hint 3:** Run the border loop to get `index`. Return `index` when `index < sortedWords.length` and `sortedWords[index] === word`. Otherwise return `-1`.
- **Starter code:**

  ```js
  function firstIndexOfWord(sortedWords, word) {
    // TODO: find the lower bound of the word, then check that it is really the word
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Last Occurrence of a Value

- **Difficulty:** Beginner
- **Concepts:** upper bound minus one, guard `index >= 0`, value check
- **Problem description:** A sorted list of daily sales counts has repeated values. Write `lastIndexOfValue(sortedNumbers, target)` that returns the position of the **last** copy of `target`, or `-1` if the value is not in the list. The last copy sits just before the first item that is larger than `target`.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer.
- **Output:** The index of the last copy of `target`, or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  lastIndexOfValue([1, 3, 3, 3, 5, 8], 3)
  Output: 3
  Input:  lastIndexOfValue([1, 3, 3, 3, 5, 8], 8)
  Output: 5
  Input:  lastIndexOfValue([1, 3, 3, 3, 5, 8], 4)
  Output: -1
  Input:  lastIndexOfValue([1, 3, 3, 3, 5, 8], 0)
  Output: -1
  ```

- **Explanation:** The first item greater than 3 is the 5 at index 4, so the last 3 is at index 3. For 8 nothing is greater, the upper bound is 6, and one step back is index 5. The value 4 is missing: the item just before the upper bound is the 3, which is not 4. For 0 the upper bound is 0, and one step back is `-1`, which is not a position.
- **Hints:**
  - **Hint 1:** The last 3 is the item just before the first item that is bigger than 3.
  - **Hint 2:** Find the upper bound (the first item greater than the target), step back one position, and then check what is there.
  - **Hint 3:** Border loop with `sortedNumbers[mid] <= target` giving `low = mid + 1`. Let `index = low - 1`. Return `index` only when `index >= 0` and `sortedNumbers[index] === target`; otherwise `-1`.
- **Starter code:**

  ```js
  function lastIndexOfValue(sortedNumbers, target) {
    // TODO: find the upper bound, step back one, and check the value there
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Count a Value Quickly

- **Difficulty:** Beginner
- **Concepts:** upper bound minus lower bound, O(log n) counting
- **Problem description:** A telemetry system stores millions of sorted sensor readings, and the same reading can appear many times. Write `countValue(sortedNumbers, target)` that returns how many times `target` appears. A loop that visits every item is too slow here: the function must use two boundary searches, so that counting ten million equal readings costs only a few dozen steps.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer.
- **Output:** A non-negative integer: the number of items equal to `target`.
- **Constraints:** `0 <= sortedNumbers.length <= 1000000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  countValue([4, 4, 4, 4, 4], 4)
  Output: 5
  Input:  countValue([1, 2, 2, 3], 2)
  Output: 2
  Input:  countValue([1, 2, 2, 3], 7)
  Output: 0
  Input:  countValue([], 1)
  Output: 0
  ```

- **Explanation:** In `[1, 2, 2, 3]` the run of 2s starts at index 1 (the lower bound) and ends just before index 3 (the upper bound), so there are `3 - 1 = 2` of them. A missing value has equal bounds, so the count is 0. In an empty array both bounds are 0.
- **Hints:**
  - **Hint 1:** Where does the run of equal values begin, and where does it end?
  - **Hint 2:** The beginning of the run is the lower bound and the position just after its end is the upper bound. You need both searches.
  - **Hint 3:** Write `lowerBound` and `upperBound` as two small helper functions (or one helper with a flag that chooses `<` or `<=`). Return `upperBound(target) - lowerBound(target)`.
- **Starter code:**

  ```js
  function countValue(sortedNumbers, target) {
    // TODO: upper bound minus lower bound
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Largest Value Not Above

- **Difficulty:** Beginner
- **Concepts:** floor, upper bound minus one, returning `null`
- **Problem description:** A courier charges by weight class, and the list of class limits is sorted: `[10, 20, 30, 40]`. A parcel of weight 25 is charged at the **largest class limit that is not above 25**, which is 20. This value is called the **floor** of 25 in the list. Write `largestNotAbove(sortedNumbers, target)` that returns the largest value that is less than or equal to `target`, or `null` if every value is larger than `target`.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer.
- **Output:** A value from the array, or `null`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  largestNotAbove([10, 20, 30, 40], 25)
  Output: 20
  Input:  largestNotAbove([10, 20, 30, 40], 30)
  Output: 30
  Input:  largestNotAbove([10, 20, 30, 40], 5)
  Output: null
  Input:  largestNotAbove([10, 20, 30, 40], 100)
  Output: 40
  ```

- **Explanation:** For 25 the items 10 and 20 are not above it, and 20 is the largest. For 30 the item 30 itself qualifies. Every item is larger than 5, so there is no answer and the function returns `null`. For 100 every item qualifies, and the largest is 40.
- **Hints:**
  - **Hint 1:** The answer is the last item that is not bigger than the target. It sits just before the first item that is bigger.
  - **Hint 2:** The first item that is bigger than the target is the upper bound. Step back one position, and think about what happens when the upper bound is 0.
  - **Hint 3:** Border loop with `sortedNumbers[mid] <= target` giving `low = mid + 1`. If `low === 0` return `null`, otherwise return `sortedNumbers[low - 1]`.
- **Starter code:**

  ```js
  function largestNotAbove(sortedNumbers, target) {
    // TODO: find the upper bound, then read the item just before it (if there is one)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Smallest Value Not Below

- **Difficulty:** Beginner
- **Concepts:** ceiling, lower bound, range check, returning `null`
- **Problem description:** A shoe shop lists the sizes in stock in sorted order. A customer wants the **smallest size that is at least** the size she asked for. This value is called the **ceiling**. Write `smallestNotBelow(sortedNumbers, target)` that returns the smallest value that is greater than or equal to `target`, or `null` if every value is smaller than `target`.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer.
- **Output:** A value from the array, or `null`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  smallestNotBelow([10, 20, 30, 40], 25)
  Output: 30
  Input:  smallestNotBelow([10, 20, 30, 40], 30)
  Output: 30
  Input:  smallestNotBelow([10, 20, 30, 40], 45)
  Output: null
  Input:  smallestNotBelow([10, 20, 30, 40], 5)
  Output: 10
  ```

- **Explanation:** For 25 the first size that is at least 25 is 30. For 30 the size 30 itself qualifies. Every size is smaller than 45, so the function returns `null`. For 5 every size qualifies, and the smallest is 10.
- **Hints:**
  - **Hint 1:** The answer is the first item that is not smaller than the target.
  - **Hint 2:** That position is the lower bound. What if the lower bound equals the array length?
  - **Hint 3:** Run the lower-bound loop (`<` gives `low = mid + 1`). If `low === sortedNumbers.length` return `null`, otherwise return `sortedNumbers[low]`.
- **Starter code:**

  ```js
  function smallestNotBelow(sortedNumbers, target) {
    // TODO: find the lower bound, then read the item there (if the position exists)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Where Could It Go

- **Difficulty:** Beginner
- **Concepts:** lower bound and upper bound together, returning a pair
- **Problem description:** A new value is about to be inserted into a sorted list. When the list already holds copies of that value, several insertion positions keep the list sorted: before all the copies, between them, or after all of them. Write `insertionRange(sortedNumbers, value)` that returns `[earliest, latest]`, the smallest and the largest position at which `value` could be inserted without breaking the order. (Inserting at position `p` means the new item ends up at index `p`.)
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `value`, an integer.
- **Output:** An array `[earliest, latest]` with `0 <= earliest <= latest <= sortedNumbers.length`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  insertionRange([10, 20, 20, 30, 40], 20)
  Output: [1, 3]
  Input:  insertionRange([10, 20, 20, 30, 40], 25)
  Output: [3, 3]
  Input:  insertionRange([10, 20, 20, 30, 40], 5)
  Output: [0, 0]
  Input:  insertionRange([], 8)
  Output: [0, 0]
  ```

- **Explanation:** A new 20 can go at index 1 (before both 20s), index 2 (between them) or index 3 (after them), so the range is `[1, 3]`. The value 25 is not in the list, so only one position keeps the order, and the range has equal ends. A value below everything must go at index 0.
- **Hints:**
  - **Hint 1:** List the places where a new 20 could stand in `[10, 20, 20, 30, 40]` and still keep the list sorted.
  - **Hint 2:** The earliest place is just before the first 20 (the lower bound). The latest place is just after the last 20 (the upper bound).
  - **Hint 3:** Run the loop twice: once with `sortedNumbers[mid] < value` for the earliest position, and once with `sortedNumbers[mid] <= value` for the latest. Return `[earliest, latest]`.
- **Starter code:**

  ```js
  function insertionRange(sortedNumbers, value) {
    // TODO: return [lower bound, upper bound]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Insert After Equals

- **Difficulty:** Beginner
- **Concepts:** upper bound by a key, shifting items right, objects in a sorted array
- **Problem description:** A leaderboard is an array of players `{ name, score }`, sorted by `score` from lowest to highest. Write `insertAfterEquals(board, entry)` that inserts `entry` into `board` (changing the array) so that the board stays sorted, and so that the new player stands **after** every existing player with the same score. Return the index where the new player was placed. Find the position with a boundary search on the `score` field (compare scores, never whole objects), and then make room by moving items one place to the right.
- **Input:** `board`, an array of objects `{ name, score }` sorted by `score` ascending (equal scores allowed); `entry`, an object of the same shape.
- **Output:** The index where `entry` was placed. The array `board` is changed in place and is one item longer.
- **Constraints:** `0 <= board.length <= 10000`. Finding the place must take O(log n) comparisons. Do not call `sort`, and do not build a second array.
- **Example:**

  ```text
  Input:  board = [Ana 10, Bo 20, Cy 20, Di 30],  entry = Eve 20
  Output: 3        board becomes [Ana 10, Bo 20, Cy 20, Eve 20, Di 30]
  Input:  board = [Ana 10, Bo 20],  entry = Eve 5
  Output: 0        board becomes [Eve 5, Ana 10, Bo 20]
  Input:  board = [],  entry = Eve 7
  Output: 0        board becomes [Eve 7]
  ```

- **Explanation:** The new player scores 20, the same as Bo and Cy. Standing after both of them means index 3, and Di (30) moves one place right. A score below everything goes to index 0 and every other player moves right. An empty board simply receives the entry.
- **Hints:**
  - **Hint 1:** Where must a score of 20 stand if it has to come after the other 20s? That is a boundary you already know.
  - **Hint 2:** It is the upper bound of the score, using `board[mid].score <= entry.score` as the "no" test. After finding it, you still have to open a gap.
  - **Hint 3:** After the loop gives `index`: `board.push(entry)` grows the array by one. Then, for `position` from `board.length - 1` down to `index + 1`, copy `board[position - 1]` into `board[position]`. Finally write `board[index] = entry` and return `index`.
- **Starter code:**

  ```js
  function insertAfterEquals(board, entry) {
    // TODO: find the upper bound by score, move later items one place right, store the entry
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Count in a Range

- **Difficulty:** Beginner
- **Concepts:** two bounds for a range, inclusive ends, inverted range
- **Problem description:** A log file stores response times in milliseconds, sorted. Write `countInRange(sortedNumbers, rangeStart, rangeEnd)` that returns how many items `v` satisfy `rangeStart <= v <= rangeEnd` (both ends included). If `rangeStart` is larger than `rangeEnd` the range is empty and the answer is 0. Do not visit the items one by one.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `rangeStart` and `rangeEnd`, integers.
- **Output:** A non-negative integer.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  countInRange([1, 3, 3, 5, 8, 8, 8, 12], 3, 8)
  Output: 6
  Input:  countInRange([1, 3, 3, 5, 8, 8, 8, 12], 4, 8)
  Output: 4
  Input:  countInRange([1, 3, 3, 5, 8, 8, 8, 12], 9, 11)
  Output: 0
  Input:  countInRange([1, 3, 3, 5, 8, 8, 8, 12], 8, 3)
  Output: 0
  ```

- **Explanation:** From 3 to 8 the items are 3, 3, 5, 8, 8, 8, which is 6. From 4 to 8 they are 5, 8, 8, 8, which is 4. No item lies between 9 and 11. In the last example the range is inverted (start 8 is above end 3), so it contains nothing.
- **Hints:**
  - **Hint 1:** How many items are smaller than `rangeStart`? How many items are not larger than `rangeEnd`?
  - **Hint 2:** The items in the range start at the lower bound of `rangeStart` and stop just before the upper bound of `rangeEnd`.
  - **Hint 3:** First return `0` if `rangeStart > rangeEnd` (the subtraction would give a negative number). Otherwise return `upperBound(rangeEnd) - lowerBound(rangeStart)`.
- **Starter code:**

  ```js
  function countInRange(sortedNumbers, rangeStart, rangeEnd) {
    // TODO: upper bound of rangeEnd minus lower bound of rangeStart, but watch for an inverted range
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Missing Last Slot

- **Difficulty:** Beginner
- **Concepts:** debugging the starting value of `high`, the answer `length`, testing the top edge
- **Problem description:** A classmate wrote a lower bound, but it gives the wrong answer when the target is larger than every item: for `[1, 3, 5]` and target `9` it returns `2`, although the correct answer is `3` (the length). The loop condition and the two moves are correct. Only the starting value of `high` is wrong. Fix `lowerBoundFixed` so that it returns the first position whose value is at least `target`, or the array length when there is none.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer.
- **Output:** An integer from `0` to `sortedNumbers.length`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Keep the loop `while (low < high)` and change as little as possible.
- **Example:**

  ```text
  Input:  lowerBoundFixed([1, 3, 5], 9)
  Output: 3
  Input:  lowerBoundFixed([1, 3, 5], 3)
  Output: 1
  Input:  lowerBoundFixed([7], 8)
  Output: 1
  Input:  lowerBoundFixed([], 4)
  Output: 0
  ```

- **Explanation:** In `[1, 3, 5]` every item is smaller than 9, so the border is after the last item, at position 3. The starter code starts with `high = 2`, and the loop can never produce a number larger than `high`, so it answers 2. The one-item case `[7]` with target 8 fails for the same reason: the starter answers 0.
- **Hints:**
  - **Hint 1:** Run the starter code by hand for `[1, 3, 5]` and target 9. What is the largest value that `low` can ever reach?
  - **Hint 2:** For 3 items there are 4 possible border positions: 0, 1, 2 and 3. Which starting value of `high` makes all four reachable?
  - **Hint 3:** The border can be one past the last item, so `high` must be allowed to equal the number of items. Change only the line that sets `high`.
- **Starter code:**

  ```js
  function lowerBoundFixed(sortedNumbers, target) {
    let low = 0;
    let high = sortedNumbers.length - 1; // TODO: this start value can never produce the answer "length"
    while (low < high) {
      const mid = low + Math.floor((high - low) / 2);
      if (sortedNumbers[mid] < target) {
        low = mid + 1;
      } else {
        high = mid;
      }
    }
    return low;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Endless Search

- **Difficulty:** Beginner
- **Concepts:** debugging a loop that never ends, `<` versus `<=` in the loop condition, pairing `high = mid` with `low < high`
- **Problem description:** A student wrote `upperBoundFixed`, which should return the first position whose value is greater than `target`. It starts correctly, but it never finishes on most inputs. **Do not run the starter code as it is.** Trace it by hand on `[1, 2, 2, 3]` with target `2`, find the pass after which nothing changes any more, and fix it with the smallest possible change.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer.
- **Output:** An integer from `0` to `sortedNumbers.length`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Keep `high = mid` in the "yes" branch.
- **Example:**

  ```text
  Input:  upperBoundFixed([1, 2, 2, 3], 2)
  Output: 3
  Input:  upperBoundFixed([1, 2, 2, 3], 3)
  Output: 4
  Input:  upperBoundFixed([1, 2, 2, 3], 0)
  Output: 0
  Input:  upperBoundFixed([], 5)
  Output: 0
  ```

- **Explanation:** In `[1, 2, 2, 3]` the first item greater than 2 is the 3 at index 3. The starter code gets `low = 3` and `high = 3` after two passes. Its loop condition `low <= high` is still true, `mid` is 3, the item 3 is greater than 2, so `high = mid` keeps `high` at 3 and the same situation repeats forever.
- **Hints:**
  - **Hint 1:** Trace the starter on `[1, 2, 2, 3]`, target 2. After two passes, what are `low`, `high` and `mid`? What does the third pass do?
  - **Hint 2:** When `low` equals `high`, the assignment `high = mid` changes nothing. A loop that keeps going at that moment can never end.
  - **Hint 3:** A "yes" branch that keeps `mid` (`high = mid`) must be paired with the condition `low < high`. Change the condition, nothing else.
- **Starter code:**

  ```js
  function upperBoundFixed(sortedNumbers, target) {
    let low = 0;
    let high = sortedNumbers.length;
    while (low <= high) { // TODO: this condition lets the loop run forever
      const mid = low + Math.floor((high - low) / 2);
      if (sortedNumbers[mid] <= target) {
        low = mid + 1;
      } else {
        high = mid;
      }
    }
    return low;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Strict Neighbours

- **Difficulty:** Beginner
- **Concepts:** strictly smaller and strictly larger values, lower bound minus one, upper bound, `null` at the edges
- **Problem description:** Given a sorted list and a target, a navigation widget shows the closest value strictly **below** the target and the closest value strictly **above** it. Write `strictNeighbours(sortedNumbers, target)` that returns an object `{ smaller, larger }`. `smaller` is the largest value that is **less than** `target`, and `larger` is the smallest value that is **greater than** `target`. Copies of `target` itself never count. Use `null` when no such value exists.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer (it may or may not be in the array).
- **Output:** An object `{ smaller, larger }`, each a value from the array or `null`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  strictNeighbours([10, 20, 20, 30], 20)
  Output: { smaller: 10, larger: 30 }
  Input:  strictNeighbours([10, 20, 20, 30], 25)
  Output: { smaller: 20, larger: 30 }
  Input:  strictNeighbours([10, 20, 20, 30], 5)
  Output: { smaller: null, larger: 10 }
  Input:  strictNeighbours([10, 20, 20, 30], 30)
  Output: { smaller: 20, larger: null }
  ```

- **Explanation:** For target 20 the copies of 20 are ignored, so the neighbours are 10 and 30. The value 25 is missing, and its neighbours are 20 and 30. For 5 nothing is smaller. For 30 nothing is larger.
- **Hints:**
  - **Hint 1:** Which boundary lands just before the first copy of the target? Which one lands just after the last copy?
  - **Hint 2:** The largest strictly smaller value is the item before the lower bound. The smallest strictly larger value is the item at the upper bound.
  - **Hint 3:** Compute `lower` and `upper` with the two loops. `smaller` is `sortedNumbers[lower - 1]` when `lower > 0`, otherwise `null`. `larger` is `sortedNumbers[upper]` when `upper < sortedNumbers.length`, otherwise `null`.
- **Starter code:**

  ```js
  function strictNeighbours(sortedNumbers, target) {
    // TODO: return { smaller, larger } using the lower bound and the upper bound
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Descending Lower Bound

- **Difficulty:** Beginner
- **Concepts:** reversing the yes/no question for a descending array, same border loop
- **Problem description:** A leaderboard is sorted from the **highest** score to the lowest. Write `firstAtOrBelow(descendingNumbers, limit)` that returns the position of the first item whose value is **less than or equal to** `limit`, or the array length if every item is above `limit`. This is the lower-bound idea applied to a list sorted the other way round: the loop is the same, and only the question changes.
- **Input:** `descendingNumbers`, an array of integers sorted from largest to smallest (equal values allowed); `limit`, an integer.
- **Output:** An integer from `0` to `descendingNumbers.length`.
- **Constraints:** `0 <= descendingNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  firstAtOrBelow([90, 70, 70, 50, 20], 70)
  Output: 1
  Input:  firstAtOrBelow([90, 70, 70, 50, 20], 60)
  Output: 3
  Input:  firstAtOrBelow([90, 70, 70, 50, 20], 100)
  Output: 0
  Input:  firstAtOrBelow([90, 70, 70, 50, 20], 10)
  Output: 5
  ```

- **Explanation:** The first item at or below 70 is the 70 at index 1. For limit 60 the items 90, 70, 70 are above it, and the first item at or below 60 is the 50 at index 3. Every item is at or below 100, so the answer is 0. Every item is above 10, so the answer is the length, 5.
- **Hints:**
  - **Hint 1:** Ask "is this item at or below the limit?" about every item. What do the answers look like in a descending list?
  - **Hint 2:** They read no, no, yes, yes, yes, so the border idea still works. Now a "no" means the item is **above** the limit.
  - **Hint 3:** Keep `low = 0` and `high = length`. If `descendingNumbers[mid] > limit`, the border is after `mid`, so `low = mid + 1`. Otherwise `high = mid`. Return `low`.
- **Starter code:**

  ```js
  function firstAtOrBelow(descendingNumbers, limit) {
    // TODO: the border loop with the question flipped for a descending list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Words With a Prefix

- **Difficulty:** Beginner
- **Concepts:** two lower bounds on strings, building the upper end of a block, empty prefix
- **Problem description:** A search box suggests words as you type. The word list is sorted in dictionary order, so all the words that start with the same letters stand in **one block**. Write `countWithPrefix(sortedWords, prefix)` that returns how many words start with `prefix`. A word counts if it begins with the prefix, so the prefix itself counts too. An empty prefix matches every word. The words contain only the letters `a` to `z`.
- **Input:** `sortedWords`, an array of lower-case words (letters `a` to `z` only) in dictionary order (equal words allowed); `prefix`, a lower-case string, possibly empty.
- **Output:** A non-negative integer.
- **Constraints:** `0 <= sortedWords.length <= 100000`. Use O(log n) string comparisons. Do not look at every word.
- **Example:**

  ```text
  words = ['ape', 'apple', 'apply', 'bat', 'bath', 'batman', 'cat']
  Input:  countWithPrefix(words, 'ap')
  Output: 3
  Input:  countWithPrefix(words, 'bat')
  Output: 3
  Input:  countWithPrefix(words, 'z')
  Output: 0
  Input:  countWithPrefix(words, '')
  Output: 7
  ```

- **Explanation:** The words `ape`, `apple` and `apply` start with `ap`, and they are next to each other. The words `bat`, `bath` and `batman` start with `bat` (the word `bat` itself counts). No word starts with `z`. The empty prefix matches all 7 words.
- **Hints:**
  - **Hint 1:** In dictionary order, where does the block of words starting with `'ap'` begin? A lower bound of the prefix itself finds that.
  - **Hint 2:** Where does the block end? You need a string that is larger than every word starting with `'ap'` but not larger than the first word after the block. The character `'{'` comes right after `'z'` in the character order.
  - **Hint 3:** The block starts at `lowerBound(words, prefix)` and ends at `lowerBound(words, prefix + '{')`. The count is the difference. Compare strings with `<`. Check the empty prefix by hand.
- **Starter code:**

  ```js
  function countWithPrefix(sortedWords, prefix) {
    // TODO: two lower bounds on strings: one for prefix, one for prefix + '{'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Events in a Time Window

- **Difficulty:** Beginner
- **Concepts:** searching records by a key field, half-open range, `slice`
- **Problem description:** An activity feed stores events as objects `{ time, label }`, sorted by `time` from earliest to latest (several events can share a time). Write `eventsInWindow(events, startTime, endTime)` that returns a **new array** with every event whose time satisfies `startTime <= time < endTime`, in the same order. This is a **half-open** window: an event at exactly `startTime` is included, and an event at exactly `endTime` is not. If the window is empty or inverted, return an empty array. Find the two edges with boundary searches on the `time` field.
- **Input:** `events`, an array of `{ time, label }` objects sorted by `time` ascending; `startTime` and `endTime`, numbers.
- **Output:** A new array of the events inside the window (the same objects, in order).
- **Constraints:** `0 <= events.length <= 100000`. Finding the window must take O(log n) comparisons; copying the answer costs O(k) for k results. Compare `events[mid].time`, never whole objects.
- **Example:**

  ```text
  events (time label): 5 a, 10 b, 10 c, 15 d, 20 e
  Input:  eventsInWindow(events, 10, 20)
  Output: [b, c, d]
  Input:  eventsInWindow(events, 0, 5)
  Output: []
  Input:  eventsInWindow(events, 20, 100)
  Output: [e]
  Input:  eventsInWindow(events, 20, 10)
  Output: []
  ```

- **Explanation:** In the window from 10 up to but not including 20, the events at times 10, 10 and 15 fit, which are `b`, `c` and `d`. The event `e` is at exactly 20, so it is excluded. The window from 0 to 5 stops before time 5, so it holds nothing. The window starting at 20 includes `e`. An inverted window (start after end) holds nothing.
- **Hints:**
  - **Hint 1:** Which position holds the first event inside the window, and which holds the first event after it?
  - **Hint 2:** The first event inside is the first one with `time >= startTime`. The first event after the window is the first one with `time >= endTime`. Both are lower bounds on the `time` field.
  - **Hint 3:** Compute `from` and `to` with one border loop that compares `events[mid].time < limit`. Return `events.slice(from, to)`. For an inverted window `to` is not larger than `from`, and `slice` then gives an empty array.
- **Starter code:**

  ```js
  function eventsInWindow(events, startTime, endTime) {
    // TODO: two lower bounds on the time field, then slice
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Write the Template Once

- **Difficulty:** Beginner
- **Concepts:** the border loop over a yes/no function, callbacks, generalising the loop
- **Problem description:** You have now written the border loop many times, and only the yes/no question changed. Write it **once**: `firstTrueIndex(length, isTrueAt)` receives the number of positions and a function `isTrueAt(index)`. The function answers `false` for the first part of the positions and `true` for the rest (it never goes back to `false`). Return the first index where it answers `true`, or `length` if it never does. Call `isTrueAt` only with indexes from `0` to `length - 1`.
- **Input:** `length`, a non-negative integer; `isTrueAt`, a function from an index to a boolean, with answers `false, false, ..., true, true, ...`.
- **Output:** An integer from `0` to `length`.
- **Constraints:** `0 <= length <= 1000000`. Call `isTrueAt` at most about `log2(length + 1)` times (for length 1000, at most 10 calls).
- **Example:**

  ```text
  Input:  firstTrueIndex(10, (i) => i * i >= 30)
  Output: 6
  Input:  firstTrueIndex(5, (i) => [1, 3, 5, 7, 9][i] >= 6)
  Output: 3
  Input:  firstTrueIndex(5, () => false)
  Output: 5
  Input:  firstTrueIndex(0, () => true)
  Output: 0
  ```

- **Explanation:** For squares, `5 * 5 = 25` is below 30 and `6 * 6 = 36` is not, so the first `true` is at index 6. In the second example the first value that is at least 6 is the 7 at index 3. If the function never answers `true`, the border is after the last position, which is `length`. With length 0 there is nothing to ask.
- **Hints:**
  - **Hint 1:** Look at your earlier loops. Which single line contains the question, and what could replace it?
  - **Hint 2:** Wherever you compared an item with the target, call `isTrueAt(mid)` instead. A `true` answer plays the role of "yes".
  - **Hint 3:** `low = 0`, `high = length`. While `low < high`: compute `mid`; if `isTrueAt(mid)` then `high = mid`, otherwise `low = mid + 1`. Return `low`.
- **Starter code:**

  ```js
  function firstTrueIndex(length, isTrueAt) {
    // TODO: the border loop; ask isTrueAt(mid) instead of comparing an item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Pick the Tax Bracket

- **Difficulty:** Beginner
- **Concepts:** floor position, upper bound minus one, parallel arrays
- **Problem description:** Income tax is charged in brackets. The array `thresholds` lists where each bracket starts, sorted from smallest to largest, and `thresholds[0]` is always `0`. The array `rates` has the same length, and `rates[i]` is the percentage that applies to an income that is at least `thresholds[i]` but below `thresholds[i + 1]` (the last bracket has no upper end). Write `taxRateFor(thresholds, rates, income)` that returns the percentage for the given income. An income exactly equal to a threshold belongs to the bracket that **starts** there.
- **Input:** `thresholds`, a non-empty array of integers sorted ascending with `thresholds[0] === 0`; `rates`, an array of numbers of the same length; `income`, an integer `>= 0`.
- **Output:** The rate (a number from `rates`).
- **Constraints:** `1 <= thresholds.length <= 100000`. Use O(log n) time. `thresholds` has no repeated values.
- **Example:**

  ```text
  thresholds = [0, 10000, 40000, 90000]    rates = [0, 10, 20, 30]
  Input:  taxRateFor(thresholds, rates, 5000)
  Output: 0
  Input:  taxRateFor(thresholds, rates, 10000)
  Output: 10
  Input:  taxRateFor(thresholds, rates, 39999)
  Output: 10
  Input:  taxRateFor(thresholds, rates, 1000000)
  Output: 30
  ```

- **Explanation:** An income of 5000 is below the second threshold, so it falls in the first bracket (rate 0). An income of exactly 10000 starts the second bracket (rate 10). 39999 is still below 40000, so rate 10 applies. 1000000 is above the last threshold, so the last bracket applies.
- **Hints:**
  - **Hint 1:** An income of 25000 belongs to the bracket whose threshold is the largest one that is not above 25000. That is a floor search.
  - **Hint 2:** You need the **position** of that threshold, not its value, because the rate is stored at the same position in the second array.
  - **Hint 3:** Find the upper bound of `income` in `thresholds` (the first threshold above the income) and subtract 1. That is the bracket index, and it can never be negative because `thresholds[0]` is 0 and the income is not negative. Return `rates[bracketIndex]`.
- **Starter code:**

  ```js
  function taxRateFor(thresholds, rates, income) {
    // TODO: the position of the largest threshold that is not above income, then read rates there
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Arbitrary Duplicate

- **Difficulty:** Beginner
- **Concepts:** why an early return finds some copy, remembering a candidate, leftmost match
- **Problem description:** A classmate wrote `firstIndexFixed` with the exact-match loop from the previous lesson. It returns the position of **some** copy of the target, but the task is to return the position of the **first** copy (the leftmost one), or `-1` when the value is missing. For `[1, 2, 2, 2, 2, 3]` and target 2 the starter code returns 2, but the answer is 1. Fix the code. You may keep the loop and change what happens when a match is found, or rewrite it with the border loop.
- **Input:** `sortedNumbers`, an array of integers sorted from smallest to largest (equal values allowed); `target`, an integer.
- **Output:** The index of the leftmost copy of `target`, or `-1`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  firstIndexFixed([1, 2, 2, 2, 2, 3], 2)
  Output: 1
  Input:  firstIndexFixed([5, 5, 5, 5], 5)
  Output: 0
  Input:  firstIndexFixed([1, 2, 3], 4)
  Output: -1
  Input:  firstIndexFixed([], 4)
  Output: -1
  ```

- **Explanation:** In `[1, 2, 2, 2, 2, 3]` the first `mid` is index 2, which holds a 2, so the starter returns 2 at once without looking left. The first 2 is at index 1. In `[5, 5, 5, 5]` the starter stops at index 1, and the answer is 0.
- **Hints:**
  - **Hint 1:** Run the starter by hand on `[1, 2, 2, 2, 2, 3]`, target 2. Why does it stop at index 2?
  - **Hint 2:** A match at `mid` proves that the value exists, but the first copy might be further left. What can you do with a match besides returning at once?
  - **Hint 3:** On a match, save `mid` in a variable and continue the search in the left part (`high = mid - 1`). When the loop ends, the saved variable holds the leftmost match, or `-1` if there never was one.
- **Starter code:**

  ```js
  function firstIndexFixed(sortedNumbers, target) {
    let low = 0;
    let high = sortedNumbers.length - 1;
    while (low <= high) {
      const mid = low + Math.floor((high - low) / 2);
      if (sortedNumbers[mid] === target) {
        return mid; // TODO: this may be any copy of the target, not the first
      }
      if (sortedNumbers[mid] < target) {
        low = mid + 1;
      } else {
        high = mid - 1;
      }
    }
    return -1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Where Do You Stand

- **Difficulty:** Beginner
- **Concepts:** below, tied and above counts from two bounds
- **Problem description:** A contest keeps its scores in ascending order. After a new score arrives, show the player where she stands: how many scores are **below** hers, how many are **tied** with hers, and how many are **above** it. Write `standingOf(sortedScores, score)` that returns an object `{ below, tied, above }`. The three numbers always add up to the number of scores. Use boundary searches, not a loop over all scores.
- **Input:** `sortedScores`, an array of integers sorted ascending (equal values allowed); `score`, an integer (it may or may not be in the array).
- **Output:** An object `{ below, tied, above }` of non-negative integers.
- **Constraints:** `0 <= sortedScores.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  standingOf([50, 60, 60, 70, 90], 60)
  Output: { below: 1, tied: 2, above: 2 }
  Input:  standingOf([50, 60, 60, 70, 90], 65)
  Output: { below: 3, tied: 0, above: 2 }
  Input:  standingOf([50, 60, 60, 70, 90], 100)
  Output: { below: 5, tied: 0, above: 0 }
  Input:  standingOf([], 5)
  Output: { below: 0, tied: 0, above: 0 }
  ```

- **Explanation:** For score 60 one score (50) is lower, two scores (60, 60) are equal, and two scores (70, 90) are higher. For 65 nobody is tied, three scores are lower and two are higher. A score above everyone has all five scores below it.
- **Hints:**
  - **Hint 1:** Say which of the two bounds counts the scores that are lower, and which one counts the scores that are not higher.
  - **Hint 2:** `below` is the lower bound. The scores that are not higher number `upperBound`, so `above` is the length minus the upper bound.
  - **Hint 3:** `below = lowerBound`, `tied = upperBound - lowerBound`, `above = length - upperBound`. The loop for each bound differs only in `<` versus `<=`.
- **Starter code:**

  ```js
  function standingOf(sortedScores, score) {
    // TODO: { below, tied, above } from the lower bound and the upper bound
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Closest in a Sorted List

- **Difficulty:** Basic
- **Concepts:** lower bound, comparing the two neighbours, edge positions, tie rule
- **Problem description:** A thermostat has a sorted list of preset temperatures and a requested temperature. Write `closestValue(sortedNumbers, target)` that returns the preset that is **closest** to `target`. When two presets are equally close, return the **smaller** one. The list is never empty. Do not scan the whole list: the lower bound narrows the answer down to two candidates.
- **Input:** `sortedNumbers`, a non-empty array of integers sorted ascending (equal values allowed); `target`, an integer.
- **Output:** A value from the array.
- **Constraints:** `1 <= sortedNumbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  closestValue([1, 4, 9, 16], 6)
  Output: 4
  Input:  closestValue([1, 4, 9, 16], 7)
  Output: 9
  Input:  closestValue([10, 20], 15)
  Output: 10
  Input:  closestValue([1, 4, 9, 16], 100)
  Output: 16
  ```

- **Explanation:** For 6 the distances to 4 and 9 are 2 and 3, so the answer is 4. For 7 they are 3 and 2, so the answer is 9. For 15 both 10 and 20 are 5 away, and the smaller one wins. A target above everything is closest to the last item.
- **Hints:**
  - **Hint 1:** The closest value is either the largest item below the target or the smallest item that is not below it. Which boundary separates those two items?
  - **Hint 2:** The lower bound is the position of the second candidate, and the position before it holds the first candidate. Think about what happens when the lower bound is 0 or equals the length.
  - **Hint 3:** `index = lowerBound`. If `index === 0` return the first item. If `index === length` return the last item. Otherwise compare `target - before` with `after - target` and return `before` when its distance is smaller or equal.
- **Starter code:**

  ```js
  function closestValue(sortedNumbers, target) {
    // TODO: lower bound, then compare the item before it with the item at it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Nearest Perfect Square

- **Difficulty:** Basic
- **Concepts:** integer square root by the border loop, no `Math.sqrt`, comparing two candidates
- **Problem description:** A **perfect square** is a number such as 0, 1, 4, 9, 16 that equals a whole number times itself. Write `nearestPerfectSquare(number)` that returns the perfect square that is **closest** to `number`. The squares form a sorted list that you never write down: use a border search on the whole numbers `0, 1, 2, ...`, asking "is `n * n` greater than `number`?", to find the largest root whose square fits, and then compare it with the next square. Do not use `Math.sqrt` or `**`.
- **Input:** `number`, an integer.
- **Output:** A perfect square (an integer).
- **Constraints:** `0 <= number <= 1000000000000` (10^12). Use O(log number) time. Two different squares are never equally close to a whole number (the midpoint between two consecutive squares is not a whole number), so no tie rule is needed.
- **Example:**

  ```text
  Input:  nearestPerfectSquare(10)
  Output: 9
  Input:  nearestPerfectSquare(13)
  Output: 16
  Input:  nearestPerfectSquare(0)
  Output: 0
  Input:  nearestPerfectSquare(999999999999)
  Output: 1000000000000
  ```

- **Explanation:** For 10 the surrounding squares are 9 and 16, at distances 1 and 6, so 9 wins. For 13 the distances to 9 and 16 are 4 and 3, so 16 wins. Zero is itself a perfect square. For 999999999999 the next square is 1000000000000, only 1 away.
- **Hints:**
  - **Hint 1:** Which two perfect squares surround the number? If you know the largest whole number `r` with `r * r <= number`, the two squares are `r * r` and `(r + 1) * (r + 1)`.
  - **Hint 2:** Find `r` with the border loop: the first `n` with `n * n > number` is the border, and `r` is that `n` minus 1. Start with `high = number + 1`.
  - **Hint 3:** After finding `r`, compute `smallerSquare = r * r` and `biggerSquare = (r + 1) * (r + 1)`. Return the one with the smaller distance to `number`.
- **Starter code:**

  ```js
  function nearestPerfectSquare(number) {
    // TODO: integer square root with a border loop, then compare the two surrounding squares
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Next Greatest Letter

- **Difficulty:** Basic
- **Concepts:** upper bound, wrap-around with a circular list, `%` or a fallback
- **Problem description:** A sorted list of letters (lower case, repeats allowed) is treated as **circular**: after the last letter comes the first one again. Write `nextGreatestLetter(sortedLetters, target)` that returns the smallest letter in the list that is **strictly greater** than `target`. If no letter is greater, wrap around and return the first letter of the list. Letters compare in alphabetical order with `<` and `>`.
- **Input:** `sortedLetters`, a non-empty array of single lower-case letters in alphabetical order (repeats allowed); `target`, a single lower-case letter.
- **Output:** A letter from the array.
- **Constraints:** `1 <= sortedLetters.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  nextGreatestLetter(['c', 'f', 'j'], 'a')
  Output: 'c'
  Input:  nextGreatestLetter(['c', 'f', 'j'], 'c')
  Output: 'f'
  Input:  nextGreatestLetter(['c', 'f', 'j'], 'j')
  Output: 'c'
  Input:  nextGreatestLetter(['c', 'f', 'j'], 'k')
  Output: 'c'
  ```

- **Explanation:** For `'a'` the smallest greater letter is `'c'`. For `'c'` the letter `'c'` itself does not count, so the answer is `'f'`. For `'j'` and `'k'` no letter is greater, so the list wraps around to its first letter, `'c'`.
- **Hints:**
  - **Hint 1:** You need the first letter that is strictly greater than the target. Which bound finds it?
  - **Hint 2:** That is the upper bound. If the upper bound equals the list length, no letter is greater.
  - **Hint 3:** `index = upperBound`. Return `sortedLetters[index]` when `index < length`; otherwise return `sortedLetters[0]` (wrap around). An alternative is `sortedLetters[index % length]`.
- **Starter code:**

  ```js
  function nextGreatestLetter(sortedLetters, target) {
    // TODO: upper bound, then wrap around to the first letter when needed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Last Cell Holding a Value

- **Difficulty:** Basic
- **Concepts:** matrix as one sorted list, flat position to row and column, upper bound minus one
- **Problem description:** A seating chart is stored as a matrix. Each row is sorted from left to right, and the first number of each row is at least the last number of the row above, so reading the matrix **row after row** gives one long sorted list (equal values may repeat, also across rows). Write `lastCellOf(matrix, target)` that returns `[row, column]` of the **last** cell, in reading order, that holds `target`, or `null` if the value is not in the matrix. Do not copy the matrix into a flat array.
- **Input:** `matrix`, an array of rows (arrays of integers) with the same length each, read row by row as a sorted list; `target`, an integer.
- **Output:** An array `[row, column]`, or `null`.
- **Constraints:** `0 <= matrix.length <= 1000`; if there is at least one row, each row has between 1 and 1000 numbers. Use O(log(rows * columns)) time.
- **Example:**

  ```text
  matrix = [[1, 3, 3],
            [3, 5, 7],
            [7, 7, 9]]
  Input:  lastCellOf(matrix, 3)
  Output: [1, 0]
  Input:  lastCellOf(matrix, 7)
  Output: [2, 1]
  Input:  lastCellOf(matrix, 4)
  Output: null
  Input:  lastCellOf([], 4)
  Output: null
  ```

- **Explanation:** Read in order, the matrix is `1, 3, 3, 3, 5, 7, 7, 7, 9`. The last 3 is the fourth item, at flat position 3, which is row 1, column 0. The last 7 is at flat position 7, row 2, column 1. The value 4 is not present.
- **Hints:**
  - **Hint 1:** Imagine the matrix written out as one long list, row after row. Is that list sorted? Which bound finds the last copy of a value in a sorted list?
  - **Hint 2:** Search the flat positions `0` to `rows * columns`. Flat position `p` lives in row `Math.floor(p / columns)` and column `p % columns`.
  - **Hint 3:** Upper bound over flat positions, comparing the cell values with `<=`. Let `last = upper - 1`. If `last >= 0` and the cell at flat position `last` equals the target, return its `[row, column]`; otherwise return `null`.
- **Starter code:**

  ```js
  function lastCellOf(matrix, target) {
    // TODO: upper bound over flat positions, then convert the position to [row, column]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Oldest Entry in a Ring Buffer

- **Difficulty:** Basic
- **Concepts:** minimum of a rotated sorted array, comparing records by a key, the last item as anchor
- **Problem description:** A logger keeps its newest entries in a ring buffer: when the buffer is full, a new entry overwrites the oldest one, and writing continues from the start of the array. The entries are objects `{ id, time }`. All times are different, and walking through the array from the oldest entry (wrapping around at the end) gives increasing times. So the array is a time-sorted list that has been **rotated**, and the oldest entry sits where the times drop. Write `oldestEntry(ring)` that returns the entry with the smallest time, or `null` for an empty buffer. Do not scan the whole array.
- **Input:** `ring`, an array of `{ id, time }` objects whose times are all different and form a rotated ascending sequence (possibly with no rotation).
- **Output:** One entry object from the array, or `null`.
- **Constraints:** `0 <= ring.length <= 100000`. Use O(log n) time. Compare `time` fields, never whole objects.
- **Example:**

  ```text
  ring = [d 40, e 50, a 10, b 20, c 30]     (id and time)
  Input:  oldestEntry(ring)
  Output: a 10
  Input:  oldestEntry([a 10, b 20])
  Output: a 10
  Input:  oldestEntry([c 30, a 10, b 20])
  Output: a 10
  Input:  oldestEntry([])
  Output: null
  ```

- **Explanation:** In the first buffer the times read 40, 50, 10, 20, 30. The drop from 50 to 10 shows that the entry `a` with time 10 is the oldest. A buffer that has not wrapped yet (`a`, `b`) starts with its oldest entry. An empty buffer has no entry.
- **Hints:**
  - **Hint 1:** The times form two ascending blocks. Which entry is the first of the second block?
  - **Hint 2:** Ask each entry "is your time greater than the time of the last entry in the array?" The big front block says yes and the back block says no.
  - **Hint 3:** `lastTime = ring[ring.length - 1].time`. Keep `low = 0`, `high = ring.length - 1`. While `low < high`: if `ring[mid].time > lastTime` then `low = mid + 1`, else `high = mid`. Return `ring[low]`.
- **Starter code:**

  ```js
  function oldestEntry(ring) {
    // TODO: rotated minimum search, comparing each entry's time with the last entry's time
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Peak With a Flat Top

- **Difficulty:** Basic
- **Concepts:** peak search, `<` versus `<=` on equal neighbours, plateau, `mid + 1` safety
- **Problem description:** A trail profile list `heights` first **climbs** (each step strictly higher), then may stay **flat** for a stretch at the top (equal neighbours), then **descends** (each step strictly lower). Any of the three parts can be missing: the list can only climb, only descend, or be flat all the way. Write `flatTopPeak(heights)` that returns the index of the **first** item of the top, that is, the first position from which the trail no longer climbs. Do not scan the whole list.
- **Input:** `heights`, a non-empty array of integers shaped as described: strictly rising, then equal values, then strictly falling.
- **Output:** An integer index.
- **Constraints:** `1 <= heights.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  flatTopPeak([1, 3, 5, 5, 5, 2])
  Output: 2
  Input:  flatTopPeak([1, 2, 3])
  Output: 2
  Input:  flatTopPeak([4, 2, 1])
  Output: 0
  Input:  flatTopPeak([6])
  Output: 0
  ```

- **Explanation:** In `[1, 3, 5, 5, 5, 2]` the trail climbs to 5 at index 2 and then stays flat, so the first item of the top is index 2. A trail that only climbs ends at its last item, index 2. A trail that only descends starts at the top, index 0. A one-item trail has its top at index 0.
- **Hints:**
  - **Hint 1:** Ask each item "am I still climbing?", meaning "is the next item higher than me?". What do the answers look like along the trail?
  - **Hint 2:** The answers read yes, yes, no, no, no. The first "no" is the top. Equal neighbours must count as "not climbing", so only a strictly higher next item gives "yes".
  - **Hint 3:** `low = 0`, `high = heights.length - 1`, loop while `low < high`. If `heights[mid] < heights[mid + 1]` set `low = mid + 1`, else `high = mid`. Return `low`. `mid + 1` exists because `mid < high`.
- **Starter code:**

  ```js
  function flatTopPeak(heights) {
    // TODO: border loop comparing heights[mid] with heights[mid + 1]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: One Helper for Both Bounds

- **Difficulty:** Basic
- **Concepts:** one boundary function with a flag, first and last position, `<` versus `<=` as data
- **Problem description:** Problems 03 and 04 needed two nearly identical loops. Write `searchRange(sortedNumbers, target)` that returns `[first, last]`, the positions of the first and the last copy of `target`, or `[-1, -1]` if the value is missing. Write **one** helper function that finds a border and takes a true/false parameter `includeEqual` which decides whether items equal to the target count as "not yet past" (`<=`) or not (`<`). Call it twice. This makes the whole difference between the lower and the upper bound a piece of data.
- **Input:** `sortedNumbers`, an array of integers sorted ascending (equal values allowed); `target`, an integer.
- **Output:** An array `[first, last]` or `[-1, -1]`.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Use O(log n) time. The border loop must appear only once in your code.
- **Example:**

  ```text
  Input:  searchRange([5, 7, 7, 8, 8, 10], 8)
  Output: [3, 4]
  Input:  searchRange([5, 7, 7, 8, 8, 10], 6)
  Output: [-1, -1]
  Input:  searchRange([2, 2], 2)
  Output: [0, 1]
  Input:  searchRange([], 0)
  Output: [-1, -1]
  ```

- **Explanation:** The two 8s are at indexes 3 and 4. The value 6 is missing, so both bounds are equal and there are no copies. In `[2, 2]` the lower bound is 0 and the upper bound is 2, so the last copy is at index 1.
- **Hints:**
  - **Hint 1:** The first position is the lower bound. The last position is the upper bound minus one. The two loops differ in one comparison.
  - **Hint 2:** Write `findBorder(sortedNumbers, target, includeEqual)`. Compute the "no" test as `includeEqual ? items[mid] <= target : items[mid] < target`.
  - **Hint 3:** `start = findBorder(items, target, false)`, `end = findBorder(items, target, true)`. If `start === end`, no copy exists, so return `[-1, -1]`. Otherwise return `[start, end - 1]`.
- **Starter code:**

  ```js
  function searchRange(sortedNumbers, target) {
    // TODO: one helper with an includeEqual flag, called twice
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: First Gap in a Run

- **Difficulty:** Basic
- **Concepts:** a yes/no question that uses the index, `value - index`, clean border from strictly increasing integers
- **Problem description:** A ticket counter hands out numbers in order, and the list `numbers` holds the tickets that were returned, sorted ascending with no repeats. If no ticket were missing in the middle, the list would be an unbroken run `start, start + 1, start + 2, ...` beginning with `numbers[0]`. Write `firstGapIndex(numbers)` that returns the index of the first number that is **not** equal to `numbers[0] + index`. That is the first position where a ticket was skipped. If the list is an unbroken run, return its length. An empty list returns 0.
- **Input:** `numbers`, an array of integers in strictly increasing order (no repeats; negative values allowed).
- **Output:** An integer from `0` to `numbers.length`.
- **Constraints:** `0 <= numbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  firstGapIndex([4, 5, 6, 8, 9])
  Output: 3
  Input:  firstGapIndex([1, 2, 3])
  Output: 3
  Input:  firstGapIndex([10, 12])
  Output: 1
  Input:  firstGapIndex([])
  Output: 0
  ```

- **Explanation:** In `[4, 5, 6, 8, 9]` the run should continue 4, 5, 6, 7, but the fourth number is 8, at index 3. In `[1, 2, 3]` there is no gap, so the answer is the length. In `[10, 12]` the second number should be 11, so the gap is at index 1.
- **Hints:**
  - **Hint 1:** Look at `numbers[i] - i` for each index. What value does it have in an unbroken run? What happens to it right after a gap?
  - **Hint 2:** In an unbroken run it always equals `numbers[0]`. After a skipped number it is larger, and it never goes back down, because the numbers keep increasing by at least 1.
  - **Hint 3:** Ask "is `numbers[mid] - mid` greater than `numbers[0]`?". The answers read no, no, yes, yes, so the first yes is the gap. Use the border loop with `high = numbers.length` and return `low`.
- **Starter code:**

  ```js
  function firstGapIndex(numbers) {
    // TODO: border loop asking whether numbers[mid] - mid is greater than numbers[0]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Index Equals Value

- **Difficulty:** Basic
- **Concepts:** fixed point, `value - index` is non-decreasing, border loop with a final equality check
- **Problem description:** A list of strictly increasing integers (negative values allowed) may contain positions where the value equals its own index, such as `numbers[2] === 2`. Write `fixedPointIndex(numbers)` that returns the **smallest** index `i` with `numbers[i] === i`, or `-1` if there is none. Do not scan the whole list.
- **Input:** `numbers`, an array of integers in strictly increasing order.
- **Output:** The smallest index `i` with `numbers[i] === i`, or `-1`.
- **Constraints:** `0 <= numbers.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  fixedPointIndex([-3, 0, 2, 5, 9])
  Output: 2
  Input:  fixedPointIndex([0, 1, 2, 3])
  Output: 0
  Input:  fixedPointIndex([1, 2, 3])
  Output: -1
  Input:  fixedPointIndex([-5, -3, -1])
  Output: -1
  ```

- **Explanation:** In `[-3, 0, 2, 5, 9]` the value at index 2 is 2. In `[0, 1, 2, 3]` every position matches, and the smallest is 0. In `[1, 2, 3]` every value is one above its index, and in `[-5, -3, -1]` every value is below its index, so neither has a fixed point.
- **Hints:**
  - **Hint 1:** Define `gap = numbers[i] - i`. A fixed point is a position with gap 0. Look at how the gap changes from one index to the next.
  - **Hint 2:** The numbers rise by at least 1 per step, so the gap never decreases. That means "is the gap at least 0?" reads no, no, yes, yes. The first yes is the only place where gap 0 can start.
  - **Hint 3:** Border loop with the question `numbers[mid] - mid >= 0` (yes moves `high` to `mid`). At the end `low` is the first position with gap at least 0. Return `low` if it exists and `numbers[low] === low`, otherwise `-1`.
- **Starter code:**

  ```js
  function fixedPointIndex(numbers) {
    // TODO: border loop on numbers[mid] - mid >= 0, then check the position found
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Count the Reads

- **Difficulty:** Basic
- **Concepts:** counting array reads, exact-match loop versus border loop, early exit
- **Problem description:** Both searches find a value in a sorted array, but they do not read the same number of items. Write `compareReads(sortedNumbers, target)` that runs **both** loops and returns `{ exactReads, borderReads }`. Count one read every time the loop looks at `sortedNumbers[mid]` (copy it into a variable once per pass, so one pass is one read). The exact-match version is the loop from the previous lesson: `low = 0`, `high = length - 1`, `while (low <= high)`, stop as soon as the item equals the target. The border version is the lower bound (`high = length`, `while (low < high)`, `<`), followed by one extra read of `sortedNumbers[low]` when `low < length`, to check whether the target is there.
- **Input:** `sortedNumbers`, an array of integers sorted ascending (no repeats needed); `target`, an integer.
- **Output:** An object `{ exactReads, borderReads }` of non-negative integers.
- **Constraints:** `0 <= sortedNumbers.length <= 100000`. Both loops must really run on the array; do not compute the counts from a formula.
- **Example:**

  ```text
  numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
  Input:  compareReads(numbers, 8)
  Output: { exactReads: 1, borderReads: 5 }
  Input:  compareReads(numbers, 1)
  Output: { exactReads: 4, borderReads: 5 }
  Input:  compareReads(numbers, 100)
  Output: { exactReads: 4, borderReads: 4 }
  Input:  compareReads([], 5)
  Output: { exactReads: 0, borderReads: 0 }
  ```

- **Explanation:** The value 8 is exactly in the middle, so the exact-match loop finds it with its first read. The border loop never stops early: it reads 4 middle items and then reads the item at the border once to check it, 5 reads in all. The value 1 is at the far left, so the exact loop needs 4 reads as well. The value 100 is missing, so the exact loop runs out of window after 4 reads, and the border loop needs 4 reads and no check, because the border is past the end.
- **Hints:**
  - **Hint 1:** Write the two loops one after the other, each with its own counter that starts at 0.
  - **Hint 2:** Inside each loop, read `const value = sortedNumbers[mid]` and add 1 to the counter. In the exact loop, use `break` when the value equals the target.
  - **Hint 3:** After the border loop, add one more read only when `low < sortedNumbers.length`. Return `{ exactReads, borderReads }`.
- **Starter code:**

  ```js
  function compareReads(sortedNumbers, target) {
    // TODO: run the exact-match loop and the border loop, counting reads in each
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Rotated Search in One Pass

- **Difficulty:** Intermediate
- **Concepts:** rotated sorted array, deciding which half is sorted, exact-match loop with range tests
- **Problem description:** The lesson searched a rotated array in two steps: find the minimum, then search with a position mapping. Write `findInRotatedOnePass(rotated, target)` that finds `target` in a single loop, without ever locating the minimum. At every step one of the two halves around `mid` is sorted in the ordinary way. Decide which one, test whether `target` lies in its range, and keep that half or the other. All values are different. Return the index of `target`, or `-1`.
- **Input:** `rotated`, an array of distinct integers that was sorted ascending and then rotated (possibly by 0 positions); `target`, an integer.
- **Output:** The index of `target`, or `-1`.
- **Constraints:** `0 <= rotated.length <= 100000`. Use O(log n) time and a single loop.
- **Example:**

  ```text
  Input:  findInRotatedOnePass([4, 5, 6, 7, 0, 1, 2], 0)
  Output: 4
  Input:  findInRotatedOnePass([4, 5, 6, 7, 0, 1, 2], 3)
  Output: -1
  Input:  findInRotatedOnePass([3, 1], 1)
  Output: 1
  Input:  findInRotatedOnePass([], 5)
  Output: -1
  ```

- **Explanation:** In `[4, 5, 6, 7, 0, 1, 2]` the middle item is 7 and the left half `4, 5, 6, 7` is sorted. The target 0 is not in the range 4 to 7, so the search moves right and finds 0 at index 4. The value 3 is in neither sorted range, so it is missing.
- **Hints:**
  - **Hint 1:** Look at `rotated[low]`, `rotated[mid]` and `rotated[high]`. In which situations is the left half `low..mid` guaranteed to be in ascending order?
  - **Hint 2:** If `rotated[low] <= rotated[mid]` the left half is sorted. Then the target is in it exactly when `rotated[low] <= target` and `target < rotated[mid]`. Otherwise the right half is sorted, and the target is in it exactly when `rotated[mid] < target` and `target <= rotated[high]`.
  - **Hint 3:** Use `while (low <= high)` with `mid + 1` and `mid - 1`, because `mid` is compared with the target first: if `rotated[mid] === target` return `mid`. Then pick the sorted half as in Hint 2 and move `high` to `mid - 1` or `low` to `mid + 1`.
- **Starter code:**

  ```js
  function findInRotatedOnePass(rotated, target) {
    // TODO: exact-match loop; at each step decide which half is sorted and whether the target is inside it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Find Any Peak

- **Difficulty:** Intermediate
- **Concepts:** peak with many hills, following the uphill side, invariant without a clean border
- **Problem description:** In the list `numbers` no two neighbouring values are equal. A **peak** is an item that is larger than both of its neighbours. The first and last items have only one neighbour, and you may imagine that the positions before the first and after the last item hold a value smaller than everything, so an end item is a peak if it is larger than its single neighbour. The list can have many hills. Write `findAnyPeak(numbers)` that returns the index of **any** peak. Do not scan the whole list.
- **Input:** `numbers`, a non-empty array of integers in which `numbers[i] !== numbers[i + 1]` for every valid `i`.
- **Output:** The index of any peak.
- **Constraints:** `1 <= numbers.length <= 100000`. Use O(log n) time. Any valid peak is accepted, so a list with several peaks has several correct answers.
- **Example:**

  ```text
  Input:  findAnyPeak([1, 2, 3, 1])
  Output: 2
  Input:  findAnyPeak([1, 2, 1, 3, 5, 6, 4])
  Output: 1   (5 is also accepted)
  Input:  findAnyPeak([5])
  Output: 0
  Input:  findAnyPeak([2, 1])
  Output: 0
  ```

- **Explanation:** In `[1, 2, 3, 1]` the only peak is 3, at index 2. In the second list both 2 (index 1) and 6 (index 5) are peaks, and either answer is accepted. A single item is a peak because both imagined neighbours are smaller. In `[2, 1]` the first item is larger than its only neighbour.
- **Hints:**
  - **Hint 1:** Compare `numbers[mid]` with `numbers[mid + 1]`. If the right neighbour is **higher**, what happens if you keep walking right?
  - **Hint 2:** You keep climbing, and you must stop climbing somewhere: either at a place where the next item is lower (a peak) or at the end of the list (a peak, because the imagined neighbour is smaller). So a peak exists to the right of `mid`.
  - **Hint 3:** While `low < high`: if `numbers[mid] < numbers[mid + 1]` set `low = mid + 1`, otherwise set `high = mid` (in that case `mid` itself is higher than its right neighbour, so a peak exists at `mid` or to its left). Return `low`.
- **Starter code:**

  ```js
  function findAnyPeak(numbers) {
    // TODO: follow the uphill side until the window holds a single position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Count Negatives Row by Row

- **Difficulty:** Intermediate
- **Concepts:** one boundary search per row, rows sorted in descending order, O(rows log columns)
- **Problem description:** A grid of temperature changes is stored as an array of rows. Inside every row the numbers are sorted from **largest to smallest** (non-increasing). The rows may have different lengths, and nothing is known about how different rows relate to each other. Write `countNegatives(grid)` that returns how many numbers in the whole grid are **negative** (below zero). In each row the negative numbers form the tail of the row, so find where the tail starts with a border search instead of looking at every number.
- **Input:** `grid`, an array of rows; each row is an array of integers sorted in non-increasing order.
- **Output:** A non-negative integer.
- **Constraints:** `0 <= grid.length <= 1000` and each row has `0` to `1000` numbers. Use one border search per row.
- **Example:**

  ```text
  Input:  countNegatives([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]])
  Output: 8
  Input:  countNegatives([[3, 2], [1, 0]])
  Output: 0
  Input:  countNegatives([[-1]])
  Output: 1
  Input:  countNegatives([])
  Output: 0
  ```

- **Explanation:** The four rows contain 1, 1, 2 and 4 negative numbers, which makes 8. The second grid has no negative numbers (0 is not negative). A grid without rows has nothing to count.
- **Hints:**
  - **Hint 1:** In a row sorted from largest to smallest, where do the negative numbers stand?
  - **Hint 2:** At the end of the row. If you find the position of the **first** negative number, the negatives in that row are all the numbers from that position to the end.
  - **Hint 3:** For each row run a border loop with `high = row.length`: if `row[mid] >= 0` the border is later (`low = mid + 1`), otherwise `high = mid`. The row holds `row.length - low` negative numbers. Add this to a running total.
- **Starter code:**

  ```js
  function countNegatives(grid) {
    // TODO: one border search per row; add up row.length - firstNegativeIndex
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Single Element in Sorted Pairs

- **Difficulty:** Intermediate
- **Concepts:** index parity, units of two items, border search on pairs, `2 * mid`
- **Problem description:** A sorted array holds every value **twice**, except for one value that appears only once. The array therefore has an odd length. Write `singleInPairs(numbers)` that returns the value that appears once, in O(log n) time. The usual approach of counting or XOR-ing every value is not allowed here, because it needs a pass over the whole array.
- **Input:** `numbers`, an array of integers sorted ascending in which every value appears exactly twice except one value, which appears once. The array length is odd.
- **Output:** The value that appears once.
- **Constraints:** `1 <= numbers.length <= 100001`, odd. Use O(log n) time.
- **Example:**

  ```text
  Input:  singleInPairs([1, 1, 2, 3, 3, 4, 4, 8, 8])
  Output: 2
  Input:  singleInPairs([3, 3, 7, 7, 10, 11, 11])
  Output: 10
  Input:  singleInPairs([1, 2, 2])
  Output: 1
  Input:  singleInPairs([5])
  Output: 5
  ```

- **Explanation:** In the first array the pairs `1 1`, `3 3`, `4 4`, `8 8` are complete, and the 2 stands alone. In `[1, 2, 2]` the single element is at the very start, and in `[5]` it is the only item.
- **Hints:**
  - **Hint 1:** Before the single element, each pair occupies the indexes `0 1`, `2 3`, `4 5`, and so on (even index first). What happens to this pattern after the single element?
  - **Hint 2:** After the single element every pair is shifted by one: it starts at an odd index. So think of the array as units: unit `p` is at indexes `2p` and `2p + 1`. Ask "is unit `p` still a proper pair (two equal values)?"
  - **Hint 3:** Units before the single element answer "proper pair", the unit that contains it answers "broken" (its two values differ, or the unit is cut off at the end), and all later units are broken too. Border loop over `p` from `0` to `(length - 1) / 2`: if `numbers[2 * mid] === numbers[2 * mid + 1]` set `low = mid + 1`, else `high = mid`. The answer is `numbers[2 * low]`.
- **Starter code:**

  ```js
  function singleInPairs(numbers) {
    // TODO: border loop over pair numbers; unit p holds the indexes 2p and 2p + 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Kth Missing Positive

- **Difficulty:** Intermediate
- **Concepts:** counting missing numbers before each item, `value - (index + 1)`, border search, answer from `k + low`
- **Problem description:** A sorted list `numbers` holds distinct positive integers. The positive integers that are **not** in the list are the missing numbers: for `[2, 3, 4, 7, 11]` they are `1, 5, 6, 8, 9, 10, 12, ...`. Write `kthMissingPositive(numbers, k)` that returns the **k-th** missing positive integer (counting from 1). The list is sorted in strictly increasing order, and `k` can be larger than the biggest number in the list. Do not loop over every integer.
- **Input:** `numbers`, an array of distinct positive integers sorted ascending (possibly empty); `k`, an integer with `k >= 1`.
- **Output:** The k-th missing positive integer.
- **Constraints:** `0 <= numbers.length <= 100000`, `1 <= k <= 1000000000`, numbers at most 10^9. Use O(log n) time.
- **Example:**

  ```text
  Input:  kthMissingPositive([2, 3, 4, 7, 11], 5)
  Output: 9
  Input:  kthMissingPositive([1, 2, 3, 4], 2)
  Output: 6
  Input:  kthMissingPositive([5], 5)
  Output: 6
  Input:  kthMissingPositive([], 3)
  Output: 3
  ```

- **Explanation:** For `[2, 3, 4, 7, 11]` the missing numbers are 1, 5, 6, 8, 9, so the 5th is 9. For `[1, 2, 3, 4]` the missing numbers are 5, 6, ..., so the 2nd is 6. For `[5]` the missing numbers are 1, 2, 3, 4, 6, so the 5th is 6. With an empty list every positive number is missing.
- **Hints:**
  - **Hint 1:** How many positive numbers are missing **before** `numbers[i]`? If nothing were missing, `numbers[i]` would equal `i + 1`.
  - **Hint 2:** The number of missing values before `numbers[i]` is `numbers[i] - (i + 1)`, and it never decreases as `i` grows. Find the first `i` where it reaches at least `k`.
  - **Hint 3:** Border loop with the question `numbers[mid] - (mid + 1) >= k` (yes moves `high` to `mid`). When the loop ends, exactly `low` list items are smaller than the answer, so the answer is `k + low`.
- **Starter code:**

  ```js
  function kthMissingPositive(numbers, k) {
    // TODO: border loop on numbers[mid] - (mid + 1) >= k, then return k + low
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Common Values by Probing

- **Difficulty:** Intermediate
- **Concepts:** searching a big sorted list once per item of a small list, choosing between two approaches by sizes
- **Problem description:** Two customer lists are kept in sorted order, each without repeated values. The first list `smallSorted` is short (for example today's 20 visitors). The second list `largeSorted` is huge (for example 10 million loyalty members). Write `countCommonByProbing(smallSorted, largeSorted)` that returns how many values of the small list also appear in the large list. **Probe** the large list once for each item of the small list with a binary search, instead of walking through the whole large list.
- **Input:** `smallSorted` and `largeSorted`, arrays of integers, each sorted ascending with no repeated values.
- **Output:** A non-negative integer: how many values appear in both arrays.
- **Constraints:** `0 <= smallSorted.length <= 1000`, `0 <= largeSorted.length <= 1000000`. The work must be about `smallSorted.length * log2(largeSorted.length)`.
- **Example:**

  ```text
  Input:  countCommonByProbing([3, 8, 20], [1, 3, 5, 7, 9, 11, 13, 15, 17, 20, 22])
  Output: 2
  Input:  countCommonByProbing([1, 2, 3], [1, 2, 3])
  Output: 3
  Input:  countCommonByProbing([100], [1, 2, 3])
  Output: 0
  Input:  countCommonByProbing([], [1, 2])
  Output: 0
  ```

- **Explanation:** In the first example 3 and 20 appear in the large list, and 8 does not. In the second example all three values are shared. The value 100 is above everything in the large list. An empty small list has nothing to look up.
- **Hints:**
  - **Hint 1:** For each value of the small list, the question is "is it in the large list?". That is a search in a sorted array.
  - **Hint 2:** Write one search function over the large list and call it for every item of the small list. Count the successes.
  - **Hint 3:** Use the lower bound: `index` is the first position in `largeSorted` whose value is at least the item. The item is present when `index < largeSorted.length` and `largeSorted[index] === item`. The total cost is about `m * log2(n)` for m small items and n large ones.
- **Starter code:**

  ```js
  function countCommonByProbing(smallSorted, largeSorted) {
    // TODO: for each item of smallSorted, binary search largeSorted; count the hits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Search an Unknown-Length List

- **Difficulty:** Intermediate
- **Concepts:** doubling to find an upper limit, then a binary search, a class as a data source
- **Problem description:** A remote service exposes a sorted list through a reader object whose only method is `get(index)`. It returns the value at that index, or `Infinity` when the index is past the end of the list. You are **not told the length** and you may not ask for it. Write `searchUnknownLength(reader, target)` that returns the index of `target` (all values are distinct finite integers in ascending order), or `-1` if it is missing. First find an upper limit by **doubling** an index (1, 2, 4, 8, ...) until `get` returns something that is at least `target`, then run a binary search below that limit.
- **Input:** `reader`, an object with a method `get(index)` that returns an integer, or `Infinity` past the end; the values come in ascending order. `target`, a finite integer.
- **Output:** The index of `target`, or `-1`.
- **Constraints:** The list has `0` to `1000000` items. The number of calls to `get` must stay about `2 * log2(position of the target)`. Never call `get` with a negative index.
- **Example:**

  ```text
  reader over [2, 5, 9, 14, 20, 31, 40]
  Input:  searchUnknownLength(reader, 20)
  Output: 4
  Input:  searchUnknownLength(reader, 3)
  Output: -1
  Input:  searchUnknownLength(reader, 100)
  Output: -1
  Input:  searchUnknownLength(reader over [], 5)
  Output: -1
  ```

- **Explanation:** The doubling phase reads indexes 1, 2, 4, 8: `get(8)` is `Infinity`, which is at least 20, so the target, if present, is at index 8 or before. A binary search between 0 and 8 treats the out-of-range reads as `Infinity` (too big) and finds 20 at index 4. The value 3 falls between 2 and 5, and 100 is above everything, so both are missing.
- **Hints:**
  - **Hint 1:** You cannot use the length. How can you find an index that is surely not before the target, using only `get`?
  - **Hint 2:** Start with `end = 1` and double it while `reader.get(end)` is smaller than the target. A read past the end returns `Infinity`, which is not smaller than any target, so the doubling always stops.
  - **Hint 3:** Then search the indexes from 0 to `end` with an ordinary binary search that calls `reader.get(mid)`. An `Infinity` answer is larger than the target, so it sends the search to the left. Return the index on a match and `-1` otherwise.
- **Starter code:**

  ```js
  class ArrayReader {
    constructor(items) {
      this.items = items;
      this.reads = 0; // counts the calls to get
    }

    get(index) {
      this.reads += 1;
      return index < this.items.length ? this.items[index] : Infinity;
    }
  }

  function searchUnknownLength(reader, target) {
    // TODO: double an index until get(index) >= target, then binary search from 0 to that index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Setting History Lookup

- **Difficulty:** Intermediate
- **Concepts:** a class around two parallel arrays, floor search by time, appending in order
- **Problem description:** An app remembers when each user setting was changed, so it can answer "which theme was active at 9:15 yesterday?". Write a class `SettingHistory` with two methods. `record(time, value)` stores that the setting became `value` at `time`. Calls to `record` always come with **strictly increasing** times. `valueAt(time)` returns the value of the **most recent change made at or before** `time`, or `null` if the setting had not been changed yet. Keep the data in two arrays in the same order and make `valueAt` take O(log n) time.
- **Input:** `record(time, value)`: `time` a number larger than all earlier times, `value` any value. `valueAt(time)`: `time` a number.
- **Output:** `record` returns nothing. `valueAt` returns a stored value or `null`.
- **Constraints:** Up to 100000 calls to `record`. `record` takes O(1). `valueAt` takes O(log n), where n is the number of records so far.
- **Example:**

  ```text
  history = new SettingHistory()
  history.record(10, 'light');  history.record(20, 'dark');  history.record(35, 'auto')
  Input:  history.valueAt(5)
  Output: null
  Input:  history.valueAt(10)
  Output: 'light'
  Input:  history.valueAt(19)
  Output: 'light'
  Input:  history.valueAt(100)
  Output: 'auto'
  ```

- **Explanation:** Nothing was recorded before time 10, so time 5 has no value. At time 10 the theme changed to `'light'`. Between 10 and 19 it stays `'light'`, and at 20 it becomes `'dark'`. After the last change at 35 the theme stays `'auto'` for every later time.
- **Hints:**
  - **Hint 1:** Which record is the right one for a given time? Think of the largest recorded time that is not above the query time.
  - **Hint 2:** Keep two arrays, `times` and `values`, that grow together. The record you need is a floor search on `times`.
  - **Hint 3:** In `valueAt`, run the border loop with `times[mid] <= time` as the "no" test (the upper bound). The record just before the bound is the answer; if the bound is 0, return `null`.
- **Starter code:**

  ```js
  class SettingHistory {
    constructor() {
      this.times = [];
      this.values = [];
    }

    record(time, value) {
      // TODO: append to both arrays
    }

    valueAt(time) {
      // TODO: floor search on this.times, then read this.values
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Rotated Minimum With Duplicates

- **Difficulty:** Intermediate
- **Concepts:** rotated array with repeated values, equal comparison ambiguity, shrinking `high` by one, worst case O(n)
- **Problem description:** The lesson found the minimum of a rotated array whose values are all different. Now the values may **repeat**. Write `rotatedMinimumWithDuplicates(rotated)` that returns the smallest **value** in a non-empty array that was sorted ascending (repeats allowed) and then rotated. For `[3, 3, 1, 3]` the answer is 1. The version from the lesson breaks when the middle value equals the last value, because then the comparison no longer says which side holds the minimum. Fix that case, and explain why it can make the worst case slower.
- **Input:** `rotated`, a non-empty array of integers that was sorted ascending and then rotated by any amount (repeats allowed).
- **Output:** The smallest value in the array.
- **Constraints:** `1 <= rotated.length <= 100000`. Typical inputs must take O(log n) time. The worst case may take O(n).
- **Example:**

  ```text
  Input:  rotatedMinimumWithDuplicates([2, 2, 2, 0, 1])
  Output: 0
  Input:  rotatedMinimumWithDuplicates([3, 3, 1, 3])
  Output: 1
  Input:  rotatedMinimumWithDuplicates([10, 1, 10, 10, 10])
  Output: 1
  Input:  rotatedMinimumWithDuplicates([2, 2, 2, 2])
  Output: 2
  ```

- **Explanation:** In `[2, 2, 2, 0, 1]` the sorted list `0, 1, 2, 2, 2` was rotated, so the minimum 0 sits in the middle. In `[3, 3, 1, 3]` and `[10, 1, 10, 10, 10]` the middle value equals the last value, and the minimum hides on either side. If all values are equal, the minimum is that value.
- **Hints:**
  - **Hint 1:** Compare `rotated[mid]` with `rotated[high]`. When the middle is larger, the minimum is to the right. When it is smaller, the minimum is at `mid` or to the left. What if they are equal?
  - **Hint 2:** With equal values you cannot tell the side. Compare `[3, 3, 1, 3]` and `[3, 1, 3, 3]`: in both, `mid` and `high` hold 3. But the value at `high` is safe to give up, because `mid` holds the same value and stays in the window.
  - **Hint 3:** While `low < high`: if `rotated[mid] > rotated[high]` set `low = mid + 1`; else if `rotated[mid] < rotated[high]` set `high = mid`; else set `high = high - 1`. Return `rotated[low]`.
- **Starter code:**

  ```js
  function rotatedMinimumWithDuplicates(rotated) {
    // TODO: three cases when comparing rotated[mid] with rotated[high]: greater, smaller, equal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Rows and Columns Both Sorted

- **Difficulty:** Intermediate
- **Concepts:** a matrix with sorted rows and sorted columns, one search per row, the staircase walk
- **Problem description:** A grid stores numbers so that every **row** is sorted ascending from left to right and every **column** is sorted ascending from top to bottom. Unlike Problem 24, the first number of a row is **not** necessarily larger than the last number of the row above, so the grid cannot be read as one long sorted list. Write `hasValueInGrid(grid, target)` that returns `true` if `target` occurs anywhere in the grid and `false` otherwise. Search every row with a binary search.
- **Input:** `grid`, an array of rows of integers; every row ascending and every column ascending; `target`, an integer.
- **Output:** A boolean.
- **Constraints:** `0 <= grid.length <= 1000`, and every row has at most 1000 numbers. Search each row with a binary search; do not scan rows linearly.
- **Example:**

  ```text
  grid = [[1, 4, 7, 11],
          [2, 5, 8, 12],
          [3, 6, 9, 16],
          [10, 13, 14, 17]]
  Input:  hasValueInGrid(grid, 5)
  Output: true
  Input:  hasValueInGrid(grid, 15)
  Output: false
  Input:  hasValueInGrid(grid, 10)
  Output: true
  Input:  hasValueInGrid([], 1)
  Output: false
  ```

- **Explanation:** The value 5 is in the second row. The value 15 is in no row (the rows hold 14 and 16, but no 15). The value 10 is in the last row. A grid without rows contains nothing.
- **Hints:**
  - **Hint 1:** Every row is a sorted list. What could you do with each row?
  - **Hint 2:** Search the rows one by one with a binary search, and stop as soon as one of them contains the target. A row can be skipped without any search if the target is below its first number or above its last.
  - **Hint 3:** For each row: skip it when `target < row[0]` or `target > row[row.length - 1]`; otherwise run the lower bound over the row and check `row[low] === target`. Return `true` at the first hit, and `false` after all rows.
- **Starter code:**

  ```js
  function hasValueInGrid(grid, target) {
    // TODO: a binary search in each row; skip rows whose range cannot hold the target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Raffle Tickets

- **Difficulty:** Medium
- **Concepts:** running totals (prefix sums), upper bound to find an owner, people with zero tickets
- **Problem description:** A raffle sells tickets in blocks. Person 0 holds the first `ticketCounts[0]` tickets, person 1 holds the next `ticketCounts[1]` tickets, and so on, so the tickets are numbered `0, 1, 2, ...` across all people in order. Some people hold zero tickets. Write `raffleWinner(ticketCounts, drawnTicket)` that returns the **index of the person** who owns the drawn ticket number, or `-1` if the number is not a valid ticket (negative, or at least the total number of tickets). Build the running totals once, then find the owner with a boundary search.
- **Input:** `ticketCounts`, an array of non-negative integers; `drawnTicket`, an integer.
- **Output:** The index of the owner, or `-1`.
- **Constraints:** `0 <= ticketCounts.length <= 100000`. Finding the owner after the running totals exist must take O(log n) time. People with zero tickets must never be returned.
- **Example:**

  ```text
  ticketCounts = [3, 0, 2, 4]   (tickets 0-2 belong to person 0, 3-4 to person 2, 5-8 to person 3)
  Input:  raffleWinner(ticketCounts, 0)
  Output: 0
  Input:  raffleWinner(ticketCounts, 3)
  Output: 2
  Input:  raffleWinner(ticketCounts, 8)
  Output: 3
  Input:  raffleWinner(ticketCounts, 9)
  Output: -1
  ```

- **Explanation:** Person 0 owns tickets 0, 1, 2. Person 1 owns none, so ticket 3 belongs to person 2, who owns tickets 3 and 4. Person 3 owns tickets 5 to 8, so ticket 8 is theirs. Ticket 9 does not exist (there are 9 tickets, numbered 0 to 8).
- **Hints:**
  - **Hint 1:** For each person, write down the number of tickets handed out up to and including that person: a running total. For `[3, 0, 2, 4]` it is `3, 3, 5, 9`.
  - **Hint 2:** Ticket `t` belongs to the **first** person whose running total is **greater than** `t`. The running totals never decrease, so this is a boundary search. Why does the person with zero tickets never win?
  - **Hint 3:** Build `endsAfter` in one loop (each entry is the previous entry plus the person's count). Then run the border loop with `endsAfter[mid] <= drawnTicket` as the "no" test. If `drawnTicket < 0` or the loop ends with `low === ticketCounts.length`, return `-1`; otherwise return `low`.
- **Starter code:**

  ```js
  function raffleWinner(ticketCounts, drawnTicket) {
    // TODO: build running totals, then find the first total that is greater than drawnTicket
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: H-Index of a Sorted List

- **Difficulty:** Medium
- **Concepts:** a yes/no question that compares a value with a count of the items after it
- **Problem description:** A researcher's **h-index** is the largest number `h` such that at least `h` of her papers have at least `h` citations each. Write `hIndexSorted(citations)` that computes it when the citation counts are given in **ascending** order. For `[0, 1, 3, 5, 6]` three papers (3, 5 and 6 citations) have at least 3 citations each, but there are not four papers with at least 4, so the h-index is 3. Use a boundary search, not a loop over all papers.
- **Input:** `citations`, an array of non-negative integers sorted ascending (equal values allowed).
- **Output:** The h-index, an integer from `0` to `citations.length`.
- **Constraints:** `0 <= citations.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  hIndexSorted([0, 1, 3, 5, 6])
  Output: 3
  Input:  hIndexSorted([1, 2, 100])
  Output: 2
  Input:  hIndexSorted([0, 0])
  Output: 0
  Input:  hIndexSorted([5, 5, 5, 5, 5])
  Output: 5
  ```

- **Explanation:** In `[1, 2, 100]` two papers (2 and 100 citations) have at least 2 citations, but three papers do not have at least 3. In `[0, 0]` no paper has even one citation, so the h-index is 0. In `[5, 5, 5, 5, 5]` all five papers have at least 5 citations.
- **Hints:**
  - **Hint 1:** Take the papers from position `i` to the end. How many papers is that, and which paper in the group has the fewest citations?
  - **Hint 2:** That group has `n - i` papers and its smallest citation count is `citations[i]`. The group proves an h-index of at least `n - i` when `citations[i] >= n - i`. As `i` grows, `citations[i]` does not shrink and `n - i` shrinks, so once this is true it stays true.
  - **Hint 3:** Border loop for the first `i` where `citations[i] >= n - i` (use `high = n`). The answer is `n - low`, which is 0 automatically when no position qualifies (`low === n`).
- **Starter code:**

  ```js
  function hIndexSorted(citations) {
    // TODO: find the first position where citations[i] >= citations.length - i
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Next Meeting for Each Meeting

- **Difficulty:** Medium
- **Concepts:** lower bound on one field of many records, answering a query for every record
- **Problem description:** A calendar lists meetings as objects `{ start, end }` sorted by `start` ascending (several meetings can start at the same time). Every meeting satisfies `start < end`. For **each** meeting, find the **first meeting in the list that starts at or after the end of this one**. Write `nextMeetingIndexes(meetings)` that returns an array of the same length: for each meeting its follow-up's index, or `-1` if there is none. When several meetings start at the same time, the follow-up is the one with the smallest index.
- **Input:** `meetings`, an array of `{ start, end }` objects with `start < end`, sorted by `start` ascending.
- **Output:** An array of integers, one per meeting.
- **Constraints:** `0 <= meetings.length <= 100000`. Use O(n log n) time in total.
- **Example:**

  ```text
  meetings (start-end): 1-3, 2-4, 3-5, 6-8
  Input:  nextMeetingIndexes(meetings)
  Output: [2, 3, 3, -1]
  meetings: 1-2, 1-3, 2-5
  Output: [2, -1, -1]
  meetings: []
  Output: []
  ```

- **Explanation:** Meeting 0 ends at 3, and the first meeting that starts at 3 or later is meeting 2. Meeting 1 ends at 4, and the first start at 4 or later is the 6 of meeting 3. Meeting 3 ends at 8 and nothing starts later. In the second example, meeting 0 ends at 2, which meeting 2 starts at; meeting 1 ends at 3, and no meeting starts at 3 or later.
- **Hints:**
  - **Hint 1:** For one meeting, which meeting follows it? It is the first one whose `start` is not smaller than this meeting's `end`.
  - **Hint 2:** That is a lower bound on the `start` field, for the value `end`. If the lower bound equals the number of meetings, there is no follow-up.
  - **Hint 3:** Loop over all meetings. For each one run the border loop with `meetings[mid].start < end` as the "no" test, and push `low` to the answer, or `-1` when `low === meetings.length`.
- **Starter code:**

  ```js
  function nextMeetingIndexes(meetings) {
    // TODO: for every meeting, a lower bound on start for the value meeting.end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Count Smaller After Self

- **Difficulty:** Medium
- **Concepts:** lower bound as an insertion point in a growing sorted list, right-to-left scan, honest cost of shifting
- **Problem description:** For every item of `numbers`, count how many items **to its right** are strictly smaller. Write `countSmallerAfter(numbers)` that returns an array of these counts. Scan from the **right end**: keep the items you have already passed in a separate list that is always sorted. For the current item, the number of smaller items to its right is its lower bound in that sorted list, and the same position is where the item must be inserted to keep the list sorted.
- **Input:** `numbers`, an array of integers (not sorted, repeats allowed).
- **Output:** An array of integers of the same length: `result[i]` is the number of `j > i` with `numbers[j] < numbers[i]`.
- **Constraints:** `0 <= numbers.length <= 10000`. The comparisons must total O(n log n). (Shifting items inside the array when inserting can cost more, see the solution.)
- **Example:**

  ```text
  Input:  countSmallerAfter([5, 2, 6, 1])
  Output: [2, 1, 1, 0]
  Input:  countSmallerAfter([3, 2, 1])
  Output: [2, 1, 0]
  Input:  countSmallerAfter([2, 2, 2])
  Output: [0, 0, 0]
  Input:  countSmallerAfter([])
  Output: []
  ```

- **Explanation:** For the 5 in `[5, 2, 6, 1]` the items to its right are 2, 6, 1, and two of them (2 and 1) are smaller. For the 2 only the 1 is smaller. For the 6 only the 1. The last item has nothing to its right. Equal items do not count as smaller.
- **Hints:**
  - **Hint 1:** Walk from the right end. When you stand on position `i`, which items matter? Keep them in a separate list.
  - **Hint 2:** Keep that separate list sorted. For `numbers[i]`, the number of smaller items in it is the position where `numbers[i]` would be inserted before its equals, which is the lower bound.
  - **Hint 3:** `seen = []`. For `i` from the last index down to 0: `position = lowerBound(seen, numbers[i])`; store `result[i] = position`; insert `numbers[i]` into `seen` at `position` (for example with `seen.splice(position, 0, numbers[i])`).
- **Starter code:**

  ```js
  function countSmallerAfter(numbers) {
    // TODO: scan from the right, keep a sorted list of the items already seen, use its lower bound as the count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Patience Tails

- **Difficulty:** Medium
- **Concepts:** lower bound inside a loop, longest increasing subsequence in O(n log n), a list that is not the answer but gives its length
- **Problem description:** A **subsequence** of a list keeps some of its items in their original order, skipping others. Write `longestIncreasingLength(numbers)` that returns the length of the **longest strictly increasing subsequence**. For `[10, 9, 2, 5, 3, 7, 101, 18]` one such subsequence is `2, 3, 7, 18`, and the answer is 4. Use this idea: keep a list `tails` where `tails[k]` is the **smallest possible last value** of an increasing subsequence of length `k + 1` among the items seen so far. For each new number, a lower bound in `tails` tells where it belongs.
- **Input:** `numbers`, an array of integers (not sorted, repeats allowed).
- **Output:** An integer: the length of the longest strictly increasing subsequence.
- **Constraints:** `0 <= numbers.length <= 100000`. Use O(n log n) time.
- **Example:**

  ```text
  Input:  longestIncreasingLength([10, 9, 2, 5, 3, 7, 101, 18])
  Output: 4
  Input:  longestIncreasingLength([0, 1, 0, 3, 2, 3])
  Output: 4
  Input:  longestIncreasingLength([7, 7, 7])
  Output: 1
  Input:  longestIncreasingLength([])
  Output: 0
  ```

- **Explanation:** In the first list the subsequence 2, 3, 7, 18 (or 2, 5, 7, 101) has length 4, and no increasing subsequence is longer. In the second list 0, 1, 2, 3 works. In `[7, 7, 7]` the values are equal, not strictly increasing, so every subsequence has length 1.
- **Hints:**
  - **Hint 1:** Imagine one pile of increasing subsequences for each length. For length `L` you only need to remember the smallest value that can end such a subsequence: a smaller ending is never worse.
  - **Hint 2:** The list `tails` of those smallest endings is strictly increasing. For a new number `x`, find the first tail that is not smaller than `x` (a lower bound). If there is none, `x` extends the longest subsequence. Otherwise `x` becomes a smaller ending for that length.
  - **Hint 3:** `tails = []`. For each `x`: `position = lowerBound(tails, x)`. If `position === tails.length` push `x`, otherwise set `tails[position] = x`. Return `tails.length`. Note that `tails` itself is usually not a real subsequence of the input, only its length is right.
- **Starter code:**

  ```js
  function longestIncreasingLength(numbers) {
    // TODO: keep a sorted list of smallest endings; a lower bound decides where each number goes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Search in a Mountain

- **Difficulty:** Medium
- **Concepts:** two searches in one list: find the peak, then an ascending and a descending search, preferring the left side
- **Problem description:** A **mountain** list strictly rises to a single top and then strictly falls (at least one item). Write `findInMountain(mountain, target)` that returns the **smallest index** at which `target` occurs, or `-1` if it is missing. A value can appear at most once on the rising side and at most once on the falling side. Do it in three steps: find the peak with a boundary search, search the rising part like an ordinary ascending list, and only if the target was not found there, search the falling part like a descending list.
- **Input:** `mountain`, a non-empty array of integers that strictly increases up to a peak and then strictly decreases; `target`, an integer.
- **Output:** The smallest index holding `target`, or `-1`.
- **Constraints:** `1 <= mountain.length <= 100000`. Use O(log n) time.
- **Example:**

  ```text
  Input:  findInMountain([1, 3, 5, 7, 4, 2, 0], 3)
  Output: 1
  Input:  findInMountain([1, 3, 5, 7, 4, 2, 0], 4)
  Output: 4
  Input:  findInMountain([1, 4, 6, 4, 1], 4)
  Output: 1
  Input:  findInMountain([1, 3, 5, 7, 4, 2, 0], 9)
  Output: -1
  ```

- **Explanation:** In the first list the 3 is on the rising side at index 1. The 4 is not on the rising side (1, 3, 5, 7) so it is found on the falling side at index 4. In `[1, 4, 6, 4, 1]` the value 4 appears on both sides, and the rising side (index 1) wins because we want the smallest index. The value 9 is above the peak.
- **Hints:**
  - **Hint 1:** A mountain is two sorted pieces joined at the peak: ascending up to the peak, descending after it. Which piece should be searched first if you want the smallest index?
  - **Hint 2:** First find the peak index. Then search positions `0` to `peak` with a lower bound. If the item found is not the target, search positions `peak + 1` to the end, where the order is reversed, so the "no" test is `mountain[mid] > target`.
  - **Hint 3:** Peak: `high = length - 1`, `mountain[mid] < mountain[mid + 1]` moves `low = mid + 1`, else `high = mid`. Rising part: a border loop over `[0, peak + 1)` with `<`, then check the value. Falling part: a border loop over `[peak + 1, length)` with `>`, then check the value.
- **Starter code:**

  ```js
  function findInMountain(mountain, target) {
    // TODO: peak first, then the rising part, then (if needed) the falling part
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Rotated Search With Duplicates

- **Difficulty:** Medium
- **Concepts:** rotated array with repeats, the case where the sorted half cannot be identified, dropping both ends
- **Problem description:** Problem 31 found a value in a rotated array whose items are all different by deciding which half is sorted. Now the items may **repeat**. Write `containsInRotatedWithDuplicates(rotated, target)` that returns `true` if `target` occurs in the array, and `false` otherwise. When `rotated[low]`, `rotated[mid]` and `rotated[high]` are all equal you cannot tell which half is sorted. Find a safe move for that case, and explain why the worst case can become O(n).
- **Input:** `rotated`, an array of integers that was sorted ascending (repeats allowed) and then rotated; `target`, an integer.
- **Output:** A boolean.
- **Constraints:** `0 <= rotated.length <= 100000`. Typical inputs must take O(log n) time; the worst case may take O(n).
- **Example:**

  ```text
  Input:  containsInRotatedWithDuplicates([2, 5, 6, 0, 0, 1, 2], 0)
  Output: true
  Input:  containsInRotatedWithDuplicates([2, 5, 6, 0, 0, 1, 2], 3)
  Output: false
  Input:  containsInRotatedWithDuplicates([1, 0, 1, 1, 1], 0)
  Output: true
  Input:  containsInRotatedWithDuplicates([1, 1, 1, 1], 2)
  Output: false
  ```

- **Explanation:** In `[2, 5, 6, 0, 0, 1, 2]` the 0 is present twice. The value 3 is not in the list. In `[1, 0, 1, 1, 1]` the first, middle and last items are all 1, and the only 0 hides in the left half, which the search must not miss. A list of equal values cannot contain a different target.
- **Hints:**
  - **Hint 1:** Start from the search of Problem 31. When is `rotated[low] <= rotated[mid]` no longer enough to say that the left half is sorted?
  - **Hint 2:** When `rotated[low]`, `rotated[mid]` and `rotated[high]` are all equal, the list could be `[1, 1, 3, 1]` or `[1, 3, 1, 1, 1]`: you cannot tell which half is sorted.
  - **Hint 3:** In that case, first check whether `rotated[mid]` is the target. If it is not, then `rotated[low]` and `rotated[high]` (equal to it) are not the target either, so drop both ends (`low += 1`, `high -= 1`) and continue. In every other case use the sorted-half logic of Problem 31.
- **Starter code:**

  ```js
  function containsInRotatedWithDuplicates(rotated, target) {
    // TODO: like Problem 31, plus a case for rotated[low] === rotated[mid] === rotated[high]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Exhaustive Boundary Check

- **Difficulty:** Medium
- **Concepts:** testing a function on every small input, enumerating sorted arrays, a slow trusted version
- **Problem description:** Boundary bugs usually show up on tiny inputs, so you can catch them by trying **all** tiny inputs. Write `isLowerBoundCorrect(candidate)` where `candidate(sortedNumbers, target)` is a function that claims to return the lower bound. Try it on **every** sorted array of length 0 to 4 whose items are 0, 1 or 2, and on every target from -1 to 3. Return `true` only if `candidate` returns the right lower bound in all cases, and `false` as soon as one answer is wrong. The right answer comes from a slow loop that counts the items smaller than the target. Enumerate the arrays yourself, by counting in base 3.
- **Input:** `candidate`, a function `(sortedNumbers, target) => number` that always returns (it never loops forever).
- **Output:** A boolean.
- **Constraints:** Arrays of length 0 to 4 with items 0 to 2 (the sorted ones are 1 + 3 + 6 + 10 + 15 = 35 arrays), targets -1 to 3. The `candidate` must not change the array it receives, so give it a fresh array for every call.
- **Example:**

  ```text
  correct      = the lower bound of Problem 01
  tooShort     = the lower bound that starts with high = length - 1
  upperBound   = the upper bound (uses <= instead of <)
  Input:  isLowerBoundCorrect(correct)
  Output: true
  Input:  isLowerBoundCorrect(tooShort)
  Output: false
  Input:  isLowerBoundCorrect(upperBound)
  Output: false
  Input:  isLowerBoundCorrect((numbers, target) => 0)
  Output: false
  ```

- **Explanation:** The correct function agrees with the counting loop on all 35 arrays and all targets. `tooShort` fails for the array `[0]` and target 1: the right answer is 1 but it returns 0. `upperBound` fails for `[0]` and target 0 (the right answer is 0, it returns 1). A function that always returns 0 fails as soon as some target is above an item.
- **Hints:**
  - **Hint 1:** How many arrays are there, and can you list them in a loop? Think of the arrays of length 2 as the two-digit numbers in base 3.
  - **Hint 2:** For a `length`, let `code` run from 0 to `3 ** length - 1`. Peel off the digits with `code % 3` and `Math.floor(code / 3)` to build the array. Keep only the arrays whose items never decrease.
  - **Hint 3:** For each sorted array and each target from -1 to 3, count the items smaller than the target with a plain loop, and compare with `candidate(copyOfArray, target)`. Return `false` at the first difference and `true` at the end.
- **Starter code:**

  ```js
  function isLowerBoundCorrect(candidate) {
    // TODO: every sorted array of length 0 to 4 over 0..2, every target -1..3, compare with a counting loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Kth Smallest in Two Sorted Arrays

- **Difficulty:** Medium
- **Concepts:** a border search over "how many items come from the first array", sentinels, no merging
- **Problem description:** Two sorted arrays are given. Write `kthSmallestOfTwo(first, second, k)` that returns the **k-th smallest** value among all the items of both arrays together (`k = 1` is the smallest), without merging them and without visiting every item. The k smallest items consist of some number `i` of items from the front of `first` and `k - i` items from the front of `second`. Search for the right `i` with a boundary search. Repeated values are allowed, and a repeated value counts once for each copy.
- **Input:** `first` and `second`, arrays of integers sorted ascending (either may be empty); `k`, an integer with `1 <= k <= first.length + second.length`.
- **Output:** The k-th smallest value of the two arrays together.
- **Constraints:** `0 <= first.length, second.length <= 100000`. Use O(log(min(first.length, second.length))) time.
- **Example:**

  ```text
  Input:  kthSmallestOfTwo([1, 3, 5], [2, 4, 6], 4)
  Output: 4
  Input:  kthSmallestOfTwo([1, 2], [3, 4, 5], 3)
  Output: 3
  Input:  kthSmallestOfTwo([], [7, 8], 2)
  Output: 8
  Input:  kthSmallestOfTwo([1], [1], 2)
  Output: 1
  ```

- **Explanation:** Together the first example is 1, 2, 3, 4, 5, 6, whose 4th item is 4: two items come from `first` (1, 3) and two from `second` (2, 4). In the second example the sorted whole is 1, 2, 3, 4, 5 and the 3rd is 3. In the third example only `second` contributes. In the last example both 1s count, so the 2nd smallest is 1.
- **Hints:**
  - **Hint 1:** If you knew `i`, the number of the k smallest items that come from `first`, the answer would be the larger of the last item taken from `first` and the last item taken from `second`.
  - **Hint 2:** Take `i` items from `first` and `j = k - i` from `second`. The split is right when the last item taken from each array is not larger than the first item left in the other. As `i` grows, the test `second[k - i - 1] <= first[i]` goes from false to true.
  - **Hint 3:** Border loop over `i` from `low = Math.max(0, k - second.length)` to `high = Math.min(k, first.length)`. If `second[k - i - 1] <= first[i]` set `high = i`, else `low = i + 1`. At the end `i = low`; the answer is the larger of `first[i - 1]` (if `i > 0`) and `second[k - i - 1]` (if `k - i > 0`).
- **Starter code:**

  ```js
  function kthSmallestOfTwo(first, second, k) {
    // TODO: search for how many of the k smallest items come from first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Median of Two Sorted Arrays

- **Difficulty:** Medium
- **Concepts:** median from two order statistics, reusing the partition search, even and odd totals
- **Problem description:** The **median** of a collection is its middle value when sorted: for an odd number of items the middle item, for an even number the average of the two middle items. Write `medianOfTwoSorted(first, second)` that returns the median of **all** the items of two sorted arrays together, without merging them. The two arrays are never both empty. Reuse the idea of Problem 49: the median needs only one or two order statistics (the k-th smallest for the right values of k), and each of them can be found with a boundary search.
- **Input:** `first` and `second`, arrays of integers sorted ascending; together they hold at least one item.
- **Output:** The median, a number (it can end in `.5`).
- **Constraints:** `0 <= first.length, second.length <= 100000`, not both empty. Use O(log(min(first.length, second.length))) time.
- **Example:**

  ```text
  Input:  medianOfTwoSorted([1, 3], [2])
  Output: 2
  Input:  medianOfTwoSorted([1, 2], [3, 4])
  Output: 2.5
  Input:  medianOfTwoSorted([], [5])
  Output: 5
  Input:  medianOfTwoSorted([], [1, 2, 3, 4])
  Output: 2.5
  ```

- **Explanation:** Together `[1, 3]` and `[2]` form 1, 2, 3 with the middle item 2. The four items 1, 2, 3, 4 have two middle items, 2 and 3, whose average is 2.5. A single item is its own median. In the last example the middle items of 1, 2, 3, 4 are again 2 and 3.
- **Hints:**
  - **Hint 1:** How many items are there in total, and which positions hold the middle? Think about an odd total and an even total separately.
  - **Hint 2:** For a total of `n` items, an odd `n` has its median at the k-th smallest with `k = (n + 1) / 2`. An even `n` has the average of the k-th and the (k + 1)-th smallest with `k = n / 2`.
  - **Hint 3:** Write a helper `kthItem(first, second, k)` with the partition border loop from Problem 49 (it gives the k-th smallest of the two arrays together). Then compute the median with one or two calls to it.
- **Starter code:**

  ```js
  function medianOfTwoSorted(first, second) {
    // TODO: one or two k-th smallest searches, depending on whether the total is odd or even
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can write the border loop from memory and explain `high = length`, `low = mid + 1` and `high = mid`.
- [ ] I can say which comparison gives the lower bound and which gives the upper bound, and why.
- [ ] I can build first position, last position, count, floor, ceiling and range counts from the two bounds, with the range and value checks.
- [ ] I can adapt the loop to a descending list, to strings, and to records compared by one field.
- [ ] I can search a matrix that is sorted row by row as one flat list.
- [ ] I can find the minimum of a rotated array, search a rotated array, and explain what changes when values repeat.
- [ ] I can find a peak and explain why moving toward the higher neighbour is safe.
- [ ] I can write a yes/no question that uses the index, such as `value - index`, and see that it has a clean border.
- [ ] I can say when to use the exact-match loop and when to use the border loop, and pair the moves with the loop condition.
- [ ] I can test a boundary function against a slow version on every small sorted array.

## Solutions and Explanations

### Solution 01: Lower Bound Position

```js
const assert = require('node:assert/strict');

function lowerBound(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1; // mid is too small, so the border is after it
    } else {
      high = mid; // mid is at least the target, so it may be the border
    }
  }
  return low;
}

assert.equal(lowerBound([10, 20, 20, 30, 40], 20), 1);
assert.equal(lowerBound([10, 20, 20, 30, 40], 25), 3);
assert.equal(lowerBound([10, 20, 20, 30, 40], 50), 5);
assert.equal(lowerBound([10, 20, 20, 30, 40], 5), 0);
assert.equal(lowerBound([], 7), 0);
assert.equal(lowerBound([6, 6, 6, 6], 6), 0); // additional test: all items equal the target
console.log('Solution 01: all tests passed');
```

**Approach:** The answers to "is this item at least the target?" read no, no, ..., yes, yes in a sorted array, so the first yes can be found by halving. A "no" at `mid` means the border is after it (`low = mid + 1`). A "yes" means `mid` may itself be the border, so it stays inside the window (`high = mid`). Starting with `high = length` allows the answer "after the last item". When `low` meets `high`, one position is left.

**Dry run:** `lowerBound([10, 20, 20, 30, 40], 25)`.

| Pass | low | high | mid | sortedNumbers[mid] | `< 25`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 20 | yes | `low = 3` |
| 2 | 3 | 5 | 4 | 40 | no | `high = 4` |
| 3 | 3 | 4 | 3 | 30 | no | `high = 3` |
| end | 3 | 3 | | | | return 3 |

**Time complexity:** O(log n), where n is the array length. Each pass halves the window.

**Space complexity:** O(1) auxiliary. Three variables; the input is not copied.

**Edge cases:** An empty array returns 0 because the loop never starts. A target above every item returns the length. A target at or below the first item returns 0.

**Additional test:** `lowerBound([6, 6, 6, 6], 6)` is `0`: the first 6 is at index 0 (also asserted above).

### Solution 02: Upper Bound Position

```js
const assert = require('node:assert/strict');

function upperBound(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] <= target) {
      low = mid + 1; // mid is not past the target, so the border is after it
    } else {
      high = mid; // mid is greater than the target, so it may be the border
    }
  }
  return low;
}

assert.equal(upperBound([10, 20, 20, 30, 40], 20), 3);
assert.equal(upperBound([10, 20, 20, 30, 40], 25), 3);
assert.equal(upperBound([10, 20, 20, 30, 40], 40), 5);
assert.equal(upperBound([10, 20, 20, 30, 40], 5), 0);
assert.equal(upperBound([], 3), 0);
assert.equal(upperBound([7, 7, 7], 7), 3); // additional test: all items equal the target
console.log('Solution 02: all tests passed');
```

**Approach:** The loop is the one from Problem 01 with `<` replaced by `<=`. Now an item equal to the target answers "no", so the window moves right past the whole run of equal values and the border lands on the first strictly greater item. That one character decides whether ties fall before or after the border.

**Dry run:** `upperBound([10, 20, 20, 30, 40], 20)`.

| Pass | low | high | mid | sortedNumbers[mid] | `<= 20`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 20 | yes | `low = 3` |
| 2 | 3 | 5 | 4 | 40 | no | `high = 4` |
| 3 | 3 | 4 | 3 | 30 | no | `high = 3` |
| end | 3 | 3 | | | | return 3 |

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0. A target equal to the last item returns the length, because nothing is greater. A target below the first item returns 0.

**Additional test:** `upperBound([7, 7, 7], 7)` is `3`: no item is greater than 7 (also asserted above).

### Solution 03: First Occurrence of a Word

```js
const assert = require('node:assert/strict');

function firstIndexOfWord(sortedWords, word) {
  let low = 0;
  let high = sortedWords.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedWords[mid] < word) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  // low is where the word would start; confirm that it is really there
  if (low < sortedWords.length && sortedWords[low] === word) {
    return low;
  }
  return -1;
}

const words = ['ant', 'bee', 'bee', 'bee', 'cat'];
assert.equal(firstIndexOfWord(words, 'bee'), 1);
assert.equal(firstIndexOfWord(words, 'cow'), -1);
assert.equal(firstIndexOfWord(words, 'ant'), 0);
assert.equal(firstIndexOfWord(['ant', 'bee', 'cat'], 'zebra'), -1);
assert.equal(firstIndexOfWord([], 'ant'), -1);
assert.equal(firstIndexOfWord(['a', 'a', 'a'], 'a'), 0); // additional test: every word is the target
console.log('Solution 03: all tests passed');
```

**Approach:** The lower bound of the word is the first position holding a word that is not smaller than it. If the word exists, that position holds its first copy. If it does not, the position holds a larger word (or is the length), so two checks are needed: the position must be inside the array, and the word there must equal the target. The range check comes first, because reading past the end gives `undefined`.

**Dry run:** `firstIndexOfWord(['ant', 'bee', 'bee', 'bee', 'cat'], 'bee')`.

| Pass | low | high | mid | sortedWords[mid] | `< 'bee'`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | bee | no | `high = 2` |
| 2 | 0 | 2 | 1 | bee | no | `high = 1` |
| 3 | 0 | 1 | 0 | ant | yes | `low = 1` |
| end | 1 | 1 | | | | `1 < 5` and `'bee' === 'bee'`, return 1 |

**Time complexity:** O(log n) string comparisons, where n is the number of words. Each comparison costs time proportional to the shorter word, which is treated as constant for short words.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives `low = 0`, and `0 < 0` is false, so the answer is `-1`. A word above every entry leaves `low = length`, which the range check rejects. A word below the first entry leaves `low = 0`, and the equality check rejects it.

**Additional test:** `firstIndexOfWord(['a', 'a', 'a'], 'a')` is `0` (also asserted above).

### Solution 04: Last Occurrence of a Value

```js
const assert = require('node:assert/strict');

function lastIndexOfValue(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] <= target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const index = low - 1; // the last item that is not greater than the target
  if (index >= 0 && sortedNumbers[index] === target) {
    return index;
  }
  return -1;
}

const sales = [1, 3, 3, 3, 5, 8];
assert.equal(lastIndexOfValue(sales, 3), 3);
assert.equal(lastIndexOfValue(sales, 8), 5);
assert.equal(lastIndexOfValue(sales, 4), -1);
assert.equal(lastIndexOfValue(sales, 0), -1);
assert.equal(lastIndexOfValue([], 3), -1);
assert.equal(lastIndexOfValue([9, 9, 9, 9], 9), 3); // additional test: every item equals the target
console.log('Solution 04: all tests passed');
```

**Approach:** The upper bound is the first position past the run of `target` values, so the item just before it is the last item that is not greater than `target`. It is the last copy only if it equals `target`. Two guards protect the answer: `index >= 0` (the upper bound can be 0 when the target is below everything) and the equality check (the item before the upper bound may be a smaller value when the target is missing).

**Dry run:** `lastIndexOfValue([1, 3, 3, 3, 5, 8], 3)`.

| Pass | low | high | mid | sortedNumbers[mid] | `<= 3`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 3 | yes | `low = 4` |
| 2 | 4 | 6 | 5 | 8 | no | `high = 5` |
| 3 | 4 | 5 | 4 | 5 | no | `high = 4` |
| end | 4 | 4 | | | | `index = 3`, `sortedNumbers[3] === 3`, return 3 |

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target below everything gives `index = -1`, which the `index >= 0` guard rejects. A missing target inside the range gives a smaller neighbour, which the equality check rejects. An empty array gives `-1`.

**Additional test:** `lastIndexOfValue([9, 9, 9, 9], 9)` is `3` (also asserted above).

### Solution 05: Count a Value Quickly

```js
const assert = require('node:assert/strict');

// Counts the items that are "not past" the target: smaller than it, or (when includeEqual is true) equal to it.
function boundary(sortedNumbers, target, includeEqual) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const isNo = includeEqual ? sortedNumbers[mid] <= target : sortedNumbers[mid] < target;
    if (isNo) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function countValue(sortedNumbers, target) {
  const start = boundary(sortedNumbers, target, false); // lower bound
  const end = boundary(sortedNumbers, target, true); // upper bound
  return end - start;
}

assert.equal(countValue([4, 4, 4, 4, 4], 4), 5);
assert.equal(countValue([1, 2, 2, 3], 2), 2);
assert.equal(countValue([1, 2, 2, 3], 7), 0);
assert.equal(countValue([], 1), 0);
const million = [];
for (let i = 0; i < 1000000; i += 1) {
  million.push(i < 400000 ? 1 : 2); // additional test: 400000 ones, then 600000 twos
}
assert.equal(countValue(million, 2), 600000);
console.log('Solution 05: all tests passed');
```

**Approach:** In a sorted array equal values form one block. The lower bound is where the block starts and the upper bound is the position just after it, so the block length is their difference. Each bound takes about log2(n) passes, so the cost does not depend on how many copies exist. One helper with a flag keeps the two loops identical except for the single comparison.

**Dry run:** `countValue([1, 2, 2, 3], 2)`: two boundary searches.

| Search | Pass | low | high | mid | sortedNumbers[mid] | action |
|---|---|---|---|---|---|---|
| lower (`< 2`) | 1 | 0 | 4 | 2 | 2 | not smaller, `high = 2` |
| lower | 2 | 0 | 2 | 1 | 2 | not smaller, `high = 1` |
| lower | 3 | 0 | 1 | 0 | 1 | smaller, `low = 1`, result 1 |
| upper (`<= 2`) | 1 | 0 | 4 | 2 | 2 | not past, `low = 3` |
| upper | 2 | 3 | 4 | 3 | 3 | past, `high = 3`, result 3 |

The count is `3 - 1 = 2`.

**Time complexity:** O(log n): two boundary searches of about log2(n) passes each.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing value gives equal bounds and a count of 0. An empty array gives 0. If every item equals the target the bounds are 0 and the length.

**Additional test:** A million items with 600000 twos are counted with about 40 passes (asserted above).

### Solution 06: Largest Value Not Above

```js
const assert = require('node:assert/strict');

function largestNotAbove(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] <= target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  // low is the first item above the target, so the item before it is the floor
  if (low === 0) {
    return null; // every item is above the target
  }
  return sortedNumbers[low - 1];
}

assert.equal(largestNotAbove([10, 20, 30, 40], 25), 20);
assert.equal(largestNotAbove([10, 20, 30, 40], 30), 30);
assert.equal(largestNotAbove([10, 20, 30, 40], 5), null);
assert.equal(largestNotAbove([10, 20, 30, 40], 100), 40);
assert.equal(largestNotAbove([], 5), null);
assert.equal(largestNotAbove([7, 7, 9], 7), 7); // additional test: duplicates of the answer
console.log('Solution 06: all tests passed');
```

**Approach:** The upper bound is the first item above the target, so everything before it is not above the target and the item just before it is the largest of them. If the upper bound is 0, no item qualifies. Equal values cause no trouble, because the upper bound moves past the whole run of them.

**Dry run:** `largestNotAbove([10, 20, 30, 40], 25)`.

| Pass | low | high | mid | sortedNumbers[mid] | `<= 25`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 30 | no | `high = 2` |
| 2 | 0 | 2 | 1 | 20 | yes | `low = 2` |
| end | 2 | 2 | | | | `low` is 2, return `sortedNumbers[1]` = 20 |

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target below every item leaves `low = 0` and returns `null`. A target above every item leaves `low = length` and returns the last item. An empty array returns `null`.

**Additional test:** `largestNotAbove([7, 7, 9], 7)` is `7` (also asserted above).

### Solution 07: Smallest Value Not Below

```js
const assert = require('node:assert/strict');

function smallestNotBelow(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  if (low === sortedNumbers.length) {
    return null; // every item is below the target
  }
  return sortedNumbers[low];
}

assert.equal(smallestNotBelow([10, 20, 30, 40], 25), 30);
assert.equal(smallestNotBelow([10, 20, 30, 40], 30), 30);
assert.equal(smallestNotBelow([10, 20, 30, 40], 45), null);
assert.equal(smallestNotBelow([10, 20, 30, 40], 5), 10);
assert.equal(smallestNotBelow([], 5), null);
assert.equal(smallestNotBelow([3, 3, 3], 3), 3); // additional test: duplicates of the answer
console.log('Solution 07: all tests passed');
```

**Approach:** The lower bound is the first position whose item is at least the target, which is exactly the ceiling's position. The only special case is a lower bound equal to the length, where no item qualifies. Reading `sortedNumbers[low]` without that check would give `undefined` instead of `null`.

**Dry run:** `smallestNotBelow([10, 20, 30, 40], 25)`.

| Pass | low | high | mid | sortedNumbers[mid] | `< 25`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 30 | no | `high = 2` |
| 2 | 0 | 2 | 1 | 20 | yes | `low = 2` |
| end | 2 | 2 | | | | `2 < 4`, return `sortedNumbers[2]` = 30 |

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target above every item gives `low = length` and `null`. A target at or below the first item returns the first item. An empty array returns `null` (`0 === 0`).

**Additional test:** `smallestNotBelow([3, 3, 3], 3)` is `3` (also asserted above).

### Solution 08: Where Could It Go

```js
const assert = require('node:assert/strict');

function insertionRange(sortedNumbers, value) {
  let earliest = 0;
  let high = sortedNumbers.length;
  while (earliest < high) {
    const mid = earliest + Math.floor((high - earliest) / 2);
    if (sortedNumbers[mid] < value) {
      earliest = mid + 1;
    } else {
      high = mid;
    }
  }

  let latest = 0;
  high = sortedNumbers.length;
  while (latest < high) {
    const mid = latest + Math.floor((high - latest) / 2);
    if (sortedNumbers[mid] <= value) {
      latest = mid + 1;
    } else {
      high = mid;
    }
  }
  return [earliest, latest];
}

assert.deepEqual(insertionRange([10, 20, 20, 30, 40], 20), [1, 3]);
assert.deepEqual(insertionRange([10, 20, 20, 30, 40], 25), [3, 3]);
assert.deepEqual(insertionRange([10, 20, 20, 30, 40], 5), [0, 0]);
assert.deepEqual(insertionRange([10, 20, 20, 30, 40], 99), [5, 5]);
assert.deepEqual(insertionRange([], 8), [0, 0]);
assert.deepEqual(insertionRange([4, 4, 4], 4), [0, 3]); // additional test: all items equal
console.log('Solution 08: all tests passed');
```

**Approach:** Positions that keep the list sorted form one stretch. The stretch starts where the first copy of the value is (the lower bound) and ends after the last copy (the upper bound). Here the two loops use the same variable names for `low`, so the first loop's result is stored in `earliest`, and `high` is reset to the length before the second loop starts.

**Dry run:** `insertionRange([10, 20, 20, 30, 40], 20)`.

| Search | Pass | low | high | mid | sortedNumbers[mid] | action |
|---|---|---|---|---|---|---|
| earliest (`< 20`) | 1 | 0 | 5 | 2 | 20 | no, `high = 2` |
| earliest | 2 | 0 | 2 | 1 | 20 | no, `high = 1` |
| earliest | 3 | 0 | 1 | 0 | 10 | yes, `low = 1`: earliest is 1 |
| latest (`<= 20`) | 1 | 0 | 5 | 2 | 20 | yes, `low = 3` |
| latest | 2 | 3 | 5 | 4 | 40 | no, `high = 4` |
| latest | 3 | 3 | 4 | 3 | 30 | no, `high = 3`: latest is 3 |

**Time complexity:** O(log n): two searches of about log2(n) passes each.

**Space complexity:** O(1) auxiliary (the returned pair is the output).

**Edge cases:** A missing value gives equal ends. An empty array gives `[0, 0]`. A value above everything gives `[length, length]`.

**Additional test:** `insertionRange([4, 4, 4], 4)` is `[0, 3]` (also asserted above).

### Solution 09: Insert After Equals

```js
const assert = require('node:assert/strict');

function insertAfterEquals(board, entry) {
  // 1. Find the upper bound: the first player whose score is greater than the entry's score.
  let low = 0;
  let high = board.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (board[mid].score <= entry.score) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const index = low;

  // 2. Grow the array by one, then move everything from index onward one place to the right.
  board.push(entry);
  for (let position = board.length - 1; position > index; position -= 1) {
    board[position] = board[position - 1];
  }

  // 3. Store the entry in the gap.
  board[index] = entry;
  return index;
}

function names(board) {
  return board.map((player) => player.name).join(' ');
}

const board = [{ name: 'Ana', score: 10 }, { name: 'Bo', score: 20 }, { name: 'Cy', score: 20 }, { name: 'Di', score: 30 }];
assert.equal(insertAfterEquals(board, { name: 'Eve', score: 20 }), 3);
assert.equal(names(board), 'Ana Bo Cy Eve Di');

const small = [{ name: 'Ana', score: 10 }, { name: 'Bo', score: 20 }];
assert.equal(insertAfterEquals(small, { name: 'Eve', score: 5 }), 0);
assert.equal(names(small), 'Eve Ana Bo');

const empty = [];
assert.equal(insertAfterEquals(empty, { name: 'Eve', score: 7 }), 0);
assert.equal(names(empty), 'Eve');

const tail = [{ name: 'Ana', score: 10 }];
assert.equal(insertAfterEquals(tail, { name: 'Zed', score: 99 }), 1); // additional test: goes to the end
assert.equal(names(tail), 'Ana Zed');
console.log('Solution 09: all tests passed');
```

**Approach:** Step 1 is the upper bound on the `score` field, which places the entry after all equal scores. Step 2 makes room: `push` adds one slot at the end, and the loop copies items rightwards, starting from the last one, so no item is overwritten before it has been copied. Step 3 writes the entry into the gap. The search is O(log n), but the shifting is O(n) in the worst case, so the whole insertion is O(n).

**Dry run:** `board = [Ana 10, Bo 20, Cy 20, Di 30]`, entry Eve 20.

| Step | detail | board afterwards |
|---|---|---|
| search pass 1 | `low = 0`, `high = 4`, `mid = 2`, score 20 `<= 20`, so `low = 3` | unchanged |
| search pass 2 | `low = 3`, `high = 4`, `mid = 3`, score 30 `<= 20` is false, so `high = 3` | unchanged |
| index | `low === high === 3`, so `index = 3` | unchanged |
| push | the entry is appended | Ana, Bo, Cy, Di, Eve |
| shift | `position = 4`: `board[4] = board[3]` | Ana, Bo, Cy, Di, Di |
| store | `board[3] = entry` | Ana, Bo, Cy, Eve, Di |

**Time complexity:** O(log n) comparisons to find the place plus O(n) item moves to make room, so O(n) overall for an array. A linked list would avoid the moves but could not binary search.

**Space complexity:** O(1) auxiliary. The array grows by one item, which is part of the required output.

**Edge cases:** An empty board gives `index = 0`, `push` adds the entry, the shift loop does not run, and `board[0] = entry` rewrites the same slot. A score above everyone gives `index = board.length - 1` after the push, so nothing moves. A score equal to everyone goes to the end.

**Additional test:** Inserting `Zed 99` into `[Ana 10]` returns `1` and leaves `Ana Zed` (also asserted above).

### Solution 10: Count in a Range

```js
const assert = require('node:assert/strict');

// How many items come before the border? "No" means the item is below the limit
// (or equal to it when includeEqual is true).
function countBefore(sortedNumbers, limit, includeEqual) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const isNo = includeEqual ? sortedNumbers[mid] <= limit : sortedNumbers[mid] < limit;
    if (isNo) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function countInRange(sortedNumbers, rangeStart, rangeEnd) {
  if (rangeStart > rangeEnd) {
    return 0;
  }
  const notAfterEnd = countBefore(sortedNumbers, rangeEnd, true); // items <= rangeEnd
  const belowStart = countBefore(sortedNumbers, rangeStart, false); // items < rangeStart
  return notAfterEnd - belowStart;
}

const data = [1, 3, 3, 5, 8, 8, 8, 12];
assert.equal(countInRange(data, 3, 8), 6);
assert.equal(countInRange(data, 4, 8), 4);
assert.equal(countInRange(data, 9, 11), 0);
assert.equal(countInRange(data, 8, 3), 0);
assert.equal(countInRange(data, 0, 100), 8);
assert.equal(countInRange([], 1, 2), 0);
assert.equal(countInRange(data, 5, 5), 1); // additional test: a one-value range
console.log('Solution 10: all tests passed');
```

**Approach:** Items that are not larger than `rangeEnd` number `upperBound(rangeEnd)`. Items smaller than `rangeStart` number `lowerBound(rangeStart)`. Removing the second group from the first leaves exactly the items from `rangeStart` to `rangeEnd`. The early return handles an inverted range, where the subtraction could otherwise produce a negative count.

**Dry run:** `countInRange([1, 3, 3, 5, 8, 8, 8, 12], 3, 8)`.

| Step | detail | result |
|---|---|---|
| range check | `3 > 8` is false | continue |
| upper bound of 8 | passes: `mid = 4` (8, no), `low = 5`; `mid = 6` (8, no), `low = 7`; `mid = 7` (12, past) `high = 7` | 7 items are `<= 8` |
| lower bound of 3 | passes: `mid = 4` (8) `high = 4`; `mid = 2` (3) `high = 2`; `mid = 1` (3) `high = 1`; `mid = 0` (1) `low = 1` | 1 item is `< 3` |
| subtract | `7 - 1` | 6 |

**Time complexity:** O(log n): two boundary searches.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An inverted range returns 0 at once. A range with no items inside gives equal counts and 0. A range wider than the data counts every item. A one-value range counts that value's copies.

**Additional test:** `countInRange(data, 5, 5)` is `1` (also asserted above): one 5 in the data.

### Solution 11: Fix the Missing Last Slot

```js
const assert = require('node:assert/strict');

function lowerBoundFixed(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length; // the border may be one past the last item
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

assert.equal(lowerBoundFixed([1, 3, 5], 9), 3);
assert.equal(lowerBoundFixed([1, 3, 5], 3), 1);
assert.equal(lowerBoundFixed([7], 8), 1);
assert.equal(lowerBoundFixed([], 4), 0);
// additional test: every target from -1 to 8 against a counting loop (the lower bound counts items below the target)
const items = [1, 3, 3, 5, 7];
for (let target = -1; target <= 8; target += 1) {
  let smaller = 0;
  for (const value of items) {
    if (value < target) {
      smaller += 1;
    }
  }
  assert.equal(lowerBoundFixed(items, target), smaller);
}
console.log('Solution 11: all tests passed');
```

**Approach:** For `n` items the border can be at any of `n + 1` positions, `0` to `n`. The loop returns a value between `low` and `high`, so `high` must start at `n`. The starter's `n - 1` removes the last possible answer, which is why only targets above every item fail. After the one-line fix, the other lines are untouched: the "no" case still moves `low` past `mid`, and the "yes" case still keeps `mid`.

**Dry run:** `lowerBoundFixed([1, 3, 5], 9)` with the corrected start `high = 3`.

| Pass | low | high | mid | sortedNumbers[mid] | `< 9`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | 3 | yes | `low = 2` |
| 2 | 2 | 3 | 2 | 5 | yes | `low = 3` |
| end | 3 | 3 | | | | return 3 |

With the starter's `high = 2` the second pass would not exist: `low` becomes 2 after pass 1, `low < high` is false, and the answer 2 is wrong.

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives `high = 0` and returns 0. A one-item array whose item is below the target must return 1, which only works with the fix. Targets inside the range were already correct before the fix.

**Additional test:** The loop over every target from -1 to 8 compares the function with a plain counting loop (asserted above).

### Solution 12: Fix the Endless Search

```js
const assert = require('node:assert/strict');

function upperBoundFixed(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) { // stop when one border position is left
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] <= target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

assert.equal(upperBoundFixed([1, 2, 2, 3], 2), 3);
assert.equal(upperBoundFixed([1, 2, 2, 3], 3), 4);
assert.equal(upperBoundFixed([1, 2, 2, 3], 0), 0);
assert.equal(upperBoundFixed([], 5), 0);
assert.equal(upperBoundFixed([4], 4), 1); // additional test: one item, equal to the target
console.log('Solution 12: all tests passed');
```

**Approach:** With `high = mid` in the "yes" branch, `mid` stays inside the window. When `low === high` the window holds a single position and the answer is known. The starter's `low <= high` asks for one more pass in that situation. That pass computes `mid === high`, which is the position past the end when `high` equals the length (so it even reads `sortedNumbers[length]`, which is `undefined`), and `high = mid` leaves everything unchanged forever. Using `low < high` stops exactly when one position is left.

**Dry run:** `upperBoundFixed([1, 2, 2, 3], 2)` with the corrected loop.

| Pass | low | high | mid | sortedNumbers[mid] | `<= 2`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 2 | yes | `low = 3` |
| 2 | 3 | 4 | 3 | 3 | no | `high = 3` |
| end | 3 | 3 | | | | `low < high` is false, return 3 |

The starter would run a third pass here: `mid = 3`, `high = 3`, and then again and again.

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array has `low = high = 0`, so the corrected loop never starts and returns 0. The starter would have started a pass there and looped forever. A target above every item ends with `low = high = length` and is also handled by `low < high`.

**Additional test:** `upperBoundFixed([4], 4)` is `1` (also asserted above).

### Solution 13: Strict Neighbours

```js
const assert = require('node:assert/strict');

function countBefore(sortedNumbers, target, includeEqual) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const isNo = includeEqual ? sortedNumbers[mid] <= target : sortedNumbers[mid] < target;
    if (isNo) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function strictNeighbours(sortedNumbers, target) {
  const lower = countBefore(sortedNumbers, target, false); // first item >= target
  const upper = countBefore(sortedNumbers, target, true); // first item > target
  const smaller = lower > 0 ? sortedNumbers[lower - 1] : null;
  const larger = upper < sortedNumbers.length ? sortedNumbers[upper] : null;
  return { smaller, larger };
}

const data = [10, 20, 20, 30];
assert.deepEqual(strictNeighbours(data, 20), { smaller: 10, larger: 30 });
assert.deepEqual(strictNeighbours(data, 25), { smaller: 20, larger: 30 });
assert.deepEqual(strictNeighbours(data, 5), { smaller: null, larger: 10 });
assert.deepEqual(strictNeighbours(data, 30), { smaller: 20, larger: null });
assert.deepEqual(strictNeighbours([], 3), { smaller: null, larger: null });
assert.deepEqual(strictNeighbours([4, 4, 4], 4), { smaller: null, larger: null }); // additional test: only copies of the target
console.log('Solution 13: all tests passed');
```

**Approach:** The lower bound is the first item that is not smaller than the target, so the item before it is the largest item that is strictly smaller. The upper bound is the first item strictly larger than the target, so the item there is the smallest strictly larger one. Each side needs its own range check: `lower > 0` before reading backwards, and `upper < length` before reading forwards.

**Dry run:** `strictNeighbours([10, 20, 20, 30], 20)`.

| Step | detail | result |
|---|---|---|
| lower bound | `mid = 2` (20, not below) `high = 2`; `mid = 1` (20) `high = 1`; `mid = 0` (10, below) `low = 1` | `lower = 1` |
| upper bound | `mid = 2` (20, not past) `low = 3`; `mid = 3` (30, past) `high = 3` | `upper = 3` |
| smaller | `lower > 0`, so `sortedNumbers[0]` | 10 |
| larger | `upper < 4`, so `sortedNumbers[3]` | 30 |

**Time complexity:** O(log n): two boundary searches.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns `null` for both sides. A target below every item gives `lower = 0`, so `smaller` is `null`. A target equal to the last item gives `upper = length`, so `larger` is `null`. An array containing only copies of the target gives `null` for both.

**Additional test:** `strictNeighbours([4, 4, 4], 4)` is `{ smaller: null, larger: null }` (also asserted above).

### Solution 14: Descending Lower Bound

```js
const assert = require('node:assert/strict');

function firstAtOrBelow(descendingNumbers, limit) {
  let low = 0;
  let high = descendingNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (descendingNumbers[mid] > limit) {
      low = mid + 1; // still above the limit, so the border is after mid
    } else {
      high = mid; // at or below the limit, so mid may be the border
    }
  }
  return low;
}

const board = [90, 70, 70, 50, 20];
assert.equal(firstAtOrBelow(board, 70), 1);
assert.equal(firstAtOrBelow(board, 60), 3);
assert.equal(firstAtOrBelow(board, 100), 0);
assert.equal(firstAtOrBelow(board, 10), 5);
assert.equal(firstAtOrBelow([], 5), 0);
assert.equal(firstAtOrBelow([8, 8, 8], 8), 0); // additional test: all items equal the limit
console.log('Solution 14: all tests passed');
```

**Approach:** In a descending list the items above the limit come first and the items at or below it come last, so the answers to "is this item at or below the limit?" still read no, no, yes, yes, yes. The loop is the one from Problem 01 with the comparison flipped: a "no" item is one that is greater than the limit. Everything else, including `high = length` and `low < high`, is unchanged.

**Dry run:** `firstAtOrBelow([90, 70, 70, 50, 20], 60)`.

| Pass | low | high | mid | descendingNumbers[mid] | `> 60`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 70 | yes | `low = 3` |
| 2 | 3 | 5 | 4 | 20 | no | `high = 4` |
| 3 | 3 | 4 | 3 | 50 | no | `high = 3` |
| end | 3 | 3 | | | | return 3 |

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0. A limit above every item returns 0. A limit below every item returns the length.

**Additional test:** `firstAtOrBelow([8, 8, 8], 8)` is `0` (also asserted above).

### Solution 15: Words With a Prefix

```js
const assert = require('node:assert/strict');

function firstWordNotBelow(sortedWords, text) {
  let low = 0;
  let high = sortedWords.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedWords[mid] < text) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function countWithPrefix(sortedWords, prefix) {
  // '{' is the character right after 'z', so prefix + '{' is larger than every word that starts with prefix
  // (such a word continues with a letter, and any letter is smaller than '{')
  // but not larger than the first word after the block.
  const blockStart = firstWordNotBelow(sortedWords, prefix);
  const blockEnd = firstWordNotBelow(sortedWords, prefix + '{');
  return blockEnd - blockStart;
}

const words = ['ape', 'apple', 'apply', 'bat', 'bath', 'batman', 'cat'];
assert.equal(countWithPrefix(words, 'ap'), 3);
assert.equal(countWithPrefix(words, 'bat'), 3);
assert.equal(countWithPrefix(words, 'z'), 0);
assert.equal(countWithPrefix(words, ''), 7);
assert.equal(countWithPrefix(words, 'apple'), 1);
assert.equal(countWithPrefix([], 'a'), 0);
assert.equal(countWithPrefix(['a', 'ab', 'abc', 'b'], 'ab'), 2); // additional test: the prefix is itself a word
console.log('Solution 15: all tests passed');
```

**Approach:** Words that start with the prefix form a block. Every word before the block is smaller than the prefix, so the block starts at the lower bound of the prefix. Every word inside the block is smaller than `prefix + '{'`, because after the prefix such a word either ends or continues with a letter, and every letter is smaller than `'{'`. Every word after the block is larger than that string. So the block ends at the lower bound of `prefix + '{'`. An empty prefix gives bounds 0 and the length (no letter-only word reaches `'{'`).

**Dry run:** `countWithPrefix(words, 'ap')`: two searches over the 7 words.

| Search | Pass | low | high | mid | words[mid] | `< text`? | action |
|---|---|---|---|---|---|---|---|
| text `'ap'` | 1 | 0 | 7 | 3 | bat | no | `high = 3` |
| `'ap'` | 2 | 0 | 3 | 1 | apple | no | `high = 1` |
| `'ap'` | 3 | 0 | 1 | 0 | ape | no | `high = 0`: start is 0 |
| text `'ap{'` | 1 | 0 | 7 | 3 | bat | no | `high = 3` |
| `'ap{'` | 2 | 0 | 3 | 1 | apple | yes | `low = 2` |
| `'ap{'` | 3 | 2 | 3 | 2 | apply | yes | `low = 3`: end is 3 |

The count is `3 - 0 = 3`.

**Time complexity:** O(log n) string comparisons, where n is the number of words (each comparison costs at most the length of the prefix plus one).

**Space complexity:** O(1) auxiliary apart from the short string `prefix + '{'`.

**Edge cases:** An empty prefix counts all words. A prefix equal to a word counts that word and the longer words that start with it. A prefix larger than every word, or an empty list, gives 0.

**Additional test:** `countWithPrefix(['a', 'ab', 'abc', 'b'], 'ab')` is `2`: the words `ab` and `abc` (also asserted above).

### Solution 16: Events in a Time Window

```js
const assert = require('node:assert/strict');

// First position whose event time is not below the limit.
function firstEventAtOrAfter(events, limit) {
  let low = 0;
  let high = events.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (events[mid].time < limit) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function eventsInWindow(events, startTime, endTime) {
  const from = firstEventAtOrAfter(events, startTime);
  const to = firstEventAtOrAfter(events, endTime);
  return events.slice(from, to); // slice(from, to) is [] when to <= from
}

function labels(list) {
  return list.map((event) => event.label).join('');
}

const events = [
  { time: 5, label: 'a' },
  { time: 10, label: 'b' },
  { time: 10, label: 'c' },
  { time: 15, label: 'd' },
  { time: 20, label: 'e' },
];
assert.equal(labels(eventsInWindow(events, 10, 20)), 'bcd');
assert.equal(labels(eventsInWindow(events, 0, 5)), '');
assert.equal(labels(eventsInWindow(events, 20, 100)), 'e');
assert.equal(labels(eventsInWindow(events, 20, 10)), '');
assert.equal(labels(eventsInWindow([], 0, 10)), '');
assert.equal(labels(eventsInWindow(events, 0, 100)), 'abcde'); // additional test: a window around everything
assert.notEqual(eventsInWindow(events, 0, 100), events); // a new array, not the original
console.log('Solution 16: all tests passed');
```

**Approach:** A half-open window `[startTime, endTime)` starts at the first event that is not earlier than `startTime` and stops at the first event that is not earlier than `endTime`. Both are lower bounds, and the only change from earlier problems is that the loop reads the `time` field of each record. `slice(from, to)` copies the items from `from` up to, but not including, `to`, and returns an empty array when `to` is not larger than `from`, which covers inverted windows. Using a half-open window is convenient because neighbouring windows never share an event.

**Dry run:** `eventsInWindow(events, 10, 20)` with times `[5, 10, 10, 15, 20]`.

| Search | Pass | low | high | mid | time at mid | `< limit`? | action |
|---|---|---|---|---|---|---|---|
| limit 10 | 1 | 0 | 5 | 2 | 10 | no | `high = 2` |
| limit 10 | 2 | 0 | 2 | 1 | 10 | no | `high = 1` |
| limit 10 | 3 | 0 | 1 | 0 | 5 | yes | `low = 1`: `from = 1` |
| limit 20 | 1 | 0 | 5 | 2 | 10 | yes | `low = 3` |
| limit 20 | 2 | 3 | 5 | 4 | 20 | no | `high = 4` |
| limit 20 | 3 | 3 | 4 | 3 | 15 | yes | `low = 4`: `to = 4` |

`slice(1, 4)` returns the events at positions 1, 2 and 3: `b`, `c`, `d`.

**Time complexity:** O(log n + k): two boundary searches plus copying the k events in the window.

**Space complexity:** O(k) for the returned array; O(1) auxiliary besides that. The event objects are shared, not copied.

**Edge cases:** An empty feed gives an empty window. A window before the first event or after the last gives `from === to`, so the result is empty. An inverted window gives `to < from`, and `slice` returns `[]`. A window around everything returns all events in a new array.

**Additional test:** `eventsInWindow(events, 0, 100)` returns all five events in a new array (also asserted above).

### Solution 17: Write the Template Once

```js
const assert = require('node:assert/strict');

function firstTrueIndex(length, isTrueAt) {
  let low = 0;
  let high = length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (isTrueAt(mid)) {
      high = mid; // "yes": mid may be the first true
    } else {
      low = mid + 1; // "no": the first true is after mid
    }
  }
  return low;
}

assert.equal(firstTrueIndex(10, (i) => i * i >= 30), 6);
assert.equal(firstTrueIndex(5, (i) => [1, 3, 5, 7, 9][i] >= 6), 3);
assert.equal(firstTrueIndex(5, () => false), 5);
assert.equal(firstTrueIndex(5, () => true), 0);
assert.equal(firstTrueIndex(0, () => true), 0);

// additional test: the number of questions asked stays small
let calls = 0;
const answer = firstTrueIndex(1000, (i) => {
  calls += 1;
  return i >= 640;
});
assert.equal(answer, 640);
assert.ok(calls <= 10);
console.log('Solution 17: all tests passed');
```

**Approach:** The loop never needed the array itself. It needs a way to ask "is the answer at `mid` yes or no?". Passing that question as a function makes the loop reusable: a lower bound, an upper bound, a floor and a peak search all become one-line calls with a suitable question. The invariant is unchanged: the first `true` is at `low` or later and at `high` or earlier. Starting with `high = length` lets "never true" return `length`.

**Dry run:** `firstTrueIndex(10, (i) => i * i >= 30)`.

| Pass | low | high | mid | `mid * mid >= 30`? | action |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 25: false | `low = 6` |
| 2 | 6 | 10 | 8 | 64: true | `high = 8` |
| 3 | 6 | 8 | 7 | 49: true | `high = 7` |
| 4 | 6 | 7 | 6 | 36: true | `high = 6` |
| end | 6 | 6 | | | return 6 |

**Time complexity:** O(log n) calls of `isTrueAt`, where n is `length`. The total time also includes the cost of each call.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Length 0 returns 0 without calling the function. A function that is always `false` returns `length`. A function that is always `true` returns 0.

**Additional test:** For length 1000 and a border at 640 the loop asks at most 10 questions (asserted above).

### Solution 18: Pick the Tax Bracket

```js
const assert = require('node:assert/strict');

function taxRateFor(thresholds, rates, income) {
  // upper bound: the first threshold that is above the income
  let low = 0;
  let high = thresholds.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (thresholds[mid] <= income) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const bracketIndex = low - 1; // the last threshold that is not above the income
  return rates[bracketIndex];
}

const thresholds = [0, 10000, 40000, 90000];
const rates = [0, 10, 20, 30];
assert.equal(taxRateFor(thresholds, rates, 5000), 0);
assert.equal(taxRateFor(thresholds, rates, 10000), 10);
assert.equal(taxRateFor(thresholds, rates, 39999), 10);
assert.equal(taxRateFor(thresholds, rates, 40000), 20);
assert.equal(taxRateFor(thresholds, rates, 1000000), 30);
assert.equal(taxRateFor(thresholds, rates, 0), 0);
assert.equal(taxRateFor([0], [5], 123), 5); // additional test: a single bracket
console.log('Solution 18: all tests passed');
```

**Approach:** The bracket for an income is the last threshold that is not above it, which is the item just before the upper bound. The upper bound (not the lower bound) is used because an income equal to a threshold must belong to the bracket that starts there, so equal values count as "not yet past". Keeping the thresholds and the rates in two arrays of the same length means the index found in one array is also the index in the other.

**Dry run:** `taxRateFor(thresholds, rates, 40000)`.

| Pass | low | high | mid | thresholds[mid] | `<= 40000`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 40000 | yes | `low = 3` |
| 2 | 3 | 4 | 3 | 90000 | no | `high = 3` |
| end | 3 | 3 | | | | `bracketIndex = 2`, return `rates[2]` = 20 |

**Time complexity:** O(log n), where n is the number of brackets.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An income of 0 gives upper bound 1 and bracket 0. An income above the last threshold gives upper bound `length` and the last bracket. One bracket always gives index 0. The index is never -1 because `thresholds[0]` is 0 and no income is negative.

**Additional test:** `taxRateFor([0], [5], 123)` is `5` (also asserted above).

### Solution 19: Fix the Arbitrary Duplicate

```js
const assert = require('node:assert/strict');

function firstIndexFixed(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1;
  let answer = -1; // the leftmost match seen so far
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] === target) {
      answer = mid; // a match: remember it, but a copy further left may exist
      high = mid - 1;
    } else if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return answer;
}

assert.equal(firstIndexFixed([1, 2, 2, 2, 2, 3], 2), 1);
assert.equal(firstIndexFixed([5, 5, 5, 5], 5), 0);
assert.equal(firstIndexFixed([1, 2, 3], 4), -1);
assert.equal(firstIndexFixed([], 4), -1);
assert.equal(firstIndexFixed([1, 2, 3], 1), 0);
assert.equal(firstIndexFixed([1, 2, 2, 2, 2, 3], 3), 5); // additional test: a single copy at the end
console.log('Solution 19: all tests passed');
```

**Approach:** The exact-match loop is allowed to stop on any equal item, so for "first" it stops too early. The repair keeps the exact-match loop but changes the meaning of a match: it is a **candidate**. Save it in `answer`, then search only the part to the left (`high = mid - 1`) for a better candidate. Items to the right of a match cannot be earlier, so they are never needed. Because every pass shrinks the window, the loop ends, and `answer` is the leftmost match.

**Dry run:** `firstIndexFixed([1, 2, 2, 2, 2, 3], 2)`.

| Pass | low | high | mid | sortedNumbers[mid] | action | answer |
|---|---|---|---|---|---|---|
| start | 0 | 5 | | | | -1 |
| 1 | 0 | 5 | 2 | 2 | match, `answer = 2`, `high = 1` | 2 |
| 2 | 0 | 1 | 0 | 1 | smaller, `low = 1` | 2 |
| 3 | 1 | 1 | 1 | 2 | match, `answer = 1`, `high = 0` | 1 |
| end | 1 | 0 | | | `low <= high` is false | return 1 |

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing value never matches, so `answer` stays `-1`. An empty array skips the loop and returns `-1`. If every item matches, each pass moves `high` left of `mid` and the answer ends at index 0.

**Additional test:** `firstIndexFixed([1, 2, 2, 2, 2, 3], 3)` is `5`: a single copy (also asserted above).

#### Improved approach: The border loop

```js
const assert = require('node:assert/strict');

function firstIndexFixed(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low < sortedNumbers.length && sortedNumbers[low] === target ? low : -1;
}

assert.equal(firstIndexFixed([1, 2, 2, 2, 2, 3], 2), 1);
assert.equal(firstIndexFixed([5, 5, 5, 5], 5), 0);
assert.equal(firstIndexFixed([1, 2, 3], 4), -1);
assert.equal(firstIndexFixed([], 4), -1);
console.log('Solution 19 (improved): all tests passed');
```

**Trade-offs:** Both versions are O(log n). The candidate version keeps the loop from the previous lesson and adds one variable. The border version has no early exit and no extra variable, and it generalises to every other problem in this file (last occurrence, count, floor, ceiling), but it needs the final range-and-value check. Choose the one you can write correctly from memory.

### Solution 20: Where Do You Stand

```js
const assert = require('node:assert/strict');

function countBefore(sortedScores, limit, includeEqual) {
  let low = 0;
  let high = sortedScores.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const isNo = includeEqual ? sortedScores[mid] <= limit : sortedScores[mid] < limit;
    if (isNo) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function standingOf(sortedScores, score) {
  const below = countBefore(sortedScores, score, false);
  const notAbove = countBefore(sortedScores, score, true);
  return { below, tied: notAbove - below, above: sortedScores.length - notAbove };
}

const scores = [50, 60, 60, 70, 90];
assert.deepEqual(standingOf(scores, 60), { below: 1, tied: 2, above: 2 });
assert.deepEqual(standingOf(scores, 65), { below: 3, tied: 0, above: 2 });
assert.deepEqual(standingOf(scores, 100), { below: 5, tied: 0, above: 0 });
assert.deepEqual(standingOf(scores, 40), { below: 0, tied: 0, above: 5 });
assert.deepEqual(standingOf([], 5), { below: 0, tied: 0, above: 0 });
assert.deepEqual(standingOf([7, 7, 7], 7), { below: 0, tied: 3, above: 0 }); // additional test: everyone is tied
console.log('Solution 20: all tests passed');
```

**Approach:** The lower bound is the number of scores below the player's score. The upper bound is the number of scores that are not above it, so subtracting the lower bound leaves the tied scores, and subtracting the upper bound from the length leaves the higher ones. Three counts from two searches, and they always add up to the length.

**Dry run:** `standingOf([50, 60, 60, 70, 90], 60)`.

| Step | detail | result |
|---|---|---|
| lower bound of 60 | `mid = 2` (60) `high = 2`; `mid = 1` (60) `high = 1`; `mid = 0` (50) `low = 1` | `below = 1` |
| upper bound of 60 | `mid = 2` (60) `low = 3`; `mid = 4` (90) `high = 4`; `mid = 3` (70) `high = 3` | `notAbove = 3` |
| tied | `3 - 1` | 2 |
| above | `5 - 3` | 2 |

**Time complexity:** O(log n): two boundary searches.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives three zeros. A score below everyone gives `below = 0` and `above = length`. A score above everyone gives `below = length`. If all scores are equal to the given score, `tied` is the length.

**Additional test:** `standingOf([7, 7, 7], 7)` is `{ below: 0, tied: 3, above: 0 }` (also asserted above).

### Solution 21: Closest in a Sorted List

```js
const assert = require('node:assert/strict');

function closestValue(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  // low is the first item that is not below the target
  if (low === 0) {
    return sortedNumbers[0]; // nothing is below the target
  }
  if (low === sortedNumbers.length) {
    return sortedNumbers[low - 1]; // everything is below the target
  }
  const before = sortedNumbers[low - 1];
  const after = sortedNumbers[low];
  return target - before <= after - target ? before : after; // a tie goes to the smaller value
}

const presets = [1, 4, 9, 16];
assert.equal(closestValue(presets, 6), 4);
assert.equal(closestValue(presets, 7), 9);
assert.equal(closestValue([10, 20], 15), 10);
assert.equal(closestValue(presets, 100), 16);
assert.equal(closestValue(presets, -5), 1);
assert.equal(closestValue(presets, 9), 9); // additional test: an exact match is its own closest value
assert.equal(closestValue([3, 3, 3], 3), 3);
console.log('Solution 21: all tests passed');
```

**Approach:** Every item before the lower bound is below the target, and every item from it onward is not below it. So the closest value is the last item before the border or the first item after it. Comparing the two distances picks the winner, and `<=` sends a tie to the smaller value. The two ends of the array have only one neighbour, so they are answered before the comparison.

**Dry run:** `closestValue([1, 4, 9, 16], 7)`.

| Step | detail | result |
|---|---|---|
| pass 1 | `low = 0`, `high = 4`, `mid = 2`: 9 `< 7` is false, so `high = 2` | |
| pass 2 | `low = 0`, `high = 2`, `mid = 1`: 4 `< 7` is true, so `low = 2` | `low = high = 2` |
| neighbours | `before = 4`, `after = 9` | |
| distances | `7 - 4 = 3`, `9 - 7 = 2`; `3 <= 2` is false | return `after`, 9 |

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target below everything returns the first item and a target above everything returns the last item, because the lower bound is 0 or the length and only one neighbour exists. An exact match has distance 0 and wins. A one-item array always returns that item.

**Additional test:** `closestValue([1, 4, 9, 16], 9)` is `9` (also asserted above).

### Solution 22: Nearest Perfect Square

```js
const assert = require('node:assert/strict');

function nearestPerfectSquare(number) {
  // Find the first n whose square is above the number; the root is one less.
  let low = 0;
  let high = number + 1;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mid * mid <= number) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const root = low - 1;
  const smallerSquare = root * root;
  const biggerSquare = (root + 1) * (root + 1);
  return number - smallerSquare <= biggerSquare - number ? smallerSquare : biggerSquare;
}

assert.equal(nearestPerfectSquare(10), 9);
assert.equal(nearestPerfectSquare(13), 16);
assert.equal(nearestPerfectSquare(0), 0);
assert.equal(nearestPerfectSquare(1), 1);
assert.equal(nearestPerfectSquare(2), 1);
assert.equal(nearestPerfectSquare(3), 4);
assert.equal(nearestPerfectSquare(999999999999), 1000000000000);
assert.equal(nearestPerfectSquare(1000000000000), 1000000000000); // additional test: the largest allowed input
console.log('Solution 22: all tests passed');
```

**Approach:** The squares `0, 1, 4, 9, ...` are sorted, so "is `n * n` greater than `number`?" reads no, no, ..., yes, yes. The first yes is `root + 1`, so `root` is the integer square root. The number lies between `root * root` and `(root + 1) * (root + 1)`, and the closer of the two is the answer. Both products stay below about 10^12 plus a little, so JavaScript numbers hold them exactly. The tie test `<=` can never be an exact tie, as the constraint explains.

**Dry run:** `nearestPerfectSquare(13)`.

| Pass | low | high | mid | `mid * mid` | `<= 13`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 14 | 7 | 49 | no | `high = 7` |
| 2 | 0 | 7 | 3 | 9 | yes | `low = 4` |
| 3 | 4 | 7 | 5 | 25 | no | `high = 5` |
| 4 | 4 | 5 | 4 | 16 | no | `high = 4` |
| end | 4 | 4 | | | | `root = 3`, squares 9 and 16 |

Distances: `13 - 9 = 4` and `16 - 13 = 3`. Since `4 <= 3` is false, return 16.

**Time complexity:** O(log number): the window starts at `number + 1` positions and halves each pass.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 gives `high = 1`, the loop finds root 0, and `0 - 0 <= 1 - 0` returns 0. 1 is its own square. In the first passes `mid * mid` can be much larger than `number`, which is harmless because only the comparison matters.

**Additional test:** `nearestPerfectSquare(1000000000000)` is `1000000000000` (also asserted above).

### Solution 23: Next Greatest Letter

```js
const assert = require('node:assert/strict');

function nextGreatestLetter(sortedLetters, target) {
  let low = 0;
  let high = sortedLetters.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedLetters[mid] <= target) {
      low = mid + 1; // not greater than the target
    } else {
      high = mid; // greater than the target: may be the first such letter
    }
  }
  return sortedLetters[low % sortedLetters.length]; // low === length wraps to index 0
}

const letters = ['c', 'f', 'j'];
assert.equal(nextGreatestLetter(letters, 'a'), 'c');
assert.equal(nextGreatestLetter(letters, 'c'), 'f');
assert.equal(nextGreatestLetter(letters, 'j'), 'c');
assert.equal(nextGreatestLetter(letters, 'k'), 'c');
assert.equal(nextGreatestLetter(['a', 'a', 'b', 'b'], 'a'), 'b');
assert.equal(nextGreatestLetter(['z'], 'a'), 'z'); // additional test: a single letter
assert.equal(nextGreatestLetter(['a', 'a'], 'a'), 'a'); // wraps around to the same letter
console.log('Solution 23: all tests passed');
```

**Approach:** The first letter strictly greater than the target is at the upper bound (letters equal to the target say "no", so repeats of the target are skipped). If the upper bound is the length, no letter is greater. Because the list is circular, the answer is then the first letter, and `low % length` gives index 0 in exactly that case and leaves every other index unchanged.

**Dry run:** `nextGreatestLetter(['c', 'f', 'j'], 'j')`.

| Pass | low | high | mid | letter | `<= 'j'`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | f | yes | `low = 2` |
| 2 | 2 | 3 | 2 | j | yes | `low = 3` |
| end | 3 | 3 | | | | `3 % 3 = 0`, return `'c'` |

**Time complexity:** O(log n), where n is the list length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target equal to the last letter wraps to the first. A one-letter list always returns that letter. Repeated letters equal to the target are all skipped, because the upper bound passes the whole run.

**Additional test:** `nextGreatestLetter(['z'], 'a')` is `'z'` (also asserted above).

### Solution 24: Last Cell Holding a Value

```js
const assert = require('node:assert/strict');

function lastCellOf(matrix, target) {
  if (matrix.length === 0) {
    return null;
  }
  const columns = matrix[0].length;
  const cellCount = matrix.length * columns;

  let low = 0;
  let high = cellCount; // flat positions 0 .. cellCount - 1, plus "past the end"
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const value = matrix[Math.floor(mid / columns)][mid % columns];
    if (value <= target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const last = low - 1; // the last cell that is not above the target
  if (last < 0) {
    return null;
  }
  const row = Math.floor(last / columns);
  const column = last % columns;
  return matrix[row][column] === target ? [row, column] : null;
}

const seats = [[1, 3, 3], [3, 5, 7], [7, 7, 9]];
assert.deepEqual(lastCellOf(seats, 3), [1, 0]);
assert.deepEqual(lastCellOf(seats, 7), [2, 1]);
assert.deepEqual(lastCellOf(seats, 9), [2, 2]);
assert.equal(lastCellOf(seats, 4), null);
assert.equal(lastCellOf(seats, 0), null);
assert.equal(lastCellOf([], 4), null);
assert.deepEqual(lastCellOf([[5]], 5), [0, 0]); // additional test: a one-cell matrix
console.log('Solution 24: all tests passed');
```

**Approach:** Reading the matrix row by row gives a sorted list of `rows * columns` cells, so every one-dimensional idea applies. We never build that list: a flat position `p` is read as `matrix[Math.floor(p / columns)][p % columns]`. The upper bound is the first cell above the target, so the cell before it is the last cell that is not above the target. It is the answer only if it equals the target.

**Dry run:** `lastCellOf(seats, 3)`: 9 cells, 3 columns, the value at flat position `p` is `seats[floor(p / 3)][p % 3]`.

| Pass | low | high | mid | cell | value | `<= 3`? | action |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9 | 4 | row 1, column 1 | 5 | no | `high = 4` |
| 2 | 0 | 4 | 2 | row 0, column 2 | 3 | yes | `low = 3` |
| 3 | 3 | 4 | 3 | row 1, column 0 | 3 | yes | `low = 4` |
| end | 4 | 4 | | | | `last = 3`: row 1, column 0 holds 3, return `[1, 0]` |

**Time complexity:** O(log(r * c)) for r rows and c columns: the flat list has r * c cells.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty matrix returns `null` before `matrix[0]` is read. A target below every cell gives `last = -1`, which is rejected before any array access. A target above every cell leaves `last` at the final cell, whose value is not the target. A one-cell matrix works like a one-item array.

**Additional test:** `lastCellOf([[5]], 5)` is `[0, 0]` (also asserted above).

### Solution 25: Oldest Entry in a Ring Buffer

```js
const assert = require('node:assert/strict');

function oldestEntry(ring) {
  if (ring.length === 0) {
    return null;
  }
  const lastTime = ring[ring.length - 1].time; // the anchor: works for every rotation
  let low = 0;
  let high = ring.length - 1; // the last entry is never "greater than itself", so the border is at most here
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (ring[mid].time > lastTime) {
      low = mid + 1; // mid is in the big front block of newer entries
    } else {
      high = mid; // mid is in the back block or is the oldest entry
    }
  }
  return ring[low];
}

const ring = [
  { id: 'd', time: 40 },
  { id: 'e', time: 50 },
  { id: 'a', time: 10 },
  { id: 'b', time: 20 },
  { id: 'c', time: 30 },
];
assert.equal(oldestEntry(ring).id, 'a');
assert.equal(oldestEntry([{ id: 'a', time: 10 }, { id: 'b', time: 20 }]).id, 'a');
assert.equal(oldestEntry([{ id: 'c', time: 30 }, { id: 'a', time: 10 }, { id: 'b', time: 20 }]).id, 'a');
assert.equal(oldestEntry([]), null);
assert.equal(oldestEntry([{ id: 'x', time: 99 }]).id, 'x');
assert.equal(oldestEntry([{ id: 'b', time: 20 }, { id: 'a', time: 10 }]).id, 'a'); // additional test: two entries, rotated
console.log('Solution 25: all tests passed');
```

**Approach:** This is the rotated minimum from the lesson, with the comparison reading a `time` field. Every entry in the big front block is newer than the last entry, and every entry from the oldest one onward is not. So the question "is this entry newer than the last entry?" has a clean border, and the first "no" is the oldest entry. The last entry always says "no" to itself, so `high` can start at `length - 1`.

**Dry run:** Times `[40, 50, 10, 20, 30]`, so `lastTime = 30`.

| Pass | low | high | mid | time at mid | `> 30`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 10 | no | `high = 2` |
| 2 | 0 | 2 | 1 | 50 | yes | `low = 2` |
| end | 2 | 2 | | | | return `ring[2]`, the entry `a` |

**Time complexity:** O(log n), where n is the buffer size.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty buffer returns `null`. A buffer that has not wrapped is fully sorted, so every entry before the last has a smaller time, every `mid` answers "no", `high` keeps moving left, and the loop ends at index 0. A one-entry buffer returns that entry.

**Additional test:** Two entries in the order `b 20`, `a 10` return `a` (also asserted above).

### Solution 26: Peak With a Flat Top

```js
const assert = require('node:assert/strict');

function flatTopPeak(heights) {
  let low = 0;
  let high = heights.length - 1; // the last item has no next item, so it is a legal answer
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2); // mid < high, so mid + 1 is a valid index
    if (heights[mid] < heights[mid + 1]) {
      low = mid + 1; // still climbing: the top is after mid
    } else {
      high = mid; // flat or falling: mid may be the first item of the top
    }
  }
  return low;
}

assert.equal(flatTopPeak([1, 3, 5, 5, 5, 2]), 2);
assert.equal(flatTopPeak([1, 2, 3]), 2);
assert.equal(flatTopPeak([4, 2, 1]), 0);
assert.equal(flatTopPeak([6]), 0);
assert.equal(flatTopPeak([2, 4, 4, 3]), 1);
assert.equal(flatTopPeak([5, 5, 5, 5]), 0); // additional test: flat all the way
console.log('Solution 26: all tests passed');
```

**Approach:** Along the trail the answers to "is the next item strictly higher?" read yes, yes, ..., no, no. The first no is the first item of the top: either the final climbing step has just ended, the flat stretch begins, or the descent begins. With `<` the flat neighbours answer "no", so the border lands on the first of them. Writing `<=` would make flat neighbours say "yes" and push the answer to the last item of the plateau, or beyond. The last item is always a legal answer, so `high` starts at `length - 1`.

**Dry run:** `flatTopPeak([1, 3, 5, 5, 5, 2])`.

| Pass | low | high | mid | heights[mid] vs heights[mid + 1] | `<`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 5 vs 5 | no | `high = 2` |
| 2 | 0 | 2 | 1 | 3 vs 5 | yes | `low = 2` |
| end | 2 | 2 | | | | return 2 |

**Time complexity:** O(log n), where n is the number of heights.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item list never enters the loop and returns 0. A list that only climbs ends at the last index because every `mid` says "climbing". A flat list answers "not climbing" everywhere and returns 0.

**Additional test:** `flatTopPeak([5, 5, 5, 5])` is `0` (also asserted above).

### Solution 27: One Helper for Both Bounds

```js
const assert = require('node:assert/strict');

// includeEqual false: finds the lower bound. includeEqual true: finds the upper bound.
function findBorder(sortedNumbers, target, includeEqual) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const isNo = includeEqual ? sortedNumbers[mid] <= target : sortedNumbers[mid] < target;
    if (isNo) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function searchRange(sortedNumbers, target) {
  const start = findBorder(sortedNumbers, target, false);
  const end = findBorder(sortedNumbers, target, true);
  if (start === end) {
    return [-1, -1]; // the run of copies has length zero
  }
  return [start, end - 1];
}

assert.deepEqual(searchRange([5, 7, 7, 8, 8, 10], 8), [3, 4]);
assert.deepEqual(searchRange([5, 7, 7, 8, 8, 10], 6), [-1, -1]);
assert.deepEqual(searchRange([2, 2], 2), [0, 1]);
assert.deepEqual(searchRange([], 0), [-1, -1]);
assert.deepEqual(searchRange([5, 7, 7, 8, 8, 10], 10), [5, 5]);
assert.deepEqual(searchRange([5, 7, 7, 8, 8, 10], 99), [-1, -1]); // additional test: above everything
console.log('Solution 27: all tests passed');
```

**Approach:** The loop is the same for both bounds, and only the meaning of "no" changes: with `includeEqual` false an item says no when it is below the target, with `includeEqual` true it says no when it is not above the target. Passing that choice as a parameter writes the loop once. A missing target gives equal bounds, so "start equals end" is a clean way to detect it without reading the array at all. Otherwise the copies occupy positions `start` to `end - 1`.

**Dry run:** `searchRange([5, 7, 7, 8, 8, 10], 8)`.

| Search | Pass | low | high | mid | item | action |
|---|---|---|---|---|---|---|
| lower (`< 8`) | 1 | 0 | 6 | 3 | 8 | not below, `high = 3` |
| lower | 2 | 0 | 3 | 1 | 7 | below, `low = 2` |
| lower | 3 | 2 | 3 | 2 | 7 | below, `low = 3`: start is 3 |
| upper (`<= 8`) | 1 | 0 | 6 | 3 | 8 | not past, `low = 4` |
| upper | 2 | 4 | 6 | 5 | 10 | past, `high = 5` |
| upper | 3 | 4 | 5 | 4 | 8 | not past, `low = 5`: end is 5 |

`start` is 3 and `end` is 5, so the answer is `[3, 4]`.

**Time complexity:** O(log n): two border searches.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing target inside or outside the range gives `start === end` and `[-1, -1]`. An empty array gives 0 and 0, so also `[-1, -1]`. A single copy gives `end = start + 1`, so first and last are equal.

**Additional test:** `searchRange([5, 7, 7, 8, 8, 10], 99)` is `[-1, -1]` (also asserted above).

### Solution 28: First Gap in a Run

```js
const assert = require('node:assert/strict');

function firstGapIndex(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  const start = numbers[0];
  let low = 0;
  let high = numbers.length; // "no gap at all" returns the length
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (numbers[mid] - mid > start) {
      high = mid; // a number was skipped at or before mid
    } else {
      low = mid + 1; // the run is still unbroken up to mid
    }
  }
  return low;
}

assert.equal(firstGapIndex([4, 5, 6, 8, 9]), 3);
assert.equal(firstGapIndex([1, 2, 3]), 3);
assert.equal(firstGapIndex([10, 12]), 1);
assert.equal(firstGapIndex([]), 0);
assert.equal(firstGapIndex([7]), 1);
assert.equal(firstGapIndex([-2, -1, 0, 2]), 3); // additional test: the run crosses zero
console.log('Solution 28: all tests passed');
```

**Approach:** Define `shift[i] = numbers[i] - i`. In an unbroken run every item has the same shift, `numbers[0]`. Each skipped number raises the shift by at least 1. Because the numbers are strictly increasing integers, the shift never decreases. So the question "is the shift above `numbers[0]`?" reads no, no, yes, yes, and the first yes is the first position after a skipped number. This is a border search whose question uses the index as well as the value.

**Dry run:** `firstGapIndex([4, 5, 6, 8, 9])`, `start = 4`.

| Pass | low | high | mid | numbers[mid] - mid | `> 4`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 6 - 2 = 4 | no | `low = 3` |
| 2 | 3 | 5 | 4 | 9 - 4 = 5 | yes | `high = 4` |
| 3 | 3 | 4 | 3 | 8 - 3 = 5 | yes | `high = 3` |
| end | 3 | 3 | | | | return 3 |

**Time complexity:** O(log n), where n is the number of tickets.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns 0 before `numbers[0]` is read. An unbroken run never gives a yes and returns the length. A one-item list is an unbroken run of length 1. Negative numbers work because only differences matter.

**Additional test:** `firstGapIndex([-2, -1, 0, 2])` is `3`: the run -2, -1, 0 should continue with 1 (also asserted above).

### Solution 29: Index Equals Value

```js
const assert = require('node:assert/strict');

function fixedPointIndex(numbers) {
  let low = 0;
  let high = numbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (numbers[mid] - mid >= 0) {
      high = mid; // the gap is not negative any more: mid may be the first such position
    } else {
      low = mid + 1; // the gap is still negative
    }
  }
  if (low < numbers.length && numbers[low] === low) {
    return low;
  }
  return -1;
}

assert.equal(fixedPointIndex([-3, 0, 2, 5, 9]), 2);
assert.equal(fixedPointIndex([0, 1, 2, 3]), 0);
assert.equal(fixedPointIndex([1, 2, 3]), -1);
assert.equal(fixedPointIndex([-5, -3, -1]), -1);
assert.equal(fixedPointIndex([]), -1);
assert.equal(fixedPointIndex([-1, 1, 3]), 1); // additional test: the gap goes -1, 0, 1
console.log('Solution 29: all tests passed');
```

**Approach:** For strictly increasing integers the gap `numbers[i] - i` never decreases: going one step right raises the number by at least 1 and the index by exactly 1. So the positions where the gap is below 0 come first, and the positions where it is at least 0 come last. A fixed point has gap exactly 0. If any position has gap 0, then the first position with gap at least 0 has a gap between 0 (it is at least 0) and 0 (gaps never decrease, so it cannot exceed the later gap 0), so it is itself a fixed point and the smallest one. The loop finds that position, and a final check decides whether its gap is exactly 0.

**Dry run:** `fixedPointIndex([-3, 0, 2, 5, 9])`.

| Pass | low | high | mid | numbers[mid] - mid | `>= 0`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 2 - 2 = 0 | yes | `high = 2` |
| 2 | 0 | 2 | 1 | 0 - 1 = -1 | no | `low = 2` |
| end | 2 | 2 | | | | `numbers[2] === 2`, return 2 |

**Time complexity:** O(log n), where n is the number of items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns -1. If every gap is negative, `low` becomes the length and the range check rejects it. If every gap is positive, `low` is 0 and `numbers[0] === 0` is false. A run such as `[0, 1, 2, 3]` has many fixed points and the smallest is found.

**Additional test:** `fixedPointIndex([-1, 1, 3])` is `1` (also asserted above).

### Solution 30: Count the Reads

```js
const assert = require('node:assert/strict');

function compareReads(sortedNumbers, target) {
  // Exact-match loop: may stop early.
  let exactReads = 0;
  let low = 0;
  let high = sortedNumbers.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const value = sortedNumbers[mid];
    exactReads += 1;
    if (value === target) {
      break;
    }
    if (value < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }

  // Border loop (lower bound), then one read to check the border.
  let borderReads = 0;
  low = 0;
  high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const value = sortedNumbers[mid];
    borderReads += 1;
    if (value < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  if (low < sortedNumbers.length) {
    borderReads += 1; // the final check of sortedNumbers[low]
  }
  return { exactReads, borderReads };
}

const fifteen = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15];
assert.deepEqual(compareReads(fifteen, 8), { exactReads: 1, borderReads: 5 });
assert.deepEqual(compareReads(fifteen, 1), { exactReads: 4, borderReads: 5 });
assert.deepEqual(compareReads(fifteen, 100), { exactReads: 4, borderReads: 4 });
assert.deepEqual(compareReads([], 5), { exactReads: 0, borderReads: 0 });
assert.deepEqual(compareReads([7], 7), { exactReads: 1, borderReads: 2 });

// additional test: for every target from 0 to 16 neither loop needs more than 4 passes plus one check
for (let target = 0; target <= 16; target += 1) {
  const result = compareReads(fifteen, target);
  assert.ok(result.exactReads <= 4);
  assert.ok(result.borderReads <= 5);
}
console.log('Solution 30: all tests passed');
```

**Approach:** The exact-match loop can leave early, so for a found value its cost ranges from 1 read (the value is in the middle) to about log2(n) reads. The border loop always runs until the window is a single position, so it always uses about log2(n + 1) reads, plus one read to check the result. For arrays of 15 items both need at most 4 loop passes, and the border version pays one extra read for its check. The border version is not slower in the big O sense, and in exchange it answers the harder questions (first, last, count) that the exact-match loop cannot.

**Dry run:** `compareReads([1, 2, ..., 15], 8)`.

| Loop | Pass | low | high | mid | value | reads so far | action |
|---|---|---|---|---|---|---|---|
| exact | 1 | 0 | 14 | 7 | 8 | 1 | equals the target, `break` |
| border | 1 | 0 | 15 | 7 | 8 | 1 | not below 8, `high = 7` |
| border | 2 | 0 | 7 | 3 | 4 | 2 | below, `low = 4` |
| border | 3 | 4 | 7 | 5 | 6 | 3 | below, `low = 6` |
| border | 4 | 6 | 7 | 6 | 7 | 4 | below, `low = 7` |
| border | check | 7 | 7 | | 8 | 5 | `low < 15`, one more read |

**Time complexity:** O(log n) for both loops, where n is the array length. The counters do not change the cost.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives zero reads in both loops (and no check, because `low < 0` is false). A one-item array that holds the target gives 1 exact read and 2 border reads. A missing target above everything gives no check read in the border version.

**Additional test:** For every target from 0 to 16 in the 15-item array, the loops stay within 4 and 5 reads (asserted above).

### Solution 31: Rotated Search in One Pass

```js
const assert = require('node:assert/strict');

function findInRotatedOnePass(rotated, target) {
  let low = 0;
  let high = rotated.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (rotated[mid] === target) {
      return mid;
    }
    if (rotated[low] <= rotated[mid]) {
      // the left half low..mid is sorted
      if (rotated[low] <= target && target < rotated[mid]) {
        high = mid - 1; // the target is inside the sorted left half
      } else {
        low = mid + 1;
      }
    } else {
      // the right half mid..high is sorted
      if (rotated[mid] < target && target <= rotated[high]) {
        low = mid + 1; // the target is inside the sorted right half
      } else {
        high = mid - 1;
      }
    }
  }
  return -1;
}

assert.equal(findInRotatedOnePass([4, 5, 6, 7, 0, 1, 2], 0), 4);
assert.equal(findInRotatedOnePass([4, 5, 6, 7, 0, 1, 2], 3), -1);
assert.equal(findInRotatedOnePass([3, 1], 1), 1);
assert.equal(findInRotatedOnePass([], 5), -1);
assert.equal(findInRotatedOnePass([1], 1), 0);
assert.equal(findInRotatedOnePass([1, 3], 3), 1);

// additional test: every value of every rotation of 1..7, plus a missing value
const base = [1, 2, 3, 4, 5, 6, 7];
for (let shift = 0; shift < base.length; shift += 1) {
  const rotated = base.slice(shift).concat(base.slice(0, shift));
  for (let index = 0; index < rotated.length; index += 1) {
    assert.equal(findInRotatedOnePass(rotated, rotated[index]), index);
  }
  assert.equal(findInRotatedOnePass(rotated, 8), -1);
}
console.log('Solution 31: all tests passed');
```

**Approach:** A rotated array has only one place where the order breaks, so for any `mid` at least one of the halves `low..mid` and `mid..high` has no break and is sorted. If `rotated[low] <= rotated[mid]` the left half is sorted (the `<=` matters when `low === mid`). A sorted half can answer "is the target in here?" with two comparisons. If yes, keep that half. If no, the target can only be in the other half. This is the exact-match loop, so both moves step past `mid`, which has just been compared.

**Dry run:** `findInRotatedOnePass([4, 5, 6, 7, 0, 1, 2], 0)`.

| Pass | low | high | mid | rotated[mid] | sorted half | target inside it? | action |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 7 | left (4 `<=` 7) | `4 <= 0`? no | `low = 4` |
| 2 | 4 | 6 | 5 | 1 | left (0 `<=` 1) | `0 <= 0` and `0 < 1`: yes | `high = 4` |
| 3 | 4 | 4 | 4 | 0 | | | equals the target, return 4 |

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array skips the loop. When `low === mid` (a window of one or two items) `rotated[low] <= rotated[mid]` is true, so the left half is treated as the sorted one, which is correct. An array that is not rotated is handled like ordinary binary search.

**Additional test:** Every value of every rotation of `[1..7]` is found at its index, and 8 is missing in all of them (asserted above).

### Solution 32: Find Any Peak

```js
const assert = require('node:assert/strict');

function findAnyPeak(numbers) {
  let low = 0;
  let high = numbers.length - 1;
  // Invariant: at least one peak exists at an index from low to high.
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (numbers[mid] < numbers[mid + 1]) {
      low = mid + 1; // climbing to the right: a peak exists at mid + 1 or later
    } else {
      high = mid; // mid is higher than its right neighbour: a peak exists at mid or earlier
    }
  }
  return low;
}

function isPeak(numbers, index) {
  const left = index === 0 ? -Infinity : numbers[index - 1];
  const right = index === numbers.length - 1 ? -Infinity : numbers[index + 1];
  return numbers[index] > left && numbers[index] > right;
}

assert.equal(findAnyPeak([1, 2, 3, 1]), 2);
assert.ok(isPeak([1, 2, 1, 3, 5, 6, 4], findAnyPeak([1, 2, 1, 3, 5, 6, 4])));
assert.equal(findAnyPeak([5]), 0);
assert.equal(findAnyPeak([2, 1]), 0);
assert.equal(findAnyPeak([1, 2]), 1);
const zigzag = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 7]; // additional test: many hills, any peak is accepted
assert.ok(isPeak(zigzag, findAnyPeak(zigzag)));
console.log('Solution 32: all tests passed');
```

**Approach:** With several hills the answers to a single yes/no question do not form a clean row, but the loop does not need one. It keeps a promise (the invariant): a peak exists somewhere from `low` to `high`. If `numbers[mid] < numbers[mid + 1]`, walking right from `mid + 1` can only climb until it reaches a peak, or the end of the list, which counts as one, so a peak exists in `mid + 1..high`. Otherwise `numbers[mid] > numbers[mid + 1]`, because no two neighbours are equal, so `mid` is higher than its right neighbour, and walking left from `mid` also ends at a peak at or before `mid`. Each pass halves the window and keeps the promise, and a window of one item is a peak.

**Dry run:** `findAnyPeak([1, 2, 1, 3, 5, 6, 4])`.

| Pass | low | high | mid | numbers[mid] vs numbers[mid + 1] | action |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | 3 vs 5, climbing | `low = 4` |
| 2 | 4 | 6 | 5 | 6 vs 4, falling | `high = 5` |
| 3 | 4 | 5 | 4 | 5 vs 6, climbing | `low = 5` |
| end | 5 | 5 | | | return 5 (the value 6) |

**Time complexity:** O(log n), where n is the number of items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item list returns 0 at once. A two-item list returns the index of the larger item. The answer depends on the loop's choices when several peaks exist, which is why the tests check that the result is a peak instead of comparing it with one fixed index.

**Additional test:** For `[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 7]` the function returns an index that passes the `isPeak` check (asserted above).

### Solution 33: Count Negatives Row by Row

```js
const assert = require('node:assert/strict');

function countNegatives(grid) {
  let total = 0;
  for (const row of grid) {
    let low = 0;
    let high = row.length;
    while (low < high) {
      const mid = low + Math.floor((high - low) / 2);
      if (row[mid] >= 0) {
        low = mid + 1; // not negative yet: the first negative number is later
      } else {
        high = mid; // negative: mid may be the first negative number
      }
    }
    total += row.length - low; // every number from the first negative one onward is negative
  }
  return total;
}

assert.equal(countNegatives([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]]), 8);
assert.equal(countNegatives([[3, 2], [1, 0]]), 0);
assert.equal(countNegatives([[-1]]), 1);
assert.equal(countNegatives([]), 0);
assert.equal(countNegatives([[], []]), 0);
assert.equal(countNegatives([[5, 0, -1, -2, -3], [-4]]), 4); // additional test: rows of different lengths
console.log('Solution 33: all tests passed');
```

**Approach:** In a row sorted from largest to smallest the answers to "is this number negative?" read no, no, ..., yes, yes, so each row has a clean border. The first yes is where the negative tail starts, and the tail length is `row.length - low`. Rows are independent, so the grid's total is the sum over rows. Zero is not negative, so it says "no" (`>= 0`).

**Dry run:** `countNegatives([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]])`, first row `[4, 3, 2, -1]` in detail.

| Pass | low | high | mid | row[mid] | `>= 0`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 2 | yes | `low = 3` |
| 2 | 3 | 4 | 3 | -1 | no | `high = 3` |
| end | 3 | 3 | | | | `4 - 3 = 1` negative |

The four rows contribute 1, 1, 2 and 4, so the total is 8.

**Time complexity:** O(m log n) for m rows of at most n numbers each. A linear scan of the grid would be O(m n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty grid returns 0. Empty rows have `low = high = 0` and add 0. A row without negatives ends with `low = row.length` and adds 0. A row made only of negatives ends with `low = 0` and adds its whole length.

**Additional test:** `countNegatives([[5, 0, -1, -2, -3], [-4]])` is `4` (also asserted above).

### Solution 34: Single Element in Sorted Pairs

```js
const assert = require('node:assert/strict');

function singleInPairs(numbers) {
  let low = 0;
  let high = (numbers.length - 1) / 2; // the last unit is only one item long, so it is always "broken"
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2); // mid < high, so 2 * mid + 1 is a valid index
    if (numbers[2 * mid] === numbers[2 * mid + 1]) {
      low = mid + 1; // a proper pair: the single element is in a later unit
    } else {
      high = mid; // a broken unit: the single element is here or earlier
    }
  }
  return numbers[2 * low];
}

assert.equal(singleInPairs([1, 1, 2, 3, 3, 4, 4, 8, 8]), 2);
assert.equal(singleInPairs([3, 3, 7, 7, 10, 11, 11]), 10);
assert.equal(singleInPairs([1, 2, 2]), 1);
assert.equal(singleInPairs([5]), 5);
assert.equal(singleInPairs([1, 1, 2]), 2);

// additional test: put the single value at every possible place in a longer array
const pairs = [1, 1, 3, 3, 5, 5, 7, 7];
for (let place = 0; place <= pairs.length; place += 2) {
  const single = place === 0 ? 0 : pairs[place - 1] + 1; // a value that fits between the pairs
  const numbers = pairs.slice(0, place).concat([single], pairs.slice(place));
  assert.equal(singleInPairs(numbers), single);
}
console.log('Solution 34: all tests passed');
```

**Approach:** Number the units: unit `p` covers the indexes `2p` and `2p + 1`. Before the single element every unit holds two equal values. The unit that contains the single element holds two different values, or, if the single is last, the unit is cut off by the end of the array. Every unit after that is also misaligned, because the pairs start on odd indexes, so its two values differ as well (neighbouring pairs hold different values). So "is the unit broken?" reads no, no, yes, yes, with a last unit that always says yes. The first yes contains the single element at its first index, `2 * low`.

**Dry run:** `singleInPairs([1, 1, 2, 3, 3, 4, 4, 8, 8])`, 9 items, so `high = 4`.

| Pass | low | high | mid | items at `2 * mid` and `2 * mid + 1` | proper pair? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 3 and 4 | no | `high = 2` |
| 2 | 0 | 2 | 1 | 2 and 3 | no | `high = 1` |
| 3 | 0 | 1 | 0 | 1 and 1 | yes | `low = 1` |
| end | 1 | 1 | | | | return `numbers[2]` = 2 |

**Time complexity:** O(log n), where n is the array length: the number of units is about n / 2 and each pass halves it.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item array gives `high = 0`, so the loop does not run and `numbers[0]` is returned. A single element at the start or at the end is found because the first unit or the last unit is broken. The array length must be odd, which the constraint guarantees.

**Additional test:** The single value is inserted at every even position of a longer array and found each time (asserted above).

### Solution 35: Kth Missing Positive

```js
const assert = require('node:assert/strict');

function kthMissingPositive(numbers, k) {
  let low = 0;
  let high = numbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const missingBefore = numbers[mid] - (mid + 1); // positives below numbers[mid] that are not in the list
    if (missingBefore >= k) {
      high = mid; // the k-th missing number is already below numbers[mid]
    } else {
      low = mid + 1;
    }
  }
  return k + low; // `low` list items are smaller than the answer, and each of them takes one number
}

assert.equal(kthMissingPositive([2, 3, 4, 7, 11], 5), 9);
assert.equal(kthMissingPositive([1, 2, 3, 4], 2), 6);
assert.equal(kthMissingPositive([5], 5), 6);
assert.equal(kthMissingPositive([], 3), 3);
assert.equal(kthMissingPositive([2], 1), 1);

// additional test: compare with counting upward one integer at a time
function slowKthMissing(numbers, k) {
  let missing = 0;
  let position = 0; // the next list item that has not been passed yet
  for (let value = 1; ; value += 1) {
    if (position < numbers.length && numbers[position] === value) {
      position += 1;
    } else {
      missing += 1;
      if (missing === k) {
        return value;
      }
    }
  }
}
const sample = [2, 3, 4, 7, 11, 12, 20];
for (let k = 1; k <= 30; k += 1) {
  assert.equal(kthMissingPositive(sample, k), slowKthMissing(sample, k));
}
console.log('Solution 35: all tests passed');
```

**Approach:** Define `missingBefore(i) = numbers[i] - (i + 1)`: among the positive numbers below `numbers[i]` there are `numbers[i] - 1` candidates, and `i` of them are in the list. Because the list is strictly increasing, this count never decreases. The first position where it reaches `k` marks where the k-th missing number lies **before** `numbers[low]`. Exactly `low` list items are smaller than the answer, and the answer is not in the list, so counting from 1 the answer is `k + low` (the k missing numbers plus the `low` present ones). If no position reaches `k`, then `low` is the length and the answer lies after the whole list.

**Dry run:** `kthMissingPositive([2, 3, 4, 7, 11], 5)`.

| Pass | low | high | mid | numbers[mid] - (mid + 1) | `>= 5`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 4 - 3 = 1 | no | `low = 3` |
| 2 | 3 | 5 | 4 | 11 - 5 = 6 | yes | `high = 4` |
| 3 | 3 | 4 | 3 | 7 - 4 = 3 | no | `low = 4` |
| end | 4 | 4 | | | | return `5 + 4` = 9 |

**Time complexity:** O(log n), where n is the list length. The test helper `slowKthMissing` in the solution file is only there to check the answer and is not part of the solution.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives `low = 0` and returns `k`. If the k-th missing number lies beyond the last item, `low` is the length and the answer is `k + length`. If the list starts above 1, the numbers below it count as missing, as in `[5]`.

**Additional test:** For `[2, 3, 4, 7, 11, 12, 20]` and every k from 1 to 30 the result agrees with a slow count that tries 1, 2, 3, ... (asserted above).

### Solution 36: Common Values by Probing

```js
const assert = require('node:assert/strict');

function isPresent(sortedNumbers, value) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < value) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low < sortedNumbers.length && sortedNumbers[low] === value;
}

function countCommonByProbing(smallSorted, largeSorted) {
  let common = 0;
  for (const value of smallSorted) {
    if (isPresent(largeSorted, value)) {
      common += 1;
    }
  }
  return common;
}

const large = [1, 3, 5, 7, 9, 11, 13, 15, 17, 20, 22];
assert.equal(countCommonByProbing([3, 8, 20], large), 2);
assert.equal(countCommonByProbing([1, 2, 3], [1, 2, 3]), 3);
assert.equal(countCommonByProbing([100], [1, 2, 3]), 0);
assert.equal(countCommonByProbing([], [1, 2]), 0);
assert.equal(countCommonByProbing([4], []), 0);

// additional test: a large list of half a million even numbers, probed with ten values
const evens = [];
for (let value = 0; value < 1000000; value += 2) {
  evens.push(value);
}
assert.equal(countCommonByProbing([0, 1, 2, 3, 500000, 500001, 999998, 999999, 1000000, 5], evens), 4);
console.log('Solution 36: all tests passed');
```

**Approach:** Each item of the small list needs one yes/no answer: is it in the large list? A lower bound with a final check gives that answer in about log2(n) steps, so the whole job costs about `m * log2(n)` steps for m small items and n large ones. The large list is never walked from end to end, and its items are only read where the searches land. The helper checks `low < length` before reading, as in the earlier problems.

**Dry run:** `countCommonByProbing([3, 8, 20], large)` with `large = [1, 3, 5, 7, 9, 11, 13, 15, 17, 20, 22]` (11 items).

| Small item | Search result | `large[low]` | Present? | `common` |
|---|---|---|---|---|
| 3 | `low = 1` | 3 | yes | 1 |
| 8 | `low = 4` | 9 | no | 1 |
| 20 | `low = 9` | 20 | yes | 2 |

**Time complexity:** O(m log n) for m small items and n large items. A linear walk over the large list would be O(n) per item, or O(m + n) with the merge walk below.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty small list returns 0 without any search. An empty large list makes every lower bound 0, and the range check rejects it. A value above the whole large list has `low = n`, which is also rejected before any read.

**Additional test:** Ten probes into half a million even numbers (0 to 999998) find the four even values 0, 2, 500000 and 999998 and reject the other six (asserted above).

#### Improved approach: Walk both lists together

```js
const assert = require('node:assert/strict');

function countCommonByWalking(smallSorted, largeSorted) {
  let common = 0;
  let smallIndex = 0;
  let largeIndex = 0;
  while (smallIndex < smallSorted.length && largeIndex < largeSorted.length) {
    if (smallSorted[smallIndex] === largeSorted[largeIndex]) {
      common += 1;
      smallIndex += 1;
      largeIndex += 1;
    } else if (smallSorted[smallIndex] < largeSorted[largeIndex]) {
      smallIndex += 1;
    } else {
      largeIndex += 1;
    }
  }
  return common;
}

const large = [1, 3, 5, 7, 9, 11, 13, 15, 17, 20, 22];
assert.equal(countCommonByWalking([3, 8, 20], large), 2);
assert.equal(countCommonByWalking([1, 2, 3], [1, 2, 3]), 3);
assert.equal(countCommonByWalking([100], [1, 2, 3]), 0);
assert.equal(countCommonByWalking([], [1, 2]), 0);
console.log('Solution 36 (improved): all tests passed');
```

**Trade-offs:** Walking both lists costs O(m + n) and does not need random access. Probing costs O(m log n). Probing wins when the small list is tiny compared with the large one (for example 20 items against 10 million: about 20 times 24 steps against 10 million). Walking wins when the lists have similar sizes (for two lists of a million items, probing is about 20 million steps and walking is 2 million). Pick by comparing `m * log2(n)` with `m + n`.

### Solution 37: Search an Unknown-Length List

```js
const assert = require('node:assert/strict');

class ArrayReader {
  constructor(items) {
    this.items = items;
    this.reads = 0; // counts the calls to get
  }

  get(index) {
    this.reads += 1;
    return index < this.items.length ? this.items[index] : Infinity;
  }
}

function searchUnknownLength(reader, target) {
  // Phase 1: find an index whose value is at least the target (or past the end).
  let end = 1;
  while (reader.get(end) < target) {
    end *= 2;
  }

  // Phase 2: ordinary exact-match search on the indexes 0 .. end.
  let low = 0;
  let high = end;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    const value = reader.get(mid); // Infinity when mid is past the end of the data
    if (value === target) {
      return mid;
    }
    if (value < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return -1;
}

const items = [2, 5, 9, 14, 20, 31, 40];
assert.equal(searchUnknownLength(new ArrayReader(items), 20), 4);
assert.equal(searchUnknownLength(new ArrayReader(items), 3), -1);
assert.equal(searchUnknownLength(new ArrayReader(items), 100), -1);
assert.equal(searchUnknownLength(new ArrayReader(items), 2), 0);
assert.equal(searchUnknownLength(new ArrayReader([]), 5), -1);

// additional test: the number of reads stays small even for 100000 items
const many = [];
for (let value = 0; value < 100000; value += 1) {
  many.push(value * 2);
}
const bigReader = new ArrayReader(many);
assert.equal(searchUnknownLength(bigReader, 77776), 38888);
assert.ok(bigReader.reads <= 40);
console.log('Solution 37: all tests passed');
```

**Approach:** Phase 1 (**galloping**): `end` doubles until `get(end)` is at least the target. If the target exists, it sits at an index no larger than `end`, because the values are ascending. A read past the end returns `Infinity`, so the loop also stops when it overshoots the data. Phase 2 is the ordinary exact-match search on `0..end`. Positions past the real end return `Infinity`, which is larger than any target and pushes the search left, so no length is needed. If the target is at position p, `end` is less than `2p`, so each phase takes about log2(p) reads.

**Dry run:** `searchUnknownLength(reader over [2, 5, 9, 14, 20, 31, 40], 20)`.

| Phase | step | `get` result | action |
|---|---|---|---|
| 1 | `get(1)` | 5 | below 20, `end = 2` |
| 1 | `get(2)` | 9 | below 20, `end = 4` |
| 1 | `get(4)` | 20 | not below 20, stop with `end = 4` |
| 2 | `low = 0`, `high = 4`, `mid = 2`: `get(2)` | 9 | below, `low = 3` |
| 2 | `low = 3`, `high = 4`, `mid = 3`: `get(3)` | 14 | below, `low = 4` |
| 2 | `low = 4`, `high = 4`, `mid = 4`: `get(4)` | 20 | equals the target, return 4 |

**Time complexity:** O(log p) reads, where p is the index of the target (or the length of the list when the target is missing).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list: `get(1)` is `Infinity`, so `end` stays 1, and the search reads `get(0)` and `get(1)`, finds only `Infinity`, and returns `-1`. A target at index 0 is found in phase 2. A target above the last item makes the doubling overshoot into `Infinity`, which stops it.

**Additional test:** For 100000 items the search for the value 77776 uses at most 40 reads (asserted above).

### Solution 38: Setting History Lookup

```js
const assert = require('node:assert/strict');

class SettingHistory {
  constructor() {
    this.times = []; // strictly increasing
    this.values = []; // values[i] belongs to times[i]
  }

  record(time, value) {
    this.times.push(time);
    this.values.push(value);
  }

  valueAt(time) {
    // upper bound: the first record that happened after the query time
    let low = 0;
    let high = this.times.length;
    while (low < high) {
      const mid = low + Math.floor((high - low) / 2);
      if (this.times[mid] <= time) {
        low = mid + 1;
      } else {
        high = mid;
      }
    }
    if (low === 0) {
      return null; // every record is later than the query time
    }
    return this.values[low - 1];
  }
}

const history = new SettingHistory();
assert.equal(history.valueAt(1), null); // nothing recorded yet
history.record(10, 'light');
history.record(20, 'dark');
history.record(35, 'auto');
assert.equal(history.valueAt(5), null);
assert.equal(history.valueAt(10), 'light');
assert.equal(history.valueAt(19), 'light');
assert.equal(history.valueAt(20), 'dark');
assert.equal(history.valueAt(100), 'auto');

// additional test: many records, every second query lands exactly on a record time
const many = new SettingHistory();
for (let step = 1; step <= 1000; step += 1) {
  many.record(step * 10, 'v' + step);
}
assert.equal(many.valueAt(10), 'v1');
assert.equal(many.valueAt(5005), 'v500');
assert.equal(many.valueAt(5000), 'v500');
assert.equal(many.valueAt(9), null);
assert.equal(many.valueAt(100000), 'v1000');
console.log('Solution 38: all tests passed');
```

**Approach:** The recorded times are in increasing order because the calls arrive in that order, so `times` is a sorted array that is built by appending. The right record for a query is the last one whose time is not above the query: a floor search, which is the item just before the upper bound. Records and times sit at the same index in two arrays, so the index found in `times` reads the value from `values`. Appending is O(1), and no sorting is ever needed.

**Dry run:** `valueAt(19)` after the records `(10, 'light')`, `(20, 'dark')`, `(35, 'auto')`.

| Pass | low | high | mid | times[mid] | `<= 19`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | 20 | no | `high = 1` |
| 2 | 0 | 1 | 0 | 10 | yes | `low = 1` |
| end | 1 | 1 | | | | return `values[0]` = `'light'` |

**Time complexity:** `record` is O(1) (amortised). `valueAt` is O(log n), where n is the number of records.

**Space complexity:** O(n) for the two arrays that hold the n records.

**Edge cases:** With no records the loop never runs, `low` is 0 and the answer is `null`. A query before the first record gives `low = 0` and `null`. A query exactly at a record time includes that record, because the test is `<=`. A query after the last record returns the last value.

**Additional test:** With 1000 records, `valueAt(5005)` is `'v500'` and `valueAt(9)` is `null` (also asserted above).

### Solution 39: Rotated Minimum With Duplicates

```js
const assert = require('node:assert/strict');

function rotatedMinimumWithDuplicates(rotated) {
  let low = 0;
  let high = rotated.length - 1;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (rotated[mid] > rotated[high]) {
      low = mid + 1; // mid is in the big front block, so the minimum is after it
    } else if (rotated[mid] < rotated[high]) {
      high = mid; // mid is in the back block, so the minimum is at mid or before it
    } else {
      high -= 1; // equal: we cannot tell the side, but dropping high loses nothing (mid has the same value)
    }
  }
  return rotated[low];
}

assert.equal(rotatedMinimumWithDuplicates([2, 2, 2, 0, 1]), 0);
assert.equal(rotatedMinimumWithDuplicates([3, 3, 1, 3]), 1);
assert.equal(rotatedMinimumWithDuplicates([10, 1, 10, 10, 10]), 1);
assert.equal(rotatedMinimumWithDuplicates([2, 2, 2, 2]), 2);
assert.equal(rotatedMinimumWithDuplicates([1]), 1);
assert.equal(rotatedMinimumWithDuplicates([1, 3, 3]), 1);

// additional test: every rotation of every sorted array of length 1 to 6 with values 0 to 2
function sortedArrays(length, smallest, prefix, found) {
  if (prefix.length === length) {
    found.push(prefix.slice());
    return;
  }
  for (let value = smallest; value <= 2; value += 1) {
    prefix.push(value);
    sortedArrays(length, value, prefix, found);
    prefix.pop();
  }
}
for (let length = 1; length <= 6; length += 1) {
  const found = [];
  sortedArrays(length, 0, [], found);
  for (const base of found) {
    for (let shift = 0; shift < length; shift += 1) {
      const rotated = base.slice(shift).concat(base.slice(0, shift));
      assert.equal(rotatedMinimumWithDuplicates(rotated), base[0]);
    }
  }
}
console.log('Solution 39: all tests passed');
```

**Approach:** Comparing `rotated[mid]` with the last value `rotated[high]` works as in the lesson in two cases: bigger means the minimum is after `mid`, smaller means it is at `mid` or before. When they are equal, both orders `[3, 3, 1, 3]` and `[3, 1, 3, 3]` are possible, so the side is unknown. But the last item can be dropped safely: if it were the minimum, `mid` holds the same value and remains in the window. So `high -= 1` never loses the answer. When most values are equal this step runs many times, and the worst case, such as an array of all equal values or `[1, 1, ..., 1, 0, 1, ..., 1]`, takes O(n).

**Dry run:** `rotatedMinimumWithDuplicates([3, 3, 1, 3])`.

| Pass | low | high | mid | rotated[mid] vs rotated[high] | action |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | 3 vs 3, equal | `high = 2` |
| 2 | 0 | 2 | 1 | 3 vs 1, greater | `low = 2` |
| end | 2 | 2 | | | return `rotated[2]` = 1 |

**Time complexity:** O(log n) when few values repeat. O(n) in the worst case (for example all values equal), because the equal case shrinks the window by only one item.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item array returns that item. An array of all equal values shrinks `high` down to 0 and returns the common value. An array that is not rotated is sorted, so `rotated[mid] <= rotated[high]` always and the window moves left until `low`.

**Additional test:** Every rotation of every sorted array of length 1 to 6 over the values 0 to 2 returns the first (smallest) value of the sorted array (asserted above).

### Solution 40: Rows and Columns Both Sorted

```js
const assert = require('node:assert/strict');

function hasValueInGrid(grid, target) {
  for (const row of grid) {
    if (row.length === 0 || target < row[0] || target > row[row.length - 1]) {
      continue; // the target cannot be in this row
    }
    let low = 0;
    let high = row.length;
    while (low < high) {
      const mid = low + Math.floor((high - low) / 2);
      if (row[mid] < target) {
        low = mid + 1;
      } else {
        high = mid;
      }
    }
    if (low < row.length && row[low] === target) {
      return true;
    }
  }
  return false;
}

const grid = [
  [1, 4, 7, 11],
  [2, 5, 8, 12],
  [3, 6, 9, 16],
  [10, 13, 14, 17],
];
assert.equal(hasValueInGrid(grid, 5), true);
assert.equal(hasValueInGrid(grid, 15), false);
assert.equal(hasValueInGrid(grid, 10), true);
assert.equal(hasValueInGrid([], 1), false);
assert.equal(hasValueInGrid([[]], 1), false);
assert.equal(hasValueInGrid(grid, 17), true); // additional test: the bottom-right corner
console.log('Solution 40: all tests passed');
```

**Approach:** Each row is a sorted list, so one lower bound per row answers whether the target is in that row. The quick range test (`target < row[0]` or `target > row[last]`) skips rows that cannot contain it. Rows are independent, so stopping at the first hit is correct. Because the first number of a row can be below the last number of the previous row, the rows cannot be merged into one sorted list, and this per-row search is the simple, safe approach.

**Dry run:** `hasValueInGrid(grid, 5)`.

| Row | range test | search | result |
|---|---|---|---|
| `[1, 4, 7, 11]` | `1 <= 5 <= 11`, so search | `mid = 2` (7) `high = 2`; `mid = 1` (4) `low = 2`; `low = high = 2`, `row[2] = 7` | not 5 |
| `[2, 5, 8, 12]` | `2 <= 5 <= 12`, so search | `mid = 2` (8) `high = 2`; `mid = 1` (5) `high = 1`; `mid = 0` (2) `low = 1`; `row[1] = 5` | found, return `true` |

**Time complexity:** O(m log n) for m rows of at most n numbers each.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty grid and a grid of empty rows return `false`: the loop does nothing, or the guard `row.length === 0` skips the row. A target outside the range of every row is skipped quickly. The corners work like any other cell.

**Additional test:** `hasValueInGrid(grid, 17)` is `true`: the bottom-right corner (also asserted above).

#### Improved approach: The staircase walk

```js
const assert = require('node:assert/strict');

function hasValueInGrid(grid, target) {
  if (grid.length === 0) {
    return false;
  }
  let row = 0;
  let column = grid[0].length - 1; // start in the top-right corner
  while (row < grid.length && column >= 0) {
    const value = grid[row][column];
    if (value === target) {
      return true;
    }
    if (value > target) {
      column -= 1; // everything below this value in the column is even bigger, so drop the column
    } else {
      row += 1; // everything left of this value in the row is even smaller, so drop the row
    }
  }
  return false;
}

const grid = [
  [1, 4, 7, 11],
  [2, 5, 8, 12],
  [3, 6, 9, 16],
  [10, 13, 14, 17],
];
assert.equal(hasValueInGrid(grid, 5), true);
assert.equal(hasValueInGrid(grid, 15), false);
assert.equal(hasValueInGrid(grid, 10), true);
assert.equal(hasValueInGrid([], 1), false);
assert.equal(hasValueInGrid([[]], 1), false);
console.log('Solution 40 (improved): all tests passed');
```

**Trade-offs:** The staircase walk starts in the top-right corner: if the value is too big, no cell below it in that column can be the target, so it moves left; if the value is too small, no cell to its left in that row can match, so it moves down. It makes at most `rows + columns` steps, which is O(m + n). Searching every row costs O(m log n). For a square grid with n rows and n columns the staircase is O(n) against O(n log n). When there are very few rows and very many columns (say 2 rows of a million numbers) the per-row binary search is better: about 40 steps against a million.

### Solution 41: Raffle Tickets

```js
const assert = require('node:assert/strict');

function raffleWinner(ticketCounts, drawnTicket) {
  // endsAfter[i] is the number of tickets held by persons 0..i, so it is the first ticket number AFTER person i's block.
  const endsAfter = [];
  let runningTotal = 0;
  for (const count of ticketCounts) {
    runningTotal += count;
    endsAfter.push(runningTotal);
  }

  if (drawnTicket < 0) {
    return -1;
  }
  // Upper bound: the first person whose block ends after the drawn ticket.
  let low = 0;
  let high = endsAfter.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (endsAfter[mid] <= drawnTicket) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low === endsAfter.length ? -1 : low;
}

const counts = [3, 0, 2, 4];
assert.equal(raffleWinner(counts, 0), 0);
assert.equal(raffleWinner(counts, 2), 0);
assert.equal(raffleWinner(counts, 3), 2);
assert.equal(raffleWinner(counts, 4), 2);
assert.equal(raffleWinner(counts, 8), 3);
assert.equal(raffleWinner(counts, 9), -1);
assert.equal(raffleWinner(counts, -1), -1);
assert.equal(raffleWinner([], 0), -1);
assert.equal(raffleWinner([0, 0, 1], 0), 2); // additional test: leading people with no tickets
console.log('Solution 41: all tests passed');
```

**Approach:** The running totals form a non-decreasing array, and the owner of ticket `t` is the first person whose total is **above** `t`: before that person's block ends, the ticket has not been reached yet. That is the upper bound of `t` in the totals. A person with zero tickets has the same total as the person before them, so the first total above `t` can never belong to them. When no total is above `t`, the ticket number is beyond the last ticket, so the answer is `-1`.

**Dry run:** `raffleWinner([3, 0, 2, 4], 4)`: the running totals are `[3, 3, 5, 9]`.

| Pass | low | high | mid | endsAfter[mid] | `<= 4`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 5 | no | `high = 2` |
| 2 | 0 | 2 | 1 | 3 | yes | `low = 2` |
| end | 2 | 2 | | | | `2 < 4`, return 2 |

**Time complexity:** O(n) to build the running totals plus O(log n) for the search, where n is the number of people. If the same raffle is drawn many times, keep `endsAfter` and each draw costs only O(log n).

**Space complexity:** O(n) for the running totals array.

**Edge cases:** A negative ticket is rejected first. A ticket equal to the total (one past the last ticket) leaves `low === length` and returns -1. People with zero tickets at the start or in the middle are skipped by the `<=` test. An empty list has no tickets.

**Additional test:** `raffleWinner([0, 0, 1], 0)` is `2`: the first two people hold nothing (also asserted above).

### Solution 42: H-Index of a Sorted List

```js
const assert = require('node:assert/strict');

function hIndexSorted(citations) {
  const count = citations.length;
  let low = 0;
  let high = count;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    // The papers from mid to the end number count - mid. Each of them has at least citations[mid] citations.
    if (citations[mid] >= count - mid) {
      high = mid; // this group of papers already proves an h-index of count - mid
    } else {
      low = mid + 1;
    }
  }
  return count - low; // the group starting at the first qualifying position is the largest one
}

assert.equal(hIndexSorted([0, 1, 3, 5, 6]), 3);
assert.equal(hIndexSorted([1, 2, 100]), 2);
assert.equal(hIndexSorted([0, 0]), 0);
assert.equal(hIndexSorted([5, 5, 5, 5, 5]), 5);
assert.equal(hIndexSorted([]), 0);
assert.equal(hIndexSorted([10]), 1);
assert.equal(hIndexSorted([0]), 0);
assert.equal(hIndexSorted([0, 1, 4, 4, 4, 4]), 4); // additional test: several papers share a count
console.log('Solution 42: all tests passed');
```

**Approach:** Position `i` stands for the group of the last `n - i` papers. Every paper in it has at least `citations[i]` citations, because the list is ascending. So the group proves "h-index at least `n - i`" when `citations[i] >= n - i`. Moving right makes the left side bigger or equal and the right side smaller, so the test goes from false to true exactly once. The first true position gives the **largest** group, which is the best proof, and the h-index is that group's size, `n - low`. If no group qualifies, `low` is `n` and the answer is 0.

**Dry run:** `hIndexSorted([0, 1, 3, 5, 6])`, `count = 5`.

| Pass | low | high | mid | citations[mid] | `count - mid` | `>=`? | action |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 3 | 3 | yes | `high = 2` |
| 2 | 0 | 2 | 1 | 1 | 4 | no | `low = 2` |
| end | 2 | 2 | | | | | return `5 - 2` = 3 |

**Time complexity:** O(log n), where n is the number of papers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns 0 (`count - 0`). A list of zeros never satisfies the test, so `low = count` and the answer is 0. One paper with at least one citation has h-index 1. When every paper qualifies, `low = 0` and the h-index is the number of papers.

**Additional test:** `hIndexSorted([0, 1, 4, 4, 4, 4])` is `4` (also asserted above): four papers with at least 4 citations.

### Solution 43: Next Meeting for Each Meeting

```js
const assert = require('node:assert/strict');

function nextMeetingIndexes(meetings) {
  const result = [];
  for (const meeting of meetings) {
    let low = 0;
    let high = meetings.length;
    while (low < high) {
      const mid = low + Math.floor((high - low) / 2);
      if (meetings[mid].start < meeting.end) {
        low = mid + 1; // this meeting starts before the current one ends
      } else {
        high = mid;
      }
    }
    result.push(low === meetings.length ? -1 : low);
  }
  return result;
}

function make(pairs) {
  return pairs.map((pair) => ({ start: pair[0], end: pair[1] }));
}

assert.deepEqual(nextMeetingIndexes(make([[1, 3], [2, 4], [3, 5], [6, 8]])), [2, 3, 3, -1]);
assert.deepEqual(nextMeetingIndexes(make([[1, 2], [1, 3], [2, 5]])), [2, -1, -1]);
assert.deepEqual(nextMeetingIndexes([]), []);
assert.deepEqual(nextMeetingIndexes(make([[1, 2]])), [-1]);
assert.deepEqual(nextMeetingIndexes(make([[1, 2], [2, 3], [2, 4], [4, 5]])), [1, 3, 3, -1]); // additional test: equal starts
console.log('Solution 43: all tests passed');
```

**Approach:** All meetings are sorted by start, so "does the meeting at `mid` start before the current meeting ends?" reads yes, yes, ..., no, no. The first no is the first meeting that starts at or after the end, which is the lower bound on the `start` field for the value `end`. Using the lower bound, not the upper bound, means that a meeting starting exactly at the end counts as a follow-up, and among equal starts the smallest index is returned. The search runs once per meeting, so n meetings cost n searches.

**Dry run:** `nextMeetingIndexes` for the meetings 1-3, 2-4, 3-5, 6-8; the meeting 1-3 in detail (it ends at 3).

| Pass | low | high | mid | meetings[mid].start | `< 3`? | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 3 | no | `high = 2` |
| 2 | 0 | 2 | 1 | 2 | yes | `low = 2` |
| end | 2 | 2 | | | | follow-up is index 2 |

The other meetings end at 4, 5 and 8, giving indexes 3, 3 and -1, so the result is `[2, 3, 3, -1]`.

**Time complexity:** O(n log n) for n meetings: one O(log n) search per meeting.

**Space complexity:** O(n) for the result array; O(1) auxiliary.

**Edge cases:** An empty list gives an empty array. A meeting whose end is after every start gets -1. Meetings with equal starts: the lower bound returns the first of them. A meeting never returns itself, because its start is below its own end.

**Additional test:** `[1-2, 2-3, 2-4, 4-5]` gives `[1, 3, 3, -1]`: the follow-up of meeting 0 is the first meeting that starts at 2, which is index 1 (also asserted above).

### Solution 44: Count Smaller After Self

```js
const assert = require('node:assert/strict');

function countSmallerAfter(numbers) {
  const result = new Array(numbers.length).fill(0);
  const seen = []; // the items to the right of the current position, always sorted
  for (let i = numbers.length - 1; i >= 0; i -= 1) {
    // lower bound of numbers[i] in seen: the number of items strictly smaller than it
    let low = 0;
    let high = seen.length;
    while (low < high) {
      const mid = low + Math.floor((high - low) / 2);
      if (seen[mid] < numbers[i]) {
        low = mid + 1;
      } else {
        high = mid;
      }
    }
    result[i] = low;
    seen.splice(low, 0, numbers[i]); // insert at the same position: the list stays sorted
  }
  return result;
}

assert.deepEqual(countSmallerAfter([5, 2, 6, 1]), [2, 1, 1, 0]);
assert.deepEqual(countSmallerAfter([3, 2, 1]), [2, 1, 0]);
assert.deepEqual(countSmallerAfter([2, 2, 2]), [0, 0, 0]);
assert.deepEqual(countSmallerAfter([]), []);
assert.deepEqual(countSmallerAfter([1, 2, 3]), [0, 0, 0]);

// additional test: compare with the obvious two-loop count on a longer array
const sample = [8, 3, 5, 3, 9, 1, 7, 7, 2, 6];
const expected = [];
for (let i = 0; i < sample.length; i += 1) {
  let smaller = 0;
  for (let j = i + 1; j < sample.length; j += 1) {
    if (sample[j] < sample[i]) {
      smaller += 1;
    }
  }
  expected.push(smaller);
}
assert.deepEqual(countSmallerAfter(sample), expected);
console.log('Solution 44: all tests passed');
```

**Approach:** When the scan stands on position `i`, the list `seen` holds exactly the items to its right, in sorted order. The items of `seen` that are strictly smaller than `numbers[i]` form its front part, so their number is the lower bound of `numbers[i]` in `seen` (equal items are not smaller, which the `<` test handles). Inserting `numbers[i]` at that same position keeps `seen` sorted for the next step. The searches make O(n log n) comparisons in total. Honest cost: `splice` moves the items after the insertion point, so the whole function can take O(n^2) item moves in the worst case. Faster solutions (a merge sort that counts, or a Fenwick tree) avoid this, and appear in later topics.

**Dry run:** `countSmallerAfter([5, 2, 6, 1])`, scanning from the right.

| Step | i | numbers[i] | `seen` before | lower bound (count) | `seen` after |
|---|---|---|---|---|---|
| 1 | 3 | 1 | `[]` | 0 | `[1]` |
| 2 | 2 | 6 | `[1]` | 1 | `[1, 6]` |
| 3 | 1 | 2 | `[1, 6]` | 1 | `[1, 2, 6]` |
| 4 | 0 | 5 | `[1, 2, 6]` | 2 | `[1, 2, 5, 6]` |

Reading the counts from i = 0 to 3 gives `[2, 1, 1, 0]`.

**Time complexity:** O(n log n) comparisons for the n searches, plus O(n^2) item moves in the worst case from `splice`.

**Space complexity:** O(n) for the sorted list `seen` and the result.

**Edge cases:** An empty array returns an empty array. Equal items are never counted as smaller because the test is `<`, so `[2, 2, 2]` gives zeros. An ascending array always inserts at the end of `seen`, so every count is 0.

**Additional test:** A ten-item array is compared with the plain two-loop count (asserted above).

### Solution 45: Patience Tails

```js
const assert = require('node:assert/strict');

function longestIncreasingLength(numbers) {
  const tails = []; // tails[k] is the smallest value that ends an increasing subsequence of length k + 1
  for (const value of numbers) {
    // lower bound: the first tail that is not smaller than value
    let low = 0;
    let high = tails.length;
    while (low < high) {
      const mid = low + Math.floor((high - low) / 2);
      if (tails[mid] < value) {
        low = mid + 1;
      } else {
        high = mid;
      }
    }
    if (low === tails.length) {
      tails.push(value); // value is larger than every ending: a longer subsequence exists
    } else {
      tails[low] = value; // value is a smaller (better) ending for length low + 1
    }
  }
  return tails.length;
}

assert.equal(longestIncreasingLength([10, 9, 2, 5, 3, 7, 101, 18]), 4);
assert.equal(longestIncreasingLength([0, 1, 0, 3, 2, 3]), 4);
assert.equal(longestIncreasingLength([7, 7, 7]), 1);
assert.equal(longestIncreasingLength([]), 0);
assert.equal(longestIncreasingLength([1, 2, 3, 4]), 4);
assert.equal(longestIncreasingLength([4, 3, 2, 1]), 1);

// additional test: every array of length 0 to 6 with values 0 to 2, against the slow O(n^2) method
function slowLength(numbers) {
  const best = []; // best[i] is the length of the longest increasing subsequence that ends at i
  let longest = 0;
  for (let i = 0; i < numbers.length; i += 1) {
    best.push(1);
    for (let j = 0; j < i; j += 1) {
      if (numbers[j] < numbers[i] && best[j] + 1 > best[i]) {
        best[i] = best[j] + 1;
      }
    }
    longest = Math.max(longest, best[i]);
  }
  return longest;
}
for (let length = 0; length <= 6; length += 1) {
  for (let code = 0; code < 3 ** length; code += 1) {
    const numbers = [];
    let rest = code;
    for (let slot = 0; slot < length; slot += 1) {
      numbers.push(rest % 3);
      rest = Math.floor(rest / 3);
    }
    assert.equal(longestIncreasingLength(numbers), slowLength(numbers));
  }
}
console.log('Solution 45: all tests passed');
```

**Approach:** `tails[k]` is the smallest last value among all increasing subsequences of length `k + 1` seen so far. This list is strictly increasing: if a subsequence of length `k + 2` ends at `v`, then removing its last item gives one of length `k + 1` that ends at a smaller value. So the lower bound of a new number `x` is meaningful. If `x` is larger than every tail, it extends the longest subsequence, so `tails` grows. Otherwise `x` replaces the first tail that is not smaller than it, which is at least as good an ending for that length. The final length of `tails` is the answer, even though `tails` may not be a real subsequence of the input.

**Dry run:** `longestIncreasingLength([10, 9, 2, 5, 3, 7, 101, 18])`.

| Number | lower bound in `tails` | action | `tails` after |
|---|---|---|---|
| 10 | 0 | equals length, push | `[10]` |
| 9 | 0 | replace | `[9]` |
| 2 | 0 | replace | `[2]` |
| 5 | 1 | push | `[2, 5]` |
| 3 | 1 | replace | `[2, 3]` |
| 7 | 2 | push | `[2, 3, 7]` |
| 101 | 3 | push | `[2, 3, 7, 101]` |
| 18 | 3 | replace | `[2, 3, 7, 18]` |

The length of `tails` is 4.

**Time complexity:** O(n log n) for n numbers: one O(log n) search per number. The slow check in the solution file is O(n^2) and is only used for testing.

**Space complexity:** O(n) auxiliary for `tails` in the worst case (a fully increasing input).

**Edge cases:** An empty array gives an empty `tails` and 0. Equal values replace an equal tail (the lower bound stops at the first tail that is not smaller), so `[7, 7, 7]` stays at length 1. A fully decreasing input keeps replacing the first tail, so the length stays 1.

**Additional test:** Every array of length 0 to 6 over the values 0 to 2 agrees with the slow O(n^2) method (asserted above).

### Solution 46: Search in a Mountain

```js
const assert = require('node:assert/strict');

function findInMountain(mountain, target) {
  // Step 1: the peak, the first position whose next item is not higher.
  let low = 0;
  let high = mountain.length - 1;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mountain[mid] < mountain[mid + 1]) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  const peak = low;

  // Step 2: the rising part, positions 0 .. peak, an ascending list: lower bound.
  low = 0;
  high = peak + 1;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mountain[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  if (low <= peak && mountain[low] === target) {
    return low;
  }

  // Step 3: the falling part, positions peak + 1 .. end, a descending list: "no" means still above the target.
  low = peak + 1;
  high = mountain.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mountain[mid] > target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  if (low < mountain.length && mountain[low] === target) {
    return low;
  }
  return -1;
}

const hill = [1, 3, 5, 7, 4, 2, 0];
assert.equal(findInMountain(hill, 3), 1);
assert.equal(findInMountain(hill, 4), 4);
assert.equal(findInMountain(hill, 7), 3);
assert.equal(findInMountain(hill, 9), -1);
assert.equal(findInMountain([1, 4, 6, 4, 1], 4), 1);
assert.equal(findInMountain([5], 5), 0);
assert.equal(findInMountain([2, 1], 1), 1);
assert.equal(findInMountain([1, 2], 2), 1);
assert.equal(findInMountain([1, 2, 3, 2], 0), -1); // additional test: below every item
console.log('Solution 46: all tests passed');
```

**Approach:** The peak splits the list into an ascending piece (including the peak) and a descending piece. The ascending piece is searched with the usual lower bound. The descending piece is the same border idea with the order flipped, so an item that is still above the target says "no". Searching the rising piece first, and the falling piece only when the first search fails, returns the smallest index when the value appears on both sides. Each step is O(log n), so the total is O(log n).

**Dry run:** `findInMountain([1, 3, 5, 7, 4, 2, 0], 4)`.

| Step | detail | result |
|---|---|---|
| peak | `low = 0`, `high = 6`: `mid = 3` (7 vs 4, not climbing) `high = 3`; `mid = 1` (3 vs 5, climbing) `low = 2`; `mid = 2` (5 vs 7, climbing) `low = 3` | `peak = 3` |
| rising part | border loop on `[0, 4)` for 4: `mid = 2` (5 not below 4) `high = 2`; `mid = 1` (3 below) `low = 2` | `low = 2`, `mountain[2]` is 5, not 4 |
| falling part | border loop on `[4, 7)`: `mid = 5` (2 is not above 4) `high = 5`; `mid = 4` (4 is not above 4) `high = 4` | `low = 4`, `mountain[4]` is 4: return 4 |

**Time complexity:** O(log n): three binary searches.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-item list has `peak = 0`. A target above the peak or below every item is rejected by both searches. A target equal to the peak is found in the rising part (the peak is included there). A value on both sides returns the rising-side index.

**Additional test:** `findInMountain([1, 2, 3, 2], 0)` is `-1` (also asserted above).

### Solution 47: Rotated Search With Duplicates

```js
const assert = require('node:assert/strict');

function containsInRotatedWithDuplicates(rotated, target) {
  let low = 0;
  let high = rotated.length - 1;
  while (low <= high) {
    const mid = low + Math.floor((high - low) / 2);
    if (rotated[mid] === target) {
      return true;
    }
    if (rotated[low] === rotated[mid] && rotated[mid] === rotated[high]) {
      // Ambiguous: the three values are equal and none is the target, so both ends can go.
      low += 1;
      high -= 1;
    } else if (rotated[low] <= rotated[mid]) {
      // the left half low..mid is sorted
      if (rotated[low] <= target && target < rotated[mid]) {
        high = mid - 1;
      } else {
        low = mid + 1;
      }
    } else {
      // the right half mid..high is sorted
      if (rotated[mid] < target && target <= rotated[high]) {
        low = mid + 1;
      } else {
        high = mid - 1;
      }
    }
  }
  return false;
}

assert.equal(containsInRotatedWithDuplicates([2, 5, 6, 0, 0, 1, 2], 0), true);
assert.equal(containsInRotatedWithDuplicates([2, 5, 6, 0, 0, 1, 2], 3), false);
assert.equal(containsInRotatedWithDuplicates([1, 0, 1, 1, 1], 0), true);
assert.equal(containsInRotatedWithDuplicates([1, 1, 1, 1], 2), false);
assert.equal(containsInRotatedWithDuplicates([], 1), false);
assert.equal(containsInRotatedWithDuplicates([1, 1, 3, 1], 3), true);

// additional test: every rotation of every sorted array of length 1 to 6 over the values 0 to 2, targets -1 to 3
function sortedArrays(length, smallest, prefix, found) {
  if (prefix.length === length) {
    found.push(prefix.slice());
    return;
  }
  for (let value = smallest; value <= 2; value += 1) {
    prefix.push(value);
    sortedArrays(length, value, prefix, found);
    prefix.pop();
  }
}
for (let length = 1; length <= 6; length += 1) {
  const found = [];
  sortedArrays(length, 0, [], found);
  for (const base of found) {
    for (let shift = 0; shift < length; shift += 1) {
      const rotated = base.slice(shift).concat(base.slice(0, shift));
      for (let target = -1; target <= 3; target += 1) {
        let expected = false;
        for (const value of rotated) {
          if (value === target) {
            expected = true;
          }
        }
        assert.equal(containsInRotatedWithDuplicates(rotated, target), expected);
      }
    }
  }
}
console.log('Solution 47: all tests passed');
```

**Approach:** The loop is the one from Problem 31 (the exact-match style with `mid + 1` and `mid - 1`). The extra branch handles the case in which the first, middle and last items are all equal. Then `rotated[low] <= rotated[mid]` is true, but it would wrongly suggest that the left half is sorted: `[1, 0, 1, 1, 1]` has `rotated[low] === rotated[mid]` while the break lies in the left half. Because `rotated[mid]` is already known not to be the target, the equal items at both ends cannot be the target either, so removing them loses nothing. This shrinks the window by only 2 and can repeat many times, so when almost all items are equal the cost drops to O(n).

**Dry run:** `containsInRotatedWithDuplicates([1, 0, 1, 1, 1], 0)`.

| Pass | low | high | mid | values at low, mid, high | branch | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 1, 1, 1 | all equal, and 1 is not 0 | `low = 1`, `high = 3` |
| 2 | 1 | 3 | 2 | 0, 1, 1 | left sorted (0 `<=` 1): `0 <= 0` and `0 < 1` | `high = 1` |
| 3 | 1 | 1 | 1 | 0 | `rotated[1] === 0` | return `true` |

**Time complexity:** O(log n) for most inputs. O(n) in the worst case (for example a list of identical values with one different item), because the ambiguous case removes only two items per pass.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array skips the loop. A list of equal values drops its ends until the window is empty (or `mid` equals the target). The check `rotated[mid] === target` comes first, so the ambiguous branch is only used when the middle is not the target.

**Additional test:** Every rotation of every sorted array of length 1 to 6 over the values 0 to 2, with targets from -1 to 3, agrees with a plain scan (asserted above).

### Solution 48: Exhaustive Boundary Check

```js
const assert = require('node:assert/strict');

function isLowerBoundCorrect(candidate) {
  for (let length = 0; length <= 4; length += 1) {
    for (let code = 0; code < 3 ** length; code += 1) {
      // Turn the number "code" into `length` digits, each 0 to 2, and remember whether they never decrease.
      const numbers = [];
      let rest = code;
      let isSorted = true;
      for (let slot = 0; slot < length; slot += 1) {
        const digit = rest % 3;
        if (slot > 0 && numbers[slot - 1] > digit) {
          isSorted = false;
        }
        numbers.push(digit);
        rest = Math.floor(rest / 3);
      }
      if (!isSorted) {
        continue;
      }
      for (let target = -1; target <= 3; target += 1) {
        let expected = 0; // the slow, certain answer: how many items are smaller than the target?
        for (const value of numbers) {
          if (value < target) {
            expected += 1;
          }
        }
        if (candidate(numbers.slice(), target) !== expected) {
          return false;
        }
      }
    }
  }
  return true;
}

function correct(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function tooShort(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length - 1; // the bug
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] < target) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function upperBoundInstead(sortedNumbers, target) {
  let low = 0;
  let high = sortedNumbers.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sortedNumbers[mid] <= target) { // the bug: <= instead of <
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

assert.equal(isLowerBoundCorrect(correct), true);
assert.equal(isLowerBoundCorrect(tooShort), false);
assert.equal(isLowerBoundCorrect(upperBoundInstead), false);
assert.equal(isLowerBoundCorrect(() => 0), false);
assert.equal(isLowerBoundCorrect((numbers, target) => numbers.length), false); // additional test: always answers "length"
console.log('Solution 48: all tests passed');
```

**Approach:** A boundary function has few ways to be wrong, and almost all of them already show up on arrays with a handful of items. Counting in base 3 lists every array: `code` from 0 to `3 ** length - 1` gives each combination of `length` digits exactly once, and the arrays whose digits never decrease are the sorted ones (1 + 3 + 6 + 10 + 15 = 35 for lengths 0 to 4). The trusted answer comes from a plain loop (the lower bound is the number of items smaller than the target). The candidate gets a fresh copy each time, so one wrong function cannot damage the next test. The check stops at the first disagreement.

**Dry run:** `isLowerBoundCorrect(tooShort)`: the first arrays in the order of the loops.

| length | code | array | sorted? | targets tried | outcome |
|---|---|---|---|---|---|
| 0 | 0 | `[]` | yes | -1 to 3 | expected 0 each time, `tooShort` returns 0: agrees |
| 1 | 0 | `[0]` | yes | -1, 0 | expected 0, returns 0: agrees |
| 1 | 0 | `[0]` | yes | 1 | expected 1, `tooShort` returns 0: **disagrees**, return `false` |

**Time complexity:** O(1): the number of arrays and targets is fixed (35 sorted arrays, 5 targets each, each call costs at most a few steps).

**Space complexity:** O(1) auxiliary: one small array at a time.

**Edge cases:** A function that always returns 0 or always returns the length fails at once. A function that is correct on all small arrays could still be wrong for longer ones, so passing is strong evidence, not a proof. A candidate that never returns would make this checker hang, which is why the input must be a function that always returns.

**Additional test:** A function that always answers `numbers.length` fails: for `[]` it is right, but for `[0]` with target 0 it returns 1 instead of 0 (also asserted above).

### Solution 49: Kth Smallest in Two Sorted Arrays

```js
const assert = require('node:assert/strict');

function kthSmallestOfTwo(first, second, k) {
  // i = how many of the k smallest items come from first. It cannot be negative, cannot exceed k or first.length,
  // and k - i cannot exceed second.length.
  let low = Math.max(0, k - second.length);
  let high = Math.min(k, first.length);
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2); // mid < high <= first.length and mid < k, so both reads below are valid
    // second[k - mid - 1] is the last item taken from second if we take mid items from first.
    if (second[k - mid - 1] <= first[mid]) {
      high = mid; // taking mid items from first is enough: no item of second needs to be replaced by first[mid]
    } else {
      low = mid + 1; // we must take more items from first
    }
  }
  const fromFirst = low;
  const fromSecond = k - low;
  const lastOfFirst = fromFirst > 0 ? first[fromFirst - 1] : -Infinity;
  const lastOfSecond = fromSecond > 0 ? second[fromSecond - 1] : -Infinity;
  return Math.max(lastOfFirst, lastOfSecond);
}

assert.equal(kthSmallestOfTwo([1, 3, 5], [2, 4, 6], 4), 4);
assert.equal(kthSmallestOfTwo([1, 2], [3, 4, 5], 3), 3);
assert.equal(kthSmallestOfTwo([], [7, 8], 2), 8);
assert.equal(kthSmallestOfTwo([1], [1], 2), 1);
assert.equal(kthSmallestOfTwo([1, 2, 3], [], 3), 3);
assert.equal(kthSmallestOfTwo([4, 5], [1, 2, 3], 1), 1);

// additional test: every pair of sorted arrays of length 0 to 3 over the values 0 to 2, every k, against a merge by hand
function sortedArrays(length, smallest, prefix, found) {
  if (prefix.length === length) {
    found.push(prefix.slice());
    return;
  }
  for (let value = smallest; value <= 2; value += 1) {
    prefix.push(value);
    sortedArrays(length, value, prefix, found);
    prefix.pop();
  }
}
function mergeByHand(a, b) {
  const merged = [];
  let i = 0;
  let j = 0;
  while (i < a.length || j < b.length) {
    if (j >= b.length || (i < a.length && a[i] <= b[j])) {
      merged.push(a[i]);
      i += 1;
    } else {
      merged.push(b[j]);
      j += 1;
    }
  }
  return merged;
}
const everyArray = [];
for (let length = 0; length <= 3; length += 1) {
  sortedArrays(length, 0, [], everyArray);
}
for (const a of everyArray) {
  for (const b of everyArray) {
    const merged = mergeByHand(a, b);
    for (let k = 1; k <= merged.length; k += 1) {
      assert.equal(kthSmallestOfTwo(a, b, k), merged[k - 1]);
    }
  }
}
console.log('Solution 49: all tests passed');
```

**Approach:** Let `i` items come from `first` and `k - i` from `second`. The split is correct when the last item taken from `second` is not larger than the first item left in `first` (and, symmetrically, the last item taken from `first` is not larger than the first item left in `second`). As `i` grows, `first[i]` grows and `second[k - i - 1]` shrinks, so the test `second[k - i - 1] <= first[i]` goes from false to true: a clean border. The smallest `i` where it is true satisfies both conditions, because at `i - 1` it was false, which means `first[i - 1] < second[k - i]`. The k-th smallest is then the larger of the two last items taken. The range of `i` is limited so that no read goes outside either array.

**Dry run:** `kthSmallestOfTwo([1, 3, 5], [2, 4, 6], 4)`: `low = max(0, 4 - 3) = 1`, `high = min(4, 3) = 3`.

| Pass | low | high | mid (i) | second[k - i - 1] | first[i] | `<=`? | action |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3 | 2 | second[1] = 4 | first[2] = 5 | yes | `high = 2` |
| 2 | 1 | 2 | 1 | second[2] = 6 | first[1] = 3 | no | `low = 2` |
| end | 2 | 2 | | | | | take 2 from `first`, 2 from `second` |

The last items taken are `first[1] = 3` and `second[1] = 4`. The larger one, 4, is the answer.

**Time complexity:** O(log(min(m, n))): the window for `i` has at most min(m, n) + 1 positions, where m and n are the array lengths.

**Space complexity:** O(1) auxiliary. The test code in the solution builds extra arrays only to check the answer.

**Edge cases:** An empty `first` gives `low = high = 0` when k is at most the length of `second`, so the answer is `second[k - 1]`. An empty `second` forces `low = k`, so all k items come from `first`. Repeated values across the arrays work because the test uses `<=`. The sentinel `-Infinity` stands for "no item taken from this array".

**Additional test:** Every pair of sorted arrays of length 0 to 3 over the values 0 to 2, with every valid k, agrees with a merge done by hand (asserted above).

### Solution 50: Median of Two Sorted Arrays

```js
const assert = require('node:assert/strict');

// The k-th smallest (k starts at 1) of the two sorted arrays together, found without merging.
function kthItem(first, second, k) {
  let low = Math.max(0, k - second.length);
  let high = Math.min(k, first.length);
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (second[k - mid - 1] <= first[mid]) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  const lastOfFirst = low > 0 ? first[low - 1] : -Infinity;
  const lastOfSecond = k - low > 0 ? second[k - low - 1] : -Infinity;
  return Math.max(lastOfFirst, lastOfSecond);
}

function medianOfTwoSorted(first, second) {
  const total = first.length + second.length;
  if (total % 2 === 1) {
    return kthItem(first, second, (total + 1) / 2);
  }
  const lower = kthItem(first, second, total / 2);
  const upper = kthItem(first, second, total / 2 + 1);
  return (lower + upper) / 2;
}

assert.equal(medianOfTwoSorted([1, 3], [2]), 2);
assert.equal(medianOfTwoSorted([1, 2], [3, 4]), 2.5);
assert.equal(medianOfTwoSorted([], [5]), 5);
assert.equal(medianOfTwoSorted([], [1, 2, 3, 4]), 2.5);
assert.equal(medianOfTwoSorted([0, 0], [0, 0]), 0);
assert.equal(medianOfTwoSorted([2], []), 2);
assert.equal(medianOfTwoSorted([1, 2, 3, 4, 5], [10]), 3.5); // additional test: very different sizes
console.log('Solution 50: all tests passed');
```

**Approach:** If the two arrays were merged, the median would sit at the middle of the result. For an odd total `n` that is the k-th smallest with `k = (n + 1) / 2`. For an even total it is the average of the k-th and (k + 1)-th smallest with `k = n / 2`. The helper `kthItem` finds the k-th smallest by searching for how many of the k smallest items come from `first`, exactly as in Problem 49, so no merged array is ever built. Two calls cost twice a logarithm, which is still O(log(min(m, n))).

**Dry run:** `medianOfTwoSorted([1, 2], [3, 4])`: total 4 (even), so `k = 2` and `k + 1 = 3`.

| Call | low | high | search | result |
|---|---|---|---|---|
| `kthItem(first, second, 2)` | `max(0, 2 - 2) = 0` | `min(2, 2) = 2` | `mid = 1`: `second[0] = 3 <= first[1] = 2`? no, `low = 2` | take 2 from `first`, 0 from `second`: `max(2, -Infinity)` = 2 |
| `kthItem(first, second, 3)` | `max(0, 3 - 2) = 1` | `min(3, 2) = 2` | `mid = 1`: `second[1] = 4 <= first[1] = 2`? no, `low = 2` | take 2 from `first`, 1 from `second`: `max(2, 3)` = 3 |

The median is `(2 + 3) / 2 = 2.5`.

**Time complexity:** O(log(min(m, n))) for arrays of lengths m and n: two searches of that cost.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One empty array reduces the problem to the middle of the other array. An even total averages two values, which can give a `.5` result. The first array can be the shorter or the longer one, because the search range is bounded by both lengths. Equal values everywhere give that value.

**Additional test:** `medianOfTwoSorted([1, 2, 3, 4, 5], [10])` is `3.5` (also asserted above): the six items are 1, 2, 3, 4, 5, 10.
