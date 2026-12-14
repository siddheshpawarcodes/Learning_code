# Two Pointers

> **Phase 7 · Topic 2 of 16 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Hash Map and Hash Set Techniques](../../07-problem-solving-patterns/01-hash-map-and-set-techniques/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Look at how people handle sorted things in real life. Two cashiers merge two queues that are each already in order of arrival. A teacher proofreads a page and copies only the good lines onto a clean sheet. Someone checks whether a word reads the same backwards by comparing the first letter with the last, then the second with the second-to-last. In every case the person keeps **two fingers** on the data and moves them in a planned way.

Programs do exactly the same thing:

- **Merging sorted data.** Combining the sorted logs of two servers, joining two sorted customer lists, and the "merge" step inside merge sort all use one position marker per list.
- **Cleaning data in place.** Removing blank rows, dropping deleted records or compacting an array without building a second one is done with a "reader" that looks at every item and a "writer" that stores the ones to keep. This matters on devices with little memory, and in interviews where "use O(1) extra space" is a requirement.
- **Checking symmetry.** Palindromes, mirrored layouts and "does this string read the same from both ends" all compare from the outside in.
- **Finding pairs.** "Which two products add up exactly to this gift-card balance?" is answered by two markers sliding over a price list sorted from cheapest to dearest.
- **Comparing edited text.** A text box where the user pressed backspace can be compared with another text by walking both from the right.

In data structures and algorithms (DSA), two pointers is one of the most common problem-solving **patterns**. It often turns a slow "try every pair" idea into a single walk across the data. It is also the engine inside well-known algorithms: the merge step of merge sort, the partition step of quicksort, and the three-number search known as three-sum.

This topic is mostly about **recognition**. After this lesson you should be able to read a problem statement, spot the words that point to two pointers, and also spot the words that say "this is a different pattern". The next topic, sliding window, is a close cousin, so we will be careful to say where the border between them lies.

## B. Prerequisites

You should already be comfortable with these ideas. Each item links to the lesson that taught it.

- Reading and writing array elements by index, using `length`, and swapping two elements with a temporary variable: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- `while` and `for` loops, and leaving a loop early with `return` or `break`: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md).
- Writing functions with parameters and return values: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).
- Reading a string character by character, and using `split('')` and `join('')`: [Strings and Character Processing](../../03-javascript-for-dsa/04-strings-and-character-processing/lesson.md).
- Sorting with `sort` and a comparator, and the fact that `sort` changes the array you call it on: [Sorting Basics](../../03-javascript-for-dsa/03-sorting-basics/lesson.md) and [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Counting work with Big O, and comparing a brute-force idea with an improved one: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).
- Tracing code by hand in a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).
- The hash-map approach to "find two numbers that add up to a target", because this lesson compares it with the pointer approach: [Hash Map and Hash Set Techniques](../../07-problem-solving-patterns/01-hash-map-and-set-techniques/lesson.md).

## C. Explanation from zero

### C.1 The problem with one finger

Suppose a shop lists its gift cards by price, cheapest first: `2, 5, 8, 11, 15, 20`. A customer has a balance of exactly 19 and wants **two different cards whose prices add up to 19**.

With one finger you would fix a first card, then scan every card after it looking for a partner. You repeat that for every first card. For 6 cards that is 15 pairs. For 1,000 cards it is 499,500 pairs. The work grows with the square of the list length. The list being sorted is a gift that this idea ignores completely.

### C.2 Two fingers and a safe discard

Now put one finger on the cheapest card and another on the dearest card. Add their prices.

```text
prices:  2   5   8   11   15   20
         ^                     ^
       left                  right
```

`2 + 20 = 22`. That is more than 19. Think about the 20 card: its **best chance** of being part of an answer is to be paired with the cheapest card, because a cheaper partner gives a smaller total. Even that best chance is already too big. So the 20 card cannot be in any answer, with any partner. We can **discard it safely** and move the right finger one step left.

Next, `2 + 15 = 17`. That is too small. Now think about the 2 card: its best chance is to be paired with the dearest card still in play, which is 15, and that is already too small. So the 2 card cannot be in any answer. Discard it by moving the left finger one step right.

This is the heart of the pattern:

> Each comparison lets you throw away at least one element for good, without checking it against anyone else.

Because every step discards one element, and there are only `n` elements, the walk ends after at most `n - 1` steps. That is the improvement: from "about n times n pair checks" to "about n steps".

### C.3 Words we will use

- **Pointer.** In this lesson a pointer is just a variable that holds an **index**, a position number in an array or a string. It is not the memory address pointer used in languages like C. We name pointers for what they do: `left`, `right`, `readIndex`, `writeIndex`.
- **Converge.** Two pointers that start far apart and move toward each other converge.
- **Reader and writer.** A reader is a pointer that looks at every element. A writer is a pointer that marks the next slot to fill with a kept element.
- **In place.** The answer is built inside the same array you were given. No second array of similar size is created. The extra memory used is only a few variables, which is **O(1) auxiliary space**. ("Auxiliary" means "extra, not counting the input and output".)
- **Invariant.** A sentence about your pointers that is true before the loop starts and stays true after every step. If you can state the invariant, you can explain why the algorithm is correct.

### C.4 The four shapes

Almost every two-pointer solution is one of these shapes.

