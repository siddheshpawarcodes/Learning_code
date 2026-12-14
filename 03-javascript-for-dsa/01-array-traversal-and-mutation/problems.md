# Array Traversal and Mutation: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Walk an array forwards, backwards, with a step of 2, and with `for...of` or `forEach`, and pick the loop that fits the job.
- Change an array **in place**: overwrite slots, swap them, `fill` a range, and cut the array with `length`.
- Tell an in-place function from a new-array function, draw the before and after memory picture for each, and test both kinds.
- Count the cost of `push`, `pop`, `shift`, `unshift` and `splice` in slid elements, and avoid hidden cost inside loops.
- Remove elements while walking without skipping any: backwards, stay put, or with a read index and a write index.
- Slide elements left or right in the direction that never overwrites an unmoved value.
- Rotate, reverse ranges, partition and merge arrays.

## The concept in brief

**Traversal** is a walk along an array that you steer: start, direction, step size, and how many indexes walk at once. **Mutation** changes the array itself. A change made where the array sits is **in place** and returns nothing; the alternative is to build a **new array** and leave the input alone. `push` and `pop` slide nothing, but `shift`, `unshift` and `splice` slide up to `n` elements, so the cost multiplies inside loops. The [lesson](./lesson.md) builds each idea from the beginning.

## Syntax and important rules

```text
for (let index = 0; index < items.length; index++)         forward
for (let index = items.length - 1; index >= 0; index--)    backward (last index first)
for (let index = 0; index < items.length; index += 2)      every second slot
for (const item of items)                                  values only: item is a COPY
items.forEach((item, index) => { ... })                    value and index, no early exit
```

| Task | Tool | Cost (n = number of elements) |
|---|---|---|
| overwrite a slot | `items[index] = value` | O(1) |
| swap two slots | spare variable, three lines | O(1) |
| fill a range | `items.fill(value, start, end)` (stops before `end`) | O(range) |
| cut or empty | `items.length = k` or `items.length = 0` | no sliding |
| add or remove at the back | `push`, `pop` | O(1) |
| add or remove at the front | `unshift`, `shift` | O(n) |
| add or remove in the middle | `splice` | O(n) |

Rules that apply to every problem:

- **Say which kind it is.** The problem tells you whether to change the argument (return nothing) or return a new array. Do exactly that.
- **Save before you overwrite**, and **slide right from the back, slide left from the front**.
- `items = []` inside a function does not change the caller's array. `items.length = 0` does.
- Tests: `assert.deepEqual(array, expected)` compares contents. After an in-place call, check the **variable**. For a new array, also check the input is unchanged. `assert.equal(a, b)` on arrays passes only for the very same array, so `assert.notEqual(result, items)` checks for a new array.

```js
const assert = require('node:assert/strict');
```

## Worked examples

### Worked Example 1: Cap the Values

**Restate the task.** Write `capInPlace(numbers, limit)`, which replaces every number above `limit` with `limit`, **in place**, and returns nothing. Then write `cappedCopy(numbers, limit)`, which returns the same result as a **new** array and leaves the input alone.

**Inputs and output.** `numbers`: an array of numbers (possibly empty). `limit`: a number. After `capInPlace([40, 95, 70, 120], 100)` the array is `[40, 95, 70, 100]`.

**Solve it by hand first.** Look at each slot in order. 40, 95 and 70 are at most 100, so they stay. 120 is above 100, so that slot is overwritten with 100. An empty array has nothing to look at.

**Plan in pseudocode.**

```text
capInPlace:   for each index: if numbers[index] > limit then numbers[index] = limit
cappedCopy:   result = []; for each number: push (number > limit ? limit : number); return result
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function capInPlace(numbers, limit) {
  for (let index = 0; index < numbers.length; index++) {
    if (numbers[index] > limit) {
      numbers[index] = limit;
    }
  }
}

function cappedCopy(numbers, limit) {
  const result = [];
  for (const number of numbers) {
    result.push(number > limit ? limit : number);
  }
  return result;
}

const scores = [40, 95, 70, 120];
const copy = cappedCopy(scores, 100);
assert.deepEqual(copy, [40, 95, 70, 100]);
assert.deepEqual(scores, [40, 95, 70, 120]); // the input is untouched

capInPlace(scores, 100);
assert.deepEqual(scores, [40, 95, 70, 100]); // the input itself changed

const empty = [];
capInPlace(empty, 100);
assert.deepEqual(empty, []);
console.log('capInPlace and cappedCopy work');
```

```output
capInPlace and cappedCopy work
```

**Trace of `capInPlace([40, 95, 70, 120], 100)`.**

| Step | `index` | `numbers[index] > 100`? | `numbers` afterwards |
|---|---|---|---|
| start | | | `[40, 95, 70, 120]` |
| 1 | 0 | no | `[40, 95, 70, 120]` |
| 2 | 1 | no | `[40, 95, 70, 120]` |
| 3 | 2 | no | `[40, 95, 70, 120]` |
| 4 | 3 | yes, write 100 | `[40, 95, 70, 100]` |

**Why this shape?** The in-place version needs the **index** because it writes into slots; `for...of` would only change a copy. The new-array version reads values only, so `for...of` is enough. The tests show the habit to copy: the first checks the input after the new-array call, the second checks the variable after the in-place call.

### Worked Example 2: Remove the First Negative Number

**Restate the task.** Write `removeFirstNegative(numbers)`, which removes the first negative number from the array **in place** and returns it. If there is none, it returns `undefined` and the array stays as it was.

**Solve it by hand first.** In `[4, -2, 7, -9]` the first negative number is `-2`, at index 1. Removing it leaves `[4, 7, -9]`; the later `-9` is not touched. Because only **one** element is removed and the loop ends at once, there is no danger of skipping an element.

**Plan in pseudocode.**

```text
for each index from the front:
    if numbers[index] < 0: remove that slot, return the removed value
return undefined
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function removeFirstNegative(numbers) {
  for (let index = 0; index < numbers.length; index++) {
    if (numbers[index] < 0) {
      const removed = numbers.splice(index, 1);
      return removed[0];
    }
  }
  return undefined;
}

const temps = [4, -2, 7, -9];
assert.equal(removeFirstNegative(temps), -2);
assert.deepEqual(temps, [4, 7, -9]);

const warm = [1, 2];
assert.equal(removeFirstNegative(warm), undefined);
assert.deepEqual(warm, [1, 2]);
console.log('removeFirstNegative works');
```

```output
removeFirstNegative works
```

**Trace of the first call.**

| Step | `index` | `numbers[index]` | Negative? | Action | `numbers` |
|---|---|---|---|---|---|
| 1 | 0 | 4 | no | continue | `[4, -2, 7, -9]` |
| 2 | 1 | -2 | yes | `splice(1, 1)` removes it, `return -2` | `[4, 7, -9]` |

**Why this shape?** `splice` returns an **array** of removed elements, so `removed[0]` is the element itself. The `return` inside the loop is what makes forward walking safe here: the loop never continues after the array changed. Removing **all** negatives would need one of the three safe habits from the lesson.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C2, C3, C4 and G.
2. **Do the problems in order.** Problems 01 to 10 each use one idea; later ones combine them.
3. **For every problem:**
   - Read the description and examples. Work an example **by hand**, writing the array after each step. For in-place problems, draw the before and after picture.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one check per example.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. The third hint gives the idea but never the finished code.
   - After a passing version (or an honest attempt), open the solution and compare. Read its trace table, and read its complexity lines: they say what the function costs.
4. **Tick the Practice status boxes** as you go.
5. **Allowed tools.** Use what the lesson taught: loops, `push`, `pop`, `length`, `fill`, `slice` for copies, and `shift`, `unshift` and `splice` where a problem allows them. Where a problem says "without `splice`" or similar, the point is to practise the underlying idea. `sort` is not needed anywhere. Problems with two functions list both.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Label the Seats | Beginner | index loop using both the index and the element |
| 2 | Last to First | Beginner | backward index loop |
| 3 | Every Second Item | Beginner | step of 2 from index 0 |
| 4 | Swap Two Seats | Beginner | swap with a spare variable, in place |
| 5 | Paint Every Slot | Beginner | overwriting every slot in a loop |
| 6 | Paint a Stretch | Beginner | `fill` with a start and an end |
| 7 | Trim to Size | Beginner | cutting an array with `length` |
| 8 | Slides Needed | Beginner | cost of `push`, `pop`, `shift`, `unshift` |
| 9 | Even Position Total | Beginner | `forEach` with the index argument |
| 10 | Copy by Hand | Beginner | building a new, independent array |
| 11 | Every Kth Item | Beginner | variable step and start offset |
| 12 | Swap Neighbours | Beginner | stepping by 2 and swapping in place |
| 13 | Square Two Ways | Beginner | in place versus new array, side by side |
| 14 | Fresh Row | Beginner | `new Array(size).fill(value)` |
| 15 | Empty It for Real | Beginner | changing the array versus reassigning a parameter |
| 16 | Chop the Tail | Beginner | `pop` in a loop that depends on `length` |
| 17 | Drain From the Front | Beginner | adding up the slides of repeated `shift` |
| 18 | Mirror Sums | Beginner | two indexes from both ends |
| 19 | Replace Every Match | Beginner | conditional overwrite in place |
| 20 | Front to Back | Beginner | `shift` and `push`, and the empty array |
| 21 | Predict the Memory | Basic | tracing aliases, in-place calls and new arrays |
| 22 | Stay Put After Removing | Basic | removing while walking forward with a controlled index |
| 23 | Make Room by Hand | Basic | inserting by sliding right, from the back |
| 24 | Close the Gap | Basic | removing by sliding left, from the front |
| 25 | Mirror the Left Half | Basic | index arithmetic with mirrored slots |
| 26 | Append All | Basic | growing an array in a loop, with the end fixed first |
| 27 | Move Item | Basic | remove and insert inside one array |
| 28 | Swap the Halves | Basic | index arithmetic with an offset, odd lengths |
| 29 | Safe Swap | Basic | validating indexes before changing anything |
| 30 | Matching Start | Basic | walking two arrays with one index, stopping early |
| 31 | Rotate Into a New Array | Intermediate | modulo index arithmetic |
| 32 | Reverse in Groups | Intermediate | reversing consecutive blocks in place |
| 33 | Pack the Seats | Intermediate | read and write index, stable order, filling the tail |
| 34 | Keep Every Second In Place | Intermediate | stepping read index, write index, truncation |
| 35 | Squeeze Repeats | Intermediate | comparing with the last kept element |
| 36 | Partition Around a Pivot | Intermediate | swapping from both ends |
| 37 | Merge Without Repeats | Intermediate | one index per array, handling ties |
| 38 | Serve in Batches | Intermediate | a head index instead of `shift` or `splice` |
| 39 | Running Totals In Place and Back | Intermediate | overwriting while reading, then undoing backwards |
| 40 | Splice Versus Compaction | Intermediate | counting the slides of two removal strategies |
| 41 | Rotate Left in Place | Medium | three reversals |
| 42 | Reverse the Words In Place | Medium | reversing everything, then each word |
| 43 | Merge Into the First Array | Medium | merging from the back into spare slots |
| 44 | Negatives, Zeros, Positives | Medium | three-way partition in one pass |
| 45 | Duplicate the Zeros | Medium | growing in place from the back |
| 46 | Allow Two Copies | Medium | comparing with the slot two behind the write index |
| 47 | Undo the Swaps | Medium | undoing a log of changes in reverse order |
| 48 | Insert a Block | Medium | one slide for many insertions |
| 49 | Delete a Range | Medium | one slide for many removals |
| 50 | Best on the Right | Medium | backward traversal with a running best |

## Problems

### Problem 01: Label the Seats

- **Difficulty:** Beginner
- **Concepts:** index loop, using the index and the element together, building a new array
- **Problem description:** A class list needs numbered labels. Fill in `labelSeats` so that it returns a new array in which every name is written as `index: name`, counting from 0. The input array must not change.
- **Input:** `names`, an array of strings (possibly empty).
- **Output:** a new array of strings, one label per name, in the same order.
- **Constraints:** none beyond being an array of strings.
- **Example:**

  ```text
  Input:  labelSeats(['Ana', 'Ben', 'Cy'])
  Output: ['0: Ana', '1: Ben', '2: Cy']
  Input:  labelSeats([])
  Output: []
  ```

- **Explanation:** `'Ana'` sits at index 0, `'Ben'` at index 1 and `'Cy'` at index 2. An empty list has no seats, so the result is empty.
- **Hints:**
  - **Hint 1:** You need each element **and** its position, so decide which loop gives you both.
  - **Hint 2:** An index loop gives `index` and `names[index]`. Build the label with `+` between a number, `': '` and a string.
  - **Hint 3:** Start with an empty `labels` array; for each index, push `index + ': ' + names[index]`; return `labels`.