**Shape 1: opposite ends (converging).** One pointer starts at index 0 and one at the last index. They walk toward each other until they meet or cross.

Analogy: two people start at opposite ends of a rope bridge and walk toward the middle.

Use it when the order of the data (sorted) or the symmetry of the data (palindrome, mirror) lets you decide which end to move. Typical tasks: pair with a given sum on sorted data, reverse in place, palindrome checks, container with most water, partitioning a list into two kinds.

**Shape 2: same direction (reader and writer).** Both pointers start at the left and walk right. The reader moves on every step. The writer moves only when something is kept. The writer never gets ahead of the reader, so it never overwrites something that has not been read.

Analogy: a proofreader (reader) goes through a draft line by line, and a typist (writer) copies only the approved lines onto a clean sheet. The clean sheet is the front part of the same page.

Typical tasks: remove a value, move zeros to the end, remove duplicates from a sorted array, squeeze extra spaces out of a sentence.

**Shape 3: one pointer per sequence.** You have two arrays or two strings and each gets its own pointer. You compare what the pointers point at, then move one or both.

Analogy: a zipper. The two rows of teeth are the two sorted lists, and the slider takes one tooth at a time from whichever side comes first.

Typical tasks: merge two sorted arrays, find common elements of two sorted arrays, check whether one string is a subsequence of another, compare two texts with backspaces.

**Shape 4: anchor plus pair, or a pair spreading outward.** Fix one element with an ordinary loop, then run Shape 1 over the rest (three-sum). Or start both pointers in the middle and move them apart (finding the longest palindrome around a centre).

Analogy: a photographer picks one tall person to stand at the back (the anchor) and then arranges two others in front of them.

### C.5 Why each move must be justified

A beginner often moves pointers "until something works". That does not give a correct algorithm. For every pointer move you should be able to finish this sentence: *"I can move this pointer because everything it skips is certain to be useless, since ..."*.

Examples:

- Pair sum on sorted data, sum too big: "the right element is already too big even with the smallest partner, since the numbers are sorted."
- Reverse in place: "the elements at `left` and `right` have just been swapped, so both ends are finished."
- Remove duplicates: "everything before `writeIndex` is the finished list of distinct values seen so far."

If you cannot finish the sentence, the pattern probably does not fit.

### C.6 How to recognise two pointers in a problem statement

Look for these signals:

| Signal in the problem | Likely shape |
|---|---|
| "sorted array", "find a pair/triple with sum ..." | opposite ends (plus an anchor for three numbers) |
| "palindrome", "mirror", "read the same backwards" | opposite ends, or spreading outward |
| "in place", "O(1) extra space", "remove/move/filter and keep the order" | reader and writer |
| "merge", "two sorted arrays", "common elements", "is A a subsequence of B" | one pointer per sequence |
| "partition", "separate evens and odds", "sort 0s, 1s and 2s" | opposite ends or three pointers |
| "compare two strings where `#` is a backspace" | one pointer per string, walking from the right |
| "maximize something between two positions" (container with most water) | opposite ends, discarding the weaker side at each step |

Now the equally important list: **when two pointers does NOT apply.**

- **The data is unsorted and sorting would destroy what you need.** If the answer must be the original positions, sorting loses them. (A hash map from the previous topic fits this better.)
- **You need every combination.** If the task is "list all subsets", no element can be discarded safely.
- **The discard argument fails.** For example "longest stretch of consecutive values whose sum is at most k" with negative numbers: moving one end does not move the sum in one known direction.
- **The question is about a contiguous stretch with a rule that changes as the stretch grows.** That is a **sliding window**, which is the next topic. Two pointers on sorted data discard single elements. A sliding window keeps a whole stretch and adjusts its edges.
- **The question is "have I seen this value before?"** That is a hash set question.
- **Linked lists with cycles.** Fast and slow pointers have their own topic later.

When you meet a new problem, ask these questions in order:

```text
1. Is the data sorted, or can I sort a copy without losing something the answer needs (such as the original positions)?
2. Do I need a pair, a triple, a partner for each item, or a symmetry check?        -> opposite ends (add an anchor for triples)
3. Must I change the array in place while keeping the order of what stays?          -> reader and writer
4. Am I walking two sorted lists or two texts side by side?                         -> one pointer per sequence
5. Is the question about a whole contiguous stretch with a rule on its contents?    -> probably a sliding window (next topic)
6. Is the question "have I seen this before?"                                       -> a hash set
```

### C.7 Brute force versus pointers

| Task | Brute-force idea | Time | Two-pointer idea | Time |
|---|---|---|---|---|
| Pair with a sum in a sorted array | try every pair | O(n²) | converge from both ends | O(n) |
| Merge two sorted arrays | join and sort again | O((n + m) log(n + m)) | one pointer per array | O(n + m) |
| Remove a value in place | shift everything left after each removal | O(n²) | reader and writer | O(n) |
| Three numbers that sum to 0 | three nested loops | O(n³) | sort, anchor, then converge | O(n²) |

When the input is **not** sorted, the two-pointer idea may need a sort first. Sorting costs O(n log n), so the whole solution becomes O(n log n). That is still far better than O(n²) for large inputs. Always state that cost when you sort. Sort a **copy** unless the problem says you may change the input.

## D. Syntax and rules

Two pointers uses no new JavaScript. It is ordinary variables, loops and indexing, arranged in a few repeatable templates. Learn the templates, because most problems are one of them with a small change.

### Template 1: opposite ends

```js
let left = 0;
let right = items.length - 1;

while (left < right) {
  // look at items[left] and items[right], then decide
  // move left forward, or right backward, or both.
  // At least one pointer must move on every pass.
}
```

Piece by piece:

- `let left = 0;` creates the variable `left` and puts index `0` (the first element) in it. We use `let` because the value will change.
- `let right = items.length - 1;` the last element sits at index `length - 1`, because indexes start at 0. An array of 6 items has indexes 0 to 5.
- `while (left < right)` keeps looping while the pointers have not met. Use `<` when the task needs two **different** elements (a pair, a swap). Using `<=` would allow both pointers to sit on the same element.
- `left += 1` moves a pointer one step right. `right -= 1` moves a pointer one step left.

### Template 2: reader and writer

```js
let writeIndex = 0;

for (let readIndex = 0; readIndex < items.length; readIndex += 1) {
  if (shouldKeep(items[readIndex])) {
    items[writeIndex] = items[readIndex];
    writeIndex += 1;
  }
}

// items[0] to items[writeIndex - 1] is the finished result.
// writeIndex is also the number of kept items.
```

Rules for this template:

1. `writeIndex <= readIndex` is always true. The writer can only store into a slot the reader has already passed, so unread data is never overwritten.
2. After the loop, the slots from `writeIndex` onward still hold **old leftovers**. The array keeps its old length. The answer is the front part, and the usual way to report it is to return `writeIndex`.
3. The writer moves only when something is kept.

### Template 3: one pointer per sequence (merge style)

```js
let firstIndex = 0;
let secondIndex = 0;

while (firstIndex < first.length && secondIndex < second.length) {
  // compare first[firstIndex] with second[secondIndex]
  // take the one that should come first, and advance only that pointer
}

while (firstIndex < first.length) {
  // first still has leftovers
  firstIndex += 1;
}
while (secondIndex < second.length) {
  // second still has leftovers
  secondIndex += 1;
}
```

Rules: the main loop stops when **either** sequence runs out, so the two small loops after it deal with whatever is left. Only one of them will ever do any work. Use `<=` in the comparison when equal values should keep the order of the first sequence first (this is called a **stable** merge).

### Template 4: anchor plus converging pair

```js
for (let anchor = 0; anchor < sortedItems.length - 2; anchor += 1) {
  let left = anchor + 1;
  let right = sortedItems.length - 1;
  while (left < right) {
    // same decisions as Template 1, using sortedItems[anchor] as the third value
  }
}
```

### Rules of the pattern, with reasons

1. **Say what each pointer means, in a comment.** Future you will need it.
2. **Check the precondition.** Opposite-end pair searches need sorted input. Reader/writer needs no order. Merging needs both inputs sorted the same way.
3. **Make progress on every pass.** If a loop pass moves no pointer, the next pass is identical, and the program never ends.
4. **Pick the loop condition by asking: can the pointers still describe a valid candidate?** A pair needs two different positions, so `left < right`.
5. **Do not change the caller's array unless the task says so.** `sort` changes the array it is called on, so call it on a copy: `numbers.slice().sort((a, b) => a - b)`. State the extra cost: sorting is O(n log n) time and the copy is O(n) space.
6. **Strings cannot be changed in place in JavaScript.** To "modify" a string, turn it into an array of characters with `split('')`, work on the array, and `join('')` it back. That array is O(n) auxiliary space, and the problem statements say so.
7. **State complexity honestly.** The pointer walk is O(n) time and O(1) auxiliary space. Add O(n log n) time if you sorted, and O(n) space if you copied.

## E. Code examples

### Example 1: Pair with a target sum in a sorted array

**The problem in words.** Given numbers sorted from smallest to largest and a target, return the positions of two different numbers that add up to the target, or `null` if there are none.

**The plan.**

```text
left  = first index
right = last index
while left is before right:
    sum = numbers[left] + numbers[right]
    if sum equals target: return [left, right]
    if sum is too small:  move left forward   (a bigger left value is needed)
    otherwise:            move right backward (a smaller right value is needed)
return null
```

**The code and its verified output.**

```js
function findPairWithSum(sortedNumbers, target) {
  let left = 0;
  let right = sortedNumbers.length - 1;

  while (left < right) {
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      return [left, right];
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return null;
}

const prices = [2, 5, 8, 11, 15, 20];
console.log('target 19:', findPairWithSum(prices, 19));
console.log('target 35:', findPairWithSum(prices, 35));
console.log('target 4:', findPairWithSum(prices, 4));
console.log('empty list:', findPairWithSum([], 5));
```

```output
target 19: [ 2, 3 ]
target 35: [ 4, 5 ]
target 4: null
empty list: null
```

**Line by line.**

1. `function findPairWithSum(sortedNumbers, target) {` declares a function that receives the sorted array and the target.
2. `let left = 0;` starts the left pointer at the first element.
3. `let right = sortedNumbers.length - 1;` starts the right pointer at the last element.
4. `while (left < right) {` repeats while there are two different positions left to compare.
5. `const sum = sortedNumbers[left] + sortedNumbers[right];` adds the two values the pointers point at.
6. `if (sum === target) { return [left, right]; }` found a pair, so report the positions and stop.
7. `if (sum < target) { left += 1; }` the sum is too small, so the left value can never work with anything remaining. Move it forward to try a bigger left value.
8. `else { right -= 1; }` the sum is too big, so the right value can never work with anything remaining. Move it backward.
9. `return null;` the pointers met without a match.
10. The four `console.log` lines test a hit, the largest possible pair, a miss and an empty array.