- **Starter code:**

  ```js
  function labelSeats(names) {
    // TODO: return a new array of 'index: name' labels
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Last to First

- **Difficulty:** Beginner
- **Concepts:** backward index loop, building a string
- **Problem description:** A queue is read from the back to the front. Fill in `lastToFirst` so that it returns the names as one string, starting with the **last** name and ending with the first, separated by a comma and a space. Walk the array backwards with an index loop. Do not change the input.
- **Input:** `names`, an array of strings (possibly empty).
- **Output:** a string such as `'Cy, Ben, Ana'`, or `''` for an empty array.
- **Constraints:** names may be any strings, including empty ones.
- **Example:**

  ```text
  Input:  lastToFirst(['Ana', 'Ben', 'Cy'])
  Output: Cy, Ben, Ana
  Input:  lastToFirst(['Zed'])
  Output: Zed
  ```

- **Explanation:** The last index is 2 (`'Cy'`), then 1, then 0. A single name needs no separator, and an empty array gives the empty string.
- **Hints:**
  - **Hint 1:** The last slot of an array with `length` elements has index `length - 1`.
  - **Hint 2:** Count down with `index--` and keep going while `index >= 0`.
  - **Hint 3:** Start `text` as `''`. For each index from the back, append the name, and append `', '` after it only while `index > 0`.
- **Starter code:**

  ```js
  function lastToFirst(names) {
    // TODO: return the names from last to first, joined by ', '
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Every Second Item

- **Difficulty:** Beginner
- **Concepts:** step of 2, new array
- **Problem description:** Fill in `everySecondItem` so that it returns a new array holding the elements at indexes 0, 2, 4, and so on. Use a loop whose index goes up by 2 each time instead of testing each index for evenness.
- **Input:** `items`, an array (possibly empty).
- **Output:** a new array with the elements at the even indexes, in order.
- **Constraints:** the input must not change.
- **Example:**

  ```text
  Input:  everySecondItem([10, 20, 30, 40, 50])
  Output: [10, 30, 50]
  Input:  everySecondItem(['a', 'b'])
  Output: ['a']
  ```

- **Explanation:** In the first call, indexes 0, 2 and 4 hold 10, 30 and 50. In the second, index 0 holds `'a'` and index 2 does not exist.
- **Hints:**
  - **Hint 1:** The loop still starts at 0 and still stops when `index < items.length` is false.
  - **Hint 2:** Replace `index++` with `index += 2`.
  - **Hint 3:** `for (let index = 0; index < items.length; index += 2)`, and push `items[index]` into a result array.
- **Starter code:**

  ```js
  function everySecondItem(items) {
    // TODO: return a new array with the items at indexes 0, 2, 4, ...
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Swap Two Seats

- **Difficulty:** Beginner
- **Concepts:** swap, spare variable, in-place change
- **Problem description:** Two students want to trade seats. Fill in `swapTwoSeats` so that it swaps the elements at `firstIndex` and `secondIndex` **in place** and returns nothing. Overwriting one slot first would lose its value, so keep it in a spare variable.
- **Input:** `seats`, an array; `firstIndex` and `secondIndex`, two valid indexes of that array (they may be equal).
- **Output:** nothing. The caller's array has the two slots exchanged.
- **Constraints:** `0 <= firstIndex, secondIndex < seats.length`.
- **Example:**

  ```text
  Input:  const seats = ['Ana', 'Ben', 'Cy'];  swapTwoSeats(seats, 0, 2);
  Output: seats is now ['Cy', 'Ben', 'Ana']
  Input:  const solo = ['Ana', 'Ben'];  swapTwoSeats(solo, 1, 1);
  Output: solo is still ['Ana', 'Ben']
  ```

- **Explanation:** The first call trades the ends. Swapping a slot with itself changes nothing, and the spare-variable swap handles that case without a special rule.
- **Hints:**
  - **Hint 1:** Copy the first slot's value somewhere safe before you overwrite that slot.
  - **Hint 2:** Three lines: save, overwrite the first slot with the second, write the saved value into the second slot.
  - **Hint 3:** `const spare = seats[firstIndex];` then `seats[firstIndex] = seats[secondIndex];` then `seats[secondIndex] = spare;`.
- **Starter code:**

  ```js
  function swapTwoSeats(seats, firstIndex, secondIndex) {
    // TODO: swap the two slots in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Paint Every Slot

- **Difficulty:** Beginner
- **Concepts:** index loop, overwriting slots, in-place change
- **Problem description:** Fill in `paintEverySlot` so that it overwrites **every** slot of the array with `color`. Use an index loop and assignment (the `fill` method is the next problem). The function changes the caller's array and returns nothing.
- **Input:** `slots`, an array (possibly empty); `color`, any number or string.
- **Output:** nothing. Afterwards every slot of `slots` holds `color`, and the length is unchanged.
- **Constraints:** none beyond the above.
- **Example:**

  ```text
  Input:  const slots = [1, 2, 3];  paintEverySlot(slots, 0);
  Output: slots is now [0, 0, 0]
  Input:  const none = [];  paintEverySlot(none, 'red');
  Output: none is still []
  ```

- **Explanation:** Each of the three slots is overwritten with 0. An empty array has no slots to paint, so the loop body never runs.
- **Hints:**
  - **Hint 1:** Writing into a slot needs its index, so `for...of` cannot help.
  - **Hint 2:** An index loop from 0 to `length - 1`, and an assignment inside.
  - **Hint 3:** `slots[index] = color;` inside `for (let index = 0; index < slots.length; index++)`.
- **Starter code:**

  ```js
  function paintEverySlot(slots, color) {
    // TODO: overwrite every slot with color, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Paint a Stretch

- **Difficulty:** Beginner
- **Concepts:** `fill` with a start and an end, in-place change
- **Problem description:** Fill in `paintStretch` so that it overwrites the slots from index `start` up to, but **not including**, index `end` with `color`, **in place**. Use the array method `fill`. The function returns nothing, so the caller's array is what changes.
- **Input:** `slots`, an array; `color`, a number or string; `start` and `end`, indexes.
- **Output:** nothing. Slots `start` to `end - 1` hold `color`; all other slots are unchanged.
- **Constraints:** `0 <= start <= end <= slots.length`.
- **Example:**

  ```text
  Input:  const slots = [1, 1, 1, 1, 1];  paintStretch(slots, 'x', 1, 3);
  Output: slots is now [1, 'x', 'x', 1, 1]
  Input:  const same = [1, 2];  paintStretch(same, 0, 1, 1);
  Output: same is still [1, 2]
  ```

- **Explanation:** In the first call the painted slots are 1 and 2; slot 3 is the `end` and is left alone. With `start` equal to `end` the range is empty, so nothing changes.
- **Hints:**
  - **Hint 1:** `fill` can take more than one argument.
  - **Hint 2:** The arguments are the value, then where to start, then where to stop (the stop slot is not painted).
  - **Hint 3:** Call `slots.fill(color, start, end);` and do not return its result.
- **Starter code:**

  ```js
  function paintStretch(slots, color, start, end) {
    // TODO: fill slots start..end-1 with color, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Trim to Size

- **Difficulty:** Beginner
- **Concepts:** assigning to `length`, in-place change
- **Problem description:** A leaderboard shows only the top few entries. Fill in `trimToSize` so that it cuts the array **in place** to at most `size` elements, keeping the first ones, and returns nothing. If the array already has `size` elements or fewer, leave it alone (assigning a larger `length` would create empty gaps).
- **Input:** `items`, an array; `size`, a whole number.
- **Output:** nothing. Afterwards `items.length` is `Math.min(original length, size)` and the kept elements are the first ones, in order.
- **Constraints:** `size >= 0`.
- **Example:**

  ```text
  Input:  const items = [5, 4, 3, 2, 1];  trimToSize(items, 3);
  Output: items is now [5, 4, 3]
  Input:  const few = [5, 4];  trimToSize(few, 10);
  Output: few is still [5, 4]
  ```

- **Explanation:** Five elements are cut to three. Two elements are already fewer than ten, so nothing is cut.
- **Hints:**
  - **Hint 1:** The array has a property that stores how many elements it holds, and you can assign to it.
  - **Hint 2:** Setting `items.length = 3` keeps the first three elements and drops the rest.
  - **Hint 3:** Only assign when `items.length > size`.
- **Starter code:**

  ```js
  function trimToSize(items, size) {
    // TODO: cut items to at most size elements, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Slides Needed

- **Difficulty:** Beginner
- **Concepts:** cost of `push`, `pop`, `shift`, `unshift`
- **Problem description:** Fill in `slidesNeeded` so that it tells how many elements slide to a different slot when one operation is called on an array that currently holds `length` elements. `push` and `pop` slide nothing. `shift` slides every element except the one removed. `unshift` slides every existing element one place back. An empty array has nothing to slide.
- **Input:** `operation`, one of `'push'`, `'pop'`, `'shift'`, `'unshift'`; `length`, the number of elements before the call.
- **Output:** the number of elements that slide.
- **Constraints:** `length` is a whole number, `length >= 0`.
- **Example:**

  ```text
  Input:  slidesNeeded('shift', 10)
  Output: 9
  Input:  slidesNeeded('unshift', 10)
  Output: 10
  Input:  slidesNeeded('pop', 10)
  Output: 0
  Input:  slidesNeeded('shift', 0)
  Output: 0
  ```

- **Explanation:** Removing the first of 10 elements moves the other 9 forward. Adding at the front moves all 10 back. `pop` only drops the last slot. Shifting an empty array removes nothing, so `length - 1` would wrongly give -1.
- **Hints:**
  - **Hint 1:** Picture a line of people (lesson section C3): who has to step when someone leaves or joins?
  - **Hint 2:** Handle `'shift'` and `'unshift'` separately; every other operation costs 0.
  - **Hint 3:** `'shift'` is `length - 1` when `length > 0`, and 0 otherwise; `'unshift'` is `length`.
- **Starter code:**

  ```js
  function slidesNeeded(operation, length) {
    // TODO: return how many elements slide
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Even Position Total

- **Difficulty:** Beginner
- **Concepts:** `forEach` with the index argument
- **Problem description:** Fill in `evenPositionTotal` so that it adds up the numbers that sit at even **indexes** (0, 2, 4, ...), whatever their values. Use `forEach` with a callback that receives the element and its index.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** the sum of the elements at even indexes (0 for an empty array).
- **Constraints:** the array must not change.
- **Example:**

  ```text
  Input:  evenPositionTotal([10, 20, 30, 40, 50])
  Output: 90
  Input:  evenPositionTotal([7])
  Output: 7
  ```

- **Explanation:** The elements at indexes 0, 2 and 4 are 10, 30 and 50, and 10 + 30 + 50 = 90. A one-element array has only index 0.
- **Hints:**
  - **Hint 1:** The second parameter of a `forEach` callback is the index.
  - **Hint 2:** An index is even when `index % 2 === 0`.
  - **Hint 3:** Keep `let total = 0;` outside the callback and add to it inside the callback when the index is even.
- **Starter code:**

  ```js
  function evenPositionTotal(numbers) {
    // TODO: use forEach((number, index) => ...) to add up the even positions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Copy by Hand

- **Difficulty:** Beginner
- **Concepts:** building a new array, `for...of`, independence from the input
- **Problem description:** Fill in `copyByHand` so that it returns a **new** array with the same elements in the same order. Build it yourself with a loop and `push`; do not call `slice`, `concat` or the spread syntax. Afterwards changing the copy must not change the original.
- **Input:** `items`, an array of numbers or strings (possibly empty).
- **Output:** a different array with equal contents.
- **Constraints:** elements are numbers or strings, never arrays or objects.
- **Example:**

  ```text
  Input:  const copy = copyByHand([1, 2, 3]);
  Output: copy is [1, 2, 3] and is not the same array as the input
  Input:  copyByHand([])
  Output: []
  ```

- **Explanation:** The copy holds the same values, but it is a second row in memory. Pushing onto `copy` later leaves the first row alone.
- **Hints:**
  - **Hint 1:** You need an empty array to collect into, created inside the function.
  - **Hint 2:** `for...of` is enough, because the positions are not needed.
  - **Hint 3:** `const copy = [];`, push every element, `return copy;`.
- **Starter code:**

  ```js
  function copyByHand(items) {
    // TODO: build and return a new array with the same elements
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Every Kth Item

- **Difficulty:** Beginner
- **Concepts:** step size as a parameter, start offset, new array
- **Problem description:** Generalise "every second item". Fill in `everyKthItem` so that it returns a new array of the elements at indexes `start`, `start + step`, `start + 2 * step`, and so on, as long as the index exists.
- **Input:** `items`, an array; `step`, how far to jump each time; `start`, the first index to read.
- **Output:** a new array of the selected elements, in order.
- **Constraints:** `step >= 1` and `start >= 0`, both whole numbers. `start` may be beyond the end of the array.
- **Example:**

  ```text
  Input:  everyKthItem([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 3, 1)
  Output: [1, 4, 7]
  Input:  everyKthItem(['a', 'b', 'c'], 5, 0)
  Output: ['a']
  Input:  everyKthItem([1, 2], 1, 5)
  Output: []
  ```

- **Explanation:** The first call reads indexes 1, 4 and 7; the next index, 10, does not exist. The second reads only index 0, because index 5 does not exist. In the third, `start` is already past the end.
- **Hints:**
  - **Hint 1:** The start, the stopping test and the step of a `for` loop are three separate parts.
  - **Hint 2:** Put `start` in the first part and `step` in the third.
  - **Hint 3:** `for (let index = start; index < items.length; index += step)`.
- **Starter code:**

  ```js
  function everyKthItem(items, step, start) {
    // TODO: return a new array of items[start], items[start + step], ...
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Swap Neighbours

- **Difficulty:** Beginner
- **Concepts:** step of 2, swap in place, odd length
- **Problem description:** Fill in `swapNeighbours` so that it swaps slots 0 and 1, then slots 2 and 3, then 4 and 5, and so on, **in place**. If the length is odd, the last element has no partner and stays where it is. The function returns nothing.
- **Input:** `items`, an array (possibly empty).
- **Output:** nothing. The caller's array has every pair exchanged.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const items = [1, 2, 3, 4, 5];  swapNeighbours(items);
  Output: items is now [2, 1, 4, 3, 5]
  Input:  const pair = ['a', 'b'];  swapNeighbours(pair);
  Output: pair is now ['b', 'a']
  ```

- **Explanation:** Pairs (1, 2) and (3, 4) trade places; 5 has no partner. A pair of two simply swaps.
- **Hints:**
  - **Hint 1:** Visit the first slot of each pair: indexes 0, 2, 4, ...
  - **Hint 2:** The partner is at `index + 1`, which must exist: stop when `index + 1` is not less than `length`.
  - **Hint 3:** `for (let index = 0; index + 1 < items.length; index += 2)` and a spare-variable swap inside.
- **Starter code:**

  ```js
  function swapNeighbours(items) {
    // TODO: swap each pair of neighbours in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Square Two Ways

- **Difficulty:** Beginner
- **Concepts:** in place versus new array, return value convention
- **Problem description:** Write the same job in the two styles from the lesson. `squareInPlace` replaces every number with its square **in the caller's array** and returns nothing. `squaredCopy` returns a **new** array of squares and leaves the input unchanged. Then compare what each style does to a second name for the same array.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** `squareInPlace`: nothing. `squaredCopy`: a new array.
- **Constraints:** none beyond being an array of numbers.
- **Example:**

  ```text
  Input:  const nums = [2, 3];  const squares = squaredCopy(nums);
  Output: squares is [4, 9], nums is still [2, 3], and squares is not the same array as nums
  Input:  const alias = nums;  squareInPlace(nums);
  Output: nums is [4, 9], and alias shows [4, 9] too (one array, two names)
  ```

- **Explanation:** `squaredCopy` builds a second row, so `nums` is untouched. `squareInPlace` rewrites the one row that `nums` and `alias` both point to.
- **Hints:**
  - **Hint 1:** One function writes into slots (it needs the index); the other collects results (it needs an empty array).
  - **Hint 2:** Only the new-array version has a `return` with a value.
  - **Hint 3:** `numbers[index] = numbers[index] * numbers[index]` in one; `result.push(number * number)` in the other.
- **Starter code:**

  ```js
  function squareInPlace(numbers) {
    // TODO: replace every number with its square, in place
  }

  function squaredCopy(numbers) {
    // TODO: return a new array of squares; leave numbers unchanged
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fresh Row

- **Difficulty:** Beginner
- **Concepts:** `new Array(size).fill(value)`, creating arrays of a given size
- **Problem description:** Fill in `freshRow` so that it returns a **new** array with `size` slots, each holding `value`. Use `new Array(size).fill(value)`. (`new Array(size)` alone makes empty gaps, which is why `fill` is needed.) Every call must return a separate array.
- **Input:** `size`, the number of slots; `value`, a number, string or boolean.
- **Output:** a new array of length `size` in which every slot is `value`.
- **Constraints:** `size >= 0`, a whole number. `value` is never an array or object (those would be shared by every slot).
- **Example:**

  ```text
  Input:  freshRow(3, 0)
  Output: [0, 0, 0]
  Input:  freshRow(0, 'x')
  Output: []
  ```

- **Explanation:** Three slots, each holding 0. A size of 0 gives an empty array.
- **Hints:**
  - **Hint 1:** `new Array(4)` creates an array with `length` 4 but nothing in its slots.
  - **Hint 2:** `fill` writes a value into every slot and returns the same array.
  - **Hint 3:** `return new Array(size).fill(value);`
- **Starter code:**

  ```js
  function freshRow(size, value) {
    // TODO: return a new array of size slots, all holding value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Empty It for Real

- **Difficulty:** Beginner
- **Concepts:** changing the array versus reassigning a parameter, `length = 0`
- **Problem description:** The function below is meant to empty the caller's array, but a test shows the caller's array is still full afterwards. Fix `emptyItForReal` so that the array the caller passed in becomes empty, and so that a second name for that array sees it empty too. The function returns nothing.
- **Input:** `items`, an array (possibly already empty).
- **Output:** nothing. Afterwards the caller's array has length 0.
- **Constraints:** do not create a new array and return it; the caller keeps using the same array.
- **Example:**

  ```text
  Input:  const basket = ['egg', 'milk'];  const alias = basket;  emptyItForReal(basket);
  Output: basket is [] and alias is []
  Input:  const none = [];  emptyItForReal(none);
  Output: none is []
  ```

- **Explanation:** `basket` and `alias` are two names for one array, so emptying that array is visible through both.
- **Hints:**
  - **Hint 1:** `items = []` points the local name `items` at a different array; the caller's array is untouched.
  - **Hint 2:** You must change the array itself, not what the name points to.
  - **Hint 3:** Setting `items.length` to a smaller number cuts the array.
- **Starter code:**

  ```js
  function emptyItForReal(items) {
    items = []; // TODO: this only changes the local name; empty the real array instead
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Chop the Tail

- **Difficulty:** Beginner
- **Concepts:** `pop` in a loop, a loop that depends on `length`, returning what was removed
- **Problem description:** Fill in `chopTail` so that it removes elements from the **end** of the array, **in place**, until only `keep` elements remain. It returns a new array of the removed elements in the order they came off (the last element first). If the array already has `keep` elements or fewer, nothing is removed.
- **Input:** `items`, an array; `keep`, how many elements must remain.
- **Output:** an array of the removed elements, in the order they were popped.
- **Constraints:** `keep >= 0`, a whole number.
- **Example:**

  ```text
  Input:  const items = [1, 2, 3, 4, 5];  chopTail(items, 2)
  Output: [5, 4, 3], and items is now [1, 2]
  Input:  const short = [1, 2];  chopTail(short, 5)
  Output: [], and short is still [1, 2]
  ```

- **Explanation:** 5, 4 and 3 are popped in that order until two elements remain. A two-element array is already shorter than five.
- **Hints:**
  - **Hint 1:** `pop` removes the last element and hands it back.
  - **Hint 2:** Repeat while `items.length > keep`; the length shrinks after every pop, so the test changes by itself.
  - **Hint 3:** `while (items.length > keep) { removed.push(items.pop()); }`.
- **Starter code:**

  ```js
  function chopTail(items, keep) {
    // TODO: pop until keep elements remain; return the popped elements in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Drain From the Front

- **Difficulty:** Beginner
- **Concepts:** cost of repeated `shift`, accumulating slides
- **Problem description:** A program empties an array of `count` elements by calling `shift()` until nothing is left. Fill in `drainCostFromFront` so that it returns the **total number of slides** over all those calls. Recall that one `shift` on an array of length `L` slides `L - 1` elements (0 when `L` is 0 or 1). Work it out with a loop that follows the shrinking length; no real array is needed.
- **Input:** `count`, the starting number of elements.
- **Output:** the total number of slides.
- **Constraints:** `count >= 0`, a whole number.
- **Example:**

  ```text
  Input:  drainCostFromFront(6)
  Output: 15
  Input:  drainCostFromFront(1)
  Output: 0
  ```

- **Explanation:** For six elements the shifts slide 5, 4, 3, 2, 1 and 0 elements: 15 in total. A single element is removed without anything sliding.
- **Hints:**
  - **Hint 1:** Keep a variable for the current length and one for the total.
  - **Hint 2:** Each round adds `length - 1` to the total and then the length drops by one.
  - **Hint 3:** `while (length > 0) { slides = slides + (length - 1); length = length - 1; }`.
- **Starter code:**

  ```js
  function drainCostFromFront(count) {
    // TODO: return the total slides of calling shift() count times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Mirror Sums

- **Difficulty:** Beginner
- **Concepts:** two indexes, one from each end
- **Problem description:** Fill in `mirrorSums` so that it pairs the first element with the last, the second with the second to last, and so on, and returns the sum of each pair as a new array. If the length is odd, the middle element has no partner and is left out. Use two indexes: one starting at the front and one at the back, moving towards each other.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** a new array with one sum per pair, outermost pair first.
- **Constraints:** the input must not change.
- **Example:**

  ```text
  Input:  mirrorSums([1, 2, 3, 4])
  Output: [5, 5]
  Input:  mirrorSums([1, 2, 3, 4, 5])
  Output: [6, 6]
  Input:  mirrorSums([9])
  Output: []
  ```

- **Explanation:** In `[1, 2, 3, 4]` the pairs are (1, 4) and (2, 3). In the five-element array the pairs are (1, 5) and (2, 4); the 3 in the middle is alone.
- **Hints:**
  - **Hint 1:** `left` starts at 0 and `right` starts at `numbers.length - 1`.
  - **Hint 2:** After each pair, `left` moves up by one and `right` moves down by one. When do they meet or cross?
  - **Hint 3:** Repeat while `left < right`: push `numbers[left] + numbers[right]`, then `left++` and `right--`.
- **Starter code:**

  ```js
  function mirrorSums(numbers) {
    // TODO: return the sums of mirrored pairs, outermost pair first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Replace Every Match

- **Difficulty:** Beginner
- **Concepts:** conditional overwrite in place, counting changes
- **Problem description:** Fill in `replaceEveryMatch` so that every element strictly equal (`===`) to `target` is overwritten with `replacement`, **in place**. The array keeps its length and its order. The function returns how many slots it replaced.
- **Input:** `items`, an array of numbers or strings; `target` and `replacement`, values of the same kinds.
- **Output:** the number of replaced slots. The caller's array holds the replacements.
- **Constraints:** none beyond the above.
- **Example:**

  ```text
  Input:  const items = ['a', 'b', 'a'];  replaceEveryMatch(items, 'a', 'z')
  Output: 2, and items is now ['z', 'b', 'z']
  Input:  const numbers = [1, 2];  replaceEveryMatch(numbers, 9, 0)
  Output: 0, and numbers is still [1, 2]
  ```

- **Explanation:** Two slots hold `'a'`, so both are overwritten. In the second call nothing equals 9.
- **Hints:**
  - **Hint 1:** Writing needs the index.
  - **Hint 2:** Compare each slot with `===`; when they match, assign and count.
  - **Hint 3:** `if (items[index] === target) { items[index] = replacement; replaced = replaced + 1; }`
- **Starter code:**

  ```js
  function replaceEveryMatch(items, target, replacement) {
    // TODO: overwrite matching slots in place; return how many were replaced
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Front to Back

- **Difficulty:** Beginner
- **Concepts:** `shift` and `push`, cost, empty array edge case
- **Problem description:** In a turn-based game the player at the front plays and then goes to the back of the line. Fill in `frontToBack` so that it moves the first element to the end of the array, **in place**, using `shift` and `push`. The function returns nothing. An empty array must stay empty (careful: `shift` on an empty array gives `undefined`).
- **Input:** `items`, an array (possibly empty).
- **Output:** nothing. The caller's array has its first element moved to the end.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const line = [1, 2, 3];  frontToBack(line);
  Output: line is now [2, 3, 1]
  Input:  const none = [];  frontToBack(none);
  Output: none is still []
  ```

- **Explanation:** 1 leaves the front and joins the back. For an empty line there is nobody to move, so nothing may be pushed.
- **Hints:**
  - **Hint 1:** `shift()` removes and returns the first element; `push` adds at the end.
  - **Hint 2:** Pushing what `shift` returned works, but only when there is something to shift.
  - **Hint 3:** Guard with `if (items.length > 0)`, then `items.push(items.shift());`.
- **Starter code:**

  ```js
  function frontToBack(items) {
    // TODO: move the first element to the end, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Predict the Memory

- **Difficulty:** Basic
- **Concepts:** aliases, in-place methods, new-array methods, tracing memory
- **Problem description:** The function below runs a short sequence of array operations. Some lines create a **second name** for an array, some **change an array in place**, and some **build a new array**. Without running the sequence, work out on paper what `first`, `second`, `third` and `fourth` hold at the end, then fill in the returned object. Draw the arrays as rows with arrows from the names, as in the lesson.
- **Input:** none.
- **Output:** an object `{ first, second, third, fourth }` holding the predicted final contents of the four arrays.
- **Constraints:** predict by hand first; running the code to check your answer comes second.
- **Example:**

  ```text
  Smaller sequence:  const a = [1, 2];  const b = a;  b.push(3);  const c = a.slice();  c.pop();
  Result:            a is [1, 2, 3], b is [1, 2, 3], c is [1, 2]
  Another:           const x = [5, 6];  const y = x.concat([7]);  y[0] = 0;
  Result:            x is [5, 6], y is [0, 6, 7]
  ```

- **Explanation:** In the first sequence `b` is another name for `a`, so the `push` shows in both; `slice` made a separate row, so `pop` on `c` leaves `a` alone. In the second, `concat` built a new array, so changing `y` cannot touch `x`.
- **Hints:**
  - **Hint 1:** For every line, ask: does it create a new array, a second name, or change an existing array?
  - **Hint 2:** `concat` and `slice` build new arrays; `push`, `pop`, `reverse` and index assignment change the array they are called on; `const second = first` adds a name.
  - **Hint 3:** Write the contents of each row after every line. `first` and `second` are one row, so they always show the same contents.
- **Starter code:**

  ```js
  function predictTheMemory() {
    const first = [1, 2, 3];
    const second = first;
    const third = first.concat([4]);
    second.push(9);
    third.pop();
    first.reverse();
    const fourth = first.slice(1);
    fourth[0] = 0;
    // TODO: replace the empty arrays with what you predict each array holds now
    return { first: [], second: [], third: [], fourth: [] };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Stay Put After Removing

- **Difficulty:** Basic
- **Concepts:** removing while walking forward, a loop index you control, `splice`
- **Problem description:** Fill in `removeAllStayPut` so that it removes **every** element equal to `target` from the array, **in place**, and returns how many were removed. Walk the array forward with a `while` loop and advance the index only when nothing was removed. A plain forward `for` loop with `splice` skips elements; this version must not.
- **Input:** `items`, an array; `target`, a number or string.
- **Output:** the number of removed elements. The caller's array no longer contains `target`.
- **Constraints:** use `===` for the comparison and `splice(index, 1)` for the removal.
- **Example:**

  ```text
  Input:  const items = [1, 0, 0, 5];  removeAllStayPut(items, 0)
  Output: 2, and items is now [1, 5]
  Input:  const same = [3, 3, 3];  removeAllStayPut(same, 3)
  Output: 3, and same is now []
  ```

- **Explanation:** After the first 0 is removed, the second 0 slides into the same index. Because the index stays put, that slot is checked again and the second 0 is removed too.
- **Hints:**
  - **Hint 1:** After `splice(index, 1)`, which element is now at `index`?
  - **Hint 2:** Use `let index = 0; while (index < items.length)` and increase `index` in only one of the two cases.
  - **Hint 3:** If `items[index] === target`: splice and count, and leave `index` alone. Otherwise: `index = index + 1`.
- **Starter code:**

  ```js
  function removeAllStayPut(items, target) {
    // TODO: remove every element equal to target, in place; return how many
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Make Room by Hand

- **Difficulty:** Basic
- **Concepts:** inserting by sliding right, copy direction, in place
- **Problem description:** Fill in `insertByHand` so that it inserts `value` at position `index`, **in place**, moving the elements from `index` onwards one slot to the right. Do the sliding yourself with a loop: do not use `splice` or `unshift`. First grow the array by one slot, then slide, then write. The function returns nothing.
- **Input:** `items`, an array; `index`, where the new element must end up; `value`, the element.
- **Output:** nothing. The caller's array is one longer and `items[index]` is `value`.
- **Constraints:** `0 <= index <= items.length`. When `index` equals the length the value goes at the end.
- **Example:**

  ```text
  Input:  const letters = ['a', 'b', 'c'];  insertByHand(letters, 1, 'x');
  Output: letters is now ['a', 'x', 'b', 'c']
  Input:  const empty = [];  insertByHand(empty, 0, 'q');
  Output: empty is now ['q']
  ```

- **Explanation:** `'b'` and `'c'` each move one slot to the right and `'x'` takes slot 1. In an empty array the only valid index is 0, and the value simply becomes the first element.
- **Hints:**
  - **Hint 1:** The array must get longer by one. `push` can do that.
  - **Hint 2:** Slide right starting from the **back**. Starting at the front would overwrite elements that have not moved yet.
  - **Hint 3:** `items.push(value)`; then for `slot` from `items.length - 1` down to `index + 1`, copy `items[slot - 1]` into `items[slot]`; finally `items[index] = value`.
- **Starter code:**

  ```js
  function insertByHand(items, index, value) {
    // TODO: insert value at index by sliding the later elements right, without splice
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Close the Gap

- **Difficulty:** Basic
- **Concepts:** removing by sliding left, copy direction, in place
- **Problem description:** Fill in `removeByHand` so that it removes the element at position `index`, **in place**, and returns it. Slide the later elements one slot to the left yourself, then drop the leftover last slot with `pop`. Do not use `splice` or `shift`.
- **Input:** `items`, an array with at least one element; `index`, the position to remove.
- **Output:** the removed element. The caller's array is one shorter, with the later elements closed up.
- **Constraints:** `0 <= index < items.length`.
- **Example:**

  ```text
  Input:  const letters = ['a', 'b', 'c', 'd'];  removeByHand(letters, 1)
  Output: 'b', and letters is now ['a', 'c', 'd']
  Input:  const one = [5];  removeByHand(one, 0)
  Output: 5, and one is now []
  ```

- **Explanation:** `'c'` and `'d'` each slide one slot left, covering the gap, and the stale duplicate of `'d'` at the end is dropped.
- **Hints:**
  - **Hint 1:** Save the element you are about to overwrite before you overwrite it.
  - **Hint 2:** Slide left starting from the **front** of the gap: copy slot `index + 1` into `index`, then `index + 2` into `index + 1`, and so on.
  - **Hint 3:** Loop `slot` from `index` while `slot < items.length - 1`, copying `items[slot + 1]` into `items[slot]`; then `items.pop()`.
- **Starter code:**

  ```js
  function removeByHand(items, index) {
    // TODO: remove and return the element at index without splice or shift
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Mirror the Left Half

- **Difficulty:** Basic
- **Concepts:** index arithmetic, mirrored slots, in-place overwrite
- **Problem description:** Fill in `mirrorLeftHalf` so that it overwrites the right half of the array with a mirror image of the left half, **in place**, so that the array reads the same from both ends. The slot at `index` is mirrored by the slot at `length - 1 - index`. For an odd length the middle element stays. The function returns nothing.
- **Input:** `items`, an array (possibly empty).
- **Output:** nothing. The caller's array is mirrored.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const six = [1, 2, 3, 4, 5, 6];  mirrorLeftHalf(six);
  Output: six is now [1, 2, 3, 3, 2, 1]
  Input:  const five = [1, 2, 3, 4, 5];  mirrorLeftHalf(five);
  Output: five is now [1, 2, 3, 2, 1]
  ```

- **Explanation:** In the six-element array, slot 5 receives slot 0, slot 4 receives slot 1 and slot 3 receives slot 2. In the five-element array the middle 3 stays and slots 3 and 4 receive slots 1 and 0.
- **Hints:**
  - **Hint 1:** Decide how many slots are in the left half: half of the length, rounded down.
  - **Hint 2:** For each index in the left half, the target slot is `items.length - 1 - index`.
  - **Hint 3:** `for (let index = 0; index < Math.floor(items.length / 2); index++)`, and assign `items[items.length - 1 - index] = items[index]`.
- **Starter code:**

  ```js
  function mirrorLeftHalf(items) {
    // TODO: overwrite the right half with the mirror of the left half
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Append All

- **Difficulty:** Basic
- **Concepts:** growing an array inside a loop, fixing the loop's end first, aliasing
- **Problem description:** Fill in `appendAll` so that it adds every element of `extra` to the end of `target`, **in place**, using a loop and `push`. The function returns nothing. Be careful: the caller may pass the **same array** as both arguments, in which case the array should end up holding its original elements twice. A loop that keeps testing `extra.length` would then chase its own tail forever.
- **Input:** `target`, the array to extend; `extra`, the array to read from (possibly the very same array).
- **Output:** nothing. The caller's `target` has the elements of `extra` appended, in order.
- **Constraints:** do not use `concat` or the spread syntax. Read `extra` as it was when the call began.
- **Example:**

  ```text
  Input:  const list = [1, 2];  appendAll(list, [3, 4]);
  Output: list is now [1, 2, 3, 4]
  Input:  const twin = [1, 2];  appendAll(twin, twin);
  Output: twin is now [1, 2, 1, 2]
  ```

- **Explanation:** In the second call both names refer to one array. Only the two elements that were there when the call began are appended, so the result has four elements.
- **Hints:**
  - **Hint 1:** What happens to `extra.length` while you push into the same array?
  - **Hint 2:** Store the length in a variable before the loop starts, and use that variable in the loop test.
  - **Hint 3:** `const count = extra.length;` then `for (let index = 0; index < count; index++) { target.push(extra[index]); }`.
- **Starter code:**

  ```js
  function appendAll(target, extra) {
    // TODO: push every element of extra onto target, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Move Item

- **Difficulty:** Basic
- **Concepts:** remove and insert inside one array, `splice`, in place
- **Problem description:** Fill in `moveItem` so that the element at `fromIndex` is taken out of the array and put back so that it ends up at `toIndex` in the **final** array, **in place**. The other elements keep their relative order. This is what dragging an item to a new position in a playlist does. The function returns nothing.
- **Input:** `items`, an array; `fromIndex`, where the element is now; `toIndex`, where it must be afterwards.
- **Output:** nothing. The caller's array has the same elements with one of them moved.
- **Constraints:** `0 <= fromIndex < items.length` and `0 <= toIndex < items.length`.
- **Example:**

  ```text
  Input:  const songs = ['a', 'b', 'c', 'd'];  moveItem(songs, 0, 2);
  Output: songs is now ['b', 'c', 'a', 'd']
  Input:  const other = ['a', 'b', 'c', 'd'];  moveItem(other, 3, 0);
  Output: other is now ['d', 'a', 'b', 'c']
  ```

- **Explanation:** In the first call `'a'` is removed, leaving `['b', 'c', 'd']`, then inserted so that it sits at index 2 of the final array. In the second `'d'` moves to the front.
- **Hints:**
  - **Hint 1:** Two steps: remove the element, then insert it again.
  - **Hint 2:** `splice(fromIndex, 1)` returns an array holding the removed element. `splice(toIndex, 0, element)` inserts.
  - **Hint 3:** Remove first, then insert at `toIndex`: the removal has already happened, so `toIndex` refers to the final array.
- **Starter code:**

  ```js
  function moveItem(items, fromIndex, toIndex) {
    // TODO: move the element at fromIndex so that it ends at toIndex, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Swap the Halves

- **Difficulty:** Basic
- **Concepts:** index arithmetic with an offset, swap in place, odd lengths
- **Problem description:** Fill in `swapTheHalves` so that the first half of the array and the second half trade places, **in place**, keeping each half's inner order. For an odd length the middle element stays where it is. The function returns nothing.
- **Input:** `items`, an array (possibly empty).
- **Output:** nothing. The caller's array has its halves exchanged.
- **Constraints:** none beyond being an array.
- **Example:**

  ```text
  Input:  const four = [1, 2, 3, 4];  swapTheHalves(four);
  Output: four is now [3, 4, 1, 2]
  Input:  const five = [1, 2, 3, 4, 5];  swapTheHalves(five);
  Output: five is now [4, 5, 3, 1, 2]
  ```

- **Explanation:** For four elements, slots 0 and 1 trade with slots 2 and 3. For five, the halves are `[1, 2]` and `[4, 5]`; the 3 in the middle stays.
- **Hints:**
  - **Hint 1:** The left half has `Math.floor(length / 2)` slots. Each left slot has a partner a fixed distance to its right.
  - **Hint 2:** That distance is `length - half`: 2 for four elements, 3 for five.
  - **Hint 3:** For each `index` below `half`, swap `items[index]` with `items[index + offset]` using a spare variable.
- **Starter code:**

  ```js
  function swapTheHalves(items) {
    // TODO: exchange the first half with the second half, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Safe Swap

- **Difficulty:** Basic
- **Concepts:** validating indexes before changing an array, edge cases
- **Problem description:** Fill in `safeSwap` so that it swaps the elements at two indexes, **in place**, but only when both indexes are valid. A valid index is a whole number from 0 to `length - 1`. If either index is invalid (negative, too large, fractional or not a number), the array must stay completely unchanged. The function returns `true` when the indexes were valid and `false` otherwise. Equal valid indexes count as valid.
- **Input:** `items`, an array; `firstIndex` and `secondIndex`, any values.
- **Output:** `true` if the swap was done (possibly trading a slot with itself), `false` if nothing was done.
- **Constraints:** `Number.isInteger(value)` is `true` for whole numbers and `false` for fractions and for anything that is not a number.
- **Example:**

  ```text
  Input:  const a = ['a', 'b', 'c'];  safeSwap(a, 0, 2)
  Output: true, and a is now ['c', 'b', 'a']
  Input:  const b = ['a', 'b'];  safeSwap(b, 0, 5)
  Output: false, and b is still ['a', 'b']
  Input:  const c = ['a', 'b'];  safeSwap(c, 0.5, 1)
  Output: false, and c is still ['a', 'b']
  ```

- **Explanation:** In the second call index 5 does not exist; the third uses a fraction. Reading `items[5]` would not even cause an error (it gives `undefined`), so without a check a swap would silently write `undefined` into the array.
- **Hints:**
  - **Hint 1:** Check **before** you change anything.
  - **Hint 2:** An index is valid when it is a whole number, at least 0, and less than `items.length`. A small helper function keeps the check readable.
  - **Hint 3:** `if (!isValidIndex(first) || !isValidIndex(second)) { return false; }`, then the spare-variable swap, then `return true;`.
- **Starter code:**

  ```js
  function safeSwap(items, firstIndex, secondIndex) {
    // TODO: swap only when both indexes are valid; return true or false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Matching Start

- **Difficulty:** Basic
- **Concepts:** walking two arrays with one index, early exit, different lengths
- **Problem description:** Fill in `matchingStartLength` so that it returns how many elements at the **start** of the two arrays are equal, comparing `first[0]` with `second[0]`, then `first[1]` with `second[1]`, and so on with `===`. Stop at the first difference, or when the shorter array runs out. This is how a program finds the shared beginning of two lists, for example two file paths split into pieces.
- **Input:** `first` and `second`, arrays (possibly empty, possibly of different lengths).
- **Output:** the number of leading positions that match.
- **Constraints:** neither array may change.
- **Example:**

  ```text
  Input:  matchingStartLength([1, 2, 3, 9], [1, 2, 3, 4, 5])
  Output: 3
  Input:  matchingStartLength([5, 6], [7, 6])
  Output: 0
  Input:  matchingStartLength([], [1])
  Output: 0
  ```

- **Explanation:** In the first call the first three positions agree and the fourth differs (9 against 4). In the second the very first position differs, even though the second positions agree.
- **Hints:**
  - **Hint 1:** One index can address both arrays at once.
  - **Hint 2:** The index must stay inside the **shorter** array, and the walk must stop at the first mismatch.
  - **Hint 3:** Work out `shorter`, then `while (count < shorter && first[count] === second[count]) { count = count + 1; }`.
- **Starter code:**

  ```js
  function matchingStartLength(first, second) {
    // TODO: count how many leading elements are equal in both arrays
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Rotate Into a New Array

- **Difficulty:** Intermediate
- **Concepts:** modulo index arithmetic, wrapping around, new array
- **Problem description:** Fill in `rotatedCopy` so that it returns a **new** array in which every element has moved `steps` places to the **right**, with the elements that fall off the end wrapping around to the front. The element at index `i` lands at index `(i + steps) % length`. The input must not change. `steps` may be larger than the length.
- **Input:** `items`, an array (possibly empty); `steps`, a whole number.
- **Output:** a new rotated array of the same length.
- **Constraints:** `steps >= 0`. Do not use `slice`, `concat` or `splice`: compute each destination index.
- **Example:**

  ```text
  Input:  rotatedCopy([1, 2, 3, 4, 5], 2)
  Output: [4, 5, 1, 2, 3]
  Input:  rotatedCopy([1, 2, 3], 7)
  Output: [3, 1, 2]
  Input:  rotatedCopy([], 4)
  Output: []
  ```

- **Explanation:** In the first call 4 and 5 wrap to the front. Seven steps on three elements is the same as `7 % 3 = 1` step, which moves 3 to the front. An empty array has nothing to rotate (and `% 0` must never be evaluated).
- **Hints:**
  - **Hint 1:** The `%` operator gives the remainder, which wraps an index back to the start once it passes the end.
  - **Hint 2:** Start from a result array of the right length (`new Array(length).fill(null)`) and write each element into its destination slot.
  - **Hint 3:** For each `index`, assign `result[(index + steps) % length] = items[index]`.
- **Starter code:**

  ```js
  function rotatedCopy(items, steps) {
    // TODO: return a new array rotated right by steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Reverse in Groups

- **Difficulty:** Intermediate
- **Concepts:** reversing consecutive blocks in place, clamping the last block
- **Problem description:** Fill in `reverseInGroups` so that it reverses each consecutive block of `groupSize` elements **in place**: slots 0 to `groupSize - 1`, then the next block, and so on. If the last block is shorter, it is reversed too. The function returns nothing.
- **Input:** `items`, an array (possibly empty); `groupSize`, the block length.
- **Output:** nothing. The caller's array has every block reversed.
- **Constraints:** `groupSize >= 1`, a whole number, possibly larger than the array.
- **Example:**

  ```text
  Input:  const items = [1, 2, 3, 4, 5, 6, 7];  reverseInGroups(items, 3);
  Output: items is now [3, 2, 1, 6, 5, 4, 7]
  Input:  const small = [1, 2, 3];  reverseInGroups(small, 10);
  Output: small is now [3, 2, 1]
  ```

- **Explanation:** The blocks are `[1, 2, 3]`, `[4, 5, 6]` and `[7]`; a single element reversed is itself. With a group size larger than the array, the whole array is one short block.
- **Hints:**
  - **Hint 1:** An outer loop that jumps by `groupSize` finds where each block starts.
  - **Hint 2:** A block runs from `start` to `start + groupSize - 1`, but its end must not pass the last index. Reverse it with a left index and a right index moving inwards.
  - **Hint 3:** `for (let start = 0; start < items.length; start += groupSize)`, clamp `right` to `items.length - 1`, then swap while `left < right`.
- **Starter code:**

  ```js
  function reverseInGroups(items, groupSize) {
    // TODO: reverse every block of groupSize elements, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Pack the Seats

- **Difficulty:** Intermediate
- **Concepts:** read index and write index, keeping the order, filling the tail
- **Problem description:** A theatre row has empty seats shown as `''` between the occupied ones. Fill in `packTheSeats` so that every non-empty name moves to the front of the row, in the same order, and the freed slots at the end become `''`, **in place**. It returns how many seats are occupied. Do this in a single pass with a read index and a write index, not with repeated `splice`.
- **Input:** `seats`, an array of strings (possibly empty). A seat is empty when its value is `''`.
- **Output:** the number of occupied seats. The caller's array is packed and has its original length.
- **Constraints:** the order of the occupied seats must be kept.
- **Example:**

  ```text
  Input:  const row = ['a', '', 'b', '', 'c'];  packTheSeats(row)
  Output: 3, and row is now ['a', 'b', 'c', '', '']
  Input:  const empty = ['', ''];  packTheSeats(empty)
  Output: 0, and empty is still ['', '']
  ```

- **Explanation:** The three names move left over the gaps, and the last two slots, which hold leftovers, are blanked.
- **Hints:**
  - **Hint 1:** One index visits every slot. A second index remembers where the next occupied name belongs.
  - **Hint 2:** Copy an occupied name to the write slot and advance the write index. Skip empty seats without advancing it.
  - **Hint 3:** After the loop, `seats.fill('', writeIndex)` blanks everything from the write index to the end.
- **Starter code:**

  ```js
  function packTheSeats(seats) {
    // TODO: move non-empty seats to the front in order, blank the rest, return the count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Keep Every Second In Place

- **Difficulty:** Intermediate
- **Concepts:** stepping read index, write index, truncating with `length`
- **Problem description:** Problem 03 built a **new** array of the elements at even indexes. Now do it **in place**: fill in `keepEverySecondInPlace` so that the caller's array ends up holding only the elements that were at indexes 0, 2, 4, and so on, in order. The read index steps by 2, the write index steps by 1, and `length` cuts the leftovers. The function returns nothing.
- **Input:** `items`, an array (possibly empty).
- **Output:** nothing. The caller's array is shorter: about half its original length (rounded up).
- **Constraints:** do not create a second array.
- **Example:**

  ```text
  Input:  const items = [10, 20, 30, 40, 50];  keepEverySecondInPlace(items);
  Output: items is now [10, 30, 50]
  Input:  const letters = ['a', 'b', 'c', 'd'];  keepEverySecondInPlace(letters);
  Output: letters is now ['a', 'c']
  ```

- **Explanation:** 10, 30 and 50 are copied into slots 0, 1 and 2; the array is then cut to length 3.
- **Hints:**
  - **Hint 1:** The element to keep next is always at or ahead of the slot it is copied into, so copying forward never destroys an unread element.
  - **Hint 2:** `readIndex` goes up by 2, `writeIndex` goes up by 1 each time something is copied.
  - **Hint 3:** After the loop, set `items.length = writeIndex`.
- **Starter code:**

  ```js
  function keepEverySecondInPlace(items) {
    // TODO: keep only the elements at even indexes, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Squeeze Repeats

- **Difficulty:** Intermediate
- **Concepts:** read and write index, comparing with the last kept element, truncation
- **Problem description:** Fill in `squeezeRepeats` so that every run of equal neighbours collapses to a single element, **in place**: `[1, 1, 2, 2, 2, 3, 1, 1]` becomes `[1, 2, 3, 1]`. Equal values that are **not** neighbours are all kept. The function returns the new length, and the caller's array is cut to that length.
- **Input:** `items`, an array of numbers or strings (possibly empty).
- **Output:** the new length. The caller's array holds the squeezed sequence.
- **Constraints:** one pass, no `splice`, no second array.
- **Example:**

  ```text
  Input:  const items = [1, 1, 2, 2, 2, 3, 1, 1];  squeezeRepeats(items)
  Output: 4, and items is now [1, 2, 3, 1]
  Input:  const same = [7, 7, 7];  squeezeRepeats(same)
  Output: 1, and same is now [7]
  ```

- **Explanation:** Each run keeps its first element: `1`, `2`, `3`, and the final `1`, which is a different run from the first one.
- **Hints:**
  - **Hint 1:** The last element you kept is at `writeIndex - 1`.
  - **Hint 2:** Keep an element when nothing has been kept yet, or when it differs from the last kept element.
  - **Hint 3:** `if (writeIndex === 0 || items[readIndex] !== items[writeIndex - 1])`: copy it, advance `writeIndex`. Finally `items.length = writeIndex`.
- **Starter code:**

  ```js
  function squeezeRepeats(items) {
    // TODO: collapse runs of equal neighbours in place; return the new length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Partition Around a Pivot

- **Difficulty:** Intermediate
- **Concepts:** partitioning in place, swapping from both ends, returning a boundary
- **Problem description:** Fill in `partitionAroundPivot` so that it rearranges the array **in place** into two groups: first every number **smaller than** `pivot`, then every number that is **at least** `pivot`. The order inside each group does not matter. It returns the boundary: the index where the second group starts, which equals how many numbers are smaller than `pivot`. Walk with two indexes, one at each end, and swap instead of sliding.
- **Input:** `numbers`, an array of numbers (possibly empty); `pivot`, a number.
- **Output:** the boundary index. The caller's array is partitioned.
- **Constraints:** one pass, no second array, no `splice`. The same elements must remain (only their order changes).
- **Example:**

  ```text
  Input:  const nums = [5, 1, 8, 3, 9, 2];  partitionAroundPivot(nums, 5)
  Output: 3, and nums could be [2, 1, 3, 9, 8, 5]: the first 3 slots are below 5, the rest are 5 or more
  Input:  const same = [4, 4, 4];  partitionAroundPivot(same, 4)
  Output: 0, because nothing is smaller than 4
  ```

- **Explanation:** 1, 2 and 3 are the numbers below 5, so the boundary is 3. Any arrangement with those three first (in any order) is accepted. A test must check the groups, not one exact order.
- **Hints:**
  - **Hint 1:** Keep `left` at the front and `right` at the back. Everything before `left` is already known to be small; everything after `right` is already known to be large.
  - **Hint 2:** If `numbers[left]` is small, it is in the right group: move `left` forward. Otherwise swap it with `numbers[right]` and move `right` back (the swapped-in element has not been checked yet).
  - **Hint 3:** Repeat while `left <= right`. The answer is `left` at the end.
- **Starter code:**

  ```js
  function partitionAroundPivot(numbers, pivot) {
    // TODO: put numbers smaller than pivot first, in place; return the boundary index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Merge Without Repeats

- **Difficulty:** Intermediate
- **Concepts:** one index per array, handling ties, new array
- **Problem description:** Two lists of ticket numbers are each in strictly increasing order. Fill in `mergeWithoutRepeats` so that it returns a **new** array, in increasing order, containing every number that appears in either list, **once** (a number in both lists appears once). Walk both arrays with one index each, always taking the smaller front number, and move both indexes when the two front numbers are equal. When one list runs out, copy the rest of the other.
- **Input:** `first` and `second`, arrays of numbers, each strictly increasing (possibly empty).
- **Output:** a new increasing array without repeats.
- **Constraints:** do not sort and do not use `includes`. Neither input may change.
- **Example:**

  ```text
  Input:  mergeWithoutRepeats([1, 2, 4], [2, 3, 4, 5])
  Output: [1, 2, 3, 4, 5]
  Input:  mergeWithoutRepeats([], [1])
  Output: [1]
  ```

- **Explanation:** 1 comes from the first list; 2 is in both, so one copy is taken and both indexes move; then 3, then 4 (in both), then 5, which is what remains of the second list.
- **Hints:**
  - **Hint 1:** Three cases when comparing `first[a]` with `second[b]`: smaller, larger, equal.
  - **Hint 2:** Take the smaller one and move only its index; if equal, take one copy and move both indexes.
  - **Hint 3:** After the main loop (`a < first.length && b < second.length`), two more loops copy whichever list still has elements.
- **Starter code:**

  ```js
  function mergeWithoutRepeats(first, second) {
    // TODO: merge two increasing arrays into one increasing array without repeats
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Serve in Batches

- **Difficulty:** Intermediate
- **Concepts:** a head index instead of `shift` or `splice`, counting avoided slides
- **Problem description:** A help desk serves `batchSize` tickets at a time from the front of a queue. Calling `splice(0, batchSize)` on the queue each round would slide all remaining tickets every time. Fill in `serveInBatches` so that it instead keeps a **head index** (where the next batch starts) and copies each batch with `slice`, leaving `tickets` unchanged. Return an object `{ batches, slidesAvoided }`: the list of batches in order, and the total number of elements that `splice(0, ...)` would have slid if it had been used on a copy of the queue.
- **Input:** `tickets`, an array (possibly empty); `batchSize`, how many to serve per round.
- **Output:** `{ batches: [...], slidesAvoided: number }`.
- **Constraints:** `batchSize >= 1`. When `w` tickets are waiting and `s` are served, the `splice` version slides `w - s` elements.
- **Example:**

  ```text
  Input:  serveInBatches([1, 2, 3, 4, 5, 6, 7], 3)
  Output: { batches: [[1, 2, 3], [4, 5, 6], [7]], slidesAvoided: 5 }
  Input:  serveInBatches([], 3)
  Output: { batches: [], slidesAvoided: 0 }
  ```

- **Explanation:** Seven are waiting and 3 are served: 4 would slide. Then 4 wait and 3 are served: 1 would slide. Then 1 waits and 1 is served: 0 would slide. Total 5.
- **Hints:**
  - **Hint 1:** `head` starts at 0 and jumps to the end of each batch. No element ever moves.
  - **Hint 2:** A batch ends at `head + batchSize`, but not past `tickets.length`.
  - **Hint 3:** Per round: `waiting = tickets.length - head`, `served = end - head`, and add `waiting - served` to `slidesAvoided`.
- **Starter code:**

  ```js
  function serveInBatches(tickets, batchSize) {
    // TODO: return { batches, slidesAvoided } without changing tickets
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Running Totals In Place and Back

- **Difficulty:** Intermediate
- **Concepts:** overwriting while reading, direction of traversal, undoing a change
- **Problem description:** Write two functions that change the array they receive. `runningTotalsInPlace` replaces each number with the sum of itself and everything before it. `undoRunningTotals` takes an array of running totals and restores the original numbers, **in place**. Both return nothing. One of the two must walk **backwards**: walking forward in that function would use neighbours that have already been changed back into plain numbers.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** nothing. The caller's array holds the totals (first function) or the restored numbers (second function).
- **Constraints:** no second array.
- **Example:**

  ```text
  Input:  const nums = [3, 1, 4, 1, 5];  runningTotalsInPlace(nums);
  Output: nums is now [3, 4, 8, 9, 14]
  Input:  undoRunningTotals(nums);
  Output: nums is [3, 1, 4, 1, 5] again
  ```

- **Explanation:** 4 = 3 + 1, 8 = 4 + 4, 9 = 8 + 1 and 14 = 9 + 5. To undo, each number is its total minus the total just before it.
- **Hints:**
  - **Hint 1:** In the forward direction each slot needs its neighbour on the left, which is already a total.
  - **Hint 2:** To undo, slot `i` needs `numbers[i - 1]` while it still holds a **total**. Which direction keeps it that way?
  - **Hint 3:** Forward from index 1: `numbers[i] = numbers[i] + numbers[i - 1]`. Backward from the last index down to 1: `numbers[i] = numbers[i] - numbers[i - 1]`.
- **Starter code:**

  ```js
  function runningTotalsInPlace(numbers) {
    // TODO: replace every number with the sum so far, in place
  }

  function undoRunningTotals(numbers) {
    // TODO: turn running totals back into the original numbers, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Splice Versus Compaction

- **Difficulty:** Intermediate
- **Concepts:** counting slides, comparing two removal strategies, first optimization
- **Problem description:** To remove every occurrence of `target` from an array there are two in-place strategies: **backwards with `splice`**, and a **read and write index** (compaction). Fill in `compareRemovalWork` so that it runs both strategies on **copies** of `numbers` and returns how much sliding each one needed: `{ backwards, readWrite }`. For the backwards strategy, count the elements that each `splice` slides (the elements after the removed one at that moment). For the read/write strategy, count the kept elements that are copied into a **different** slot.
- **Input:** `numbers`, an array of numbers (possibly empty); `target`, the number to remove.
- **Output:** an object with the two counts. The input array must not change.
- **Constraints:** work on `numbers.slice()` copies.
- **Example:**

  ```text
  Input:  compareRemovalWork([0, 4, 0, 0, 5, 6, 0], 0)
  Output: { backwards: 7, readWrite: 3 }
  Input:  compareRemovalWork([1, 2, 3], 9)
  Output: { backwards: 0, readWrite: 0 }
  ```

- **Explanation:** Backwards removal of the four zeros slides 0 + 2 + 2 + 3 = 7 elements in total. The compaction moves only the three kept numbers (4, 5 and 6) to new slots. With nothing to remove, neither strategy slides anything.
- **Hints:**
  - **Hint 1:** Count the slides of one `splice(index, 1)` as `array.length - index - 1`, measured **before** the splice.
  - **Hint 2:** In the compaction, a write is a slide only when `readIndex !== writeIndex`.
  - **Hint 3:** Two separate loops on two separate copies, each with its own counter.
- **Starter code:**

  ```js
  function compareRemovalWork(numbers, target) {
    // TODO: return { backwards, readWrite } slide counts for the two strategies
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Rotate Left in Place

- **Difficulty:** Medium
- **Concepts:** rotation by three reversals, modulo, in place
- **Problem description:** Problem 20 moved one element from the front to the back with `shift`, which slides every other element. Repeating it `steps` times would slide about `steps * n` elements. Fill in `rotateLeftInPlace` so that it rotates the array **left** by `steps` places **in place** using only swaps: reverse the first `steps` elements, then reverse the rest, then reverse the whole array. It returns nothing. `steps` may be larger than the length.
- **Input:** `items`, an array (possibly empty); `steps`, a whole number.
- **Output:** nothing. The caller's array is rotated left.
- **Constraints:** `steps >= 0`. No second array, no `shift`, no `splice`. Write a small helper that reverses a range of slots.
- **Example:**

  ```text
  Input:  const days = [1, 2, 3, 4, 5, 6, 7];  rotateLeftInPlace(days, 2);
  Output: days is now [3, 4, 5, 6, 7, 1, 2]
  Input:  const few = [1, 2, 3];  rotateLeftInPlace(few, 7);
  Output: few is now [2, 3, 1]
  ```

- **Explanation:** Rotating left by 2 moves the first two elements to the end. Seven steps on three elements equals `7 % 3 = 1` step.
- **Hints:**
  - **Hint 1:** First reduce `steps` with `%` so it is smaller than the length. Arrays of length 0 or 1 cannot change (and `% 0` is not a number).
  - **Hint 2:** Reverse the block that will move to the back, reverse the block that will move to the front, then reverse everything.
  - **Hint 3:** With `shift = steps % length`: reverse slots `0` to `shift - 1`, then `shift` to `length - 1`, then `0` to `length - 1`.
- **Starter code:**

  ```js
  function rotateLeftInPlace(items, steps) {
    // TODO: rotate left by steps using three range reversals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Reverse the Words In Place

- **Difficulty:** Medium
- **Concepts:** reversing a whole array, then each word, in place
- **Problem description:** A sentence is stored as an array of single characters, with a single `' '` between words. Fill in `reverseWordsInPlace` so that the **words** come out in reverse order while each word keeps its letter order, **in place**: `cat dog` becomes `dog cat`. The trick: reverse the whole array (which reverses the words and also their letters), then reverse each word back. The function returns nothing.
- **Input:** `chars`, an array of one-character strings, with no leading, trailing or doubled spaces (possibly empty).
- **Output:** nothing. The caller's array holds the words in reverse order.
- **Constraints:** no second array. A helper that reverses a range of slots is allowed.
- **Example:**

  ```text
  Input:  const text = 'cat dog'.split('');  reverseWordsInPlace(text);
  Output: text.join('') is 'dog cat'
  Input:  const one = 'hi'.split('');  reverseWordsInPlace(one);
  Output: one.join('') is 'hi'
  ```

- **Explanation:** Reversing all of `cat dog` gives `god tac`. Reversing each word then gives `dog cat`. A single word is reversed twice and comes back unchanged.
- **Hints:**
  - **Hint 1:** Reversing the entire array puts the words in the right order but with backwards letters.
  - **Hint 2:** A word ends just before a space, or at the end of the array. Remember where the current word started.
  - **Hint 3:** Loop `index` up to and including `chars.length`; when `index` is the length or `chars[index] === ' '`, reverse `wordStart` to `index - 1` and set `wordStart = index + 1`.
- **Starter code:**

  ```js
  function reverseWordsInPlace(chars) {
    // TODO: reverse the order of the words in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Merge Into the First Array

- **Difficulty:** Medium
- **Concepts:** merging from the back, spare slots, copy direction
- **Problem description:** The array `first` has `m` numbers in increasing order followed by empty placeholder slots (zeros) to make room for all the numbers of `second`, which is also in increasing order. Fill in `mergeIntoFirst` so that `first` ends up holding all the numbers of both arrays in increasing order, **in place**, without a third array. Fill `first` from the **back**: the largest number goes into the last slot. The function returns nothing.
- **Input:** `first`, an array of length `m + second.length`; `m`, how many real numbers it holds at the front; `second`, an array of numbers.
- **Output:** nothing. The caller's `first` holds the merged result.
- **Constraints:** `first.length === m + second.length`. Both groups of numbers are in increasing order. Do not use `sort`.
- **Example:**

  ```text
  Input:  const first = [1, 3, 5, 0, 0, 0];  mergeIntoFirst(first, 3, [2, 4, 6]);
  Output: first is now [1, 2, 3, 4, 5, 6]
  Input:  const low = [4, 5, 0, 0, 0];  mergeIntoFirst(low, 2, [1, 2, 3]);
  Output: low is now [1, 2, 3, 4, 5]
  ```

- **Explanation:** Filling from the back means the placeholders are overwritten first and no real number is overwritten before it has been placed. Merging from the front would overwrite numbers of `first` that have not been used yet.
- **Hints:**
  - **Hint 1:** Use three indexes: the last real number of `first`, the last number of `second`, and the slot to write.
  - **Hint 2:** Write the larger of the two candidates into the write slot, then move that candidate's index and the write index down.
  - **Hint 3:** Loop while `second` has numbers left (`b >= 0`). When `first`'s real numbers run out, only `second`'s numbers are left to copy. Anything left in `first` is already in place.
- **Starter code:**

  ```js
  function mergeIntoFirst(first, m, second) {
    // TODO: merge second into first from the back, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Negatives, Zeros, Positives

- **Difficulty:** Medium
- **Concepts:** three-way partition in one pass, three indexes, in place
- **Problem description:** Fill in `threeWaySplit` so that it rearranges the array **in place** into three zones: all negative numbers, then all zeros, then all positive numbers. The order inside each zone does not matter. Use a single pass with three indexes: `low` (end of the negative zone), `mid` (the next number to examine) and `high` (start of the positive zone, counting from the back). It returns nothing.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** nothing. The caller's array is split into the three zones.
- **Constraints:** one pass, no second array, no `sort`. The same numbers must remain.
- **Example:**

  ```text
  Input:  const nums = [2, 0, -1, 1, -3];  threeWaySplit(nums);
  Output: nums could be [-3, -1, 0, 1, 2]: negatives, then the zero, then positives
  Input:  const zeros = [0, 0];  threeWaySplit(zeros);
  Output: zeros is still [0, 0]
  ```

- **Explanation:** Any arrangement with `-1` and `-3` first (either order), then `0`, then `1` and `2` (either order) is correct. A test should check the zones, not one exact order.
- **Hints:**
  - **Hint 1:** Keep `low = 0`, `mid = 0`, `high = length - 1`. Slots before `low` are negative, slots from `low` to `mid - 1` are zeros, slots after `high` are positive, and `mid` to `high` is unchecked.
  - **Hint 2:** Look at `numbers[mid]`: negative means swap it with `numbers[low]` and move both `low` and `mid`; zero means just move `mid`; positive means swap it with `numbers[high]` and move only `high`.
  - **Hint 3:** Repeat while `mid <= high`. After swapping with `high`, the number that arrived at `mid` is unchecked, so `mid` stays.
- **Starter code:**

  ```js
  function threeWaySplit(numbers) {
    // TODO: negatives first, then zeros, then positives, in one pass, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Duplicate the Zeros

- **Difficulty:** Medium
- **Concepts:** growing in place from the back, truncation, two indexes with a virtual end
- **Problem description:** Fill in `duplicateZeros` so that every `0` in the array is written **twice**, and the elements after it slide right to make room, **in place**. The array keeps its length, so elements pushed beyond the end are dropped. It returns nothing. Sliding right from the front would overwrite elements before they move, so work from the back, treating the array as if it were long enough for all the duplicates.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** nothing. The caller's array holds the first `length` elements of the expanded sequence.
- **Constraints:** no second array; do not change the array's length.
- **Example:**

  ```text
  Input:  const nums = [1, 0, 2, 3, 0, 4, 5, 0];  duplicateZeros(nums);
  Output: nums is now [1, 0, 0, 2, 3, 0, 0, 4]
  Input:  const flat = [1, 2, 3];  duplicateZeros(flat);
  Output: flat is still [1, 2, 3]
  ```

- **Explanation:** The expanded sequence is `1, 0, 0, 2, 3, 0, 0, 4, 5, 0, 0`; only the first eight values fit. The last original `0` and the `5` are pushed off the end.
- **Hints:**
  - **Hint 1:** Count the zeros first. The expanded sequence would be `length + zeros` long.
  - **Hint 2:** Walk `read` from the last real index down to 0, with a `write` index that starts at `length + zeros - 1`. Only write when `write < length`.
  - **Hint 3:** Per element: copy it to `write` (if in range) and decrement `write`. If it was a 0, write a second 0 (if in range) and decrement `write` again.
- **Starter code:**

  ```js
  function duplicateZeros(numbers) {
    // TODO: write every zero twice, sliding the rest right; drop what falls off the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Allow Two Copies

- **Difficulty:** Medium
- **Concepts:** read and write index, comparing with the slot two behind the write index, truncation
- **Problem description:** An array of numbers is in increasing order, so equal numbers sit side by side. Fill in `keepAtMostTwo` so that every value appears **at most twice**: extra copies are removed, **in place**. It returns the new length, and the caller's array is cut to that length. Do one pass with a read index and a write index.
- **Input:** `numbers`, an array of numbers in non-decreasing order (possibly empty).
- **Output:** the new length. The caller's array holds the kept numbers, still in order.
- **Constraints:** no second array, no `splice`.
- **Example:**

  ```text
  Input:  const nums = [1, 1, 1, 2, 2, 3];  keepAtMostTwo(nums)
  Output: 5, and nums is now [1, 1, 2, 2, 3]
  Input:  const fours = [4, 4, 4, 4];  keepAtMostTwo(fours)
  Output: 2, and fours is now [4, 4]
  ```

- **Explanation:** The third `1` is dropped. Both `2`s and the single `3` stay. Four `4`s shrink to two.
- **Hints:**
  - **Hint 1:** The kept part is `numbers[0 .. writeIndex - 1]`. Because the input is in order, a third copy of a value would be equal to the element two slots before the write position.
  - **Hint 2:** Keep the first two elements always. After that, keep a number only if it differs from `numbers[writeIndex - 2]`.
  - **Hint 3:** `if (writeIndex < 2 || numbers[readIndex] !== numbers[writeIndex - 2])`: copy and advance. Finally cut with `numbers.length = writeIndex`.
- **Starter code:**

  ```js
  function keepAtMostTwo(numbers) {
    // TODO: allow each value at most twice, in place; return the new length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Undo the Swaps

- **Difficulty:** Medium
- **Concepts:** undoing a log of in-place changes, traversing the log backwards
- **Problem description:** A program changed an array by performing a list of swaps, one after the other. Each entry of `swaps` is a pair `[i, j]` meaning "swap the slots `i` and `j`". Fill in `undoSwaps` so that it restores the array to the way it was before the swaps, **in place**, using the same list. The key idea: undo the **last** swap first. The function returns nothing and must not change the list.
- **Input:** `items`, the array **after** all the swaps were applied; `swaps`, the list of `[i, j]` pairs in the order they were applied.
- **Output:** nothing. The caller's `items` is back to its original order.
- **Constraints:** every index in `swaps` is a valid index of `items`. Do not change `swaps`.
- **Example:**

  ```text
  Original: ['a', 'b', 'c', 'd']   swaps: [[0, 1], [1, 2], [0, 3]]
  After applying them in order: ['d', 'c', 'a', 'b']
  Input:  undoSwaps(['d', 'c', 'a', 'b'], [[0, 1], [1, 2], [0, 3]])
  Output: the array is back to ['a', 'b', 'c', 'd']
  ```

- **Explanation:** A swap undoes itself when repeated. But the swaps do not commute (the order matters), so they must be undone in the **reverse** order: `[0, 3]`, then `[1, 2]`, then `[0, 1]`.
- **Hints:**
  - **Hint 1:** Think of taking off socks and shoes: whatever you did last, you undo first.
  - **Hint 2:** Walk the list from its last entry to its first.
  - **Hint 3:** For each pair, read both indexes (`swaps[k][0]` and `swaps[k][1]`) and swap those two slots with a spare variable.
- **Starter code:**

  ```js
  function undoSwaps(items, swaps) {
    // TODO: undo the swaps, last one first, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Insert a Block

- **Difficulty:** Medium
- **Concepts:** one slide for many insertions, copy direction, in place
- **Problem description:** Calling `insertByHand` from problem 23 once per element of a block would slide the tail of the array once **per element**. Fill in `insertBlock` so that it inserts all of `block` at `index` **in place**, sliding the elements from `index` onwards to the right **once**, by `block.length` places. Grow the array first, slide from the back, then write the block into the gap. Do not use `splice`, `concat` or the spread syntax. The function returns nothing.
- **Input:** `items`, an array; `index`, where the block must start; `block`, an array of the elements to insert (possibly empty).
- **Output:** nothing. The caller's array holds the block starting at `index`, followed by the elements that used to be there.
- **Constraints:** `0 <= index <= items.length`. `block` is a different array from `items`.
- **Example:**

  ```text
  Input:  const nums = [1, 2, 3, 4];  insertBlock(nums, 2, ['a', 'b']);
  Output: nums is now [1, 2, 'a', 'b', 3, 4]
  Input:  const few = [1, 2];  insertBlock(few, 2, [3, 4, 5]);
  Output: few is now [1, 2, 3, 4, 5]
  ```

- **Explanation:** In the first call `3` and `4` each slide two places to the right, and `'a'` and `'b'` fill the gap. Inserting at the end slides nothing.
- **Hints:**
  - **Hint 1:** Remember the original length before the array grows. Make room by pushing `block.length` placeholders.
  - **Hint 2:** Slide from the back: slot `slot` moves to `slot + block.length`, for `slot` from the old last index down to `index`.
  - **Hint 3:** Finish with a loop writing `block[k]` into `items[index + k]`.
- **Starter code:**

  ```js
  function insertBlock(items, index, block) {
    // TODO: insert block at index, sliding the tail once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Delete a Range

- **Difficulty:** Medium
- **Concepts:** one slide for many removals, copy direction, truncation
- **Problem description:** Removing `count` elements one at a time with `splice(start, 1)` slides the tail `count` times. Fill in `deleteRange` so that it removes `count` consecutive elements starting at `start`, **in place**, sliding the tail left **once** by `count` places, and then cutting the array with `length`. It returns a new array holding the removed elements in order. Do not use `splice` or `shift`.
- **Input:** `items`, an array; `start`, the first index to remove; `count`, how many elements to remove (possibly 0).
- **Output:** an array of the removed elements. The caller's array is shorter by `count`.
- **Constraints:** `0 <= start` and `start + count <= items.length`.
- **Example:**

  ```text
  Input:  const nums = [1, 2, 3, 4, 5, 6];  deleteRange(nums, 1, 3)
  Output: [2, 3, 4], and nums is now [1, 5, 6]
  Input:  const keep = [1, 2, 3];  deleteRange(keep, 1, 0)
  Output: [], and keep is still [1, 2, 3]
  ```

- **Explanation:** The elements at indexes 1, 2 and 3 leave. `5` and `6` (indexes 4 and 5) each slide three slots left, to indexes 1 and 2, and the array is cut to length 3. An empty range (`count` 0) removes nothing.
- **Hints:**
  - **Hint 1:** Copy the elements to be removed into a result array first, before they are overwritten.
  - **Hint 2:** The element at `slot` moves to `slot - count`, for `slot` from `start + count` up to the last index, walking from the front.
  - **Hint 3:** Afterwards set `items.length = items.length - count`.
- **Starter code:**

  ```js
  function deleteRange(items, start, count) {
    // TODO: remove count elements from start, sliding the tail once; return them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Best on the Right

- **Difficulty:** Medium
- **Concepts:** backward traversal with a running best, overwriting while reading, in place
- **Problem description:** Fill in `bestOnTheRight` so that every element is replaced by the **greatest element to its right**, **in place**. The last element has nothing to its right, so it becomes `-1`. Walk the array **backwards**, remembering the greatest number seen so far, and save each element's old value before you overwrite it (you still need it to update the running best). The function returns nothing.
- **Input:** `numbers`, an array of positive whole numbers (possibly empty).
- **Output:** nothing. The caller's array holds, at each index, the greatest number that used to be to the right of it.
- **Constraints:** all numbers are at least 1, so `-1` can never be confused with a real value. No second array.
- **Example:**

  ```text
  Input:  const nums = [17, 18, 5, 4, 6, 1];  bestOnTheRight(nums);
  Output: nums is now [18, 6, 6, 6, 1, -1]
  Input:  const one = [400];  bestOnTheRight(one);
  Output: one is now [-1]
  ```

- **Explanation:** To the right of `17` the greatest number is 18; to the right of `18` it is 6; and so on. The last slot has no right neighbour.
- **Hints:**
  - **Hint 1:** A forward walk would need the maximum of everything to the right at every step. Which direction lets you keep that maximum as you go?
  - **Hint 2:** Start with `best = -1`. At each index (from the back), the new value of the slot is `best`; then `best` may grow to the old value of the slot.
  - **Hint 3:** `const current = numbers[index]; numbers[index] = best; if (current > best) { best = current; }`.
- **Starter code:**

  ```js
  function bestOnTheRight(numbers) {
    // TODO: replace each element by the greatest element to its right, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line when you can do it without looking anything up.

- [ ] I can write forward, backward and step-by-2 loops and name each loop's last index.
- [ ] I can swap two slots, fill a range and cut an array with `length`.
- [ ] I can say for any function whether it changes its argument or returns a new array, and test it accordingly.
- [ ] I can state how many elements `pop`, `shift`, `unshift` and `splice` slide, and spot a hidden `shift` inside a loop.
- [ ] I can remove elements while walking in at least two safe ways.
- [ ] I can choose the copy direction when sliding elements left or right.
- [ ] I can rotate, partition and merge arrays and explain the cost of my solution.

## Solutions and Explanations

### Solution 01: Label the Seats

```js
const assert = require('node:assert/strict');

function labelSeats(names) {
  const labels = [];
  for (let index = 0; index < names.length; index++) {
    labels.push(index + ': ' + names[index]);
  }
  return labels;
}

assert.deepEqual(labelSeats(['Ana', 'Ben', 'Cy']), ['0: Ana', '1: Ben', '2: Cy']);
assert.deepEqual(labelSeats([]), []);
const single = ['Zed'];
assert.deepEqual(labelSeats(single), ['0: Zed']); // additional test
assert.deepEqual(single, ['Zed']); // the input is untouched
console.log('Solution 01: all tests passed');
```

**Approach:** The label needs two facts about each slot, its position and its value, so an index loop is the right shape (`for...of` would not give the position). The function **builds a new array**: it only reads `names`, and everything it learns goes into `labels`.

**Dry run:** the call `labelSeats(['Ana', 'Ben', 'Cy'])`, step by step.

| Step | `index` | `names[index]` | `labels` afterwards |
|---|---|---|---|
| start | | | `[]` |
| 1 | 0 | `'Ana'` | `['0: Ana']` |
| 2 | 1 | `'Ben'` | `['0: Ana', '1: Ben']` |
| 3 | 2 | `'Cy'` | `['0: Ana', '1: Ben', '2: Cy']` |
| end | 3 | loop stops (`3 < 3` is false) | same |

**Time complexity:** O(n), where n is the number of names: one visit and one `push` per name.

**Space complexity:** O(1) auxiliary besides the returned array, which holds n labels (O(n) total with the output).

**Edge cases:** An empty array never enters the loop and returns `[]`. The input is only read, so it is unchanged.

**Additional test:** `labelSeats(['Zed'])` returns `['0: Zed']` (also asserted in the code above).

### Solution 02: Last to First

```js
const assert = require('node:assert/strict');

function lastToFirst(names) {
  let text = '';
  for (let index = names.length - 1; index >= 0; index--) {
    text = text + names[index];
    if (index > 0) {
      text = text + ', ';
    }
  }
  return text;
}

assert.equal(lastToFirst(['Ana', 'Ben', 'Cy']), 'Cy, Ben, Ana');
assert.equal(lastToFirst(['Zed']), 'Zed');
assert.equal(lastToFirst([]), '');
assert.equal(lastToFirst(['a', '', 'c']), 'c, , a'); // additional test: an empty name is still a name
console.log('Solution 02: all tests passed');
```

**Approach:** Start at the last index, `length - 1`, and count down while `index >= 0`. Each pass appends the name, and appends the separator only while `index > 0`, because the name at index 0 is the **last one written** and nothing follows it. Deciding the separator by position (not by "is `text` empty") also works when a name is an empty string.

**Dry run:** the call `lastToFirst(['Ana', 'Ben', 'Cy'])`, step by step.

| Step | `index` | `names[index]` | Separator added? | `text` afterwards |
|---|---|---|---|---|
| start | 2 | | | `''` |
| 1 | 2 | `'Cy'` | yes (`2 > 0`) | `'Cy, '` |
| 2 | 1 | `'Ben'` | yes (`1 > 0`) | `'Cy, Ben, '` |
| 3 | 0 | `'Ana'` | no (`0 > 0` is false) | `'Cy, Ben, Ana'` |
| end | -1 | loop stops | | `'Cy, Ben, Ana'` |

**Time complexity:** O(n), where n is the number of names (each is appended once; string building cost also grows with total characters).

**Space complexity:** O(1) auxiliary beyond the result string.

**Edge cases:** For an empty array `index` starts at -1, so the loop never runs and the result is `''`. A single name gets no separator.

**Additional test:** `lastToFirst(['a', '', 'c'])` returns `'c, , a'` (also asserted in the code above).

### Solution 03: Every Second Item

```js
const assert = require('node:assert/strict');

function everySecondItem(items) {
  const picked = [];
  for (let index = 0; index < items.length; index += 2) {
    picked.push(items[index]);
  }
  return picked;
}

assert.deepEqual(everySecondItem([10, 20, 30, 40, 50]), [10, 30, 50]);
assert.deepEqual(everySecondItem(['a', 'b']), ['a']);
assert.deepEqual(everySecondItem([]), []);
const four = [1, 2, 3, 4]; // additional test: even length
assert.deepEqual(everySecondItem(four), [1, 3]);
assert.deepEqual(four, [1, 2, 3, 4]);
console.log('Solution 03: all tests passed');
```

**Approach:** `index += 2` makes the loop land on 0, 2, 4, ... and the usual test `index < items.length` stops it as soon as the index passes the last slot. No evenness test is needed, and the loop does half the iterations. The result is a **new array**.

**Dry run:** the call `everySecondItem([10, 20, 30, 40, 50])`, step by step.

| Step | `index` | `items[index]` | `picked` afterwards |
|---|---|---|---|
| start | 0 | | `[]` |
| 1 | 0 | 10 | `[10]` |
| 2 | 2 | 30 | `[10, 30]` |
| 3 | 4 | 50 | `[10, 30, 50]` |
| end | 6 | loop stops (`6 < 5` is false) | same |

**Time complexity:** O(n), where n is the length of `items`: about n / 2 passes, which is still proportional to n.

**Space complexity:** O(1) auxiliary besides the returned array of about n / 2 elements.

**Edge cases:** An empty array returns `[]`. For an even length the last element is skipped (`[1, 2, 3, 4]` gives `[1, 3]`); for an odd length it is included.

**Additional test:** `everySecondItem([1, 2, 3, 4])` returns `[1, 3]` and leaves the input as it was (also asserted in the code above).

### Solution 04: Swap Two Seats

```js
const assert = require('node:assert/strict');

function swapTwoSeats(seats, firstIndex, secondIndex) {
  const spare = seats[firstIndex];
  seats[firstIndex] = seats[secondIndex];
  seats[secondIndex] = spare;
}

const seats = ['Ana', 'Ben', 'Cy'];
assert.equal(swapTwoSeats(seats, 0, 2), undefined); // nothing is returned
assert.deepEqual(seats, ['Cy', 'Ben', 'Ana']);

const solo = ['Ana', 'Ben'];
swapTwoSeats(solo, 1, 1);
assert.deepEqual(solo, ['Ana', 'Ben']); // edge case: same slot

const numbers = [1, 2, 3, 4]; // additional test: neighbours
swapTwoSeats(numbers, 1, 2);
assert.deepEqual(numbers, [1, 3, 2, 4]);
console.log('Solution 04: all tests passed');
```

**Approach:** The spare variable holds the first value while its slot is overwritten. Without it, the second line would destroy the only copy of that value. The function works on the one array the caller owns, so it returns nothing.

```text
before:  seats --> [ Ana | Ben | Cy  ]     spare: (none)
step 1:  seats --> [ Ana | Ben | Cy  ]     spare: Ana
step 2:  seats --> [ Cy  | Ben | Cy  ]     spare: Ana
step 3:  seats --> [ Cy  | Ben | Ana ]     same array, two slots exchanged
```

**Dry run:** the call `swapTwoSeats(seats, 0, 2)`, step by step.

| Step | Line | `seats` | `spare` |
|---|---|---|---|
| start | | `['Ana', 'Ben', 'Cy']` | (none) |
| 1 | `const spare = seats[0];` | `['Ana', 'Ben', 'Cy']` | `'Ana'` |
| 2 | `seats[0] = seats[2];` | `['Cy', 'Ben', 'Cy']` | `'Ana'` |
| 3 | `seats[2] = spare;` | `['Cy', 'Ben', 'Ana']` | `'Ana'` |

**Time complexity:** O(1): three assignments, whatever the length.

**Space complexity:** O(1) auxiliary: one spare variable and no second array.

**Edge cases:** Equal indexes: the spare holds a value, the slot is overwritten with itself, and the spare writes it back, so nothing changes.

**Additional test:** `swapTwoSeats([1, 2, 3, 4], 1, 2)` gives `[1, 3, 2, 4]` (also asserted in the code above).

### Solution 05: Paint Every Slot

```js
const assert = require('node:assert/strict');

function paintEverySlot(slots, color) {
  for (let index = 0; index < slots.length; index++) {
    slots[index] = color;
  }
}

const slots = [1, 2, 3];
assert.equal(paintEverySlot(slots, 0), undefined); // nothing is returned
assert.deepEqual(slots, [0, 0, 0]);

const none = [];
paintEverySlot(none, 'red');
assert.deepEqual(none, []);

const words = ['a', 'b']; // additional test: strings, and the same array is kept
const sameArray = words;
paintEverySlot(words, 'z');
assert.deepEqual(sameArray, ['z', 'z']);
console.log('Solution 05: all tests passed');
```

**Approach:** Writing into slot `index` needs the index, so an index loop is used. A `for...of` loop would paint its own copy and leave the array alone. The loop never changes the length, so the usual `index < slots.length` test is safe. The function changes the caller's array and returns nothing.

**Dry run:** the call `paintEverySlot([1, 2, 3], 0)`, step by step.

| Step | `index` | Line | `slots` afterwards |
|---|---|---|---|
| start | 0 | | `[1, 2, 3]` |
| 1 | 0 | `slots[0] = 0` | `[0, 2, 3]` |
| 2 | 1 | `slots[1] = 0` | `[0, 0, 3]` |
| 3 | 2 | `slots[2] = 0` | `[0, 0, 0]` |
| end | 3 | loop stops | `[0, 0, 0]` |

**Time complexity:** O(n), where n is the number of slots: one write each.

**Space complexity:** O(1) auxiliary: only the loop variable.

**Edge cases:** An empty array has no slots, so nothing happens. The length is never changed.

**Additional test:** painting `['a', 'b']` with `'z'` gives `['z', 'z']`, seen through a second name for the same array (also asserted in the code above).

### Solution 06: Paint a Stretch

```js
const assert = require('node:assert/strict');

function paintStretch(slots, color, start, end) {
  slots.fill(color, start, end);
}

const slots = [1, 1, 1, 1, 1];
assert.equal(paintStretch(slots, 'x', 1, 3), undefined); // nothing is returned
assert.deepEqual(slots, [1, 'x', 'x', 1, 1]);

const same = [1, 2];
paintStretch(same, 0, 1, 1);
assert.deepEqual(same, [1, 2]); // edge case: start equals end, an empty range

const whole = [1, 2, 3]; // additional test: the whole array
paintStretch(whole, 9, 0, whole.length);
assert.deepEqual(whole, [9, 9, 9]);
console.log('Solution 06: all tests passed');
```

**Approach:** `fill(value, start, end)` does the loop for us: it overwrites from `start` up to but **not including** `end`, the same convention as `slice`. We call it for its effect and do not return its result, so the function follows the "change the argument, return nothing" rule.

**Dry run:** the call `paintStretch([1, 1, 1, 1, 1], 'x', 1, 3)`, slot by slot.

| Slot | In the range `1 <= slot < 3`? | Value afterwards |
|---|---|---|
| 0 | no | 1 |
| 1 | yes | `'x'` |
| 2 | yes | `'x'` |
| 3 | no (`end` is excluded) | 1 |
| 4 | no | 1 |

**Time complexity:** O(k), where k = `end - start` is the number of painted slots (at most n, the array length).

**Space complexity:** O(1) auxiliary: the array is changed in place.

**Edge cases:** `start === end` paints nothing. `end === slots.length` paints to the last slot.

**Additional test:** painting the whole of `[1, 2, 3]` with 9 gives `[9, 9, 9]` (also asserted in the code above).

### Solution 07: Trim to Size

```js
const assert = require('node:assert/strict');

function trimToSize(items, size) {
  if (items.length > size) {
    items.length = size;
  }
}

const items = [5, 4, 3, 2, 1];
assert.equal(trimToSize(items, 3), undefined);
assert.deepEqual(items, [5, 4, 3]);

const few = [5, 4];
trimToSize(few, 10);
assert.deepEqual(few, [5, 4]); // already short enough: no gaps are created
assert.equal(few.length, 2);

const everything = [1, 2, 3]; // additional test: size 0 empties the array
trimToSize(everything, 0);
assert.deepEqual(everything, []);
console.log('Solution 07: all tests passed');
```

**Approach:** Assigning a smaller number to `length` drops every slot beyond it, and the kept slots do not move. The `if` guards the other direction: assigning a **larger** length would add empty gaps instead of leaving the array alone. The function changes the caller's array and returns nothing.

**Dry run:** two calls, step by step.

| Step | Call | `items.length > size`? | Action | `items` afterwards |
|---|---|---|---|---|
| 1 | `trimToSize([5, 4, 3, 2, 1], 3)` | `5 > 3`, yes | `items.length = 3` | `[5, 4, 3]` |
| 2 | `trimToSize([5, 4], 10)` | `2 > 10`, no | nothing | `[5, 4]` |

**Time complexity:** O(1) in slid elements: no element moves. (The engine may spend time proportional to the dropped slots when it releases them.)

**Space complexity:** O(1) auxiliary: no second array.

**Edge cases:** `size` equal to the length changes nothing. `size` 0 empties the array.

**Additional test:** `trimToSize([1, 2, 3], 0)` leaves `[]` (also asserted in the code above).

### Solution 08: Slides Needed

```js
const assert = require('node:assert/strict');

function slidesNeeded(operation, length) {
  if (operation === 'shift') {
    if (length === 0) {
      return 0; // nothing to remove, so nothing slides
    }
    return length - 1;
  }
  if (operation === 'unshift') {
    return length;
  }
  return 0; // push and pop only touch the last slot
}

assert.equal(slidesNeeded('shift', 10), 9);
assert.equal(slidesNeeded('unshift', 10), 10);
assert.equal(slidesNeeded('pop', 10), 0);
assert.equal(slidesNeeded('push', 10), 0);
assert.equal(slidesNeeded('shift', 0), 0); // edge case: empty array
assert.equal(slidesNeeded('unshift', 0), 0); // additional test
assert.equal(slidesNeeded('shift', 1), 0);
console.log('Solution 08: all tests passed');
```

**Approach:** Think of the line of people. `shift` removes the front person and everyone behind steps forward: `length - 1` people move, except that an empty line has no front person. `unshift` makes room at the front, so all `length` people step back. `push` and `pop` work at the back, where nobody stands behind. The empty-array guard matters because `0 - 1` would give -1 slides.

**Dry run:** the call `slidesNeeded('shift', 10)`, step by step.

| Step | Check | Result |
|---|---|---|
| 1 | `operation === 'shift'` | yes, enter that branch |
| 2 | `length === 0` | `10 === 0` is false |
| 3 | `return length - 1` | returns 9 |

**Time complexity:** O(1): a few comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `shift` on an empty array is 0, and `shift` on a one-element array is also 0 (only the removed element was there).

**Additional test:** `slidesNeeded('unshift', 0)` is 0 and `slidesNeeded('shift', 1)` is 0 (also asserted in the code above).

### Solution 09: Even Position Total

```js
const assert = require('node:assert/strict');

function evenPositionTotal(numbers) {
  let total = 0;
  numbers.forEach((number, index) => {
    if (index % 2 === 0) {
      total = total + number;
    }
  });
  return total;
}

assert.equal(evenPositionTotal([10, 20, 30, 40, 50]), 90);
assert.equal(evenPositionTotal([7]), 7);
assert.equal(evenPositionTotal([]), 0);
const pair = [5, 100]; // additional test: the odd position is ignored
assert.equal(evenPositionTotal(pair), 5);
assert.deepEqual(pair, [5, 100]);
console.log('Solution 09: all tests passed');
```

**Approach:** `forEach` calls the callback once per element and passes the element first and its index second. The accumulator `total` lives outside the callback, so every call can add to it. The callback ignores odd indexes. Remember that `forEach` hands back `undefined`, so the answer travels through `total`, not through a return value.

**Dry run:** the call `evenPositionTotal([10, 20, 30, 40, 50])`, step by step.

| Step | `index` | `number` | Even index? | `total` afterwards |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 0 | 10 | yes | 10 |
| 2 | 1 | 20 | no | 10 |
| 3 | 2 | 30 | yes | 40 |
| 4 | 3 | 40 | no | 40 |
| 5 | 4 | 50 | yes | 90 |

**Time complexity:** O(n), where n is the number of elements: one callback call each.

**Space complexity:** O(1) auxiliary: the variable `total`.

**Edge cases:** An empty array never calls the callback, so the total stays 0. A single element sits at index 0, which counts.

**Additional test:** `evenPositionTotal([5, 100])` is 5 (also asserted in the code above).

### Solution 10: Copy by Hand

```js
const assert = require('node:assert/strict');

function copyByHand(items) {
  const copy = [];
  for (const item of items) {
    copy.push(item);
  }
  return copy;
}

const original = [1, 2, 3];
const copy = copyByHand(original);
assert.deepEqual(copy, [1, 2, 3]);
assert.notEqual(copy, original); // a different array
copy.push(4);
assert.deepEqual(original, [1, 2, 3]); // the original is unaffected
assert.deepEqual(copyByHand([]), []); // edge case: empty
assert.deepEqual(copyByHand(['a']), ['a']); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** Create an empty array inside the function and push every element into it. Only the values are needed, so `for...of` is enough. Because numbers and strings are copied by value, changing the copy afterwards cannot touch the original.

```text
after copyByHand:   original --> [ 1 | 2 | 3 ]
                    copy ------> [ 1 | 2 | 3 ]          two separate rows
after copy.push(4): original --> [ 1 | 2 | 3 ]
                    copy ------> [ 1 | 2 | 3 | 4 ]
```

**Dry run:** the call `copyByHand([1, 2, 3])`, step by step.

| Step | `item` | `copy` afterwards |
|---|---|---|
| start | | `[]` |
| 1 | 1 | `[1]` |
| 2 | 2 | `[1, 2]` |
| 3 | 3 | `[1, 2, 3]` |

**Time complexity:** O(n), where n is the number of elements: one `push` each.

**Space complexity:** O(n) for the copy, which is the output. Beyond the output, O(1).

**Edge cases:** An empty array gives a new empty array (still a different array). If the elements were themselves arrays, the copy would share them; a later topic covers that.

**Additional test:** `copyByHand(['a'])` returns `['a']` (also asserted in the code above).

### Solution 11: Every Kth Item

```js
const assert = require('node:assert/strict');

function everyKthItem(items, step, start) {
  const picked = [];
  for (let index = start; index < items.length; index += step) {
    picked.push(items[index]);
  }
  return picked;
}

assert.deepEqual(everyKthItem([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 3, 1), [1, 4, 7]);
assert.deepEqual(everyKthItem(['a', 'b', 'c'], 5, 0), ['a']);
assert.deepEqual(everyKthItem([1, 2], 1, 5), []); // start beyond the end
assert.deepEqual(everyKthItem([5, 6, 7, 8], 1, 2), [7, 8]); // additional test: step 1
console.log('Solution 11: all tests passed');
```

**Approach:** The three parts of the `for` header are independent: start where `start` says, keep going while the index exists, and jump by `step`. The normal test `index < items.length` is the only guard needed, because a jump past the end simply makes the test false. The result is a new array.

**Dry run:** the call `everyKthItem([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 3, 1)`, step by step.

| Step | `index` | `index < 10`? | `picked` afterwards |
|---|---|---|---|
| start | 1 | yes | `[]` |
| 1 | 1 | yes, push `items[1]` | `[1]` |
| 2 | 4 | yes, push `items[4]` | `[1, 4]` |
| 3 | 7 | yes, push `items[7]` | `[1, 4, 7]` |
| end | 10 | no, loop stops | `[1, 4, 7]` |

**Time complexity:** O(n / step) passes, so O(n) in the worst case (`step` 1), where n is the length of `items`.

**Space complexity:** O(1) auxiliary besides the returned array.

**Edge cases:** A `start` at or beyond the length never enters the loop and returns `[]`. A step larger than the array reads at most one element.

**Additional test:** `everyKthItem([5, 6, 7, 8], 1, 2)` returns `[7, 8]` (also asserted in the code above).

### Solution 12: Swap Neighbours

```js
const assert = require('node:assert/strict');

function swapNeighbours(items) {
  for (let index = 0; index + 1 < items.length; index += 2) {
    const spare = items[index];
    items[index] = items[index + 1];
    items[index + 1] = spare;
  }
}

const items = [1, 2, 3, 4, 5];
assert.equal(swapNeighbours(items), undefined);
assert.deepEqual(items, [2, 1, 4, 3, 5]);

const pair = ['a', 'b'];
swapNeighbours(pair);
assert.deepEqual(pair, ['b', 'a']);

const empty = [];
swapNeighbours(empty);
assert.deepEqual(empty, []); // edge case: empty
const single = [7];
swapNeighbours(single);
assert.deepEqual(single, [7]); // edge case: one element, no partner

const four = [1, 2, 3, 4]; // additional test: even length
swapNeighbours(four);
assert.deepEqual(four, [2, 1, 4, 3]);
console.log('Solution 12: all tests passed');
```

**Approach:** The index visits the first slot of each pair (0, 2, 4, ...). The pair exists only when its second slot, `index + 1`, is inside the array, so that condition goes in the loop test. That is what protects an odd-length array: for the last, unpaired element, `index + 1 < items.length` is false and the loop ends before any swap. The swap uses a spare variable.

**Dry run:** the call `swapNeighbours([1, 2, 3, 4, 5])`, step by step.

| Step | `index` | `index + 1 < 5`? | `items` afterwards |
|---|---|---|---|
| start | 0 | | `[1, 2, 3, 4, 5]` |
| 1 | 0 | `1 < 5`, yes: swap slots 0 and 1 | `[2, 1, 3, 4, 5]` |
| 2 | 2 | `3 < 5`, yes: swap slots 2 and 3 | `[2, 1, 4, 3, 5]` |
| end | 4 | `5 < 5`, no: loop stops | `[2, 1, 4, 3, 5]` |

**Time complexity:** O(n), where n is the length: about n / 2 swaps.

**Space complexity:** O(1) auxiliary: the loop index and the spare variable.

**Edge cases:** Empty and one-element arrays never enter the loop. An odd length leaves the last element in place.

**Additional test:** `[1, 2, 3, 4]` becomes `[2, 1, 4, 3]` (also asserted in the code above).

### Solution 13: Square Two Ways

```js
const assert = require('node:assert/strict');

function squareInPlace(numbers) {
  for (let index = 0; index < numbers.length; index++) {
    numbers[index] = numbers[index] * numbers[index];
  }
}

function squaredCopy(numbers) {
  const result = [];
  for (const number of numbers) {
    result.push(number * number);
  }
  return result;
}

const nums = [2, 3];
const squares = squaredCopy(nums);
assert.deepEqual(squares, [4, 9]);
assert.deepEqual(nums, [2, 3]); // the input is unchanged
assert.notEqual(squares, nums); // a new array

const alias = nums;
assert.equal(squareInPlace(nums), undefined); // nothing is returned
assert.deepEqual(nums, [4, 9]);
assert.equal(alias, nums); // the same array...
assert.deepEqual(alias, [4, 9]); // ...so the second name sees the change

const mixed = [0, -3]; // additional test: zero and a negative
assert.deepEqual(squaredCopy(mixed), [0, 9]);
assert.deepEqual(squaredCopy([]), []);
console.log('Solution 13: all tests passed');
```

**Approach:** The in-place version has to **write into slots**, so it needs the index, and it returns nothing. The new-array version only **reads** values, so `for...of` is enough, and it returns the array it built.

```text
squaredCopy(nums):    nums ---> [ 2 | 3 ]      untouched
                      squares -> [ 4 | 9 ]     a second row
squareInPlace(nums):  nums --+
                             +--> [ 4 | 9 ]   one row, rewritten, two names
                      alias -+
```

**Dry run:** the call `squareInPlace([2, 3])`, step by step.

| Step | `index` | Line | `numbers` afterwards |
|---|---|---|---|
| start | 0 | | `[2, 3]` |
| 1 | 0 | `numbers[0] = 2 * 2` | `[4, 3]` |
| 2 | 1 | `numbers[1] = 3 * 3` | `[4, 9]` |
| end | 2 | loop stops | `[4, 9]` |

**Time complexity:** O(n) for both, where n is the length: one visit per element.

**Space complexity:** `squareInPlace` uses O(1) auxiliary space. `squaredCopy` allocates a new array of n elements (O(n), which is the output).

**Edge cases:** Empty arrays work in both (`[]` stays `[]`, or a new `[]` is returned). `0` squares to `0` and negative numbers square to positive ones.

**Additional test:** `squaredCopy([0, -3])` returns `[0, 9]` (also asserted in the code above).

### Solution 14: Fresh Row

```js
const assert = require('node:assert/strict');

function freshRow(size, value) {
  return new Array(size).fill(value);
}

assert.deepEqual(freshRow(3, 0), [0, 0, 0]);
assert.deepEqual(freshRow(0, 'x'), []);
assert.deepEqual(freshRow(2, '-'), ['-', '-']);

const first = freshRow(2, '-'); // additional test: every call returns a separate array
const second = freshRow(2, '-');
first[0] = 'x';
assert.deepEqual(second, ['-', '-']);
assert.notEqual(first, second);
assert.equal(new Array(3).length, 3); // length exists even though the slots are empty gaps
console.log('Solution 14: all tests passed');
```

**Approach:** `new Array(size)` makes an array whose `length` is `size` but whose slots hold nothing. `fill(value)` then writes `value` into every slot and returns that same array, so the whole thing is one expression. Each call creates its own array, so two rows never interfere.

**Dry run:** the call `freshRow(3, 0)`, step by step.

| Step | Expression | Result |
|---|---|---|
| 1 | `new Array(3)` | three empty gaps (length 3) |
| 2 | `.fill(0)` | `[0, 0, 0]` |
| 3 | `return` | the new array `[0, 0, 0]` |

**Time complexity:** O(n), where n is `size`: `fill` writes each slot once.

**Space complexity:** O(n) for the returned array (the output); O(1) beyond it.

**Edge cases:** `size` 0 gives `[]`. If `value` were an array or an object, every slot would share it (the lesson's Mistake 7), which is why the constraints exclude them.

**Additional test:** two calls return independent arrays: changing one leaves the other as it was (also asserted in the code above).

### Solution 15: Empty It for Real

```js
const assert = require('node:assert/strict');

function emptyItForReal(items) {
  items.length = 0;
}

const basket = ['egg', 'milk'];
const alias = basket;
assert.equal(emptyItForReal(basket), undefined);
assert.deepEqual(basket, []);
assert.deepEqual(alias, []); // the second name sees an empty array too

const none = [];
emptyItForReal(none);
assert.deepEqual(none, []); // edge case: already empty

const many = [1, 2, 3, 4, 5]; // additional test: same array object, now empty
const same = many;
emptyItForReal(many);
assert.equal(same, many);
assert.equal(many.length, 0);
console.log('Solution 15: all tests passed');
```

**Approach:** The parameter `items` is a local name holding a reference to the caller's array. `items = []` only moves that local name to a brand-new array and leaves the caller's array alone. Assigning `items.length = 0` changes the **array itself**, which both the caller's name and `items` point to.

```text
buggy:  basket --> [ egg | milk ]      items --> [ ]     (the local name moved away)
fixed:  basket --+
                 +--> [ ]               the one array, cut to length 0
        items  --+
```

**Dry run:** the call `emptyItForReal(basket)` where `basket` is `['egg', 'milk']`.

| Step | Line | `basket` (the caller's array) |
|---|---|---|
| start | call begins, `items` refers to the same array | `['egg', 'milk']` |
| 1 | `items.length = 0;` | `[]` |
| end | the call returns, `items` disappears | `[]` |

**Time complexity:** O(1) in slid elements: nothing moves. (The engine may spend time proportional to the dropped slots when it releases them.)

**Space complexity:** O(1) auxiliary: no new array is created.

**Edge cases:** An already empty array stays empty. A loop of `pop` calls would also work, but `length = 0` is shorter and clearer.

**Additional test:** after `emptyItForReal(many)`, a second name `same` is still the very same array and has length 0 (also asserted in the code above).

### Solution 16: Chop the Tail

```js
const assert = require('node:assert/strict');

function chopTail(items, keep) {
  const removed = [];
  while (items.length > keep) {
    removed.push(items.pop());
  }
  return removed;
}

const items = [1, 2, 3, 4, 5];
assert.deepEqual(chopTail(items, 2), [5, 4, 3]);
assert.deepEqual(items, [1, 2]);

const short = [1, 2];
assert.deepEqual(chopTail(short, 5), []);
assert.deepEqual(short, [1, 2]); // already short enough

const letters = ['a', 'b', 'c']; // additional test: keep 0 removes everything
assert.deepEqual(chopTail(letters, 0), ['c', 'b', 'a']);
assert.deepEqual(letters, []);
console.log('Solution 16: all tests passed');
```

**Approach:** Every `pop` shortens the array by one, so the test `items.length > keep` eventually becomes false by itself. The loop is a `while`, not a `for`, because the number of rounds depends on a length that the loop itself changes. `pop` slides nothing, so the whole function is cheap. The removed values are collected in the order they came off.

**Dry run:** the call `chopTail([1, 2, 3, 4, 5], 2)`, step by step.

| Step | `items.length > 2`? | Popped | `removed` | `items` afterwards |
|---|---|---|---|---|
| start | | | `[]` | `[1, 2, 3, 4, 5]` |
| 1 | `5 > 2`, yes | 5 | `[5]` | `[1, 2, 3, 4]` |
| 2 | `4 > 2`, yes | 4 | `[5, 4]` | `[1, 2, 3]` |
| 3 | `3 > 2`, yes | 3 | `[5, 4, 3]` | `[1, 2]` |
| end | `2 > 2`, no | | `[5, 4, 3]` | `[1, 2]` |

**Time complexity:** O(r), where r is the number of removed elements: each `pop` is O(1).

**Space complexity:** O(r) for the returned array; the array being chopped needs no extra space.

**Edge cases:** If the length is already at most `keep`, the loop never runs and `[]` is returned. `keep` 0 empties the array.

**Additional test:** `chopTail(['a', 'b', 'c'], 0)` returns `['c', 'b', 'a']` and leaves `[]` (also asserted in the code above).

### Solution 17: Drain From the Front

```js
const assert = require('node:assert/strict');

function drainCostFromFront(count) {
  let length = count;
  let slides = 0;
  while (length > 0) {
    slides = slides + (length - 1); // one shift on an array of this length
    length = length - 1;
  }
  return slides;
}

assert.equal(drainCostFromFront(6), 15);
assert.equal(drainCostFromFront(1), 0);
assert.equal(drainCostFromFront(0), 0);
assert.equal(drainCostFromFront(4), 6); // 3 + 2 + 1 + 0
assert.equal(drainCostFromFront(1000), 499500); // additional test: the lesson's figure
console.log('Solution 17: all tests passed');
```

**Approach:** Follow the line of people. With `length` people left, one `shift` makes `length - 1` of them step forward; then the line is one shorter. Add that up until nobody is left. The numbers form 5 + 4 + 3 + 2 + 1 + 0 for six people.

**Dry run:** the call `drainCostFromFront(6)`, step by step.

| Step | `length` before | Slides added | `slides` afterwards |
|---|---|---|---|
| 1 | 6 | 5 | 5 |
| 2 | 5 | 4 | 9 |
| 3 | 4 | 3 | 12 |
| 4 | 3 | 2 | 14 |
| 5 | 2 | 1 | 15 |
| 6 | 1 | 0 | 15 |
| end | 0 | loop stops | 15 |

**Time complexity:** O(n), where n is `count`: one loop pass per shift. The **answer** itself grows like n squared.

**Space complexity:** O(1) auxiliary: two variables.

**Edge cases:** `count` 0 and 1 both give 0, because shifting the last element slides nothing.

**Additional test:** `drainCostFromFront(1000)` is `499500`, the figure quoted in the lesson (also asserted in the code above).

#### Improved approach: the formula

```js
const assert = require('node:assert/strict');

function drainCostByFormula(count) {
  return (count * count - count) / 2; // the same as count * (count - 1) / 2
}

assert.equal(drainCostByFormula(6), 15);
assert.equal(drainCostByFormula(1), 0);
assert.equal(drainCostByFormula(0), 0);
assert.equal(drainCostByFormula(1000), 499500);
console.log('Solution 17 (formula): all tests passed');
```

**Trade-offs:** The sum 0 + 1 + ... + (n - 1) equals `n * (n - 1) / 2` (pair the first and last terms: each pair sums to n - 1, and there are n / 2 pairs). That is O(1) time instead of O(n). The loop version is easier to connect to what `shift` really does; the formula is the one to use when only the total matters.

### Solution 18: Mirror Sums

```js
const assert = require('node:assert/strict');

function mirrorSums(numbers) {
  const sums = [];
  let left = 0;
  let right = numbers.length - 1;
  while (left < right) {
    sums.push(numbers[left] + numbers[right]);
    left = left + 1;
    right = right - 1;
  }
  return sums;
}

assert.deepEqual(mirrorSums([1, 2, 3, 4]), [5, 5]);
assert.deepEqual(mirrorSums([1, 2, 3, 4, 5]), [6, 6]);
assert.deepEqual(mirrorSums([9]), []); // the middle element has no partner
assert.deepEqual(mirrorSums([]), []);
const pairOnly = [10, 20]; // additional test: one pair
assert.deepEqual(mirrorSums(pairOnly), [30]);
assert.deepEqual(pairOnly, [10, 20]);
console.log('Solution 18: all tests passed');
```

**Approach:** Two indexes walk towards each other from the two ends. Each round handles the pair `numbers[left]` and `numbers[right]` and moves both inwards. When `left < right` becomes false, they have met (odd length, the middle element) or crossed (even length), so every pair has been used. The array is only read; the answer goes into a new array.

**Dry run:** the call `mirrorSums([1, 2, 3, 4, 5])`, step by step.

| Step | `left` | `right` | `left < right`? | Pair sum | `sums` afterwards |
|---|---|---|---|---|---|
| start | 0 | 4 | yes | | `[]` |
| 1 | 0 | 4 | yes | `1 + 5` | `[6]` |
| 2 | 1 | 3 | yes | `2 + 4` | `[6, 6]` |
| end | 2 | 2 | no, they met on the middle element 3 | | `[6, 6]` |

**Time complexity:** O(n), where n is the length: about n / 2 rounds.

**Space complexity:** O(1) auxiliary besides the returned array of about n / 2 sums.

**Edge cases:** Empty and one-element arrays start with `left >= right` (`right` is -1 for an empty array), so the loop never runs.

**Additional test:** `mirrorSums([10, 20])` returns `[30]` and leaves the input as it was (also asserted in the code above).

### Solution 19: Replace Every Match

```js
const assert = require('node:assert/strict');

function replaceEveryMatch(items, target, replacement) {
  let replaced = 0;
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      items[index] = replacement;
      replaced = replaced + 1;
    }
  }
  return replaced;
}

const items = ['a', 'b', 'a'];
assert.equal(replaceEveryMatch(items, 'a', 'z'), 2);
assert.deepEqual(items, ['z', 'b', 'z']);

const numbers = [1, 2];
assert.equal(replaceEveryMatch(numbers, 9, 0), 0);
assert.deepEqual(numbers, [1, 2]);

const mixed = [1, '1', 1]; // additional test: === does not match the string '1'
assert.equal(replaceEveryMatch(mixed, 1, 0), 2);
assert.deepEqual(mixed, [0, '1', 0]);
console.log('Solution 19: all tests passed');
```

**Approach:** An overwrite needs the slot's index, so the loop is an index loop. The length never changes and no element moves, so a forward loop is safe. A counter records how many slots were overwritten. Strict equality means the number `1` and the string `'1'` are different targets.

**Dry run:** the call `replaceEveryMatch(['a', 'b', 'a'], 'a', 'z')`, step by step.

| Step | `index` | `items[index]` | Match? | `replaced` | `items` afterwards |
|---|---|---|---|---|---|
| start | | | | 0 | `['a', 'b', 'a']` |
| 1 | 0 | `'a'` | yes | 1 | `['z', 'b', 'a']` |
| 2 | 1 | `'b'` | no | 1 | `['z', 'b', 'a']` |
| 3 | 2 | `'a'` | yes | 2 | `['z', 'b', 'z']` |

**Time complexity:** O(n), where n is the length: one comparison per slot.

**Space complexity:** O(1) auxiliary: the counter and the loop index.

**Edge cases:** No match gives 0 and no change. An empty array gives 0. If `target` equals `replacement`, the function still counts the "replacements" (the values do not change).

**Additional test:** `[1, '1', 1]` with target `1` and replacement `0` becomes `[0, '1', 0]` and returns 2 (also asserted in the code above).

### Solution 20: Front to Back

```js
const assert = require('node:assert/strict');

function frontToBack(items) {
  if (items.length > 0) {
    items.push(items.shift());
  }
}

const line = [1, 2, 3];
assert.equal(frontToBack(line), undefined);
assert.deepEqual(line, [2, 3, 1]);

const none = [];
frontToBack(none);
assert.deepEqual(none, []); // edge case: no undefined is pushed

const single = [7];
frontToBack(single);
assert.deepEqual(single, [7]);

const round = [1, 2, 3]; // additional test: a full circle of turns restores the order
frontToBack(round);
frontToBack(round);
frontToBack(round);
assert.deepEqual(round, [1, 2, 3]);
console.log('Solution 20: all tests passed');
```

**Approach:** `items.shift()` removes the first element and returns it; `items.push(...)` adds it at the end. Both change the one array. The guard matters: on an empty array `shift()` returns `undefined`, and `push(undefined)` would turn `[]` into `[undefined]`.

**Dry run:** the call `frontToBack([1, 2, 3])`, step by step.

| Step | Expression | Gives | `items` afterwards |
|---|---|---|---|
| start | | | `[1, 2, 3]` |
| 1 | `items.length > 0` | true | `[1, 2, 3]` |
| 2 | `items.shift()` | 1 (2 and 3 slide left) | `[2, 3]` |
| 3 | `items.push(1)` | the new length, 3 | `[2, 3, 1]` |

**Time complexity:** O(n), where n is the length: `shift` slides n - 1 elements. `push` is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty arrays stay empty, and a one-element array keeps its element. Repeating the call k times costs k shifts; problems 31 and 41 rotate by many steps without repeating this.

**Additional test:** three calls on `[1, 2, 3]` bring back `[1, 2, 3]` (also asserted in the code above).

### Solution 21: Predict the Memory

```js
const assert = require('node:assert/strict');

function predictTheMemory() {
  const first = [1, 2, 3];
  const second = first;
  const third = first.concat([4]);
  second.push(9);
  third.pop();
  first.reverse();
  const fourth = first.slice(1);
  fourth[0] = 0;
  return {
    first: [9, 3, 2, 1],
    second: [9, 3, 2, 1],
    third: [1, 2, 3],
    fourth: [0, 2, 1],
  };
}

// The same sequence, run for real, to check the prediction.
function actualMemory() {
  const first = [1, 2, 3];
  const second = first;
  const third = first.concat([4]);
  second.push(9);
  third.pop();
  first.reverse();
  const fourth = first.slice(1);
  fourth[0] = 0;
  return { first, second, third, fourth };
}

assert.deepEqual(predictTheMemory(), actualMemory());
const actual = actualMemory();
assert.equal(actual.first, actual.second); // one row with two names
assert.notEqual(actual.first, actual.third); // concat built a different row

const a = [1, 2]; // the smaller sequence from the problem
const b = a;
b.push(3);
const c = a.slice();
c.pop();
assert.deepEqual([a, b, c], [[1, 2, 3], [1, 2, 3], [1, 2]]);
console.log('Solution 21: all tests passed');
```

**Approach:** Treat every line as one of three events: a **new row** (`[...]`, `concat`, `slice`), a **second name** for a row (`const second = first`), or a **change** to an existing row (`push`, `pop`, `reverse`, index assignment). Names that share a row always show the same contents. The prediction is a literal; `actualMemory` runs the same lines for real so that the test can confirm it.

**Dry run:** the sequence line by line (letters A, B, C label the rows).

| Line | Event | `first` | `second` | `third` | `fourth` |
|---|---|---|---|---|---|
| `const first = [1, 2, 3]` | new row A | `[1, 2, 3]` | | | |
| `const second = first` | second name for A | `[1, 2, 3]` | `[1, 2, 3]` | | |
| `const third = first.concat([4])` | new row B | `[1, 2, 3]` | `[1, 2, 3]` | `[1, 2, 3, 4]` | |
| `second.push(9)` | changes A | `[1, 2, 3, 9]` | `[1, 2, 3, 9]` | `[1, 2, 3, 4]` | |
| `third.pop()` | changes B | `[1, 2, 3, 9]` | `[1, 2, 3, 9]` | `[1, 2, 3]` | |
| `first.reverse()` | changes A | `[9, 3, 2, 1]` | `[9, 3, 2, 1]` | `[1, 2, 3]` | |
| `const fourth = first.slice(1)` | new row C | `[9, 3, 2, 1]` | `[9, 3, 2, 1]` | `[1, 2, 3]` | `[3, 2, 1]` |
| `fourth[0] = 0` | changes C | `[9, 3, 2, 1]` | `[9, 3, 2, 1]` | `[1, 2, 3]` | `[0, 2, 1]` |

```text
first, second --> [ 9 | 3 | 2 | 1 ]     row A: two names
third ----------> [ 1 | 2 | 3 ]         row B: built by concat, then shortened by pop
fourth ---------> [ 0 | 2 | 1 ]         row C: built by slice after the reverse, then changed
```

**Time complexity:** O(1): the sequence has a fixed number of steps on arrays of at most four elements.

**Space complexity:** O(1) auxiliary: three small arrays beyond the first.

**Edge cases:** The tricky lines are `second.push(9)` (it changes `first` too) and `first.reverse()` (it happens **after** `third` was copied, so `third` is not reversed, and **before** `fourth` was sliced, so `fourth` starts from the reversed order).

**Additional test:** the shorter sequence from the problem leaves `a` and `b` as `[1, 2, 3]` and `c` as `[1, 2]` (also asserted in the code above).

### Solution 22: Stay Put After Removing

```js
const assert = require('node:assert/strict');

function removeAllStayPut(items, target) {
  let removed = 0;
  let index = 0;
  while (index < items.length) {
    if (items[index] === target) {
      items.splice(index, 1); // the next element slides into this slot
      removed = removed + 1;
    } else {
      index = index + 1; // move on only when nothing was removed
    }
  }
  return removed;
}

const items = [1, 0, 0, 5];
assert.equal(removeAllStayPut(items, 0), 2);
assert.deepEqual(items, [1, 5]);

const same = [3, 3, 3];
assert.equal(removeAllStayPut(same, 3), 3);
assert.deepEqual(same, []); // every element matched

const none = [1, 2];
assert.equal(removeAllStayPut(none, 7), 0);
assert.deepEqual(none, [1, 2]); // edge case: no match

const zeros = [0, 0, 0, 1]; // additional test: a run at the front
assert.equal(removeAllStayPut(zeros, 0), 3);
assert.deepEqual(zeros, [1]);
console.log('Solution 22: all tests passed');
```

**Approach:** A forward `for` loop always adds 1 to the index, so after a removal it steps over the element that slid into the gap. A `while` loop lets the index stay put in exactly that case. Each pass either removes the element at `index` (the array gets shorter and the next element takes its place) or moves on. Every element is therefore examined exactly once.

**Dry run:** the call `removeAllStayPut([1, 0, 0, 5], 0)`, step by step.

| Step | `index` | `items[index]` | Match? | `items` afterwards | `removed` |
|---|---|---|---|---|---|
| start | 0 | | | `[1, 0, 0, 5]` | 0 |
| 1 | 0 | 1 | no, move on | `[1, 0, 0, 5]` | 0 |
| 2 | 1 | 0 | yes, `splice(1, 1)` | `[1, 0, 5]` | 1 |
| 3 | 1 | 0 | yes (the second 0 slid in), splice | `[1, 5]` | 2 |
| 4 | 1 | 5 | no, move on | `[1, 5]` | 2 |
| end | 2 | | `2 < 2` is false | `[1, 5]` | 2 |

**Time complexity:** O(n²) in the worst case, where n is the length: each `splice` slides up to n elements and there can be n removals. A write-index approach (problems 33 to 35) avoids that.

**Space complexity:** O(1) auxiliary: two counters.

**Edge cases:** No match returns 0 and changes nothing. If every element matches, the array ends up empty.

**Additional test:** `[0, 0, 0, 1]` with target 0 returns 3 and leaves `[1]` (also asserted in the code above).

### Solution 23: Make Room by Hand

```js
const assert = require('node:assert/strict');

function insertByHand(items, index, value) {
  items.push(value); // grow by one slot; this pushed value is overwritten below if needed
  for (let slot = items.length - 1; slot > index; slot--) {
    items[slot] = items[slot - 1]; // slide right, starting from the back
  }
  items[index] = value;
}

const letters = ['a', 'b', 'c'];
assert.equal(insertByHand(letters, 1, 'x'), undefined);
assert.deepEqual(letters, ['a', 'x', 'b', 'c']);

const empty = [];
insertByHand(empty, 0, 'q');
assert.deepEqual(empty, ['q']); // edge case: empty array

const atEnd = [1, 2];
insertByHand(atEnd, 2, 3);
assert.deepEqual(atEnd, [1, 2, 3]); // index equal to the length: no sliding

const atFront = [1, 2, 3]; // additional test: the front slides everything
insertByHand(atFront, 0, 0);
assert.deepEqual(atFront, [0, 1, 2, 3]);
console.log('Solution 23: all tests passed');
```

**Approach:** The array first grows by one slot (`push` gives it the new last slot). Then each element from `index` onwards moves one slot to the right, **starting from the back**, so that every slot is overwritten only after its old value has already moved on. Finally the value is written into the gap at `index`. Sliding from the front would copy the same value over every slot after `index`.

```text
insert 'x' at index 1 of [ a | b | c ]:
after push:   [ a | b | c | x ]
slot 3 <- 2:  [ a | b | c | c ]
slot 2 <- 1:  [ a | b | b | c ]
write slot 1: [ a | x | b | c ]
```

**Dry run:** the call `insertByHand(['a', 'b', 'c'], 1, 'x')`, step by step.

| Step | `slot` | Line | `items` afterwards |
|---|---|---|---|
| start | | | `['a', 'b', 'c']` |
| 1 | | `items.push('x')` | `['a', 'b', 'c', 'x']` |
| 2 | 3 | `items[3] = items[2]` | `['a', 'b', 'c', 'c']` |
| 3 | 2 | `items[2] = items[1]` | `['a', 'b', 'b', 'c']` |
| 4 | 1 | `1 > 1` is false, loop stops | `['a', 'b', 'b', 'c']` |
| 5 | | `items[1] = 'x'` | `['a', 'x', 'b', 'c']` |

**Time complexity:** O(n - index), so O(n) in the worst case (inserting at the front), where n is the original length: that many elements slide. This is the cost the built-in `splice(index, 0, value)` and `unshift` pay too.

**Space complexity:** O(1) auxiliary: the loop variable.

**Edge cases:** An `index` equal to the length slides nothing; the pushed value is already in place. Inserting into an empty array works for the same reason.

**Additional test:** inserting 0 at the front of `[1, 2, 3]` gives `[0, 1, 2, 3]` (also asserted in the code above).

### Solution 24: Close the Gap

```js
const assert = require('node:assert/strict');

function removeByHand(items, index) {
  const removed = items[index];
  for (let slot = index; slot < items.length - 1; slot++) {
    items[slot] = items[slot + 1]; // slide left, starting from the gap
  }
  items.pop(); // drop the stale duplicate of the last element
  return removed;
}

const letters = ['a', 'b', 'c', 'd'];
assert.equal(removeByHand(letters, 1), 'b');
assert.deepEqual(letters, ['a', 'c', 'd']);

const one = [5];
assert.equal(removeByHand(one, 0), 5);
assert.deepEqual(one, []); // edge case: the only element

const last = [1, 2, 3]; // additional test: removing the last element slides nothing
assert.equal(removeByHand(last, 2), 3);
assert.deepEqual(last, [1, 2]);
console.log('Solution 24: all tests passed');
```

**Approach:** Save the element to remove, then close the gap: slot `index` receives the value from `index + 1`, that slot receives the one after it, and so on, **starting at the gap** so that each value is copied before its slot is overwritten. After the last copy, the last two slots hold the same value, so `pop` removes the duplicate and the array is exactly one shorter.

**Dry run:** the call `removeByHand(['a', 'b', 'c', 'd'], 1)`, step by step.

| Step | `slot` | Line | `items` afterwards |
|---|---|---|---|
| start | | `removed = items[1]` is `'b'` | `['a', 'b', 'c', 'd']` |
| 1 | 1 | `items[1] = items[2]` | `['a', 'c', 'c', 'd']` |
| 2 | 2 | `items[2] = items[3]` | `['a', 'c', 'd', 'd']` |
| 3 | 3 | `3 < 3` is false, loop stops | `['a', 'c', 'd', 'd']` |
| 4 | | `items.pop()` | `['a', 'c', 'd']` |

**Time complexity:** O(n - index), so O(n) in the worst case (removing the first element), where n is the length: that many elements slide. This is the cost of `shift` and `splice`.

**Space complexity:** O(1) auxiliary: the saved element and the loop variable.

**Edge cases:** Removing the last element makes the loop run zero times; `pop` does all the work. A one-element array ends up empty.

**Additional test:** removing the last element of `[1, 2, 3]` returns 3 and leaves `[1, 2]` (also asserted in the code above).

### Solution 25: Mirror the Left Half

```js
const assert = require('node:assert/strict');

function mirrorLeftHalf(items) {
  const halfLength = Math.floor(items.length / 2);
  for (let index = 0; index < halfLength; index++) {
    items[items.length - 1 - index] = items[index];
  }
}

const six = [1, 2, 3, 4, 5, 6];
assert.equal(mirrorLeftHalf(six), undefined);
assert.deepEqual(six, [1, 2, 3, 3, 2, 1]);

const five = [1, 2, 3, 4, 5];
mirrorLeftHalf(five);
assert.deepEqual(five, [1, 2, 3, 2, 1]); // the middle element stays

const single = [9];
mirrorLeftHalf(single);
assert.deepEqual(single, [9]);
const empty = [];
mirrorLeftHalf(empty);
assert.deepEqual(empty, []); // edge cases: nothing to mirror

const two = [1, 2]; // additional test
mirrorLeftHalf(two);
assert.deepEqual(two, [1, 1]);
console.log('Solution 25: all tests passed');
```

**Approach:** The mirror of slot `index` is slot `length - 1 - index`: slot 0 pairs with the last slot, slot 1 with the one before it, and so on. The loop visits only the left half (`Math.floor(length / 2)` slots) and overwrites each mirror slot with the left value. The left half is never written, so no value is lost, and for an odd length the middle slot is simply not visited.

**Dry run:** the call `mirrorLeftHalf([1, 2, 3, 4, 5, 6])`, where `halfLength` is 3.

| Step | `index` | Mirror slot (`5 - index`) | `items` afterwards |
|---|---|---|---|
| start | | | `[1, 2, 3, 4, 5, 6]` |
| 1 | 0 | 5 | `[1, 2, 3, 4, 5, 1]` |
| 2 | 1 | 4 | `[1, 2, 3, 4, 2, 1]` |
| 3 | 2 | 3 | `[1, 2, 3, 3, 2, 1]` |
| end | 3 | loop stops (`3 < 3` is false) | `[1, 2, 3, 3, 2, 1]` |

**Time complexity:** O(n), where n is the length: n / 2 writes.

**Space complexity:** O(1) auxiliary: the half length and the loop index.

**Edge cases:** Empty and one-element arrays have a half length of 0. For odd lengths the middle element is untouched.

**Additional test:** `[1, 2]` becomes `[1, 1]` (also asserted in the code above).

### Solution 26: Append All

```js
const assert = require('node:assert/strict');

function appendAll(target, extra) {
  const count = extra.length; // fixed before the loop: target may be the same array
  for (let index = 0; index < count; index++) {
    target.push(extra[index]);
  }
}

const list = [1, 2];
assert.equal(appendAll(list, [3, 4]), undefined);
assert.deepEqual(list, [1, 2, 3, 4]);

const twin = [1, 2];
appendAll(twin, twin);
assert.deepEqual(twin, [1, 2, 1, 2]); // the aliasing case

const same = [7];
appendAll(same, []);
assert.deepEqual(same, [7]); // edge case: nothing to append

const empty = []; // additional test
appendAll(empty, ['a']);
assert.deepEqual(empty, ['a']);
console.log('Solution 26: all tests passed');
```

**Approach:** When `target` and `extra` are one array, every `push` makes `extra` longer. A loop that tested `extra.length` each time would always find one more element to copy and never stop. Reading the length **once** into `count` freezes the end of the walk at the original length (rule 3 of the lesson). The indexes below `count` still hold the original elements, because `push` only adds at the back.

**Dry run:** the call `appendAll(twin, twin)` where `twin` is `[1, 2]`, so `count` is 2.

| Step | `index` | `index < 2`? | Pushed | `twin` afterwards |
|---|---|---|---|---|
| start | 0 | | | `[1, 2]` |
| 1 | 0 | yes | `twin[0]`, which is 1 | `[1, 2, 1]` |
| 2 | 1 | yes | `twin[1]`, which is 2 | `[1, 2, 1, 2]` |
| end | 2 | no, loop stops | | `[1, 2, 1, 2]` |

**Time complexity:** O(m), where m is the original length of `extra`: one `push` each.

**Space complexity:** O(1) auxiliary: the saved count and the loop index. (The target grows by m elements, which is the intended output.)

**Edge cases:** An empty `extra` changes nothing. An empty `target` simply receives the elements.

**Additional test:** appending `['a']` to an empty array gives `['a']` (also asserted in the code above).

### Solution 27: Move Item

```js
const assert = require('node:assert/strict');

function moveItem(items, fromIndex, toIndex) {
  const taken = items.splice(fromIndex, 1)[0];
  items.splice(toIndex, 0, taken);
}

const songs = ['a', 'b', 'c', 'd'];
assert.equal(moveItem(songs, 0, 2), undefined);
assert.deepEqual(songs, ['b', 'c', 'a', 'd']);

const other = ['a', 'b', 'c', 'd'];
moveItem(other, 3, 0);
assert.deepEqual(other, ['d', 'a', 'b', 'c']);

const still = ['a', 'b', 'c']; // edge case: same position
moveItem(still, 1, 1);
assert.deepEqual(still, ['a', 'b', 'c']);

const pair = [1, 2]; // additional test: swap the only two
moveItem(pair, 0, 1);
assert.deepEqual(pair, [2, 1]);
console.log('Solution 27: all tests passed');
```

**Approach:** First remove the element (`splice(fromIndex, 1)` returns an array holding it, so `[0]` is the element). That makes the array one shorter. Then insert the element at `toIndex`, which now means a position in the **final** array, exactly what the problem asks. Doing the steps in the other order would make the indexes shift by one in some cases.

**Dry run:** the call `moveItem(['a', 'b', 'c', 'd'], 0, 2)`, step by step.

| Step | Line | `taken` | `items` afterwards |
|---|---|---|---|
| start | | | `['a', 'b', 'c', 'd']` |
| 1 | `items.splice(0, 1)[0]` | `'a'` | `['b', 'c', 'd']` |
| 2 | `items.splice(2, 0, 'a')` | `'a'` | `['b', 'c', 'a', 'd']` |

**Time complexity:** O(n), where n is the length: each `splice` may slide up to n elements.

**Space complexity:** O(1) auxiliary: the removed element (the one-element array `splice` returns is temporary).

**Edge cases:** `fromIndex === toIndex` removes and reinserts at the same place, so nothing changes. Moving to the front or the back works with the same two lines.

**Additional test:** `moveItem([1, 2], 0, 1)` gives `[2, 1]` (also asserted in the code above).

### Solution 28: Swap the Halves

```js
const assert = require('node:assert/strict');

function swapTheHalves(items) {
  const half = Math.floor(items.length / 2);
  const offset = items.length - half; // distance from a left slot to its partner
  for (let index = 0; index < half; index++) {
    const spare = items[index];
    items[index] = items[index + offset];
    items[index + offset] = spare;
  }
}

const four = [1, 2, 3, 4];
assert.equal(swapTheHalves(four), undefined);
assert.deepEqual(four, [3, 4, 1, 2]);

const five = [1, 2, 3, 4, 5];
swapTheHalves(five);
assert.deepEqual(five, [4, 5, 3, 1, 2]); // the middle stays

const empty = [];
swapTheHalves(empty);
assert.deepEqual(empty, []);
const single = [1];
swapTheHalves(single);
assert.deepEqual(single, [1]); // edge cases: nothing to swap

const six = [1, 2, 3, 4, 5, 6]; // additional test
swapTheHalves(six);
assert.deepEqual(six, [4, 5, 6, 1, 2, 3]);
console.log('Solution 28: all tests passed');
```

**Approach:** Each slot of the left half has a partner in the right half that is always the same distance away. For four elements the distance is 2 (slot 0 pairs with slot 2); for five it is 3 (slot 0 pairs with slot 3, slot 1 with slot 4), because the middle slot is skipped. `length - half` gives that distance in both cases. Each pair is swapped with a spare variable; since every swap touches two different slots and each slot belongs to one pair, no value is lost.

**Dry run:** the call `swapTheHalves([1, 2, 3, 4, 5])`, where `half` is 2 and `offset` is 3.

| Step | `index` | Partner slot | `items` afterwards |
|---|---|---|---|
| start | | | `[1, 2, 3, 4, 5]` |
| 1 | 0 | 3 | `[4, 2, 3, 1, 5]` |
| 2 | 1 | 4 | `[4, 5, 3, 1, 2]` |
| end | 2 | loop stops (`2 < 2` is false) | `[4, 5, 3, 1, 2]` |

**Time complexity:** O(n), where n is the length: n / 2 swaps.

**Space complexity:** O(1) auxiliary: a few variables.

**Edge cases:** Empty and one-element arrays have `half` equal to 0. An odd length keeps its middle element.

**Additional test:** `[1, 2, 3, 4, 5, 6]` becomes `[4, 5, 6, 1, 2, 3]` (also asserted in the code above).

### Solution 29: Safe Swap

```js
const assert = require('node:assert/strict');

function isValidIndex(items, index) {
  return Number.isInteger(index) && index >= 0 && index < items.length;
}

function safeSwap(items, firstIndex, secondIndex) {
  if (!isValidIndex(items, firstIndex) || !isValidIndex(items, secondIndex)) {
    return false; // check first, change nothing
  }
  const spare = items[firstIndex];
  items[firstIndex] = items[secondIndex];
  items[secondIndex] = spare;
  return true;
}

const a = ['a', 'b', 'c'];
assert.equal(safeSwap(a, 0, 2), true);
assert.deepEqual(a, ['c', 'b', 'a']);

const b = ['a', 'b'];
assert.equal(safeSwap(b, 0, 5), false);
assert.deepEqual(b, ['a', 'b']); // too large: unchanged

const c = ['a', 'b'];
assert.equal(safeSwap(c, 0.5, 1), false);
assert.equal(safeSwap(c, -1, 0), false);
assert.equal(safeSwap(c, '1', 0), false); // additional test: a string is not a whole number
assert.deepEqual(c, ['a', 'b']);
assert.equal(safeSwap(c, 1, 1), true); // equal valid indexes count as valid
assert.equal(safeSwap([], 0, 0), false); // an empty array has no valid index
console.log('Solution 29: all tests passed');
```

**Approach:** Reading `items[5]` on a short array gives `undefined` with no error, so an unchecked swap would quietly write `undefined` into the array and lose a value. The helper `isValidIndex` asks three questions: is it a whole number, is it at least 0, is it below the length. Both indexes are checked **before** any slot is touched, so an invalid call changes nothing. Then the usual spare-variable swap runs.

**Dry run:** the call `safeSwap(['a', 'b'], 0, 5)`, step by step.

| Step | Check | Result |
|---|---|---|
| 1 | `isValidIndex(items, 0)` | whole, `0 >= 0`, `0 < 2`: true |
| 2 | `isValidIndex(items, 5)` | whole, `5 >= 0`, `5 < 2` is false: false |
| 3 | the `if` condition (either index invalid) | true, so `return false` before any change |

**Time complexity:** O(1): a few comparisons and at most three assignments.

**Space complexity:** O(1) auxiliary: the spare variable.

**Edge cases:** An empty array has no valid index, so every call returns `false`. Equal valid indexes return `true` and leave the array as it was.

**Additional test:** the string `'1'` is not a whole number, so `safeSwap(c, '1', 0)` returns `false` (also asserted in the code above).

### Solution 30: Matching Start

```js
const assert = require('node:assert/strict');

function matchingStartLength(first, second) {
  let shorter = first.length;
  if (second.length < shorter) {
    shorter = second.length;
  }
  let count = 0;
  while (count < shorter && first[count] === second[count]) {
    count = count + 1;
  }
  return count;
}

assert.equal(matchingStartLength([1, 2, 3, 9], [1, 2, 3, 4, 5]), 3);
assert.equal(matchingStartLength([5, 6], [7, 6]), 0);
assert.equal(matchingStartLength([], [1]), 0);
assert.equal(matchingStartLength(['a', 'b'], ['a', 'b']), 2); // identical arrays
assert.equal(matchingStartLength([1, 2, 3], [1, 2]), 2); // additional test: one is a prefix of the other
console.log('Solution 30: all tests passed');
```

**Approach:** One index, `count`, addresses both arrays at the same position. It must not pass the end of the **shorter** array, because past it one side has nothing to compare. The loop stops at the first mismatch, so `count` is exactly the number of leading positions that agreed. Neither array is changed.

**Dry run:** the call `matchingStartLength([1, 2, 3, 9], [1, 2, 3, 4, 5])`, where `shorter` is 4.

| Step | `count` | `count < 4`? | `first[count]` against `second[count]` | `count` afterwards |
|---|---|---|---|---|
| 1 | 0 | yes | 1 against 1: equal | 1 |
| 2 | 1 | yes | 2 against 2: equal | 2 |
| 3 | 2 | yes | 3 against 3: equal | 3 |
| 4 | 3 | yes | 9 against 4: different | stops at 3 |

**Time complexity:** O(k), where k is the length of the shared start (at most the shorter length): one comparison per matching position, plus one for the mismatch.

**Space complexity:** O(1) auxiliary: `shorter` and `count`.

**Edge cases:** An empty array gives 0. If one array is a prefix of the other, the count equals the shorter length.

**Additional test:** `matchingStartLength([1, 2, 3], [1, 2])` is 2 (also asserted in the code above).

### Solution 31: Rotate Into a New Array

```js
const assert = require('node:assert/strict');

function rotatedCopy(items, steps) {
  const length = items.length;
  const result = new Array(length).fill(null);
  for (let index = 0; index < length; index++) {
    result[(index + steps) % length] = items[index];
  }
  return result;
}

assert.deepEqual(rotatedCopy([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3]);
assert.deepEqual(rotatedCopy([1, 2, 3], 7), [3, 1, 2]);
assert.deepEqual(rotatedCopy([], 4), []); // the loop never runs, so % 0 is never evaluated
assert.deepEqual(rotatedCopy(['a', 'b', 'c'], 3), ['a', 'b', 'c']); // a full turn
const original = [1, 2]; // additional test: the input is untouched
assert.deepEqual(rotatedCopy(original, 1), [2, 1]);
assert.deepEqual(original, [1, 2]);
console.log('Solution 31: all tests passed');
```

**Approach:** Every element has exactly one destination: `(index + steps) % length`. Adding `steps` moves it right, and `%` wraps an index that passes the end back to the front. Because `steps` can be any size, the remainder also turns 7 steps on 3 elements into 1. Different source indexes always give different destinations, so each slot of `result` is written exactly once. The result array is created first with `fill(null)` so that it has the right length and no gaps.

**Dry run:** the call `rotatedCopy([1, 2, 3, 4, 5], 2)`, where `length` is 5.

| Step | `index` | `items[index]` | Destination `(index + 2) % 5` | `result` afterwards |
|---|---|---|---|---|
| start | | | | `[null, null, null, null, null]` |
| 1 | 0 | 1 | 2 | `[null, null, 1, null, null]` |
| 2 | 1 | 2 | 3 | `[null, null, 1, 2, null]` |
| 3 | 2 | 3 | 4 | `[null, null, 1, 2, 3]` |
| 4 | 3 | 4 | 0 | `[4, null, 1, 2, 3]` |
| 5 | 4 | 5 | 1 | `[4, 5, 1, 2, 3]` |

**Time complexity:** O(n), where n is the length: one write per element.

**Space complexity:** O(n) for the new array, which is the output; O(1) beyond it.

**Edge cases:** An empty array returns `[]` (the loop body, which holds the `% length`, never runs). `steps` equal to a multiple of the length returns the same order in a new array.

**Additional test:** `rotatedCopy([1, 2], 1)` is `[2, 1]` and the input stays `[1, 2]` (also asserted in the code above).

### Solution 32: Reverse in Groups

```js
const assert = require('node:assert/strict');

function reverseInGroups(items, groupSize) {
  for (let start = 0; start < items.length; start += groupSize) {
    let left = start;
    let right = start + groupSize - 1;
    if (right > items.length - 1) {
      right = items.length - 1; // the last block may be shorter
    }
    while (left < right) {
      const spare = items[left];
      items[left] = items[right];
      items[right] = spare;
      left = left + 1;
      right = right - 1;
    }
  }
}

const items = [1, 2, 3, 4, 5, 6, 7];
assert.equal(reverseInGroups(items, 3), undefined);
assert.deepEqual(items, [3, 2, 1, 6, 5, 4, 7]);

const small = [1, 2, 3];
reverseInGroups(small, 10);
assert.deepEqual(small, [3, 2, 1]); // one short block

const ones = [1, 2, 3];
reverseInGroups(ones, 1);
assert.deepEqual(ones, [1, 2, 3]); // groups of one never change anything

const four = [1, 2, 3, 4]; // additional test: even blocks
reverseInGroups(four, 2);
assert.deepEqual(four, [2, 1, 4, 3]);
const empty = [];
reverseInGroups(empty, 3);
assert.deepEqual(empty, []);
console.log('Solution 32: all tests passed');
```

**Approach:** The outer loop jumps from block to block by `groupSize`. For each block, `left` starts at the block's first slot and `right` at its last, clamped to the final index so a short last block works. The inner loop swaps `left` and `right` and moves them inwards until they meet: the in-place reversal from the lesson, applied to a range. Nothing outside the block is touched.

**Dry run:** the call `reverseInGroups([1, 2, 3, 4, 5, 6, 7], 3)`, step by step.

| Step | `start` | Block (`left` to `right`) | `items` afterwards |
|---|---|---|---|
| start | | | `[1, 2, 3, 4, 5, 6, 7]` |
| 1 | 0 | 0 to 2 | `[3, 2, 1, 4, 5, 6, 7]` |
| 2 | 3 | 3 to 5 | `[3, 2, 1, 6, 5, 4, 7]` |
| 3 | 6 | 6 to 8, clamped to 6 to 6: one element | `[3, 2, 1, 6, 5, 4, 7]` |
| end | 9 | `9 < 7` is false | `[3, 2, 1, 6, 5, 4, 7]` |

**Time complexity:** O(n), where n is the length: every element is swapped at most once.

**Space complexity:** O(1) auxiliary: a few indexes and a spare variable.

**Edge cases:** A `groupSize` of 1 reverses single elements (no change). A `groupSize` at least as large as the array reverses the whole array. An empty array never enters the outer loop.

**Additional test:** `[1, 2, 3, 4]` in groups of 2 becomes `[2, 1, 4, 3]` (also asserted in the code above).

### Solution 33: Pack the Seats

```js
const assert = require('node:assert/strict');

function packTheSeats(seats) {
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < seats.length; readIndex++) {
    if (seats[readIndex] !== '') {
      seats[writeIndex] = seats[readIndex];
      writeIndex = writeIndex + 1;
    }
  }
  seats.fill('', writeIndex); // blank the leftovers from writeIndex to the end
  return writeIndex;
}

const row = ['a', '', 'b', '', 'c'];
assert.equal(packTheSeats(row), 3);
assert.deepEqual(row, ['a', 'b', 'c', '', '']);

const empty = ['', ''];
assert.equal(packTheSeats(empty), 0);
assert.deepEqual(empty, ['', '']);

const none = [];
assert.equal(packTheSeats(none), 0);
assert.deepEqual(none, []); // edge case: no seats

const late = ['', 'x']; // additional test: one name at the back
assert.equal(packTheSeats(late), 1);
assert.deepEqual(late, ['x', '']);
console.log('Solution 33: all tests passed');
```

**Approach:** `readIndex` visits every slot once. `writeIndex` marks the next free slot at the front. When an occupied seat is found, it is copied to `writeIndex`, which then advances. The write index can never pass the read index, so a name is never overwritten before it has been read. After the loop the slots from `writeIndex` onwards hold stale copies, and `fill('', writeIndex)` blanks them.

**Dry run:** the call `packTheSeats(['a', '', 'b', '', 'c'])`, step by step.

| Step | `readIndex` | `seats[readIndex]` | Action | `writeIndex` afterwards | `seats` afterwards |
|---|---|---|---|---|---|
| start | | | | 0 | `['a', '', 'b', '', 'c']` |
| 1 | 0 | `'a'` | copy to slot 0 | 1 | `['a', '', 'b', '', 'c']` |
| 2 | 1 | `''` | skip | 1 | same |
| 3 | 2 | `'b'` | copy to slot 1 | 2 | `['a', 'b', 'b', '', 'c']` |
| 4 | 3 | `''` | skip | 2 | same |
| 5 | 4 | `'c'` | copy to slot 2 | 3 | `['a', 'b', 'c', '', 'c']` |
| end | | | `fill('', 3)` | 3 | `['a', 'b', 'c', '', '']` |

**Time complexity:** O(n), where n is the length: one pass plus one `fill` of at most n slots. Repeated `splice` would be O(n²).

**Space complexity:** O(1) auxiliary: two indexes.

**Edge cases:** All seats empty: nothing is copied, `fill` rewrites `''` over `''`, and 0 is returned. No seats: nothing happens.

**Additional test:** `['', 'x']` becomes `['x', '']` and returns 1 (also asserted in the code above).

### Solution 34: Keep Every Second In Place

```js
const assert = require('node:assert/strict');

function keepEverySecondInPlace(items) {
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < items.length; readIndex += 2) {
    items[writeIndex] = items[readIndex];
    writeIndex = writeIndex + 1;
  }
  items.length = writeIndex;
}

const items = [10, 20, 30, 40, 50];
assert.equal(keepEverySecondInPlace(items), undefined);
assert.deepEqual(items, [10, 30, 50]);

const letters = ['a', 'b', 'c', 'd'];
keepEverySecondInPlace(letters);
assert.deepEqual(letters, ['a', 'c']);

const single = [1];
keepEverySecondInPlace(single);
assert.deepEqual(single, [1]);
const empty = [];
keepEverySecondInPlace(empty);
assert.deepEqual(empty, []); // edge cases

const same = [7, 8, 9]; // additional test: the same array object is changed
const alias = same;
keepEverySecondInPlace(same);
assert.deepEqual(alias, [7, 9]);
console.log('Solution 34: all tests passed');
```

**Approach:** The read index jumps by 2 and the write index by 1, so the write index is always at or behind the read index. The slot being overwritten is therefore either the slot just read or one whose value was already copied, and no unread element is ever lost. After the loop the first `writeIndex` slots hold the answer, and `length = writeIndex` cuts the stale tail. Unlike problem 03, no second array is needed.

**Dry run:** the call `keepEverySecondInPlace([10, 20, 30, 40, 50])`, step by step.

| Step | `readIndex` | Copy | `writeIndex` afterwards | `items` afterwards |
|---|---|---|---|---|
| start | | | 0 | `[10, 20, 30, 40, 50]` |
| 1 | 0 | `items[0] = items[0]` | 1 | `[10, 20, 30, 40, 50]` |
| 2 | 2 | `items[1] = items[2]` | 2 | `[10, 30, 30, 40, 50]` |
| 3 | 4 | `items[2] = items[4]` | 3 | `[10, 30, 50, 40, 50]` |
| end | 6 | loop stops; `length = 3` | 3 | `[10, 30, 50]` |

**Time complexity:** O(n), where n is the length: about n / 2 copies.

**Space complexity:** O(1) auxiliary: two indexes.

**Edge cases:** Empty arrays never enter the loop (length 0). A one-element array keeps its element.

**Additional test:** `[7, 8, 9]` becomes `[7, 9]`, seen through a second name for the same array (also asserted in the code above).

### Solution 35: Squeeze Repeats

```js
const assert = require('node:assert/strict');

function squeezeRepeats(items) {
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < items.length; readIndex++) {
    if (writeIndex === 0 || items[readIndex] !== items[writeIndex - 1]) {
      items[writeIndex] = items[readIndex];
      writeIndex = writeIndex + 1;
    }
  }
  items.length = writeIndex;
  return writeIndex;
}

const items = [1, 1, 2, 2, 2, 3, 1, 1];
assert.equal(squeezeRepeats(items), 4);
assert.deepEqual(items, [1, 2, 3, 1]);

const same = [7, 7, 7];
assert.equal(squeezeRepeats(same), 1);
assert.deepEqual(same, [7]);

const empty = [];
assert.equal(squeezeRepeats(empty), 0); // edge case
const distinct = [1, 2, 3]; // additional test: nothing to squeeze
assert.equal(squeezeRepeats(distinct), 3);
assert.deepEqual(distinct, [1, 2, 3]);
console.log('Solution 35: all tests passed');
```

**Approach:** The kept part of the array is the prefix `items[0 .. writeIndex - 1]`. A newly read element is kept only if it differs from the **last kept** element, `items[writeIndex - 1]`. When nothing has been kept yet (`writeIndex === 0`) there is no last kept element, so the first element is always kept; testing this first also stops the code from reading `items[-1]`. Comparing with the last kept element, not with the previous element read, is what lets a run of any length collapse.

**Dry run:** the call `squeezeRepeats([1, 1, 2, 2, 2, 3, 1, 1])`, step by step.

| Step | `readIndex` | Value | Compared with last kept | `writeIndex` afterwards | `items` afterwards |
|---|---|---|---|---|---|
| start | | | | 0 | `[1, 1, 2, 2, 2, 3, 1, 1]` |
| 1 | 0 | 1 | nothing kept yet: keep | 1 | `[1, 1, 2, 2, 2, 3, 1, 1]` |
| 2 | 1 | 1 | equals 1: skip | 1 | same |
| 3 | 2 | 2 | differs from 1: keep | 2 | `[1, 2, 2, 2, 2, 3, 1, 1]` |
| 4 | 3 and 4 | 2, 2 | equal to 2: skip | 2 | same |
| 5 | 5 | 3 | differs from 2: keep | 3 | `[1, 2, 3, 2, 2, 3, 1, 1]` |
| 6 | 6 | 1 | differs from 3: keep | 4 | `[1, 2, 3, 1, 2, 3, 1, 1]` |
| 7 | 7 | 1 | equals 1: skip | 4 | same |
| end | | | `length = 4` | 4 | `[1, 2, 3, 1]` |

**Time complexity:** O(n), where n is the length: one pass.

**Space complexity:** O(1) auxiliary: two indexes.

**Edge cases:** An empty array returns 0. An array with no neighbours equal is unchanged. Equal values separated by something else (the two 1 runs) are both kept.

**Additional test:** `[1, 2, 3]` returns 3 and stays `[1, 2, 3]` (also asserted in the code above).

### Solution 36: Partition Around a Pivot

```js
const assert = require('node:assert/strict');

function partitionAroundPivot(numbers, pivot) {
  let left = 0;
  let right = numbers.length - 1;
  while (left <= right) {
    if (numbers[left] < pivot) {
      left = left + 1; // already in the small group
    } else {
      const spare = numbers[left];
      numbers[left] = numbers[right]; // send the large number to the back
      numbers[right] = spare;
      right = right - 1; // the back slot is settled; the swapped-in number is checked next
    }
  }
  return left;
}

// Test helper: checks both groups and that no element was lost or invented.
function partitionAndCheck(original, pivot) {
  const numbers = original.slice();
  const boundary = partitionAroundPivot(numbers, pivot);
  for (let index = 0; index < numbers.length; index++) {
    if (index < boundary) {
      assert.ok(numbers[index] < pivot);
    } else {
      assert.ok(numbers[index] >= pivot);
    }
  }
  const ascending = (a, b) => a - b;
  assert.deepEqual(numbers.slice().sort(ascending), original.slice().sort(ascending));
  return boundary;
}

assert.equal(partitionAndCheck([5, 1, 8, 3, 9, 2], 5), 3);
assert.equal(partitionAndCheck([4, 4, 4], 4), 0);
assert.equal(partitionAndCheck([], 4), 0); // edge case: empty
assert.equal(partitionAndCheck([1, 2, 3], 10), 3); // additional test: everything is small
assert.equal(partitionAndCheck([9, 1], 5), 1);
console.log('Solution 36: all tests passed');
```

**Approach:** The array is split into three zones: slots before `left` are known to be small, slots after `right` are known to be large, and the slots from `left` to `right` have not been looked at. Look at `numbers[left]`. If it is small, it already belongs on the left: grow the small zone. Otherwise swap it with `numbers[right]`: the large number lands in the large zone and `right` shrinks, while the number that arrived at `left` is unchecked and is examined next (so `left` does not move). Every round shrinks the unchecked zone by one, so the loop ends when it is empty, and `left` is then the boundary.

**Dry run:** the call `partitionAroundPivot([5, 1, 8, 3, 9, 2], 5)`, step by step.

| Step | `left` | `right` | `numbers[left]` | Action | `numbers` afterwards |
|---|---|---|---|---|---|
| start | 0 | 5 | | | `[5, 1, 8, 3, 9, 2]` |
| 1 | 0 | 5 | 5 | not below 5: swap with slot 5, `right` becomes 4 | `[2, 1, 8, 3, 9, 5]` |
| 2 | 0 | 4 | 2 | below 5: `left` becomes 1 | same |
| 3 | 1 | 4 | 1 | below 5: `left` becomes 2 | same |
| 4 | 2 | 4 | 8 | swap with slot 4, `right` becomes 3 | `[2, 1, 9, 3, 8, 5]` |
| 5 | 2 | 3 | 9 | swap with slot 3, `right` becomes 2 | `[2, 1, 3, 9, 8, 5]` |
| 6 | 2 | 2 | 3 | below 5: `left` becomes 3 | same |
| end | 3 | 2 | | `3 <= 2` is false, return 3 | `[2, 1, 3, 9, 8, 5]` |

**Time complexity:** O(n), where n is the length: each round either moves `left` forward or `right` backward, so there are at most n rounds.

**Space complexity:** O(1) auxiliary: two indexes and a spare variable.

**Edge cases:** An empty array returns 0. If everything is small, `left` runs to the end and returns n. If nothing is small, every slot is swapped to the back and 0 is returned.

**Additional test:** `[1, 2, 3]` with pivot 10 returns 3 (also asserted in the code above).

### Solution 37: Merge Without Repeats

```js
const assert = require('node:assert/strict');

function mergeWithoutRepeats(first, second) {
  const merged = [];
  let a = 0;
  let b = 0;
  while (a < first.length && b < second.length) {
    if (first[a] < second[b]) {
      merged.push(first[a]);
      a = a + 1;
    } else if (first[a] > second[b]) {
      merged.push(second[b]);
      b = b + 1;
    } else {
      merged.push(first[a]); // equal: one copy, and both lists move on
      a = a + 1;
      b = b + 1;
    }
  }
  while (a < first.length) {
    merged.push(first[a]);
    a = a + 1;
  }
  while (b < second.length) {
    merged.push(second[b]);
    b = b + 1;
  }
  return merged;
}

assert.deepEqual(mergeWithoutRepeats([1, 2, 4], [2, 3, 4, 5]), [1, 2, 3, 4, 5]);
assert.deepEqual(mergeWithoutRepeats([], [1]), [1]);
assert.deepEqual(mergeWithoutRepeats([], []), []);
assert.deepEqual(mergeWithoutRepeats([1, 3], [1, 3]), [1, 3]); // identical lists
const low = [1, 2]; // additional test: no overlap at all, inputs untouched
const high = [5, 6];
assert.deepEqual(mergeWithoutRepeats(high, low), [1, 2, 5, 6]);
assert.deepEqual(low, [1, 2]);
assert.deepEqual(high, [5, 6]);
console.log('Solution 37: all tests passed');
```

**Approach:** `a` and `b` mark the next unused element of each list. Because both lists are in increasing order, the smaller of the two fronts is the smallest number not yet merged. Take it and move that list's index. If the two fronts are equal, the number appears in both lists: take one copy and move **both** indexes. When one list is used up, everything left in the other is larger than anything merged so far, so it is copied unchanged. Each list is strictly increasing, so no repeats can come from within a list.

**Dry run:** the call `mergeWithoutRepeats([1, 2, 4], [2, 3, 4, 5])`, step by step.

| Step | `a` | `b` | `first[a]` against `second[b]` | Taken | `merged` afterwards |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 against 2: smaller | 1 from `first` | `[1]` |
| 2 | 1 | 0 | 2 against 2: equal | 2, both move | `[1, 2]` |
| 3 | 2 | 1 | 4 against 3: larger | 3 from `second` | `[1, 2, 3]` |
| 4 | 2 | 2 | 4 against 4: equal | 4, both move | `[1, 2, 3, 4]` |
| 5 | 3 | 3 | `first` is used up, main loop ends | | `[1, 2, 3, 4]` |
| 6 | 3 | 3 | leftover loop for `second` | 5 | `[1, 2, 3, 4, 5]` |

**Time complexity:** O(m + n), where m and n are the two lengths: each round moves at least one index forward, and no element is visited twice.

**Space complexity:** O(m + n) for the merged array, which is the output; O(1) beyond it.

**Edge cases:** An empty list makes the main loop skip, and the other list is copied by a leftover loop. Identical lists give one copy of each number.

**Additional test:** `[5, 6]` merged with `[1, 2]` gives `[1, 2, 5, 6]`, and neither input changes (also asserted in the code above).

### Solution 38: Serve in Batches

```js
const assert = require('node:assert/strict');

function serveInBatches(tickets, batchSize) {
  const batches = [];
  let head = 0;
  let slidesAvoided = 0;
  while (head < tickets.length) {
    let end = head + batchSize;
    if (end > tickets.length) {
      end = tickets.length;
    }
    batches.push(tickets.slice(head, end));
    const waiting = tickets.length - head;
    const served = end - head;
    slidesAvoided = slidesAvoided + (waiting - served); // what splice(0, served) would have slid
    head = end;
  }
  return { batches: batches, slidesAvoided: slidesAvoided };
}

assert.deepEqual(serveInBatches([1, 2, 3, 4, 5, 6, 7], 3), {
  batches: [[1, 2, 3], [4, 5, 6], [7]],
  slidesAvoided: 5,
});
assert.deepEqual(serveInBatches([], 3), { batches: [], slidesAvoided: 0 });
assert.deepEqual(serveInBatches([1, 2], 5), { batches: [[1, 2]], slidesAvoided: 0 });
const queue = [1, 2, 3, 4]; // additional test: one at a time, and the queue is untouched
assert.deepEqual(serveInBatches(queue, 1), { batches: [[1], [2], [3], [4]], slidesAvoided: 6 });
assert.deepEqual(queue, [1, 2, 3, 4]);
console.log('Solution 38: all tests passed');
```

**Approach:** Instead of removing served tickets from the front (which makes everyone behind slide forward), the code leaves the array alone and remembers where the queue now starts: the **head index**. `slice(head, end)` copies one batch, and `head` jumps to `end`. The number of slides avoided per round is the number of tickets still waiting after the served ones: `waiting - served`, because those are the elements `splice(0, served)` would have moved.

**Dry run:** the call `serveInBatches([1, 2, 3, 4, 5, 6, 7], 3)`, step by step.

| Step | `head` | `end` | `waiting` | `served` | Batch | `slidesAvoided` afterwards |
|---|---|---|---|---|---|---|
| 1 | 0 | 3 | 7 | 3 | `[1, 2, 3]` | 4 |
| 2 | 3 | 6 | 4 | 3 | `[4, 5, 6]` | 5 |
| 3 | 6 | 7 (clamped from 9) | 1 | 1 | `[7]` | 5 |
| end | 7 | | | | `7 < 7` is false | 5 |

**Time complexity:** O(n), where n is the number of tickets: every ticket is copied into exactly one batch. The `splice(0, ...)` version would be O(n²) overall, because every round slides all waiting tickets.

**Space complexity:** O(n) for the batches, which are the output; O(1) beyond it.

**Edge cases:** An empty queue returns no batches. A batch size larger than the queue gives one batch and avoids nothing.

**Additional test:** one at a time on `[1, 2, 3, 4]` avoids 3 + 2 + 1 + 0 = 6 slides (also asserted in the code above).

### Solution 39: Running Totals In Place and Back

```js
const assert = require('node:assert/strict');

function runningTotalsInPlace(numbers) {
  for (let index = 1; index < numbers.length; index++) {
    numbers[index] = numbers[index] + numbers[index - 1]; // the left neighbour is already a total
  }
}

function undoRunningTotals(numbers) {
  for (let index = numbers.length - 1; index >= 1; index--) {
    numbers[index] = numbers[index] - numbers[index - 1]; // the left neighbour is still a total
  }
}

const nums = [3, 1, 4, 1, 5];
assert.equal(runningTotalsInPlace(nums), undefined);
assert.deepEqual(nums, [3, 4, 8, 9, 14]);
undoRunningTotals(nums);
assert.deepEqual(nums, [3, 1, 4, 1, 5]);

const empty = [];
runningTotalsInPlace(empty);
undoRunningTotals(empty);
assert.deepEqual(empty, []);
const single = [5];
runningTotalsInPlace(single);
undoRunningTotals(single);
assert.deepEqual(single, [5]); // edge cases: no neighbour to use

const mixed = [2, -2, 0, 7]; // additional test: negatives and zero
runningTotalsInPlace(mixed);
assert.deepEqual(mixed, [2, 0, 0, 7]);
undoRunningTotals(mixed);
assert.deepEqual(mixed, [2, -2, 0, 7]);

const wrong = [3, 4, 8, 9, 14]; // walking forward to undo uses slots that are no longer totals
for (let index = 1; index < wrong.length; index++) {
  wrong[index] = wrong[index] - wrong[index - 1];
}
assert.deepEqual(wrong, [3, 1, 7, 2, 12]); // not the original [3, 1, 4, 1, 5]
console.log('Solution 39: all tests passed');
```

**Approach:** Forward, each slot adds the slot to its left, which has already become a total by the time we reach it, so one pass builds all the totals. To undo, slot `i` must subtract the total stored at `i - 1`. Walking **forward**, slot `i - 1` has just been restored to a plain number and no longer holds the total, which gives wrong answers (the last assertion shows this). Walking **backward**, slot `i - 1` has not been touched yet and still holds the total. So the direction of the walk must match which values are still needed.

**Dry run:** the call `undoRunningTotals([3, 4, 8, 9, 14])`, backwards.

| Step | `index` | Line | `numbers` afterwards |
|---|---|---|---|
| start | 4 | | `[3, 4, 8, 9, 14]` |
| 1 | 4 | `14 - 9` is 5 | `[3, 4, 8, 9, 5]` |
| 2 | 3 | `9 - 8` is 1 | `[3, 4, 8, 1, 5]` |
| 3 | 2 | `8 - 4` is 4 | `[3, 4, 4, 1, 5]` |
| 4 | 1 | `4 - 3` is 1 | `[3, 1, 4, 1, 5]` |
| end | 0 | loop stops (`0 >= 1` is false) | `[3, 1, 4, 1, 5]` |

**Time complexity:** O(n) for each function, where n is the length: one pass.

**Space complexity:** O(1) auxiliary for each: only the loop index.

**Edge cases:** Empty and one-element arrays have no neighbour to use, so both loops do nothing. Negative numbers and zero work because only addition and subtraction are used.

**Additional test:** `[2, -2, 0, 7]` becomes `[2, 0, 0, 7]` and back (also asserted in the code above).

### Solution 40: Splice Versus Compaction

```js
const assert = require('node:assert/strict');

function compareRemovalWork(numbers, target) {
  const backwardsCopy = numbers.slice();
  let backwards = 0;
  for (let index = backwardsCopy.length - 1; index >= 0; index--) {
    if (backwardsCopy[index] === target) {
      backwards = backwards + (backwardsCopy.length - index - 1); // elements after it slide
      backwardsCopy.splice(index, 1);
    }
  }

  const compactCopy = numbers.slice();
  let readWrite = 0;
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < compactCopy.length; readIndex++) {
    if (compactCopy[readIndex] !== target) {
      if (readIndex !== writeIndex) {
        compactCopy[writeIndex] = compactCopy[readIndex];
        readWrite = readWrite + 1; // a kept element moved to a different slot
      }
      writeIndex = writeIndex + 1;
    }
  }
  compactCopy.length = writeIndex;
  return { backwards: backwards, readWrite: readWrite };
}

assert.deepEqual(compareRemovalWork([0, 4, 0, 0, 5, 6, 0], 0), { backwards: 7, readWrite: 3 });
assert.deepEqual(compareRemovalWork([1, 2, 3], 9), { backwards: 0, readWrite: 0 });
assert.deepEqual(compareRemovalWork([0, 0, 0], 0), { backwards: 0, readWrite: 0 }); // nothing is kept
const input = [0, 1, 2, 3];
assert.deepEqual(compareRemovalWork(input, 0), { backwards: 3, readWrite: 3 });
assert.deepEqual(input, [0, 1, 2, 3]); // the input is untouched
const big = new Array(100).fill(0).concat(new Array(100).fill(1)); // additional test
assert.deepEqual(compareRemovalWork(big, 0), { backwards: 10000, readWrite: 100 });
console.log('Solution 40: all tests passed');
```

**Approach:** Both strategies run on copies, each with its own counter. For the backwards loop, the cost of removing the element at `index` is the number of elements after it at that moment, `length - index - 1`, added **before** the `splice`. For compaction, an element costs one slide only when it lands in a different slot (`readIndex !== writeIndex`). The comparison shows the point of the read/write index: each kept element moves **at most once**, whereas with `splice` the same elements can slide again for every removal in front of them.

**Dry run:** the call `compareRemovalWork([0, 4, 0, 0, 5, 6, 0], 0)`. First the backwards strategy.

| Step | `index` of a zero | Slides (`length - index - 1`) | Array afterwards | `backwards` total |
|---|---|---|---|---|
| 1 | 6 | `7 - 6 - 1 = 0` | `[0, 4, 0, 0, 5, 6]` | 0 |
| 2 | 3 | `6 - 3 - 1 = 2` | `[0, 4, 0, 5, 6]` | 2 |
| 3 | 2 | `5 - 2 - 1 = 2` | `[0, 4, 5, 6]` | 4 |
| 4 | 0 | `4 - 0 - 1 = 3` | `[4, 5, 6]` | 7 |

Then compaction: the kept elements 4, 5 and 6 sit at read indexes 1, 4, 5 and are written to slots 0, 1, 2.

| Step | `readIndex` | Value | `writeIndex` before | Moves to a different slot? | `readWrite` total |
|---|---|---|---|---|---|
| 1 | 1 | 4 | 0 | yes | 1 |
| 2 | 4 | 5 | 1 | yes | 2 |
| 3 | 5 | 6 | 2 | yes | 3 |

**Time complexity:** O(n²) in the worst case for the first strategy and O(n) for the second, where n is the length; this function runs both, so it is O(n²) overall.

**Space complexity:** O(n) auxiliary for the two copies (O(1) for the strategies themselves).

**Edge cases:** No match gives zero for both. When everything matches nothing is kept, so compaction moves nothing.

**Additional test:** 100 zeros followed by 100 ones: each of the 100 backward removals slides the 100 ones, so `backwards` is 10000, while compaction moves each one once, so `readWrite` is 100 (also asserted in the code above).

### Solution 41: Rotate Left in Place

```js
const assert = require('node:assert/strict');

function reverseSlots(items, start, end) {
  let left = start;
  let right = end;
  while (left < right) {
    const spare = items[left];
    items[left] = items[right];
    items[right] = spare;
    left = left + 1;
    right = right - 1;
  }
}

function rotateLeftInPlace(items, steps) {
  if (items.length < 2) {
    return;
  }
  const shift = steps % items.length;
  reverseSlots(items, 0, shift - 1); // the part that moves to the back
  reverseSlots(items, shift, items.length - 1); // the part that moves to the front
  reverseSlots(items, 0, items.length - 1); // flip everything into the right order
}

const days = [1, 2, 3, 4, 5, 6, 7];
assert.equal(rotateLeftInPlace(days, 2), undefined);
assert.deepEqual(days, [3, 4, 5, 6, 7, 1, 2]);

const few = [1, 2, 3];
rotateLeftInPlace(few, 7);
assert.deepEqual(few, [2, 3, 1]); // 7 % 3 is 1

const whole = [1, 2, 3];
rotateLeftInPlace(whole, 3);
assert.deepEqual(whole, [1, 2, 3]); // a full turn
const single = [9]; // edge cases: nothing to rotate
rotateLeftInPlace(single, 5);
assert.deepEqual(single, [9]);
const empty = [];
rotateLeftInPlace(empty, 5);
assert.deepEqual(empty, []);
console.log('Solution 41: all tests passed');
```

**Approach:** Split the array into a front part `A` (the first `shift` elements) and a back part `B`. We want `B A`. Reversing each part separately and then reversing the whole thing gives exactly that: `reverse(reverse(A) reverse(B))` is `B A`. Each reversal swaps pairs inside the same array, so no element needs more room than a spare variable. When `shift` is 0, the first call is `reverseSlots(items, 0, -1)`, which does nothing, and the other two calls cancel each other out.

**Dry run:** the call `rotateLeftInPlace([1, 2, 3, 4, 5, 6, 7], 2)`, where `shift` is 2.

| Step | Call | `items` afterwards |
|---|---|---|
| start | | `[1, 2, 3, 4, 5, 6, 7]` |
| 1 | `reverseSlots(items, 0, 1)` | `[2, 1, 3, 4, 5, 6, 7]` |
| 2 | `reverseSlots(items, 2, 6)` | `[2, 1, 7, 6, 5, 4, 3]` |
| 3 | `reverseSlots(items, 0, 6)` | `[3, 4, 5, 6, 7, 1, 2]` |

**Time complexity:** O(n), where n is the length: every element is swapped at most twice, whatever `steps` is. Repeating the `shift`-and-`push` rotation of problem 20 costs O(steps * n).

**Space complexity:** O(1) auxiliary: a few indexes and a spare variable.

**Edge cases:** Empty and one-element arrays return early (so `% 0` is never computed). A multiple of the length leaves the array as it was.

**Additional test:** `[1, 2, 3]` rotated by 3 stays `[1, 2, 3]` (also asserted in the code above).

### Solution 42: Reverse the Words In Place

```js
const assert = require('node:assert/strict');

function reverseSlots(items, start, end) {
  let left = start;
  let right = end;
  while (left < right) {
    const spare = items[left];
    items[left] = items[right];
    items[right] = spare;
    left = left + 1;
    right = right - 1;
  }
}

function reverseWordsInPlace(chars) {
  reverseSlots(chars, 0, chars.length - 1); // words in the right order, letters backwards
  let wordStart = 0;
  for (let index = 0; index <= chars.length; index++) {
    if (index === chars.length || chars[index] === ' ') {
      reverseSlots(chars, wordStart, index - 1); // put this word's letters back
      wordStart = index + 1;
    }
  }
}

const text = 'cat dog'.split('');
assert.equal(reverseWordsInPlace(text), undefined);
assert.equal(text.join(''), 'dog cat');

const one = 'hi'.split('');
reverseWordsInPlace(one);
assert.equal(one.join(''), 'hi');

const empty = [];
reverseWordsInPlace(empty);
assert.deepEqual(empty, []); // edge case

const sentence = 'the sky is blue'.split(''); // additional test
reverseWordsInPlace(sentence);
assert.equal(sentence.join(''), 'blue is sky the');
console.log('Solution 42: all tests passed');
```

**Approach:** Reversing the whole array reverses the order of the words, but also the letters inside each word. A second pass finds each word (it ends at a space or at the end of the array) and reverses it again, which restores its letters. Everything happens by swapping slots inside the one array. The loop runs to `index === chars.length` so that the last word, which is followed by no space, is handled too.

**Dry run:** the call `reverseWordsInPlace(['c', 'a', 't', ' ', 'd', 'o', 'g'])`, shown as text.

| Step | Action | `chars.join('')` afterwards |
|---|---|---|
| start | | `cat dog` |
| 1 | reverse slots 0 to 6 | `god tac` |
| 2 | `index` 3 is a space: reverse slots 0 to 2, `wordStart` becomes 4 | `dog tac` |
| 3 | `index` 7 equals the length: reverse slots 4 to 6 | `dog cat` |

**Time complexity:** O(n), where n is the number of characters: each character is swapped at most twice.

**Space complexity:** O(1) auxiliary: a few indexes and a spare variable.

**Edge cases:** An empty array: the first reversal does nothing, and the loop reaches `index === 0 === chars.length` and reverses slots 0 to -1, which also does nothing. A single word comes back unchanged.

**Additional test:** `'the sky is blue'` becomes `'blue is sky the'` (also asserted in the code above).

### Solution 43: Merge Into the First Array

```js
const assert = require('node:assert/strict');

function mergeIntoFirst(first, m, second) {
  let a = m - 1; // last real number of first
  let b = second.length - 1; // last number of second
  let write = first.length - 1; // the slot to fill, starting at the back
  while (b >= 0) {
    if (a >= 0 && first[a] > second[b]) {
      first[write] = first[a];
      a = a - 1;
    } else {
      first[write] = second[b];
      b = b - 1;
    }
    write = write - 1;
  }
}

const first = [1, 3, 5, 0, 0, 0];
assert.equal(mergeIntoFirst(first, 3, [2, 4, 6]), undefined);
assert.deepEqual(first, [1, 2, 3, 4, 5, 6]);

const low = [4, 5, 0, 0, 0];
mergeIntoFirst(low, 2, [1, 2, 3]);
assert.deepEqual(low, [1, 2, 3, 4, 5]); // second is entirely smaller

const onlySecond = [0];
mergeIntoFirst(onlySecond, 0, [7]);
assert.deepEqual(onlySecond, [7]); // edge case: first holds no real numbers
const noSecond = [1, 2];
mergeIntoFirst(noSecond, 2, []);
assert.deepEqual(noSecond, [1, 2]); // edge case: nothing to merge

const ties = [2, 2, 0, 0]; // additional test: equal numbers
mergeIntoFirst(ties, 2, [2, 2]);
assert.deepEqual(ties, [2, 2, 2, 2]);
console.log('Solution 43: all tests passed');
```

**Approach:** The unused slots are at the **back** of `first`, so the largest number can be placed there without overwriting anything that is still needed. Each round compares the last unused number of `first` with the last unused number of `second`, writes the larger into the write slot and moves that list's index down. The write index is always at or ahead of `a`, so a number of `first` is only overwritten after it has been copied. When `second` is used up, the numbers still left in `first` are already in their final slots, so the loop ends.

**Dry run:** the call `mergeIntoFirst([1, 3, 5, 0, 0, 0], 3, [2, 4, 6])`, step by step.

| Step | `a` | `b` | `write` | Larger candidate | `first` afterwards |
|---|---|---|---|---|---|
| start | 2 | 2 | 5 | | `[1, 3, 5, 0, 0, 0]` |
| 1 | 2 | 2 | 5 | `5 > 6`? no: take 6 | `[1, 3, 5, 0, 0, 6]` |
| 2 | 2 | 1 | 4 | `5 > 4`: take 5 | `[1, 3, 5, 0, 5, 6]` |
| 3 | 1 | 1 | 3 | `3 > 4`? no: take 4 | `[1, 3, 5, 4, 5, 6]` |
| 4 | 1 | 0 | 2 | `3 > 2`: take 3 | `[1, 3, 3, 4, 5, 6]` |
| 5 | 0 | 0 | 1 | `1 > 2`? no: take 2 | `[1, 2, 3, 4, 5, 6]` |
| end | 0 | -1 | 0 | `b >= 0` is false | `[1, 2, 3, 4, 5, 6]` |

**Time complexity:** O(m + n), where m is the real length of `first` and n is the length of `second`: each round places one number.

**Space complexity:** O(1) auxiliary: three indexes. No third array is used.

**Edge cases:** An empty `second` skips the loop. A `first` with no real numbers (`m` 0) takes everything from `second`.

**Additional test:** `[2, 2, 0, 0]` merged with `[2, 2]` gives `[2, 2, 2, 2]` (also asserted in the code above).

### Solution 44: Negatives, Zeros, Positives

```js
const assert = require('node:assert/strict');

function threeWaySplit(numbers) {
  let low = 0; // slots before low hold negatives
  let mid = 0; // slots from low to mid - 1 hold zeros; mid is the next to examine
  let high = numbers.length - 1; // slots after high hold positives
  while (mid <= high) {
    if (numbers[mid] < 0) {
      const spare = numbers[low];
      numbers[low] = numbers[mid];
      numbers[mid] = spare;
      low = low + 1;
      mid = mid + 1;
    } else if (numbers[mid] === 0) {
      mid = mid + 1;
    } else {
      const spare = numbers[mid];
      numbers[mid] = numbers[high];
      numbers[high] = spare;
      high = high - 1; // the number that arrived at mid is unchecked, so mid stays
    }
  }
}

// Test helper: zones must never go backwards, and no number may be lost or invented.
function splitAndCheck(original) {
  const numbers = original.slice();
  threeWaySplit(numbers);
  let zone = 0;
  for (const number of numbers) {
    let kind = 1;
    if (number < 0) {
      kind = 0;
    } else if (number > 0) {
      kind = 2;
    }
    assert.ok(kind >= zone);
    zone = kind;
  }
  const ascending = (a, b) => a - b;
  assert.deepEqual(numbers.slice().sort(ascending), original.slice().sort(ascending));
  return numbers;
}

assert.deepEqual(splitAndCheck([2, 0, -1, 1, -3]), [-3, -1, 0, 1, 2]);
assert.deepEqual(splitAndCheck([0, 0]), [0, 0]);
assert.deepEqual(splitAndCheck([]), []); // edge case: empty
assert.equal(splitAndCheck([3, -1, 0, 2, -5, 0, 1]).length, 7); // additional test: mixed
assert.deepEqual(splitAndCheck([1, -1]), [-1, 1]);
console.log('Solution 44: all tests passed');
```

**Approach:** The array is divided into four zones by three indexes: negatives (before `low`), zeros (`low` to `mid - 1`), unchecked (`mid` to `high`) and positives (after `high`). Each round examines `numbers[mid]`. A **negative** goes to the front of the zeros: swap it with `numbers[low]`, which holds a zero (or is the same slot), and both `low` and `mid` grow. A **zero** is already in the right zone, so only `mid` grows. A **positive** is swapped to the back, and `high` shrinks. The swapped-in number has not been checked, so `mid` stays. Every round shrinks the unchecked zone, so the loop ends after at most n rounds.

**Dry run:** the call `threeWaySplit([2, 0, -1, 1, -3])`, step by step.

| Step | `low` | `mid` | `high` | `numbers[mid]` | Action | `numbers` afterwards |
|---|---|---|---|---|---|---|
| start | 0 | 0 | 4 | | | `[2, 0, -1, 1, -3]` |
| 1 | 0 | 0 | 4 | 2 | positive: swap with slot 4, `high` 3 | `[-3, 0, -1, 1, 2]` |
| 2 | 0 | 0 | 3 | -3 | negative: swap with slot 0 (itself), `low` 1, `mid` 1 | same |
| 3 | 1 | 1 | 3 | 0 | zero: `mid` 2 | same |
| 4 | 1 | 2 | 3 | -1 | negative: swap with slot 1, `low` 2, `mid` 3 | `[-3, -1, 0, 1, 2]` |
| 5 | 2 | 3 | 3 | 1 | positive: swap with slot 3 (itself), `high` 2 | same |
| end | 2 | 3 | 2 | | `3 <= 2` is false | `[-3, -1, 0, 1, 2]` |

**Time complexity:** O(n), where n is the length: each round settles one number.

**Space complexity:** O(1) auxiliary: three indexes and a spare variable.

**Edge cases:** An empty array never enters the loop. All zeros: only `mid` moves. The order inside a zone is not preserved, so the tests check zones, not exact arrays.

**Additional test:** `[1, -1]` becomes `[-1, 1]`, and a mixed seven-element array passes the zone check (also asserted in the code above).

### Solution 45: Duplicate the Zeros

```js
const assert = require('node:assert/strict');

function duplicateZeros(numbers) {
  const length = numbers.length;
  let zeros = 0;
  for (const number of numbers) {
    if (number === 0) {
      zeros = zeros + 1;
    }
  }
  let write = length + zeros - 1; // the last slot of the expanded sequence
  for (let read = length - 1; read >= 0; read--) {
    if (write < length) {
      numbers[write] = numbers[read];
    }
    write = write - 1;
    if (numbers[read] === 0) {
      if (write < length) {
        numbers[write] = 0; // the duplicate
      }
      write = write - 1;
    }
  }
}

const nums = [1, 0, 2, 3, 0, 4, 5, 0];
assert.equal(duplicateZeros(nums), undefined);
assert.deepEqual(nums, [1, 0, 0, 2, 3, 0, 0, 4]);

const flat = [1, 2, 3];
duplicateZeros(flat);
assert.deepEqual(flat, [1, 2, 3]); // no zeros

const zeros = [0, 0, 0];
duplicateZeros(zeros);
assert.deepEqual(zeros, [0, 0, 0]); // edge case: all zeros
const empty = [];
duplicateZeros(empty);
assert.deepEqual(empty, []);

const front = [0, 1]; // additional test: a zero at the front pushes the 1 off the end
duplicateZeros(front);
assert.deepEqual(front, [0, 0]);
console.log('Solution 45: all tests passed');
```

**Approach:** If the array were long enough, the answer would have `length + zeros` slots. The `write` index starts at the last of those virtual slots, and `read` starts at the last real element. Moving both **backwards**, every element lands at or to the right of where it was, so nothing is overwritten before it has been read. A write is skipped while `write` is still beyond the real end (those elements fall off). A zero is written twice: once for itself and once for its duplicate. When `read` and `write` meet (there are no zeros further left), the writes just copy each element onto itself.

**Dry run:** the call `duplicateZeros([1, 0, 2, 3, 0, 4, 5, 0])`: `length` is 8, `zeros` is 3, so `write` starts at 10.

| Step | `read` | `numbers[read]` | Writes (slots at or past 8 are skipped) | `numbers` afterwards |
|---|---|---|---|---|
| 1 | 7 | 0 | slots 10 and 9: both skipped | `[1, 0, 2, 3, 0, 4, 5, 0]` |
| 2 | 6 | 5 | slot 8: skipped | same |
| 3 | 5 | 4 | slot 7 receives 4 | `[1, 0, 2, 3, 0, 4, 5, 4]` |
| 4 | 4 | 0 | slots 6 and 5 receive 0 | `[1, 0, 2, 3, 0, 0, 0, 4]` |
| 5 | 3 | 3 | slot 4 receives 3 | `[1, 0, 2, 3, 3, 0, 0, 4]` |
| 6 | 2 | 2 | slot 3 receives 2 | `[1, 0, 2, 2, 3, 0, 0, 4]` |
| 7 | 1 | 0 | slots 2 and 1 receive 0 | `[1, 0, 0, 2, 3, 0, 0, 4]` |
| 8 | 0 | 1 | slot 0 receives 1 | `[1, 0, 0, 2, 3, 0, 0, 4]` |

**Time complexity:** O(n), where n is the length: one counting pass and one backward pass. Inserting each duplicate with `splice` would be O(n²).

**Space complexity:** O(1) auxiliary: a few counters and indexes.

**Edge cases:** No zeros: `write` equals `read` throughout and every element is copied onto itself. When a zero's duplicate would fall beyond the end, it is dropped.

**Additional test:** `[0, 1]` becomes `[0, 0]` (also asserted in the code above).

### Solution 46: Allow Two Copies

```js
const assert = require('node:assert/strict');

function keepAtMostTwo(numbers) {
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < numbers.length; readIndex++) {
    if (writeIndex < 2 || numbers[readIndex] !== numbers[writeIndex - 2]) {
      numbers[writeIndex] = numbers[readIndex];
      writeIndex = writeIndex + 1;
    }
  }
  numbers.length = writeIndex;
  return writeIndex;
}

const nums = [1, 1, 1, 2, 2, 3];
assert.equal(keepAtMostTwo(nums), 5);
assert.deepEqual(nums, [1, 1, 2, 2, 3]);

const fours = [4, 4, 4, 4];
assert.equal(keepAtMostTwo(fours), 2);
assert.deepEqual(fours, [4, 4]);

const empty = [];
assert.equal(keepAtMostTwo(empty), 0); // edge case
const single = [5];
assert.equal(keepAtMostTwo(single), 1);

const long = [0, 0, 1, 1, 1, 1, 2, 3, 3]; // additional test
assert.equal(keepAtMostTwo(long), 7);
assert.deepEqual(long, [0, 0, 1, 1, 2, 3, 3]);
console.log('Solution 46: all tests passed');
```

**Approach:** The kept prefix is always in increasing order, because the input is. Suppose the next number equals the kept element **two slots back** (`numbers[writeIndex - 2]`). Then the last two kept elements are also equal to it (everything between is in order), so keeping it would make a third copy. In every other case it is safe to keep. The first two elements are always kept, because there is no element two slots back to compare with. Reading and writing in one pass with `writeIndex <= readIndex` never overwrites an unread element.

**Dry run:** the call `keepAtMostTwo([1, 1, 1, 2, 2, 3])`, step by step.

| Step | `readIndex` | Value | Compared with `numbers[writeIndex - 2]` | `writeIndex` afterwards | `numbers` afterwards |
|---|---|---|---|---|---|
| start | | | | 0 | `[1, 1, 1, 2, 2, 3]` |
| 1 | 0 | 1 | `writeIndex < 2`: keep | 1 | same |
| 2 | 1 | 1 | `writeIndex < 2`: keep | 2 | same |
| 3 | 2 | 1 | equals `numbers[0]` (1): skip | 2 | same |
| 4 | 3 | 2 | differs from `numbers[0]`: keep | 3 | same (slot 2 receives 2) |
| 5 | 4 | 2 | differs from `numbers[1]` (1): keep | 4 | same (slot 3 receives 2) |
| 6 | 5 | 3 | differs from `numbers[2]` (2): keep | 5 | `[1, 1, 2, 2, 3, 3]` |
| end | | | `length = 5` | 5 | `[1, 1, 2, 2, 3]` |

**Time complexity:** O(n), where n is the length: one pass.

**Space complexity:** O(1) auxiliary: two indexes.

**Edge cases:** An empty array returns 0. One- and two-element arrays are always kept as they are.

**Additional test:** `[0, 0, 1, 1, 1, 1, 2, 3, 3]` becomes `[0, 0, 1, 1, 2, 3, 3]` with length 7 (also asserted in the code above).

### Solution 47: Undo the Swaps

```js
const assert = require('node:assert/strict');

function undoSwaps(items, swaps) {
  for (let step = swaps.length - 1; step >= 0; step--) {
    const first = swaps[step][0];
    const second = swaps[step][1];
    const spare = items[first];
    items[first] = items[second];
    items[second] = spare;
  }
}

const log = [[0, 1], [1, 2], [0, 3]];
const afterSwaps = ['d', 'c', 'a', 'b'];
assert.equal(undoSwaps(afterSwaps, log), undefined);
assert.deepEqual(afterSwaps, ['a', 'b', 'c', 'd']);
assert.deepEqual(log, [[0, 1], [1, 2], [0, 3]]); // the log is unchanged

const untouched = ['x', 'y'];
undoSwaps(untouched, []);
assert.deepEqual(untouched, ['x', 'y']); // edge case: no swaps to undo

const once = ['b', 'a']; // additional test: a single swap
undoSwaps(once, [[0, 1]]);
assert.deepEqual(once, ['a', 'b']);

const wrongOrder = ['d', 'c', 'a', 'b']; // undoing in the original order gives the wrong array
for (let step = 0; step < log.length; step++) {
  const spare = wrongOrder[log[step][0]];
  wrongOrder[log[step][0]] = wrongOrder[log[step][1]];
  wrongOrder[log[step][1]] = spare;
}
assert.deepEqual(wrongOrder, ['b', 'a', 'd', 'c']);
console.log('Solution 47: all tests passed');
```

**Approach:** One swap undoes itself: doing it again puts the two values back. But a sequence of swaps that share slots does not commute, so the order matters. The state before the last swap is reached by undoing the last swap, the state before that by undoing the second last, and so on. The loop therefore walks the log **backwards**, from `swaps.length - 1` down to 0, swapping the two slots named by each pair. The last assertion shows that replaying the log in its original order gives a wrong array.

**Dry run:** the call `undoSwaps(['d', 'c', 'a', 'b'], [[0, 1], [1, 2], [0, 3]])`, step by step.

| Step | `step` | Swap undone | `items` afterwards |
|---|---|---|---|
| start | 2 | | `['d', 'c', 'a', 'b']` |
| 1 | 2 | slots 0 and 3 | `['b', 'c', 'a', 'd']` |
| 2 | 1 | slots 1 and 2 | `['b', 'a', 'c', 'd']` |
| 3 | 0 | slots 0 and 1 | `['a', 'b', 'c', 'd']` |
| end | -1 | loop stops | `['a', 'b', 'c', 'd']` |

**Time complexity:** O(s), where s is the number of swaps in the log: one swap each, regardless of the array's length.

**Space complexity:** O(1) auxiliary: the indexes and a spare variable.

**Edge cases:** An empty log leaves the array alone. The log itself is only read.

**Additional test:** a single swap `[0, 1]` on `['b', 'a']` restores `['a', 'b']`, and the final assertion shows the wrong result of undoing in forward order (also asserted in the code above).

### Solution 48: Insert a Block

```js
const assert = require('node:assert/strict');

function insertBlock(items, index, block) {
  const oldLength = items.length;
  const count = block.length;
  for (let k = 0; k < count; k++) {
    items.push(null); // grow the array by block.length placeholder slots
  }
  for (let slot = oldLength - 1; slot >= index; slot--) {
    items[slot + count] = items[slot]; // slide the tail right, starting from the back
  }
  for (let k = 0; k < count; k++) {
    items[index + k] = block[k];
  }
}

const nums = [1, 2, 3, 4];
assert.equal(insertBlock(nums, 2, ['a', 'b']), undefined);
assert.deepEqual(nums, [1, 2, 'a', 'b', 3, 4]);

const few = [1, 2];
insertBlock(few, 2, [3, 4, 5]);
assert.deepEqual(few, [1, 2, 3, 4, 5]); // at the end: nothing slides

const front = [1, 2]; // additional test: at the front
insertBlock(front, 0, [7, 8]);
assert.deepEqual(front, [7, 8, 1, 2]);
const same = [1, 2];
insertBlock(same, 1, []);
assert.deepEqual(same, [1, 2]); // edge case: empty block
const empty = [];
insertBlock(empty, 0, [9]);
assert.deepEqual(empty, [9]); // edge case: empty array
console.log('Solution 48: all tests passed');
```

**Approach:** First the array grows by `block.length` slots. Then every element from `index` to the old last slot moves **right by `block.length`**, starting from the back so that no element is overwritten before it has been copied (the lesson's rule 4). The slots from `index` up to `index + block.length - 1` are now free copies, and the block is written into them. Each tail element slides exactly once, instead of once per inserted element.

**Dry run:** the call `insertBlock([1, 2, 3, 4], 2, ['a', 'b'])`: `oldLength` is 4 and `count` is 2.

| Step | Action | `items` afterwards |
|---|---|---|
| start | | `[1, 2, 3, 4]` |
| 1 | push two placeholders | `[1, 2, 3, 4, null, null]` |
| 2 | `slot` 3: `items[5] = items[3]` | `[1, 2, 3, 4, null, 4]` |
| 3 | `slot` 2: `items[4] = items[2]` | `[1, 2, 3, 4, 3, 4]` |
| 4 | `slot` 1: `1 >= 2` is false, the slide stops | `[1, 2, 3, 4, 3, 4]` |
| 5 | write the block at slots 2 and 3 | `[1, 2, 'a', 'b', 3, 4]` |

**Time complexity:** O(n - index + c), where n is the original length and c is the block length: the tail slides once and the block is written once. Calling `insertByHand` for each element would cost O(c * (n - index)).

**Space complexity:** O(1) auxiliary beyond the array's own growth.

**Edge cases:** An empty block changes nothing. `index` equal to the length slides nothing. Into an empty array the block is simply written.

**Additional test:** inserting `[7, 8]` at the front of `[1, 2]` gives `[7, 8, 1, 2]` (also asserted in the code above).

### Solution 49: Delete a Range

```js
const assert = require('node:assert/strict');

function deleteRange(items, start, count) {
  const removed = [];
  for (let k = 0; k < count; k++) {
    removed.push(items[start + k]); // save before the slots are overwritten
  }
  for (let slot = start + count; slot < items.length; slot++) {
    items[slot - count] = items[slot]; // slide the tail left, starting from the front
  }
  items.length = items.length - count;
  return removed;
}

const nums = [1, 2, 3, 4, 5, 6];
assert.deepEqual(deleteRange(nums, 1, 3), [2, 3, 4]);
assert.deepEqual(nums, [1, 5, 6]);

const keep = [1, 2, 3];
assert.deepEqual(deleteRange(keep, 1, 0), []);
assert.deepEqual(keep, [1, 2, 3]); // edge case: an empty range

const everything = [1, 2, 3];
assert.deepEqual(deleteRange(everything, 0, 3), [1, 2, 3]);
assert.deepEqual(everything, []); // edge case: the whole array

const tail = [1, 2, 3]; // additional test: the last element
assert.deepEqual(deleteRange(tail, 2, 1), [3]);
assert.deepEqual(tail, [1, 2]);
console.log('Solution 49: all tests passed');
```

**Approach:** Save the elements that will disappear. Then slide the elements after the range left by `count`: the element at `slot` goes to `slot - count`, walking from the **front** so that each destination has already been vacated or copied. Finally cut the array to its new length. Every tail element moves once, instead of once per removed element.

**Dry run:** the call `deleteRange([1, 2, 3, 4, 5, 6], 1, 3)`, step by step.

| Step | Action | `removed` | `items` afterwards |
|---|---|---|---|
| start | | `[]` | `[1, 2, 3, 4, 5, 6]` |
| 1 | copy slots 1 to 3 into `removed` | `[2, 3, 4]` | `[1, 2, 3, 4, 5, 6]` |
| 2 | `slot` 4: `items[1] = items[4]` | `[2, 3, 4]` | `[1, 5, 3, 4, 5, 6]` |
| 3 | `slot` 5: `items[2] = items[5]` | `[2, 3, 4]` | `[1, 5, 6, 4, 5, 6]` |
| 4 | `length = 6 - 3` | `[2, 3, 4]` | `[1, 5, 6]` |

**Time complexity:** O(n - start), where n is the original length: the tail slides once. Removing the elements one at a time with `splice` would cost O(count * (n - start)).

**Space complexity:** O(count) for the returned array of removed elements; O(1) beyond it.

**Edge cases:** `count` 0 returns `[]` and changes nothing. Removing a range that reaches the end slides nothing and only cuts the length. Removing everything leaves `[]`.

**Additional test:** `deleteRange([1, 2, 3], 2, 1)` returns `[3]` and leaves `[1, 2]` (also asserted in the code above).

### Solution 50: Best on the Right

```js
const assert = require('node:assert/strict');

function bestOnTheRight(numbers) {
  let best = -1;
  for (let index = numbers.length - 1; index >= 0; index--) {
    const current = numbers[index]; // save before overwriting
    numbers[index] = best;
    if (current > best) {
      best = current;
    }
  }
}

const nums = [17, 18, 5, 4, 6, 1];
assert.equal(bestOnTheRight(nums), undefined);
assert.deepEqual(nums, [18, 6, 6, 6, 1, -1]);

const one = [400];
bestOnTheRight(one);
assert.deepEqual(one, [-1]);

const empty = [];
bestOnTheRight(empty);
assert.deepEqual(empty, []); // edge case

const ties = [5, 5, 5]; // additional test: equal numbers
bestOnTheRight(ties);
assert.deepEqual(ties, [5, 5, -1]);
console.log('Solution 50: all tests passed');
```

**Approach:** Walking **backwards**, `best` is always the greatest number among the slots already visited, which are exactly the slots to the right of the current one. So the current slot can be overwritten with `best` straight away. Before overwriting, the old value is saved in `current`, because it may be the new best for the slots further left. The `-1` start gives the last slot its value, since nothing lies to its right.

**Dry run:** the call `bestOnTheRight([17, 18, 5, 4, 6, 1])`, step by step.

| Step | `index` | `current` | Slot becomes (`best` before) | `best` afterwards | `numbers` afterwards |
|---|---|---|---|---|---|
| start | 5 | | | -1 | `[17, 18, 5, 4, 6, 1]` |
| 1 | 5 | 1 | -1 | 1 | `[17, 18, 5, 4, 6, -1]` |
| 2 | 4 | 6 | 1 | 6 | `[17, 18, 5, 4, 1, -1]` |
| 3 | 3 | 4 | 6 | 6 | `[17, 18, 5, 6, 1, -1]` |
| 4 | 2 | 5 | 6 | 6 | `[17, 18, 6, 6, 1, -1]` |
| 5 | 1 | 18 | 6 | 18 | `[17, 6, 6, 6, 1, -1]` |
| 6 | 0 | 17 | 18 | 18 | `[18, 6, 6, 6, 1, -1]` |

**Time complexity:** O(n), where n is the length: one pass. Finding the greatest element to the right separately for every slot would be O(n²).

**Space complexity:** O(1) auxiliary: `best` and `current`.

**Edge cases:** An empty array does nothing, and a one-element array becomes `[-1]`. Equal numbers are not "greater", so `[5, 5, 5]` becomes `[5, 5, -1]`.

**Additional test:** `[5, 5, 5]` becomes `[5, 5, -1]` (also asserted in the code above).