### Example 2: Remove duplicates from a sorted array in place

**The problem in words.** The array is sorted, so equal numbers sit next to each other. Remove the duplicates by compacting the array **in place**, and return how many distinct values remain.

**The plan.**

```text
the first element is always kept, so writeIndex starts at 1
for each readIndex from 1 to the end:
    if numbers[readIndex] differs from the last kept value numbers[writeIndex - 1]:
        store it at numbers[writeIndex], then writeIndex moves forward
return writeIndex
```

**The code and its verified output.**

```js
function removeDuplicatesInPlace(sortedNumbers) {
  if (sortedNumbers.length === 0) {
    return 0;
  }

  let writeIndex = 1;
  for (let readIndex = 1; readIndex < sortedNumbers.length; readIndex += 1) {
    const lastKept = sortedNumbers[writeIndex - 1];
    if (sortedNumbers[readIndex] !== lastKept) {
      sortedNumbers[writeIndex] = sortedNumbers[readIndex];
      writeIndex += 1;
    }
  }
  return writeIndex;
}

const readings = [1, 1, 2, 2, 2, 3, 5, 5];
const distinctCount = removeDuplicatesInPlace(readings);
console.log('distinct count:', distinctCount);
console.log('front of array:', readings.slice(0, distinctCount));
console.log('whole array now:', readings.join(' '));
```

```output
distinct count: 4
front of array: [ 1, 2, 3, 5 ]
whole array now: 1 2 3 5 2 3 5 5
```

**Line by line.**

1. `if (sortedNumbers.length === 0) { return 0; }` an empty array has no first element to keep, so the answer is 0.
2. `let writeIndex = 1;` slot 0 already holds the first distinct value, so the next slot to fill is slot 1.
3. `for (let readIndex = 1; ...)` the reader looks at every element after the first.
4. `const lastKept = sortedNumbers[writeIndex - 1];` the most recently kept value is just before the writer.
5. `if (sortedNumbers[readIndex] !== lastKept)` a different value means a new distinct number. Equal values are skipped, because the array is sorted and duplicates are neighbours.
6. `sortedNumbers[writeIndex] = sortedNumbers[readIndex];` copies the new value to the writer's slot.
7. `writeIndex += 1;` the writer moves on only after a keep.
8. `return writeIndex;` the writer's position is also the count of kept values.
9. The last two `console.log` lines show that the array is **not** shortened: the leftovers after the front part are still there.

### Example 3: Merge two sorted arrays

**The problem in words.** Combine two arrays that are each sorted into one new sorted array.

**The plan.**

```text
one pointer per array, both at 0
while both arrays still have unread items:
    take the smaller front item (on a tie, take from the first array)
    advance only the pointer that gave the item
copy whatever is left of the array that still has items
```

**The code and its verified output.**

```js
function mergeSorted(first, second) {
  const merged = [];
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < first.length && secondIndex < second.length) {
    if (first[firstIndex] <= second[secondIndex]) {
      merged.push(first[firstIndex]);
      firstIndex += 1;
    } else {
      merged.push(second[secondIndex]);
      secondIndex += 1;
    }
  }

  while (firstIndex < first.length) {
    merged.push(first[firstIndex]);
    firstIndex += 1;
  }
  while (secondIndex < second.length) {
    merged.push(second[secondIndex]);
    secondIndex += 1;
  }
  return merged;
}

console.log(mergeSorted([1, 4, 9], [2, 3, 10, 11]).join(' '));
console.log(mergeSorted([], [7, 8]).join(' '));
console.log(mergeSorted([5, 5], [5]).join(' '));
```

```output
1 2 3 4 9 10 11
7 8
5 5 5
```

**Line by line.**

1. `const merged = [];` the new array we fill. The inputs are never changed.
2. `let firstIndex = 0; let secondIndex = 0;` one pointer for each input.
3. `while (firstIndex < first.length && secondIndex < second.length)` runs while both inputs still have unread items. `&&` means "and".
4. `if (first[firstIndex] <= second[secondIndex])` compares the two front items. `<=` takes from the first array on ties.
5. `merged.push(...)` and `... += 1` append the winner and advance only its pointer.
6. The two later `while` loops copy leftovers. At most one of them does any work, because the main loop stopped when one input ran out.
7. The three `console.log` lines test a normal merge, an empty first array and all-equal values.

### Example 4: Palindrome check that skips punctuation

**The problem in words.** A phrase is a palindrome if it reads the same forwards and backwards when you look only at letters and digits and ignore capital letters. Examples: `"A man, a plan, a canal: Panama"`. The text uses only ordinary English characters.

**The plan.**

```text
left = 0, right = last index
while left is before right:
    if the left character is not a letter or digit: move left forward
    otherwise if the right character is not a letter or digit: move right backward
    otherwise compare them in lower case:
        different -> return false
        same -> move both inward
return true
```

**The code and its verified output.**

```js
function isLetterOrDigit(character) {
  const lower = character.toLowerCase();
  const isLetter = lower >= 'a' && lower <= 'z';
  const isDigit = character >= '0' && character <= '9';
  return isLetter || isDigit;
}

function isPalindromePhrase(text) {
  let left = 0;
  let right = text.length - 1;

  while (left < right) {
    if (!isLetterOrDigit(text[left])) {
      left += 1;
    } else if (!isLetterOrDigit(text[right])) {
      right -= 1;
    } else {
      if (text[left].toLowerCase() !== text[right].toLowerCase()) {
        return false;
      }
      left += 1;
      right -= 1;
    }
  }
  return true;
}

console.log(isPalindromePhrase('A man, a plan, a canal: Panama'));
console.log(isPalindromePhrase('race a car'));
console.log(isPalindromePhrase('.,'));
console.log(isPalindromePhrase(''));
```

```output
true
false
true
true
```

**Line by line.**

1. `isLetterOrDigit` compares a lower-cased character with `'a'` and `'z'` (alphabetical order is used for one-character strings) and compares it with `'0'` and `'9'`.
2. `isPalindromePhrase` starts one pointer at each end, exactly like Template 1.
3. If the left character is punctuation or a space, only `left` moves. We skip it without comparing.
4. Else if the right character is not useful, only `right` moves.
5. Otherwise both characters matter, so compare them in lower case. A mismatch ends the search with `false`.
6. Matching characters are both finished, so both pointers move inward.
7. Reaching the end of the loop means no mismatch was found, so the answer is `true`. A text with no letters or digits at all (`'.,'` or `''`) is a palindrome by this rule.

### Example 5: Counting the work, brute force against pointers

**The problem in words.** The lesson claims the pointer walk takes about `n` steps while trying every pair takes about `n * n / 2`. Let us count instead of trusting the claim. We search a sorted list of 1,000 even numbers for a pair that adds to the odd number 2001. No such pair exists (the sum of two even numbers is even), so both versions must do all of their work.

**The code and its verified output.**

```js
function countChecksBruteForce(sortedNumbers, target) {
  let checks = 0;
  for (let first = 0; first < sortedNumbers.length; first += 1) {
    for (let second = first + 1; second < sortedNumbers.length; second += 1) {
      checks += 1;
      if (sortedNumbers[first] + sortedNumbers[second] === target) {
        return checks;
      }
    }
  }
  return checks;
}

function countChecksTwoPointers(sortedNumbers, target) {
  let checks = 0;
  let left = 0;
  let right = sortedNumbers.length - 1;
  while (left < right) {
    checks += 1;
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      return checks;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return checks;
}

const evens = [];
for (let value = 0; value < 2000; value += 2) {
  evens.push(value);
}

console.log('numbers in the list:', evens.length);
console.log('brute force checks:', countChecksBruteForce(evens, 2001));
console.log('two pointer checks:', countChecksTwoPointers(evens, 2001));
```

```output
numbers in the list: 1000
brute force checks: 499500
two pointer checks: 999
```

**Line by line.**

1. `countChecksBruteForce` has a loop inside a loop. The second index starts at `first + 1` so that every pair is looked at once.
2. `checks += 1;` counts every time two numbers are added and compared.
3. `countChecksTwoPointers` is the same walk as Example 1, with a counter added.
4. The `for` loop near the end builds the numbers `0, 2, 4, ..., 1998`, which is 1,000 numbers.
5. The three `console.log` lines print the list size and the two counts.

**Reading the result.** 499,500 is `1000 * 999 / 2`. The pointer version used exactly `n - 1 = 999` checks, because every check moves one pointer one step and the pointers must cover a distance of 999.

## F. Manual dry runs

A **dry run** means executing the code by hand with a table, one row per step.

### Dry run 1: Pair with a target sum

Input: `findPairWithSum([2, 5, 8, 11, 15, 20], 19)`.

| Step | left | right | numbers[left] | numbers[right] | sum | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 20 | 22 | too big, so `right` becomes 4 |
| 2 | 0 | 4 | 2 | 15 | 17 | too small, so `left` becomes 1 |
| 3 | 1 | 4 | 5 | 15 | 20 | too big, so `right` becomes 3 |
| 4 | 1 | 3 | 5 | 11 | 16 | too small, so `left` becomes 2 |
| 5 | 2 | 3 | 8 | 11 | 19 | equals the target, so return `[2, 3]` |

Five steps for six numbers: never more than `n - 1 = 5`.

### Dry run 2: Remove duplicates in place

Input: `[1, 1, 2, 2, 2, 3, 5, 5]`. The column `lastKept` is `numbers[writeIndex - 1]` at the moment of the comparison. The last column shows the whole array after the step.

| readIndex | numbers[readIndex] | lastKept | action | writeIndex after | array after the step |
|---|---|---|---|---|---|
| start | | 1 | | 1 | 1, 1, 2, 2, 2, 3, 5, 5 |
| 1 | 1 | 1 | equal, skip | 1 | 1, 1, 2, 2, 2, 3, 5, 5 |
| 2 | 2 | 1 | different, write 2 to slot 1 | 2 | 1, 2, 2, 2, 2, 3, 5, 5 |
| 3 | 2 | 2 | equal, skip | 2 | 1, 2, 2, 2, 2, 3, 5, 5 |
| 4 | 2 | 2 | equal, skip | 2 | 1, 2, 2, 2, 2, 3, 5, 5 |
| 5 | 3 | 2 | different, write 3 to slot 2 | 3 | 1, 2, 3, 2, 2, 3, 5, 5 |
| 6 | 5 | 3 | different, write 5 to slot 3 | 4 | 1, 2, 3, 5, 2, 3, 5, 5 |
| 7 | 5 | 5 | equal, skip | 4 | 1, 2, 3, 5, 2, 3, 5, 5 |

The function returns 4. The first four slots hold `1, 2, 3, 5`, and the last four are leftovers. This matches the verified output of Example 2.

### Dry run 3: Merge two sorted arrays

Input: `mergeSorted([1, 4, 9], [2, 3, 10, 11])`.

| Step | firstIndex | secondIndex | compare | taken | merged after the step |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 <= 2 | 1 (first) | 1 |
| 2 | 1 | 0 | 4 <= 2 is false | 2 (second) | 1, 2 |
| 3 | 1 | 1 | 4 <= 3 is false | 3 (second) | 1, 2, 3 |
| 4 | 1 | 2 | 4 <= 10 | 4 (first) | 1, 2, 3, 4 |
| 5 | 2 | 2 | 9 <= 10 | 9 (first) | 1, 2, 3, 4, 9 |
| 6 | 3 | 2 | first is empty, main loop ends | | |
| 7 | 3 | 2 | leftover loop copies 10 | 10 | 1, 2, 3, 4, 9, 10 |
| 8 | 3 | 3 | leftover loop copies 11 | 11 | 1, 2, 3, 4, 9, 10, 11 |

## G. Common mistakes

### Mistake 1: Using opposite-end pointers on unsorted data

**What you will see.** The function returns `null` even though an answer exists.

```js
function findPairWithSum(numbers, target) {
  let left = 0;
  let right = numbers.length - 1;
  while (left < right) {
    const sum = numbers[left] + numbers[right];
    if (sum === target) {
      return [left, right];
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return null;
}

// NOT sorted. 1 + 9 = 10 and 2 + 8 = 10 are both valid pairs.
console.log(findPairWithSum([6, 1, 9, 2, 8], 10));
```

```output
null
```

**Why it happens.** The discard argument relies on order: "too big" only means "the right value is useless" when everything to its left is smaller. In an unsorted array that statement is false, so we discarded values that were needed.

**How to fix it.** Sort a copy first (and say that it costs O(n log n)), or choose a pattern that does not need order, such as the hash-map approach.

### Mistake 2: Using `left <= right` when a pair needs two different elements

**What you will see.** An answer that uses the same element twice.

```js
function findPairWithSumWrongLoop(sortedNumbers, target) {
  let left = 0;
  let right = sortedNumbers.length - 1;
  while (left <= right) {
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      return [left, right];
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return null;
}

// The array holds only ONE 4, so 4 + 4 should not count.
console.log(findPairWithSumWrongLoop([1, 4, 6], 8));
```

```output
[ 1, 1 ]
```

**Why it happens.** With `<=`, the loop is still running when both pointers sit on index 1, so the same element is added to itself.

**How to fix it.** Use `left < right` for pairs. Use `<=` only when a single element is a valid answer by itself.

### Mistake 3: Forgetting to move a pointer

**What you will see.** The program never finishes. The terminal sits there until you press Ctrl+C.

```text
while (left < right) {
  const sum = numbers[left] + numbers[right];
  if (sum < target) {
    left += 1;
  } else if (sum > target) {
    right -= 1;
  }
  // when sum === target nothing moves and nothing returns
}
```

**Why it happens.** When the sum equals the target, no branch changes `left` or `right`, so the next pass sees exactly the same values and does exactly the same thing, forever.

**How to fix it.** Make sure that every pass either returns, breaks, or moves at least one pointer. Before running, point at each branch and say which pointer it moves.

### Mistake 4: Moving the wrong pointer

**What you will see.** The function reports "no pair" for an input that has one.

```js
function findPairWrongMove(sortedNumbers, target) {
  let left = 0;
  let right = sortedNumbers.length - 1;
  while (left < right) {
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      return [left, right];
    }
    if (sum < target) {
      right -= 1; // wrong: this makes the sum even smaller
    } else {
      left += 1; // wrong: this makes the sum even bigger
    }
  }
  return null;
}

console.log(findPairWrongMove([1, 3, 4, 8], 12));
```

```output
null
```

**Why it happens.** In a sorted array, moving `right` backward only gives a **smaller** right value, so a sum that is already too small becomes smaller. The direction of each move must push the sum toward the target.

**How to fix it.** Write the rule in words before coding: "too small, so I need a bigger number, so I move the **left** pointer, because bigger numbers are to the right of it."

### Mistake 5: Forgetting that an in-place filter keeps the old length

**What you will see.** Leftover values at the end of the array.

```js
function keepNonNegative(numbers) {
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < numbers.length; readIndex += 1) {
    if (numbers[readIndex] >= 0) {
      numbers[writeIndex] = numbers[readIndex];
      writeIndex += 1;
    }
  }
  return writeIndex;
}

const data = [-2, 4, -1, 7, 3];
const keptCount = keepNonNegative(data);
console.log(data);
console.log(data.slice(0, keptCount));
```

```output
[ 4, 7, 3, 7, 3 ]
[ 4, 7, 3 ]
```

**Why it happens.** The writer only copies kept values forward. It never erases the slots after `writeIndex`, so the old values at the end stay where they were.

**How to fix it.** Treat `writeIndex` as the real length. Read only `numbers[0]` to `numbers[writeIndex - 1]`, or build the final array with `slice(0, writeIndex)`. If the task wants zeros (or another filler) at the end, write them in a second loop starting at `writeIndex`.

### Mistake 6: Forgetting the leftovers when merging

**What you will see.** The merged array is missing items from the end.

```js
function mergeWithoutLeftovers(first, second) {
  const merged = [];
  let firstIndex = 0;
  let secondIndex = 0;
  while (firstIndex < first.length && secondIndex < second.length) {
    if (first[firstIndex] <= second[secondIndex]) {
      merged.push(first[firstIndex]);
      firstIndex += 1;
    } else {
      merged.push(second[secondIndex]);
      secondIndex += 1;
    }
  }
  return merged; // missing: the leftover items
}

console.log(mergeWithoutLeftovers([1, 4, 9], [2, 3, 10, 11]));
```

```output
[ 1, 2, 3, 4, 9 ]
```

**Why it happens.** The main loop stops as soon as **one** array is used up. The other may still hold items (here `10` and `11`), and nothing copies them.

**How to fix it.** After the main loop, add one loop for each input that copies whatever remains (see Template 3).

### Mistake 7: Sorting the caller's array by accident

**What you will see.** The array outside the function changes order, and other code that depended on the original order breaks.

```js
const original = [5, 1, 4];
original.sort((a, b) => a - b);
console.log('original after sort:', original);

const safeOriginal = [5, 1, 4];
const sortedCopy = safeOriginal.slice().sort((a, b) => a - b);
console.log('safe original:', safeOriginal);
console.log('sorted copy:', sortedCopy);
```

```output
original after sort: [ 1, 4, 5 ]
safe original: [ 5, 1, 4 ]
sorted copy: [ 1, 4, 5 ]
```

**Why it happens.** `sort` rearranges the array it is called on and also returns it. It does not make a copy.

**How to fix it.** Copy first with `slice()`, sort the copy, and say in your complexity note that the copy costs O(n) extra space and the sort costs O(n log n) time.

## H. Guided exercises

### Guided exercise 1: Predict the pointer moves

For the sorted array `[1, 4, 6, 9, 13]` and target `15`, write down every `(left, right, sum)` that the function from Example 1 looks at, and what it returns.

<details><summary>Check your answer</summary>

| Step | left | right | numbers[left] | numbers[right] | sum | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 1 | 13 | 14 | too small, left becomes 1 |
| 2 | 1 | 4 | 4 | 13 | 17 | too big, right becomes 3 |
| 3 | 1 | 3 | 4 | 9 | 13 | too small, left becomes 2 |
| 4 | 2 | 3 | 6 | 9 | 15 | equal, return `[2, 3]` |

The answer is `[2, 3]` (the values 6 and 9). If you had `1 + 13` too small and moved `right`, you would have missed it (Mistake 4).

</details>

### Guided exercise 2: Fill in the reader and writer

This function should keep only the **positive** numbers (greater than 0), in their original order, and return how many it kept. Fill in the two blanks marked `___`.

```text
function keepPositives(numbers) {
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < numbers.length; readIndex += 1) {
    if (___) {
      numbers[writeIndex] = numbers[readIndex];
      ___;
    }
  }
  return writeIndex;
}
```

<details><summary>Check your answer</summary>

The first blank is the keep test, `numbers[readIndex] > 0`. The second blank is the writer move, `writeIndex += 1`. For `[3, -1, 0, 7, -5, 2]` the function returns 3 and the front of the array becomes `[3, 7, 2]`. The writer moves only when an item is kept, and `writeIndex <= readIndex` always holds, so no unread item is overwritten.

</details>

### Guided exercise 3: Does two pointers fit?

For each statement, answer "two pointers" (and which shape) or "something else" (and what).

1. "Given a sorted array, count the pairs whose sum is less than a limit."
2. "Given an unsorted array, return the **original indexes** of two numbers that add up to a target."
3. "Remove all spaces from a character array in place."
4. "Find the longest stretch of consecutive items whose sum is at most 10, where items can be negative."
5. "Merge two sorted lists into one sorted list."

<details><summary>Check your answer</summary>

1. Two pointers, opposite ends. Sorted order lets one comparison count many pairs at once.
2. Something else. Sorting would lose the original positions. A hash map (previous topic) answers it in O(n). You could also sort pairs of (value, index), but that costs O(n log n) and extra space.
3. Two pointers, reader and writer. The writer keeps every non-space character.
4. Something else. With negative numbers, moving either edge of the stretch can make the sum go up or down, so there is no safe discard. This is a different pattern and the sliding window topic explains when windows are allowed.
5. Two pointers, one pointer per sequence.

</details>

### Guided exercise 4: Which pointer moves?

Text A is `"ab#c"` and text B is `"ad#c"`, where `#` means "delete the previous letter" (a backspace). A letter **survives** when no backspace deletes it. Walk from the **right** end with one pointer per text. Write down, in order, the letters each pointer settles on, and explain why walking from the right is the natural direction.

<details><summary>Check your answer</summary>

Pointer A starts on `c`. Nothing deletes it, so it survives and A settles on `c`. Pointer B also settles on `c`. They match, so both pointers move left. Now each pointer meets a `#`. A `#` means "skip the next real letter to my left", so A skips the `#` and then also skips `b`, and settles on `a`. B skips the `#` and `d`, and also settles on `a`. They match. Both texts yield the survivors `c`, `a` (read right to left), which is `"ac"` read left to right, so the texts are equal.

Walking from the right is natural because a backspace affects letters **before** it. When you meet a `#` first, you already know how many letters to the left must be skipped. Walking from the left, you would have to remember letters that might still be deleted later.

</details>

## I. Practice problems

Now it is your turn. The file [problems.md](./problems.md) holds 50 problems that move from small pointer drills to classic interview questions, followed by full solutions with dry runs and complexity notes. From problem 21 on, the solutions often show the brute-force idea first and then a `#### Improved approach`.

Suggested pacing:

1. Attempt problems 1 to 10 directly after this lesson. Write each dry run on paper before you code.
2. Re-read section G (common mistakes), then attempt 11 to 20.
3. For 21 to 30, write the brute-force version first, then improve it.
4. For 31 to 40, name the shape (opposite ends, reader and writer, one per sequence) before you write any code.
5. Treat 41 to 50 as interview practice: say out loud why each pointer move is safe.
6. Do not open a solution until you have attempted the problem. Compare your approach with the written one afterwards.

## J. Mastery checklist

- [ ] I can explain, in one sentence, why moving a pointer in a sorted pair-sum search is safe.
- [ ] I can write the opposite-ends template from memory, including the correct starting values and `left < right`.
- [ ] I can write the reader and writer template and explain why `writeIndex <= readIndex` always holds.
- [ ] I can merge two sorted arrays and remember to copy the leftovers.
- [ ] I can look at a problem statement and name at least four signals that point to two pointers.
- [ ] I can name at least three situations where two pointers does not apply.
- [ ] I can trace a pointer algorithm by hand with a table, one row per step.
- [ ] I can state the time and the auxiliary space of a pointer solution, and add the cost of sorting a copy when it is needed.
- [ ] I can explain the difference between a pair search on sorted data and a hash-map search, including their trade-offs.
- [ ] I can fix the five bugs in section G (unsorted input, wrong loop condition, missing move, wrong move, forgotten leftovers) in code I have not seen before.

## K. Revision

### Recap

Two pointers walks over data with two index variables instead of one, so that a problem needing "every pair" can be solved in a single pass. Opposite-end pointers work on sorted or symmetric data, because each comparison proves that one end can be thrown away. A reader and a writer filter an array in place. One pointer per sequence merges or compares two sorted inputs. Three-number problems fix one element and then converge on the rest. The pattern needs a reason for every move, and when that reason is missing (unsorted data, positions that must be kept, windows that need rules), another pattern fits better.

### Rules to remember

- A pointer in this lesson is an index variable.
- Every comparison must justify discarding something, and you should be able to say why.
- Opposite ends: start at `0` and `length - 1`, loop while `left < right`, move at least one pointer every pass.
- Reader and writer: the writer moves only when an item is kept, and the answer is the front part up to `writeIndex`.
- Merge: loop while both have items, then copy the leftovers.
- Sort a copy, not the caller's array, and always state the O(n log n) cost.
- JavaScript strings cannot be changed in place, so use an array of characters when the task is "in place".
- Two pointers on sorted data is O(n) after sorting. Its auxiliary space is O(1).

### Self-test

1. Why can the right pointer be moved left when the current sum is too big, in a sorted pair-sum search?

<details><summary>Answer</summary>

The right value is the largest remaining. Even paired with the smallest remaining value (the one at `left`) the total is still too big, so it cannot be part of any valid pair. It is safe to discard it.

</details>

2. In the reader and writer pattern, which pointer moves on every pass and which moves only sometimes?

<details><summary>Answer</summary>

The reader moves on every pass because it must look at every element. The writer moves only when an element is kept.

</details>

3. What goes wrong if you forget the leftover loops after merging two sorted arrays?

<details><summary>Answer</summary>

The main loop stops when one array is used up. The other array may still have elements, and without the leftover loops those elements never reach the result, so the merged array is too short.

</details>

4. Name two reasons that a problem might not be a two-pointers problem.

<details><summary>Answer</summary>

Examples: the data is unsorted and the original positions must be reported, so sorting would destroy them; the problem asks about contiguous windows whose rule changes as they grow (a sliding window); the question is "have I seen this value before?" which a hash set answers; every combination must be produced, so nothing can be discarded.

</details>

5. If you sort a copy of an array of `n` numbers and then run a pointer walk, what are the time complexity and the auxiliary space?

<details><summary>Answer</summary>

Time is O(n log n) for the sort plus O(n) for the walk, which is O(n log n) overall. Auxiliary space is O(n) for the copy, plus whatever the sort itself uses, because the copy is extra memory. Without the copy (if changing the input is allowed) the walk alone uses O(1) auxiliary space.

</details>

**Previous:** [Hash Map and Hash Set Techniques](../01-hash-map-and-set-techniques/lesson.md) · **Next:** [Sliding Window](../03-sliding-window/lesson.md)
