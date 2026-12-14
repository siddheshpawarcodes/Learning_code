# Heaps and Priority Queues: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Binary Search Trees](../08-binary-search-trees/lesson.md) and everything before it. Read the [Heaps and Priority Queues lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Move between a complete binary tree and its array, using the parent and child index formulas.
- Check the min-heap and max-heap rules, and explain what a heap does not promise.
- Write sift up, sift down, push, pop, peek and replace on an array, including the empty and one-item cases.
- Build a heap by pushing and by heapify, and say which is cheaper and why.
- Turn one heap class into a min-heap, a max-heap or a priority queue with a comparator, with ties broken fairly.
- Sort with a heap, and use size-k heaps for top-k and k-th largest.
- Merge sorted lists, track a running median with two heaps, and cancel or update waiting items.
- Simulate schedulers: serve the most urgent task, add cooldowns, and assign jobs to workers.

## The concept in brief

A **heap** is a complete binary tree stored in an array, ordered only between a parent and its children. In a **min-heap** every item is less than or equal to its children, so the smallest item is always at index 0 (a **max-heap** is the opposite).

```text
Tree of values            Same tree, showing array indexes       The array

        2                            0                           index:  0  1  2  3  4  5
      /   \                        /   \                         value:  2  5  3  9  6  8
     5     3                      1     2
    / \   /                      / \   /
   9   6 8                      3   4 5
```

`push` adds at the end and **sifts up**; `pop` takes index 0, moves the last item to the root and **sifts down**. Both are O(log n); `peek` is O(1); heapify builds a heap from n items in O(n). A heap is **not sorted**, and only the top is guaranteed.

## Syntax and important rules

```text
parent of i       Math.floor((i - 1) / 2)       left child of i    2 * i + 1
last parent       Math.floor(n / 2) - 1         right child of i   2 * i + 2
a child exists    only if its index < items.length
compare(a, b)     negative means "a belongs above b" (like an array.sort comparator)
new Heap()                    a min-heap of numbers
new Heap((a, b) => b - a)     a max-heap of numbers
```

1. **Add at the end, remove from the end,** then repair along one path.
2. **Sift down past the better child,** and check that the right child exists before reading it.
3. **Guard the empty heap.** `pop` and `peek` give `undefined` unless a problem says otherwise.
4. **Comparators return numbers,** never booleans. Heaps are not stable: break ties yourself.
5. **Never mutate a stored item's priority,** and never read a heap array as sorted.
6. **Forbidden shortcuts.** Where a problem is about building or sorting with a heap, do not call `sort`. Test code may use `sort` to check your answer.

## Worked examples

### Worked Example 1: Sum of the two largest

**Restate the task.** Return the sum of the two largest numbers in a list. A list with one number sums to that number, and an empty list sums to `0`.

**Inputs and outputs.** Input: `numbers`, an array of numbers. Output: one number.

**Solve it by hand first.** For `[4, 9, 1, 7]` the two largest are `9` and `7`, so the answer is `16`. We need the best item twice, so a max-heap fits: push everything, pop twice. Popping an empty heap gives `undefined`, so we only pop while items remain.

**Pseudocode.**

```text
heap = max-heap
push every number
total = 0
repeat 2 times: if heap is not empty: total = total + heap.pop()
return total
```

**Code, with its verified output.**

```js
class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function sumOfTwoLargest(numbers) {
  const heap = new Heap((a, b) => b - a);
  for (const number of numbers) {
    heap.push(number);
  }
  let total = 0;
  for (let count = 0; count < 2; count += 1) {
    if (!heap.isEmpty()) {
      total += heap.pop();
    }
  }
  return total;
}

console.log(sumOfTwoLargest([4, 9, 1, 7]));
console.log(sumOfTwoLargest([5]));
console.log(sumOfTwoLargest([]));
```

```output
16
5
0
```

**Test.** A typical list, a one-item list and an empty list. **Cost.** n pushes at O(log n) and two pops: O(n log n) time, O(n) space for the heap. (A plain loop that tracks the two best would be O(n); the heap is here to practise the tools.)

### Worked Example 2: Where does the max-heap rule first break?

**Restate the task.** Given an array, return the first index whose value is **greater than its parent's** value (that breaks the max-heap rule), or `-1` if the array is a valid max-heap.

**Inputs and outputs.** Input: `items`, an array of numbers. Output: an index, or `-1`.

**Solve it by hand first.** For `[9, 7, 8, 3, 9, 4]`, draw the tree: the children of `9` are `7` and `8`; the children of `7` are `3` and `9`. The second `9` is bigger than its parent `7`, so index `4` breaks the rule. Every item except the root must be checked against its parent, and the first failure is the answer.

**Pseudocode.**

```text
for index from 1 to the last index:
    parent = floor((index - 1) / 2)
    if items[index] > items[parent]: return index
return -1
```

**Code, with its verified output.**

```js
function firstMaxHeapViolation(items) {
  for (let index = 1; index < items.length; index += 1) {
    const parent = Math.floor((index - 1) / 2);
    if (items[index] > items[parent]) {
      return index;
    }
  }
  return -1;
}

console.log(firstMaxHeapViolation([9, 7, 8, 3, 5, 4]));
console.log(firstMaxHeapViolation([9, 7, 8, 3, 9, 4]));
console.log(firstMaxHeapViolation([5, 6]));
console.log(firstMaxHeapViolation([]));
```

```output
-1
4
1
-1
```

**Test.** A valid heap (`-1`), a violation deep in the tree (`4`), a violation right under the root (`1`) and the empty array (`-1`). **Cost.** One pass: O(n) time, O(1) auxiliary space.

## How to use this file

1. **Set up once.** Create a practice file, for example `practice.js`, and paste the **Heap kit** at the top. Problems that say "uses the Heap kit" rely on it, and their starter code shows only the function you write. The kit has the comparator rule from the lesson: `compare(a, b) < 0` means "a belongs above b".

   ```js
   const assert = require('node:assert/strict');

   class Heap {
     constructor(compare = (a, b) => a - b) {
       this.items = [];
       this.compare = compare; // compare(a, b) < 0 means a belongs above b
     }

     size() {
       return this.items.length;
     }

     isEmpty() {
       return this.items.length === 0;
     }

     peek() {
       return this.items[0];
     }

     push(value) {
       this.items.push(value);
       this.siftUp(this.items.length - 1);
     }

     pop() {
       if (this.items.length === 0) {
         return undefined;
       }
       const top = this.items[0];
       const last = this.items.pop();
       if (this.items.length > 0) {
         this.items[0] = last;
         this.siftDown(0);
       }
       return top;
     }

     siftUp(index) {
       let child = index;
       while (child > 0) {
         const parent = Math.floor((child - 1) / 2);
         if (this.compare(this.items[child], this.items[parent]) >= 0) {
           break;
         }
         this.swap(child, parent);
         child = parent;
       }
     }

     siftDown(index) {
       let parent = index;
       while (2 * parent + 1 < this.items.length) {
         const left = 2 * parent + 1;
         const right = left + 1;
         let better = left;
         if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
           better = right;
         }
         if (this.compare(this.items[better], this.items[parent]) >= 0) {
           break;
         }
         this.swap(parent, better);
         parent = better;
       }
     }

     swap(i, j) {
       const saved = this.items[i];
       this.items[i] = this.items[j];
       this.items[j] = saved;
     }
   }
   ```

2. **Reading the notation.** `[2, 5, 3, 9, 6, 8]` is a heap array. When a problem shows a **tree**, read it level by level, left to right, to get the array. `undefined` is what an empty heap returns for `pop` and `peek`.
3. **Try first, on paper.** Draw the tree for every example, then for the empty heap and the one-item heap. Most mistakes are visible on paper before they are visible in code.
4. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
5. **Test your own edge cases:** empty, one item, duplicates, already sorted, reverse sorted, and `k` larger than the number of items.
6. **Compare with the solution** only after you have a passing version. Each solution is a complete program with a dry run and its complexity. Where a solution redeclares the Heap kit, only the code after it is new.
7. **Complexity words.** Unless a problem says otherwise, `n` is the number of items, and "auxiliary space" means the extra memory beyond the input and the returned answer.
8. **Classes.** Problems 6, 21, 22, 23, 26, 38, 44 and 50 ask you to complete a `class`.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add variations and reasoning). Problems 21-30 are Basic, 31-40 are Intermediate, and 41-50 are Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Children That Exist | Beginner | child index formulas with a bounds check |
| 2 | Steps Up to the Top | Beginner | repeating the parent formula in a loop |
| 3 | Draw the Tree Rows | Beginner | splitting an array into tree levels |
| 4 | Where Heapify Starts | Beginner | index of the last parent |
| 5 | Is It a Min-Heap | Beginner | checking the heap rule against each parent |
| 6 | Peek Without Removing | Beginner | peek, size and isEmpty on an array heap |
| 7 | Pop Everything in Order | Beginner | push and pop with a min-heap |
| 8 | Largest Three | Beginner | a max-heap through a comparator |
| 9 | Run a Heap Script | Beginner | driving a heap with commands, empty pops |
| 10 | Pop Until the Limit | Beginner | peek and pop inside a loop |
| 11 | Sift Up Once | Beginner | one swap with the parent |
| 12 | Push into an Array Heap | Beginner | append, then sift up |
| 13 | Count the Swaps of a Push | Beginner | cost of a push, working on a copy |
| 14 | Smaller Child Position | Beginner | choosing the better child, ties and leaves |
| 15 | Sift Down Once | Beginner | one swap with the smaller child |
| 16 | Pop from an Array Heap | Beginner | last item to the root, then sift down |
| 17 | Build a Heap by Pushing | Beginner | predicting the array after many pushes |
| 18 | Replace the Top | Beginner | replacing the root and sifting down |
| 19 | Fix the Lazy Sift Down | Beginner | repairing a bug: only the left child was checked |
| 20 | How Many Levels Deep | Beginner | levels of a complete tree, and why O(log n) |
| 21 | Build a MinHeap Class | Basic | a complete class from scratch |
| 22 | Plug in a Comparator | Basic | turning a number heap into a comparator heap |
| 23 | Max Heap from a Min Heap | Basic | the negation trick and the empty-heap trap |
| 24 | Order Tasks by Priority | Basic | a comparator on an object field |
| 25 | First Come First Served Among Equals | Basic | tie-breaking with arrival order |
| 26 | Build a PriorityQueue Class | Basic | an enqueue/dequeue API over a heap |
| 27 | Alphabetical Waiting List | Basic | comparators for text |
| 28 | Serve One Per Round | Basic | interleaving pushes and pops |
| 29 | Searching a Heap Is Slow | Basic | pruning a search, heap versus BST |
| 30 | The Largest Hides in a Leaf | Basic | scanning only the leaves |
| 31 | Heapify in Place | Intermediate | bottom-up heap construction |
| 32 | Heapify vs Many Pushes | Intermediate | counting the swaps of two build methods |
| 33 | In-Place Heap Sort | Intermediate | max-heap, swap to the end, shrink |
| 34 | Heap Sort by a Key | Intermediate | heap sort with a comparator, and instability |
| 35 | Merge Two Heaps | Intermediate | concatenate, then heapify |
| 36 | Kth Largest with a Small Heap | Intermediate | a size-k min-heap |
| 37 | Closest Points to the Origin | Intermediate | a size-k max-heap on objects |
| 38 | Kth Largest in a Stream | Intermediate | a heap kept inside a class |
| 39 | Smash the Heaviest Stones | Intermediate | repeated pop two, push one |
| 40 | Sort an Almost Sorted Array | Intermediate | a sliding window of k + 1 in a heap |
| 41 | Merge Sorted Log Files | Medium | k-way merge of records with a tie rule |
| 42 | K Smallest Pair Sums | Medium | a heap frontier that grows lazily |
| 43 | Running Median with Two Heaps | Medium | two balanced heaps |
| 44 | Cancel a Waiting Task | Medium | lazy deletion with tickets |
| 45 | Cooldown Between Repeats | Medium | a ready heap plus a cooldown queue |
| 46 | Most Frequent Words with a Heap | Medium | counting, then a size-k heap with a two-key comparator |
| 47 | Reorganize a String | Medium | max-heap with a held-back item |
| 48 | Pick the Best Projects | Medium | two heaps passing items between them |
| 49 | Assign Jobs to the Earliest Free Worker | Medium | a min-heap of free times |
| 50 | Design a Heap with Update | Medium | a position map and re-sifting |

## Problems

### Problem 01: Children That Exist

- **Difficulty:** Beginner
- **Concepts:** child index formulas, checking an index against the size
- **Problem description:** A heap with `size` items fills the indexes `0` to `size - 1`. Given the index of one item, return the indexes of its children that really exist, left child first. An item with no children (a leaf) has an empty list. This is the check every sift down needs before it reads a child.
- **Input:** `index`: a position in the heap. `size`: how many items the heap holds.
- **Output:** An array of zero, one or two indexes.
- **Constraints:** `1 <= size <= 1000` and `0 <= index < size`.
- **Example:**

  ```text
  Input:  childPositions(1, 6)
  Output: [3, 4]
  Input:  childPositions(2, 6)
  Output: [5]
  Input:  childPositions(4, 6)
  Output: []
  ```

- **Explanation:** In a heap of 6 items, index 1 has children `2 * 1 + 1 = 3` and `2 * 1 + 2 = 4`, and both are below 6. Index 2 has children 5 and 6, but 6 does not exist. Index 4 has children 9 and 10, so none exist.
- **Hints:**
  - **Hint 1:** Write down the two formulas, then ask: when is an index "too big" to exist?
  - **Hint 2:** A child exists only if its index is smaller than `size`. Test the left and the right child separately.
  - **Hint 3:** Start with an empty list. If `2 * index + 1 < size`, add it. If `2 * index + 2 < size`, add it. Return the list.
- **Starter code:**

  ```js
  function childPositions(index, size) {
    // TODO: return the indexes of the children that exist, left first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Steps Up to the Top

- **Difficulty:** Beginner
- **Concepts:** the parent formula, `while` loop
- **Problem description:** When a new item is pushed, it can climb at most as many levels as it sits below the top. Given an index in a heap array, count how many times you must move to the parent to reach index 0. Use the parent formula in a loop; do not use logarithms.
- **Input:** `index`: a position in the array.
- **Output:** The number of parent steps from `index` to index 0.
- **Constraints:** `0 <= index <= 1000000`.
- **Example:**

  ```text
  Input:  stepsUpToTop(0)
  Output: 0
  Input:  stepsUpToTop(6)
  Output: 2
  Input:  stepsUpToTop(7)
  Output: 3
  ```

- **Explanation:** From index 6 the parent is `Math.floor((6 - 1) / 2) = 2`, and the parent of 2 is 0: two steps. From 7 the path is 7, 3, 1, 0: three steps. Index 0 is already at the top.
- **Hints:**
  - **Hint 1:** Follow the path by hand for index 7 and count the arrows.
  - **Hint 2:** Keep a counter. While you are not at index 0, replace the index with its parent and add one.
  - **Hint 3:** `steps = 0; while index > 0: index = floor((index - 1) / 2); steps = steps + 1; return steps`.
- **Starter code:**

  ```js
  function stepsUpToTop(index) {
    // TODO: count the parent steps from index to 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Draw the Tree Rows

- **Difficulty:** Beginner
- **Concepts:** levels of a complete tree, `slice`
- **Problem description:** To draw a heap as a tree you need its rows: row 0 holds 1 item, row 1 holds up to 2, row 2 up to 4, and each row can hold twice as many as the row above. The last row may be shorter. Split a heap array into its rows.
- **Input:** `items`: a heap array.
- **Output:** An array of rows; each row is an array. An empty array gives `[]`.
- **Constraints:** `0 <= items.length <= 1000`. Do not change `items`.
- **Example:**

  ```text
  Input:  splitIntoRows([2, 5, 3, 9, 6, 8])
  Output: [[2], [5, 3], [9, 6, 8]]
  Input:  splitIntoRows([7])
  Output: [[7]]
  Input:  splitIntoRows([])
  Output: []
  ```

- **Explanation:** Row 0 is the first item. Row 1 is the next two items. Row 2 would hold four, but only three remain, so it ends early.
- **Hints:**
  - **Hint 1:** Row sizes go 1, 2, 4, 8, and so on. What do you need to remember between rows?
  - **Hint 2:** Keep `start` (where the next row begins) and `rowSize`. `items.slice(start, start + rowSize)` copies one row, and it stops politely at the end of the array.
  - **Hint 3:** `start = 0; rowSize = 1; while start < length: add slice(start, start + rowSize) to rows; start = start + rowSize; rowSize = rowSize * 2`.
- **Starter code:**

  ```js
  function splitIntoRows(items) {
    // TODO: return the rows of the tree, top row first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Where Heapify Starts

- **Difficulty:** Beginner
- **Concepts:** last parent, parent of the last item
- **Problem description:** Heapify repairs a heap from the bottom, starting at the **last item that has a child**. Leaves need no repair. Given the number of items, return the index of that last parent, or `-1` when no item has a child. Think about which item is last, and who its parent is.
- **Input:** `size`: the number of items.
- **Output:** The index of the last parent, or `-1`.
- **Constraints:** `0 <= size <= 1000000`.
- **Example:**

  ```text
  Input:  lastParentIndex(6)
  Output: 2
  Input:  lastParentIndex(8)
  Output: 3
  Input:  lastParentIndex(1)
  Output: -1
  ```

- **Explanation:** With 6 items the last item is at index 5 and its parent is `Math.floor((5 - 1) / 2) = 2`. With 8 items the last item is at index 7, whose parent is 3. A single item (or none) has nobody with a child.
- **Hints:**
  - **Hint 1:** Which index holds the last item when there are `size` items?
  - **Hint 2:** The last parent is the parent of the last item. Handle `size` below 2 on its own.
  - **Hint 3:** `if size < 2: return -1; lastIndex = size - 1; return floor((lastIndex - 1) / 2)`.
- **Starter code:**

  ```js
  function lastParentIndex(size) {
    // TODO: return the index of the last item that has a child, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Is It a Min-Heap

- **Difficulty:** Beginner
- **Concepts:** the min-heap rule, comparing with the parent
- **Problem description:** Return `true` if an array obeys the min-heap rule: every item is greater than or equal to its parent. Items need not be sorted, and equal values are allowed. An empty array and a one-item array are valid heaps.
- **Input:** `items`: an array of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  isMinHeapArray([1, 3, 2, 7, 4])
  Output: true
  Input:  isMinHeapArray([1, 3, 2, 7, 2])
  Output: false
  Input:  isMinHeapArray([])
  Output: true
  ```

- **Explanation:** In the second array the item at index 4 is `2`, and its parent is index 1, which holds `3`. A child smaller than its parent breaks the rule. In the first array every child is at least as large as its parent.
- **Hints:**
  - **Hint 1:** Draw the first array as a tree and check each child against the item above it.
  - **Hint 2:** Every item except index 0 has a parent. Compute the parent index and compare the two values.
  - **Hint 3:** `for index from 1 to last: parent = floor((index - 1) / 2); if items[index] < items[parent]: return false`. After the loop return `true`.
- **Starter code:**

  ```js
  function isMinHeapArray(items) {
    // TODO: return true if every item is >= its parent
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Peek Without Removing

- **Difficulty:** Beginner
- **Concepts:** `peek`, `size`, `isEmpty`, the top of a heap is index 0
- **Problem description:** `TinyMinHeap` wraps an array that is already a valid min-heap. Finish its three read-only methods. `peek()` returns the smallest item, which is at index 0, **without removing it**; for an empty heap it returns `undefined`. `size()` returns the number of items and `isEmpty()` says whether there are none. None of them may change the array.
- **Input:** The constructor receives `items`, a valid min-heap array (it may be empty).
- **Output:** `peek()` returns a number or `undefined`; `size()` returns a number; `isEmpty()` returns a boolean.
- **Constraints:** Stored values are numbers, and `0` is a valid value (it must not be mistaken for "nothing").
- **Example:**

  ```text
  Input:  const heap = new TinyMinHeap([2, 5, 3]);
          heap.peek(), heap.size(), heap.isEmpty()
  Output: 2, 3, false
  Input:  const empty = new TinyMinHeap([]);
          empty.peek(), empty.size(), empty.isEmpty()
  Output: undefined, 0, true
  ```

- **Explanation:** The smallest value of a min-heap is always at index 0, so `peek` reads one slot. An empty array has no slot 0, and reading it gives `undefined`. We decide emptiness by the length, not by the value, so a stored `0` is not "empty".
- **Hints:**
  - **Hint 1:** Where is the smallest item of a min-heap?
  - **Hint 2:** `items[0]` on an empty array is `undefined`, which is exactly what `peek` should return.
  - **Hint 3:** `peek` returns `items[0]`; `size` returns the length; `isEmpty` asks whether the length is `0`.
- **Starter code:**

  ```js
  class TinyMinHeap {
    constructor(items) {
      this.items = items; // already a valid min-heap array
    }

    peek() {
      // TODO: return the smallest item without removing it (undefined when empty)
    }

    size() {
      // TODO: return how many items the heap holds
    }

    isEmpty() {
      // TODO: return true when the heap holds no items
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Pop Everything in Order

- **Difficulty:** Beginner
- **Concepts:** `push`, `pop`, `isEmpty` of a min-heap (uses the Heap kit)
- **Problem description:** Push every number into a min-heap, then pop until the heap is empty, collecting what comes out. Because each pop returns the smallest item left, the numbers come out in ascending order. This is sorting with a heap. Do not call `sort`, and do not change the input array.
- **Input:** `numbers`: an array of numbers.
- **Output:** A new array with the same numbers in ascending order.
- **Constraints:** `0 <= numbers.length <= 1000`. Duplicates are allowed.
- **Example:**

  ```text
  Input:  drainInOrder([5, 1, 4])
  Output: [1, 4, 5]
  Input:  drainInOrder([2, 2, 1])
  Output: [1, 2, 2]
  Input:  drainInOrder([])
  Output: []
  ```

- **Explanation:** After pushing 5, 1 and 4, the top is 1. Popping gives 1, then 4, then 5, and then the heap is empty. Duplicates are separate items and each one is popped.
- **Hints:**
  - **Hint 1:** Create `new Heap()`. With no comparator it is a min-heap of numbers.
  - **Hint 2:** Use one loop to push and a second loop to pop while `isEmpty()` is `false`.
  - **Hint 3:** `heap = new Heap(); for each number: heap.push(number); result = []; while heap is not empty: add heap.pop() to result; return result`.
- **Starter code:**

  ```js
  function drainInOrder(numbers) {
    // TODO: push every number into a Heap, then pop until it is empty
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Largest Three

- **Difficulty:** Beginner
- **Concepts:** a max-heap through a comparator, popping a limited number of times (uses the Heap kit)
- **Problem description:** Return the three largest numbers, biggest first. If there are fewer than three numbers, return all of them. Use a max-heap: `new Heap((a, b) => b - a)` puts the largest item on top, so the first pop is the biggest, the second pop is the next biggest, and so on.
- **Input:** `numbers`: an array of numbers.
- **Output:** An array of up to three numbers in descending order.
- **Constraints:** `0 <= numbers.length <= 1000`. Duplicates count separately.
- **Example:**

  ```text
  Input:  largestThree([4, 9, 1, 7, 3])
  Output: [9, 7, 4]
  Input:  largestThree([5, 5, 2])
  Output: [5, 5, 2]
  Input:  largestThree([8, 2])
  Output: [8, 2]
  ```

- **Explanation:** In the first list the three biggest values are 9, 7 and 4. In the second, the two fives are different items, so both are returned. The third list has only two numbers, so we stop when the heap runs out.
- **Hints:**
  - **Hint 1:** What comparator makes the *bigger* number belong above the smaller one?
  - **Hint 2:** Pop at most three times, and stop early if the heap becomes empty.
  - **Hint 3:** `heap = max-heap; push all; while result has fewer than 3 items and heap is not empty: add heap.pop() to result`.
- **Starter code:**

  ```js
  function largestThree(numbers) {
    // TODO: use a max-heap and pop up to three times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Run a Heap Script

- **Difficulty:** Beginner
- **Concepts:** driving a min-heap with commands, `undefined` for an empty heap (uses the Heap kit)
- **Problem description:** A script is a list of commands. Run them in order on a new min-heap (`new Heap()`). `['push', value]` adds a value and produces no answer. `['pop']`, `['peek']` and `['size']` each produce one answer: the popped value, the top value, or the size. Popping or peeking at an empty heap answers `undefined`. Return all answers in order.
- **Input:** `commands`: an array of arrays; the first item of each is the command name.
- **Output:** An array with one entry per `pop`, `peek` or `size` command.
- **Constraints:** `0 <= commands.length <= 1000`. Names are exactly `'push'`, `'pop'`, `'peek'`, `'size'`.
- **Example:**

  ```text
  Input:  runScript([['push', 5], ['push', 2], ['peek'], ['pop'], ['pop'], ['pop'], ['size']])
  Output: [2, 2, 5, undefined, 0]
  Input:  runScript([])
  Output: []
  ```

- **Explanation:** After the two pushes the top is `2`: `peek` answers 2 without removing it, then the first `pop` answers 2 again, the second `pop` answers 5, and the third finds an empty heap and answers `undefined`. The final `size` answers 0.
- **Hints:**
  - **Hint 1:** Each command is an array: the name is `command[0]`, and the value (if any) is `command[1]`.
  - **Hint 2:** Compare the name with `if` / `else if` and add to the answers only for `pop`, `peek` and `size`.
  - **Hint 3:** `heap = new Heap(); answers = []; for each command: if name is push: heap.push(value); else if pop: add heap.pop(); else if peek: add heap.peek(); else if size: add heap.size()`.
- **Starter code:**

  ```js
  function runScript(commands) {
    // TODO: run the commands on a min-heap and return the answers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Pop Until the Limit

- **Difficulty:** Beginner
- **Concepts:** `peek` and `pop` inside a `while` loop (uses the Heap kit)
- **Problem description:** Count how many numbers are strictly smaller than `limit`, using a min-heap. After pushing everything, look at the top with `peek`. While the heap is not empty and the top is below the limit, pop it and count it. The first top that is not below the limit means every remaining item is at least that large, so you can stop. (A plain loop over the array would also work; the point here is the peek-then-pop pattern.)
- **Input:** `numbers`: an array of numbers. `limit`: a number.
- **Output:** The count of numbers less than `limit`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  countBelowLimit([5, 1, 9, 3], 4)
  Output: 2
  Input:  countBelowLimit([4, 4], 4)
  Output: 0
  Input:  countBelowLimit([], 3)
  Output: 0
  ```

- **Explanation:** In the first list only 1 and 3 are below 4. After popping them the top is 5, which is not below 4, so we stop. A value equal to the limit is not counted.
- **Hints:**
  - **Hint 1:** Why is it safe to stop as soon as the top is not below the limit?
  - **Hint 2:** The loop condition needs two parts: the heap is not empty, and `peek()` is below `limit`.
  - **Hint 3:** `push all; count = 0; while heap is not empty and heap.peek() < limit: heap.pop(); count = count + 1; return count`.
- **Starter code:**

  ```js
  function countBelowLimit(numbers, limit) {
    // TODO: push everything into a min-heap, then pop while the top is below limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Sift Up Once

- **Difficulty:** Beginner
- **Concepts:** one step of sift up, swapping with the parent, returning the new position
- **Problem description:** In a min-heap array, the item at `index` has just been added and may be smaller than its parent. Do **one** step of sift up: if `index` is 0, or the item is not smaller than its parent, change nothing and return `index`. Otherwise swap the item with its parent and return the **parent's index**, so that the caller can continue from there. The array is changed in place.
- **Input:** `items`: a min-heap array, except that the item at `index` may be too small. `index`: the position of that item.
- **Output:** The index where the item now sits.
- **Constraints:** `0 <= index < items.length`.
- **Example:**

  ```text
  Input:  items = [3, 5, 4, 2]; siftUpOnce(items, 3)
  Output: returns 1; items is now [3, 2, 4, 5]
  Input:  items = [3, 2, 4, 5]; siftUpOnce(items, 1)
  Output: returns 0; items is now [2, 3, 4, 5]
  Input:  items = [2, 3, 4, 5]; siftUpOnce(items, 0)
  Output: returns 0; items is unchanged
  ```

- **Explanation:** In the first call the item `2` at index 3 has the parent at index 1 (`5`). `2 < 5`, so they swap and the `2` is now at index 1. In the third call index 0 has no parent, so nothing happens.
- **Hints:**
  - **Hint 1:** Handle the top of the tree first: what is the parent of index 0?
  - **Hint 2:** Compute the parent index, compare the two values, and swap with a temporary variable only if the child is smaller.
  - **Hint 3:** `if index is 0: return index; parent = floor((index - 1) / 2); if items[index] >= items[parent]: return index; swap the two items; return parent`.
- **Starter code:**

  ```js
  function siftUpOnce(items, index) {
    // TODO: swap with the parent if smaller, and return the item's new index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Push into an Array Heap

- **Difficulty:** Beginner
- **Concepts:** append at the end, sift up in a loop
- **Problem description:** Add `value` to a min-heap stored in a plain array, keeping the array a valid min-heap. Put the value at the end, then keep swapping it with its parent while it is smaller than the parent. Stop at the top or when the parent is not larger. The array is changed in place and the function returns nothing.
- **Input:** `items`: a valid min-heap array (it may be empty). `value`: a number to add.
- **Output:** Nothing; `items` is updated.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  items = [3, 5, 4]; pushMin(items, 2)
  Output: items is now [2, 3, 4, 5]
  Input:  items = []; pushMin(items, 7)
  Output: items is now [7]
  Input:  items = [1, 2, 3]; pushMin(items, 9)
  Output: items is now [1, 2, 3, 9]
  ```

- **Explanation:** The `2` is added at index 3 and swaps with its parent `5`, then with its parent `3`, and stops at the top. The `9` is already larger than its parent `2`, so it stays where it was added.
- **Hints:**
  - **Hint 1:** Where must a new item go so that the tree stays complete?
  - **Hint 2:** Keep a variable `child` for the item's current index. In a `while` loop compute the parent and compare.
  - **Hint 3:** `append value; child = last index; while child > 0: parent = floor((child - 1) / 2); if items[child] >= items[parent]: stop; swap them; child = parent`.
- **Starter code:**

  ```js
  function pushMin(items, value) {
    // TODO: add value at the end, then sift it up
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Count the Swaps of a Push

- **Difficulty:** Beginner
- **Concepts:** cost of a push, working on a copy
- **Problem description:** Before pushing a value into a min-heap you can predict how much work it will cause: the number of swaps. Return how many swaps pushing `value` would make, **without changing** the array you were given (work on a copy). A value that is not smaller than its parent causes 0 swaps; the smallest value of all climbs all the way to the top.
- **Input:** `heapItems`: a valid min-heap array. `value`: the number that would be pushed.
- **Output:** The number of swaps.
- **Constraints:** `0 <= heapItems.length <= 1000`.
- **Example:**

  ```text
  Input:  countPushSwaps([3, 5, 4, 9, 6, 8], 2)
  Output: 2
  Input:  countPushSwaps([3, 5, 4], 10)
  Output: 0
  Input:  countPushSwaps([5, 6, 7, 8, 9, 10, 11], 1)
  Output: 3
  ```

- **Explanation:** The `2` lands at index 6, swaps with the `4` above it, then with the `3`: two swaps. The `10` is larger than its parent, so none. In the last example the `1` climbs three levels: indexes 7, 3, 1, 0.
- **Hints:**
  - **Hint 1:** The array must not change, so first make a copy with `heapItems.slice()`.
  - **Hint 2:** Do the push on the copy, adding one to a counter at every swap.
  - **Hint 3:** `copy = slice of heapItems; append value; swaps = 0; child = last index; while child > 0 and copy[child] < copy[parent]: swap; swaps = swaps + 1; child = parent; return swaps`.
- **Starter code:**

  ```js
  function countPushSwaps(heapItems, value) {
    // TODO: simulate the push on a copy and count the swaps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Smaller Child Position

- **Difficulty:** Beginner
- **Concepts:** the better child, ties, leaves
- **Problem description:** Sift down must swap with the **smaller** of the two children. Write that choice as a function. Given a min-heap array and an index, return the index of its smaller child. If both children are equal, return the left one. If there is only a left child, return it. If the item has no children, return `-1`.
- **Input:** `items`: a min-heap array. `index`: a position in it.
- **Output:** The index of the smaller child, or `-1`.
- **Constraints:** `0 <= index < items.length`.
- **Example:**

  ```text
  Input:  smallerChildIndex([2, 7, 4, 9, 8], 0)
  Output: 2
  Input:  smallerChildIndex([2, 4, 4], 0)
  Output: 1
  Input:  smallerChildIndex([2, 7, 4, 9, 8], 2)
  Output: -1
  Input:  smallerChildIndex([1, 3], 0)
  Output: 1
  ```

- **Explanation:** For index 0 the children hold `7` and `4`, so the right child (index 2) is smaller. In `[2, 4, 4]` the children tie and the left one wins. Index 2 in the first array would have children at 5 and 6, so it is a leaf. In `[1, 3]` only the left child exists.
- **Hints:**
  - **Hint 1:** First find out whether the left child exists. If it does not, nothing below exists either.
  - **Hint 2:** Start by assuming the left child is the better one. Switch to the right only if it exists **and** is strictly smaller.
  - **Hint 3:** `left = 2 * index + 1; if left >= length: return -1; right = left + 1; if right < length and items[right] < items[left]: return right; return left`.
- **Starter code:**

  ```js
  function smallerChildIndex(items, index) {
    // TODO: return the index of the smaller child, or -1 if there are no children
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Sift Down Once

- **Difficulty:** Beginner
- **Concepts:** one step of sift down, swapping with the smaller child
- **Problem description:** In a min-heap array the item at `index` may be too large (for example after a pop put the last item at the root). Do **one** step of sift down: find its smaller child; if there is none, or the item is not larger than that child, change nothing and return `index`. Otherwise swap the item with the smaller child and return the **child's index**. The array is changed in place.
- **Input:** `items`: a min-heap array, except that the item at `index` may be too large. `index`: its position.
- **Output:** The index where the item now sits.
- **Constraints:** `0 <= index < items.length`.
- **Example:**

  ```text
  Input:  items = [9, 3, 2, 5]; siftDownOnce(items, 0)
  Output: returns 2; items is now [2, 3, 9, 5]
  Input:  items = [2, 3, 9, 5]; siftDownOnce(items, 2)
  Output: returns 2; items is unchanged (no children)
  Input:  items = [5, 3]; siftDownOnce(items, 0)
  Output: returns 1; items is now [3, 5]
  ```

- **Explanation:** In the first call the children of `9` are `3` and `2`. The smaller is `2` (at index 2), and `2 < 9`, so they swap. Index 2 of a four-item array has no children, so the second call changes nothing.
- **Hints:**
  - **Hint 1:** This is Problem 14 plus a comparison with the parent and a swap.
  - **Hint 2:** Remember to check that the right child exists before reading it.
  - **Hint 3:** `find the smaller child (or none); if none, or items[index] <= items[child]: return index; swap the two; return child`.
- **Starter code:**

  ```js
  function siftDownOnce(items, index) {
    // TODO: swap with the smaller child if the item is larger, and return its new index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Pop from an Array Heap

- **Difficulty:** Beginner
- **Concepts:** pop = take the root, move the last item up, sift down
- **Problem description:** Remove and return the smallest item of a min-heap stored in a plain array, keeping the array a valid min-heap. Save the root, remove the **last** item, put it at the root if any items remain, then sift it down by swapping with its smaller child until it is not larger than its children. An empty array returns `undefined` and stays empty. The array is changed in place.
- **Input:** `items`: a valid min-heap array (possibly empty).
- **Output:** The smallest item, or `undefined` for an empty heap.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  items = [1, 3, 2, 5]; popMin(items)
  Output: returns 1; items is now [2, 3, 5]
  Input:  items = [4]; popMin(items)
  Output: returns 4; items is now []
  Input:  items = []; popMin(items)
  Output: returns undefined
  ```

- **Explanation:** In the first example the last item `5` moves to the root, giving `[5, 3, 2]`. The children are `3` and `2`; the smaller is `2`, so `5` and `2` swap. The one-item heap becomes empty, so nothing is written at the root.
- **Hints:**
  - **Hint 1:** Why must the **last** item be the one that moves to the root?
  - **Hint 2:** After removing the last item, the root slot exists only if items remain. Guard that case.
  - **Hint 3:** `if empty: return undefined; smallest = items[0]; last = remove the last item; if items is not empty: items[0] = last; parent = 0; while parent has a left child: pick the smaller child; if items[parent] <= it: stop; swap; parent = child`. Return `smallest`.
- **Starter code:**

  ```js
  function popMin(items) {
    // TODO: remove and return the smallest item, keeping items a valid min-heap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Build a Heap by Pushing

- **Difficulty:** Beginner
- **Concepts:** predicting a heap array, repeated push
- **Problem description:** Start with an empty array and push the numbers one at a time into a min-heap (append, then sift up), in the order given. Return the finished heap array. Do not sort, and do not change the input. **Predict first:** work out `[7, 6, 5, 4, 3]` on paper before you run your code. The array depends on the order of the pushes, and many different heap arrays hold the same numbers.
- **Input:** `numbers`: an array of numbers.
- **Output:** The heap array after all pushes.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  buildByPushing([5, 3, 8, 1])
  Output: [1, 3, 8, 5]
  Input:  buildByPushing([7, 6, 5, 4, 3])
  Output: [3, 4, 6, 7, 5]
  Input:  buildByPushing([1, 2, 3, 4])
  Output: [1, 2, 3, 4]
  ```

- **Explanation:** For `[5, 3, 8, 1]`: after `5` the heap is `[5]`; `3` swaps above it, `[3, 5]`; `8` stays, `[3, 5, 8]`; `1` lands at index 3, swaps with `5`, then with `3`, giving `[1, 3, 8, 5]`. Numbers that are already ascending never swap.
- **Hints:**
  - **Hint 1:** The code for one push is the code of Problem 12. Reuse that idea inside a loop.
  - **Hint 2:** Build a new array, so the input stays unchanged.
  - **Hint 3:** `heap = []; for each number: append it; child = last index; while child > 0 and heap[child] < heap[parent]: swap; child = parent`. Return `heap`.
- **Starter code:**

  ```js
  function buildByPushing(numbers) {
    // TODO: push the numbers one by one into an empty min-heap array and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Replace the Top

- **Difficulty:** Beginner
- **Concepts:** replacing the root, one sift down instead of a pop plus a push
- **Problem description:** Return the smallest item of a min-heap **and** insert a new value, in one step: put the new value at the root, then sift it down. This costs one sift instead of two, and it is the tool behind top-k problems. The old top is returned. If the heap is empty, just add the value and return `undefined`. The array is changed in place.
- **Input:** `items`: a valid min-heap array. `value`: the number to insert.
- **Output:** The old smallest item, or `undefined` for an empty heap.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  items = [1, 3, 2, 5]; replaceTop(items, 4)
  Output: returns 1; items is now [2, 3, 4, 5]
  Input:  items = [2, 3]; replaceTop(items, 1)
  Output: returns 2; items is now [1, 3]
  Input:  items = []; replaceTop(items, 9)
  Output: returns undefined; items is now [9]
  ```

- **Explanation:** In the first call the `4` goes to the root: `[4, 3, 2, 5]`. Its smaller child is `2`, so they swap, and `4` stops at index 2, where it has no children. In the second call the new `1` is smaller than its children, so it stays at the root.
- **Hints:**
  - **Hint 1:** Save the old top before you overwrite it.
  - **Hint 2:** The sift down is the same loop as in Problem 16, starting at index 0.
  - **Hint 3:** `if empty: add value, return undefined; oldTop = items[0]; items[0] = value; sift down from index 0; return oldTop`.
- **Starter code:**

  ```js
  function replaceTop(items, value) {
    // TODO: return the old smallest item and put value in its place, keeping the heap valid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Lazy Sift Down

- **Difficulty:** Beginner
- **Concepts:** repairing a bug, choosing the smaller child
- **Problem description:** `siftDownFull` should move the item at `index` down a min-heap until it is not larger than its children. The code below has a bug: it only ever looks at the **left** child. When the right child is the smaller one, the heap ends up broken (a small item sits below a larger one). Fix the function so that it always swaps with the smaller child, and handles an item that has only a left child.
- **Input:** `items`: a min-heap array, except that the item at `index` may be too large. `index`: its position.
- **Output:** Nothing; `items` is repaired in place.
- **Constraints:** `0 <= index < items.length`.
- **Example:**

  ```text
  Input:  items = [4, 6, 2]; siftDownFull(items, 0)
  Output: items is now [2, 6, 4]
  Input:  items = [10, 4, 6, 5, 7, 8, 9]; siftDownFull(items, 0)
  Output: items is now [4, 5, 6, 10, 7, 8, 9]
  Input:  items = [5, 3]; siftDownFull(items, 0)
  Output: items is now [3, 5]
  ```

- **Explanation:** In `[4, 6, 2]` the right child `2` is the smaller one. The buggy code looks only at `6`, decides `4` is fine, and stops, leaving `2` below `4`. The correct code swaps `4` with `2`.
- **Hints:**
  - **Hint 1:** Run the buggy code by hand on `[4, 6, 2]`. Where does it go wrong?
  - **Hint 2:** Choose between the two children first, checking that the right child exists, and then compare the item with the chosen child.
  - **Hint 3:** `while parent has a left child: smaller = left; if the right child exists and is smaller than the left: smaller = right; if items[parent] <= items[smaller]: stop; swap; parent = smaller`.
- **Starter code:**

  ```js
  function siftDownFull(items, index) {
    // BUG: only the left child is ever considered.
    // TODO: fix it so the item is swapped with the SMALLER child.
    let parent = index;
    while (2 * parent + 1 < items.length) {
      const left = 2 * parent + 1;
      if (items[left] >= items[parent]) {
        break;
      }
      const saved = items[parent];
      items[parent] = items[left];
      items[left] = saved;
      parent = left;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: How Many Levels Deep

- **Difficulty:** Beginner
- **Concepts:** levels of a complete tree, why heap operations are O(log n)
- **Problem description:** A complete tree with `size` items has some number of levels (rows). Level 1 holds 1 slot, level 2 holds 2, level 3 holds 4, and each level has twice as many slots as the one above. Return how many levels a heap of `size` items needs; an empty heap has 0 levels. Use a loop that adds up slots; do not use logarithms. This number is the most swaps a push or pop can make, up to one off, which is why they are O(log n).
- **Input:** `size`: the number of items.
- **Output:** The number of levels.
- **Constraints:** `0 <= size <= 10000000`.
- **Example:**

  ```text
  Input:  countLevels(1)
  Output: 1
  Input:  countLevels(6)
  Output: 3
  Input:  countLevels(1000000)
  Output: 20
  ```

- **Explanation:** One level holds 1 item, two levels hold up to 3, three levels hold up to 7. Six items need three levels. A million items need only 20 levels, because 20 levels hold up to `2^20 - 1 = 1,048,575` items.
- **Hints:**
  - **Hint 1:** How many slots do 1, 2, 3 levels hold in total? (1, 3, 7, ...)
  - **Hint 2:** Keep `levels`, `capacity` (slots so far) and `rowSize` (slots in the next level). Add levels until the capacity reaches `size`.
  - **Hint 3:** `levels = 0; capacity = 0; rowSize = 1; while capacity < size: capacity = capacity + rowSize; rowSize = rowSize * 2; levels = levels + 1`. Return `levels`.
- **Starter code:**

  ```js
  function countLevels(size) {
    // TODO: return how many levels a complete tree of this size has
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Build a MinHeap Class

- **Difficulty:** Basic
- **Concepts:** a complete heap class, `push`, `pop`, `peek`, `siftUp`, `siftDown`
- **Problem description:** Finish `MinHeap`, a min-heap of numbers stored in `this.items`. `push(value)` adds at the end and calls `siftUp`. `pop()` removes and returns the smallest item (or `undefined` when empty): it saves the root, removes the last item, puts it at the root if items remain, and calls `siftDown(0)`. `peek()` returns the smallest without removing it. `siftUp` and `siftDown` swap items with their parent or smaller child until the heap rule holds. `size()` and `isEmpty()` report how many items there are.
- **Input:** Numbers passed to `push`.
- **Output:** `pop` and `peek` return a number, or `undefined` when empty; `size` a number; `isEmpty` a boolean.
- **Constraints:** At most 1000 items. Duplicates are allowed. `pop` and `peek` on an empty heap must not throw.
- **Example:**

  ```text
  Input:  const heap = new MinHeap();
          push 6, 2, 9, 4, 7, 1, 8 (in this order)
  Output: heap.items is [1, 4, 2, 6, 7, 9, 8]; heap.peek() is 1
  Input:  heap.pop()
  Output: returns 1; heap.items is now [2, 4, 8, 6, 7, 9]
  Input:  new MinHeap().pop()
  Output: undefined
  ```

- **Explanation:** The `1` is added at index 5, swaps with its parent `9`, then with `2`, and reaches the top. Popping it moves the last item `8` to the root, where it swaps with its smaller child `2` and stops at index 2 because its only child, `9`, is larger.
- **Hints:**
  - **Hint 1:** The formulas: parent `Math.floor((index - 1) / 2)`, children `2 * index + 1` and `2 * index + 2`.
  - **Hint 2:** Write `siftUp` and `siftDown` as `while` loops that follow one item along its path, and `break` when the rule holds. In `pop`, guard the case where the last item was also the root.
  - **Hint 3:** `siftUp(index)`: while index > 0 and items[index] < items[parent]: swap, index = parent. `siftDown(index)`: while a left child exists: pick the smaller child (check the right child exists); if items[index] <= it, stop; swap; index = child.
- **Starter code:**

  ```js
  class MinHeap {
    constructor() {
      this.items = [];
    }

    size() {
      // TODO: return how many items are stored
    }

    isEmpty() {
      // TODO: return true when nothing is stored
    }

    peek() {
      // TODO: return the smallest item, or undefined when empty
    }

    push(value) {
      // TODO: add value at the end, then call this.siftUp with its index
    }

    pop() {
      // TODO: remove and return the smallest item (undefined when empty), then repair with this.siftDown(0)
    }

    siftUp(index) {
      // TODO: swap the item at index with its parent while it is smaller
    }

    siftDown(index) {
      // TODO: swap the item at index with its smaller child while it is larger
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Plug in a Comparator

- **Difficulty:** Basic
- **Concepts:** the comparator rule, replacing hard-wired `<`
- **Problem description:** `FlexibleHeap` below already works, but only as a min-heap of numbers, because its comparisons are written with `<` and `>=`. Change it to use `this.compare(a, b)`, where a **negative** result means "`a` belongs above `b`". Then the same class can be a min-heap, a max-heap, or a heap of any kind of object. You need to change three comparisons: one in `push` and two in `pop`. Think about which comparison means "not above" (stop) and which means "above" (swap).
- **Input:** The constructor receives `compare`, a function of two items that returns a number.
- **Output:** `pop` returns the item that belongs on top (or `undefined` when empty); `peek` and `size` as before.
- **Constraints:** At most 1000 items. `compare` is consistent (it never contradicts itself).
- **Example:**

  ```text
  Input:  const maxHeap = new FlexibleHeap((a, b) => b - a);
          push 3, 8, 5, 10
  Output: maxHeap.items is [10, 8, 5, 3]; maxHeap.pop() returns 10
  Input:  const byLength = new FlexibleHeap((a, b) => a.length - b.length);
          push 'pear', 'fig', 'banana'; pop()
  Output: 'fig'
  ```

- **Explanation:** With `(a, b) => b - a` the bigger number gives a negative result, so it belongs above: a max-heap. With `a.length - b.length` the shorter word belongs above, so `'fig'` (3 letters) comes out first.
- **Hints:**
  - **Hint 1:** In the hard-wired code, `items[child] < items[parent]` means "the child belongs above the parent". What is that in terms of `compare`?
  - **Hint 2:** Replace `x < y` with `this.compare(x, y) < 0`, and `x >= y` with `this.compare(x, y) >= 0`. Do the same for the right-versus-left test.
  - **Hint 3:** In `push`: stop when `compare(items[child], items[parent]) >= 0`. In `pop`: `better = right` when `compare(items[right], items[left]) < 0`, and stop when `compare(items[better], items[parent]) >= 0`.
- **Starter code:**

  ```js
  class FlexibleHeap {
    constructor(compare) {
      this.items = [];
      this.compare = compare; // compare(a, b) < 0 means a belongs above b
    }

    size() {
      return this.items.length;
    }

    peek() {
      return this.items[0];
    }

    push(value) {
      this.items.push(value);
      let child = this.items.length - 1;
      while (child > 0) {
        const parent = Math.floor((child - 1) / 2);
        // TODO: use this.compare here instead of >= (it is hard-wired to "smaller on top")
        if (this.items[child] >= this.items[parent]) {
          break;
        }
        const saved = this.items[child];
        this.items[child] = this.items[parent];
        this.items[parent] = saved;
        child = parent;
      }
    }

    pop() {
      if (this.items.length === 0) {
        return undefined;
      }
      const top = this.items[0];
      const last = this.items.pop();
      if (this.items.length > 0) {
        this.items[0] = last;
        let parent = 0;
        while (2 * parent + 1 < this.items.length) {
          const left = 2 * parent + 1;
          const right = left + 1;
          let better = left;
          // TODO: use this.compare in both comparisons below
          if (right < this.items.length && this.items[right] < this.items[left]) {
            better = right;
          }
          if (this.items[better] >= this.items[parent]) {
            break;
          }
          const saved = this.items[parent];
          this.items[parent] = this.items[better];
          this.items[better] = saved;
          parent = better;
        }
      }
      return top;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Max Heap from a Min Heap

- **Difficulty:** Basic
- **Concepts:** the negation trick, wrapping a class (uses the Heap kit)
- **Problem description:** Some languages only ship a min-heap. A classic trick turns it into a max-heap of numbers: store each number **negated**, so the largest number becomes the smallest stored value, and negate again when reading. Finish `MaxHeapByNegation`, which holds a `new Heap()` (a min-heap) of negated numbers but shows the outside world the original numbers. An empty heap must answer `undefined`, not `NaN`.
- **Input:** Numbers passed to `push`.
- **Output:** `pop` and `peek` return the largest stored number (or `undefined` when empty); `size` returns the count.
- **Constraints:** Stored values are finite numbers. At most 1000 items.
- **Example:**

  ```text
  Input:  const heap = new MaxHeapByNegation();
          heap.push(3); heap.push(9); heap.push(1);
          heap.peek(), heap.pop(), heap.pop(), heap.pop(), heap.pop()
  Output: 9, 9, 3, 1, undefined
  Input:  new MaxHeapByNegation().peek()
  Output: undefined
  ```

- **Explanation:** The inner min-heap holds `-3`, `-9`, `-1`. Its smallest value is `-9`, and negating it gives back `9`. After all three pops the inner heap is empty and `pop()` returns `undefined`. Negating `undefined` would give `NaN`, so the empty case must be checked first.
- **Hints:**
  - **Hint 1:** Where must the negation happen so that callers never see a negative number?
  - **Hint 2:** Negate on the way in (`push`) and on the way out (`pop` and `peek`). Write `0 - value` for the negation.
  - **Hint 3:** `push(v)`: inner.push(0 - v). `pop()`: if inner is empty return undefined; return 0 - inner.pop(). `peek()` is the same with `inner.peek()`.
- **Starter code:**

  ```js
  class MaxHeapByNegation {
    constructor() {
      this.minHeap = new Heap(); // a min-heap of NEGATED numbers
    }

    push(value) {
      // TODO: store the negated value
    }

    pop() {
      // TODO: remove the largest original number (undefined when empty)
    }

    peek() {
      // TODO: the largest original number, without removing it (undefined when empty)
    }

    size() {
      // TODO: how many numbers are stored
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Order Tasks by Priority

- **Difficulty:** Basic
- **Concepts:** a comparator on an object field (uses the Heap kit)
- **Problem description:** Each task is an object `{ name, priority }`. A **lower** priority number means more urgent. Put all tasks into a heap whose comparator looks at `priority`, then pop them all, and return the task names in the order they would be served.
- **Input:** `tasks`: an array of `{ name, priority }` objects.
- **Output:** An array of names, most urgent first.
- **Constraints:** `0 <= tasks.length <= 1000`. All priorities are different, so the order is unambiguous.
- **Example:**

  ```text
  Input:  orderTasksByPriority([
            { name: 'email', priority: 3 },
            { name: 'deploy', priority: 1 },
            { name: 'lunch', priority: 2 }])
  Output: ['deploy', 'lunch', 'email']
  Input:  orderTasksByPriority([])
  Output: []
  ```

- **Explanation:** `deploy` has the smallest priority number, then `lunch`, then `email`. The heap compares only the `priority` fields; the names just travel along.
- **Hints:**
  - **Hint 1:** The items in the heap are objects, so the default comparator `a - b` would not make sense.
  - **Hint 2:** Pass `(a, b) => a.priority - b.priority` to `new Heap(...)`.
  - **Hint 3:** `heap = new Heap(compare by priority); push every task; while the heap is not empty: add heap.pop().name to the result`.
- **Starter code:**

  ```js
  function orderTasksByPriority(tasks) {
    // TODO: push the tasks into a Heap that compares priority, then pop them all
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: First Come First Served Among Equals

- **Difficulty:** Basic
- **Concepts:** tie-breaking, heaps are not stable (uses the Heap kit)
- **Problem description:** Tasks arrive in the order given. A lower `priority` number is more urgent, but tasks with the **same** priority must be served in the order they arrived. A heap alone does not promise that, so every entry also carries its arrival number, and the comparator uses it to break ties. Return the names in serving order.
- **Input:** `tasks`: an array of `{ name, priority }` objects, in arrival order.
- **Output:** An array of names in serving order.
- **Constraints:** `0 <= tasks.length <= 1000`. Priorities may repeat.
- **Example:**

  ```text
  Input:  orderWithArrival([
            { name: 'a', priority: 2 }, { name: 'b', priority: 1 },
            { name: 'c', priority: 2 }, { name: 'd', priority: 1 }])
  Output: ['b', 'd', 'a', 'c']
  Input:  orderWithArrival([{ name: 'x', priority: 5 }, { name: 'y', priority: 5 }])
  Output: ['x', 'y']
  ```

- **Explanation:** Both priority-1 tasks come first, and `b` arrived before `d`. The priority-2 tasks follow in arrival order, `a` then `c`.
- **Hints:**
  - **Hint 1:** What extra piece of information lets you tell apart two tasks with the same priority?
  - **Hint 2:** Push `{ task, order }` where `order` is the task's position in the input array. Compare `priority` first and `order` second.
  - **Hint 3:** `compare(a, b): if the priorities differ, return a.priority - b.priority; otherwise return a.order - b.order`.
- **Starter code:**

  ```js
  function orderWithArrival(tasks) {
    // TODO: break priority ties by arrival order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Build a PriorityQueue Class

- **Difficulty:** Basic
- **Concepts:** a priority queue API over a heap, comparator with a tie rule (uses the Heap kit)
- **Problem description:** Finish `PriorityQueue`. `enqueue(item, priority)` adds an item; `dequeue()` removes and returns the item with the **highest** priority number (here a bigger number means more urgent); `peek()` shows that item without removing it. Items with equal priority are served in the order they were enqueued. Callers see only items, never the internal entries. Empty `dequeue` and `peek` return `undefined`.
- **Input:** Items of any kind, with whole-number priorities.
- **Output:** `dequeue` and `peek` return an item or `undefined`; `size` returns a count; `isEmpty` a boolean.
- **Constraints:** At most 1000 items.
- **Example:**

  ```text
  Input:  const queue = new PriorityQueue();
          queue.enqueue('write report', 2); queue.enqueue('fix outage', 9);
          queue.enqueue('lunch', 2); queue.enqueue('call mom', 5);
          queue.peek(), then dequeue four times
  Output: 'fix outage'; then 'fix outage', 'call mom', 'write report', 'lunch'
  Input:  new PriorityQueue().dequeue()
  Output: undefined
  ```

- **Explanation:** 9 beats 5, which beats the two 2s. `write report` was enqueued before `lunch`, so it is served first.
- **Hints:**
  - **Hint 1:** Each stored entry needs the item, its priority, and an arrival number.
  - **Hint 2:** The comparator must put the **bigger** priority first: negative when `a.priority` is larger. Break ties with the smaller arrival number.
  - **Hint 3:** Constructor: `this.heap = new Heap(compare)`, `this.nextOrder = 0`. `enqueue`: push `{ item, priority, order: this.nextOrder }`, then add one to `nextOrder`. `dequeue` and `peek` unwrap `entry.item`, guarding `undefined`.
- **Starter code:**

  ```js
  class PriorityQueue {
    constructor() {
      // TODO: create this.heap (a Heap with a comparator) and a counter for arrival numbers
    }

    enqueue(item, priority) {
      // TODO: add the item with its priority and its arrival number
    }

    dequeue() {
      // TODO: remove and return the item with the highest priority number (undefined when empty)
    }

    peek() {
      // TODO: the item dequeue would return, without removing it (undefined when empty)
    }

    size() {
      // TODO: how many items are waiting
    }

    isEmpty() {
      // TODO: true when nothing is waiting
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Alphabetical Waiting List

- **Difficulty:** Basic
- **Concepts:** comparators for text, no subtraction (uses the Heap kit)
- **Problem description:** Text cannot be subtracted, so the comparator `(a, b) => a - b` does not work for names. Put names into a heap whose comparator puts the alphabetically earlier name above, **ignoring upper and lower case**, then pop them all. Return the names in alphabetical order, keeping each name exactly as it was written.
- **Input:** `names`: an array of strings.
- **Output:** A new array of the same names, sorted alphabetically ignoring case.
- **Constraints:** `0 <= names.length <= 1000`. No two names are equal when case is ignored.
- **Example:**

  ```text
  Input:  alphabeticalNames(['bob', 'Alice', 'carol'])
  Output: ['Alice', 'bob', 'carol']
  Input:  alphabeticalNames(['Zed', 'amy', 'Bea'])
  Output: ['amy', 'Bea', 'Zed']
  Input:  alphabeticalNames([])
  Output: []
  ```

- **Explanation:** Compared as lower case, the names read `alice`, `bob`, `carol`. A plain comparison would put every capital letter before every small letter and give a different order.
- **Hints:**
  - **Hint 1:** The comparator must return a negative number, a positive number, or `0`. What does `'a' < 'b'` give? (A boolean: not good enough.)
  - **Hint 2:** Make lower-case copies with `toLowerCase()` inside the comparator and return `-1`, `1` or `0` with `if` statements.
  - **Hint 3:** `compare(a, b): x = lower case of a; y = lower case of b; if x < y return -1; if x > y return 1; return 0`.
- **Starter code:**

  ```js
  function alphabeticalNames(names) {
    // TODO: use a Heap with a text comparator that ignores case
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Serve One Per Round

- **Difficulty:** Basic
- **Concepts:** interleaving pushes and pops (uses the Heap kit)
- **Problem description:** A help desk works in rounds. In each round the new requests arrive first, and then the desk serves **one** request: the most urgent one waiting at that moment (lower `priority` number = more urgent), which may have been waiting from an earlier round. If nothing is waiting, the round serves nobody. After the last round, keep serving one at a time until nothing is left. Return the names in the order they were served.
- **Input:** `rounds`: an array; each item is the array of `{ name, priority }` requests arriving that round (possibly empty).
- **Output:** An array of names in serving order.
- **Constraints:** `0 <= rounds.length <= 100`; all priorities in a test are different.
- **Example:**

  ```text
  Input:  serveOnePerRound([[{ name: 'A', priority: 3 }, { name: 'B', priority: 2 }],
                            [{ name: 'C', priority: 1 }],
                            []])
  Output: ['B', 'C', 'A']
  Input:  serveOnePerRound([])
  Output: []
  ```

- **Explanation:** Round 1: A and B arrive; B is more urgent, so B is served. Round 2: C arrives and jumps ahead of A. Round 3: nobody arrives, and A is served. A late urgent request can overtake older ones; a heap handles that with no sorting.
- **Hints:**
  - **Hint 1:** The heap is a waiting room that lives across rounds, so create it once, outside the loop.
  - **Hint 2:** In each round: push every arrival, then pop **once** if the heap is not empty.
  - **Hint 3:** `for each round: push its arrivals; if heap is not empty: add heap.pop().name to served`. After the loop: `while heap is not empty: add heap.pop().name`.
- **Starter code:**

  ```js
  function serveOnePerRound(rounds) {
    // TODO: one heap for the waiting requests; per round push arrivals, then serve one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Searching a Heap Is Slow

- **Difficulty:** Basic
- **Concepts:** heap order is not search order, pruning with the heap rule
- **Problem description:** A BST can find a value in O(log n), but a heap cannot: it only knows parent versus child. The best you can do in a min-heap is to **prune**: if an item is larger than the target, nothing below it can be the target (everything below is at least as large), so skip that item's whole subtree. Scan the array from index 0; skip any index whose parent was pruned; count every item you actually look at ("inspect"), and stop when you find the target. Return `{ found, inspected }`.
- **Input:** `items`: a valid min-heap array. `target`: the number to look for.
- **Output:** An object `{ found, inspected }`: whether the target is present, and how many items were inspected.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  searchMinHeap([1, 3, 2, 7, 4, 5, 6], 4)
  Output: { found: true, inspected: 5 }
  Input:  searchMinHeap([1, 3, 2, 7, 4, 5, 6], 0)
  Output: { found: false, inspected: 1 }
  Input:  searchMinHeap([1, 3, 2, 7, 4, 5, 6], 10)
  Output: { found: false, inspected: 7 }
  ```

- **Explanation:** For target 4 we inspect `1`, `3`, `2`, `7`, `4`. The `7` is larger than 4, so its subtree (indexes 7 and 8, which do not exist here) would be skipped, and `4` is found at the fifth look. For target 0 the root `1` is already larger, so everything is pruned. Target 10 is bigger than every item, so nothing is pruned and all 7 are inspected.
- **Hints:**
  - **Hint 1:** Why is it safe to skip the children of an item that is larger than the target?
  - **Hint 2:** Keep a list `pruned` with one `false` per index. A pruned parent makes its children pruned too (they are skipped, not inspected).
  - **Hint 3:** `for index from 0: if index > 0 and pruned[parent]: pruned[index] = true; continue; inspected = inspected + 1; if items[index] equals target: return found; if items[index] > target: pruned[index] = true`.
- **Starter code:**

  ```js
  function searchMinHeap(items, target) {
    // TODO: scan with pruning, counting the items inspected
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: The Largest Hides in a Leaf

- **Difficulty:** Basic
- **Concepts:** leaves, where the largest item of a min-heap must be
- **Problem description:** In a min-heap every item is at most as large as its children, so the **largest** item cannot be above a bigger item: it must be a leaf (or equal to one). The leaves are the last indexes, starting at `Math.floor(size / 2)`. Find the largest item by scanning only the leaves, and report how many items you checked. For an empty heap the answer is `undefined` with `0` checked.
- **Input:** `items`: a valid min-heap array.
- **Output:** An object `{ largest, checked }`.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  largestInMinHeap([1, 3, 2, 7, 4, 5, 6])
  Output: { largest: 7, checked: 4 }
  Input:  largestInMinHeap([5])
  Output: { largest: 5, checked: 1 }
  Input:  largestInMinHeap([])
  Output: { largest: undefined, checked: 0 }
  ```

- **Explanation:** With 7 items the leaves are the indexes 3 to 6 (`7, 4, 5, 6`), and the largest of those is `7`. Only 4 of the 7 items are checked: about half the heap.
- **Hints:**
  - **Hint 1:** Which indexes have no children? Use the leaf test from Problem 1, or Problem 4 for the first leaf.
  - **Hint 2:** The first leaf is the item right after the last parent, at index `Math.floor(size / 2)`.
  - **Hint 3:** `if empty: return { undefined, 0 }; first = floor(size / 2); largest = items[first]; checked = 1; for each later index: checked = checked + 1; update largest if bigger`.
- **Starter code:**

  ```js
  function largestInMinHeap(items) {
    // TODO: scan only the leaves and return { largest, checked }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Heapify in Place

- **Difficulty:** Intermediate
- **Concepts:** bottom-up heap construction, the last parent
- **Problem description:** Turn any array into a min-heap **in place**, without pushing items one by one. Start at the last parent, index `Math.floor(size / 2) - 1`, and sift each item down, moving backwards to index 0. Leaves are already one-item heaps and need no work. Return the same array. This builds the heap in O(n), faster than n pushes at O(n log n).
- **Input:** `items`: an array of numbers in any order.
- **Output:** The same array, now a valid min-heap.
- **Constraints:** `0 <= items.length <= 1000`. Duplicates are allowed.
- **Example:**

  ```text
  Input:  heapifyMin([8, 5, 6, 2, 1, 7])
  Output: [1, 2, 6, 8, 5, 7]
  Input:  heapifyMin([5, 4, 3, 2, 1])
  Output: [1, 2, 3, 5, 4]
  Input:  heapifyMin([])
  Output: []
  ```

- **Explanation:** For `[8, 5, 6, 2, 1, 7]` the last parent is index 2 (`6`), whose only child `7` is larger: nothing to do. Index 1 (`5`) swaps with its smaller child `1`. Index 0 (`8`) swaps with `1`, then with `2`. Moving from the bottom up means that, below the item being repaired, everything is already a heap.
- **Hints:**
  - **Hint 1:** Why is it safe to skip every index after the last parent?
  - **Hint 2:** Use an outer loop over the parents, counting **down** from the last parent to 0, and an inner sift-down loop (the loop of Problem 16, starting at that index).
  - **Hint 3:** `for start from floor(size / 2) - 1 down to 0: parent = start; while parent has a left child: pick the smaller child; if items[parent] <= it: stop; swap; parent = child`. Return `items`.
- **Starter code:**

  ```js
  function heapifyMin(items) {
    // TODO: sift down every parent from the last parent back to index 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Heapify vs Many Pushes

- **Difficulty:** Intermediate
- **Concepts:** counting operations, comparing two ways to build a heap
- **Problem description:** Build a min-heap from the same numbers in two ways and **count the swaps** each way makes. Way 1: push the numbers one by one into an empty array heap (append, sift up). Way 2: copy the array and heapify it bottom-up (sift down from the last parent to index 0). Return both counts. Do not change the input array.
- **Input:** `numbers`: an array of numbers.
- **Output:** An object `{ pushSwaps, heapifySwaps }`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  compareBuildCosts([5, 4, 3, 2, 1])
  Output: { pushSwaps: 6, heapifySwaps: 3 }
  Input:  compareBuildCosts([9, 8, 7, 6, 5, 4, 3, 2, 1])
  Output: { pushSwaps: 16, heapifySwaps: 7 }
  Input:  compareBuildCosts([1, 2, 3, 4, 5])
  Output: { pushSwaps: 0, heapifySwaps: 0 }
  ```

- **Explanation:** Descending numbers are the worst case for pushing into a min-heap: every new item is the smallest so far and climbs to the top. Heapify repairs only the upper half of the array and each item moves down at most a few levels. Already-ascending numbers need no swaps either way.
- **Hints:**
  - **Hint 1:** Write the two builders separately, each with its own swap counter.
  - **Hint 2:** The push builder is Problem 17 with a counter. The heapify builder is Problem 31 with a counter, run on `numbers.slice()`.
  - **Hint 3:** `pushSwaps`: for each number, append, then while child > 0 and smaller than the parent: swap and count. `heapifySwaps`: copy, then for each parent from the last down to 0: sift down and count each swap.
- **Starter code:**

  ```js
  function compareBuildCosts(numbers) {
    // TODO: count the swaps of building by pushing and of building by heapify
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: In-Place Heap Sort

- **Difficulty:** Intermediate
- **Concepts:** max-heap, swapping the top to the end, shrinking the heap
- **Problem description:** Sort an array into ascending order **in place** using a max-heap built inside the array itself. Step 1: heapify the array into a max-heap. Step 2: repeat for `end` from the last index down to 1: swap the item at index 0 (the largest) with the item at `end`, which puts the largest in its final slot, then sift the new root down, treating only the first `end` slots as the heap. Do not call `sort`. Return the same array.
- **Input:** `items`: an array of numbers.
- **Output:** The same array, sorted ascending.
- **Constraints:** `0 <= items.length <= 1000`. Duplicates are allowed.
- **Example:**

  ```text
  Input:  heapSortAscending([6, 2, 9, 4, 7])
  Output: [2, 4, 6, 7, 9]
  Input:  heapSortAscending([3, 1, 3, 2, 1])
  Output: [1, 1, 2, 3, 3]
  Input:  heapSortAscending([])
  Output: []
  ```

- **Explanation:** After heapify, `[6, 2, 9, 4, 7]` becomes the max-heap `[9, 7, 6, 4, 2]`. The `9` is swapped to the end, and the first four slots are repaired; then the next largest goes to slot 3, and so on until one item is left.
- **Hints:**
  - **Hint 1:** Why a **max**-heap for an ascending result? Where does the largest item need to end up?
  - **Hint 2:** Write a sift-down function that takes an `end` parameter: slots at `end` or later must be ignored.
  - **Hint 3:** `heapify with max rule; for end from last index down to 1: swap(0, end); siftDown(0, end)`. The sift-down picks the **bigger** child and stops when the parent is not smaller.
- **Starter code:**

  ```js
  function heapSortAscending(items) {
    // TODO: build a max-heap in place, then repeatedly move the top to the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Heap Sort by a Key

- **Difficulty:** Intermediate
- **Concepts:** heap sort with a comparator, heap sort is not stable
- **Problem description:** Heap sort works for any order you can describe. Sort `records` in place with a comparator: `compare(a, b) < 0` means `a` must come **before** `b` in the final order. Use a heap in which the item that comes **last** in the final order is on top (so `compare(child, parent) > 0` means the child belongs above its parent), and swap that top to the end, as in Problem 33. Equal keys may end up in any order: heap sort is not stable, so the tests look only at keys.
- **Input:** `records`: an array of objects. `compare`: a function of two records returning a number.
- **Output:** The same array, sorted by the comparator.
- **Constraints:** `0 <= records.length <= 1000`.
- **Example:**

  ```text
  Input:  heapSortRecords([{ name: 'Cy', age: 30 }, { name: 'Al', age: 25 }, { name: 'Bo', age: 35 }],
                          (a, b) => a.age - b.age)
  Output: names in order: Al, Cy, Bo
  Input:  heapSortRecords([], (a, b) => a.age - b.age)
  Output: []
  ```

- **Explanation:** The comparator orders by age, so the result is 25, 30, 35, which are Al, Cy and Bo. If two people had the same age, either could come first.
- **Hints:**
  - **Hint 1:** Problem 33 compared numbers with `>`. What do you write instead, using `compare`?
  - **Hint 2:** Replace `items[x] > items[y]` with `compare(records[x], records[y]) > 0`, and `<=` with `compare(...) <= 0`.
  - **Hint 3:** Same plan as Problem 33: heapify with the "later item on top" rule, then `swap(0, end)` and sift down within the first `end` slots.
- **Starter code:**

  ```js
  function heapSortRecords(records, compare) {
    // TODO: heap sort in place, with compare(a, b) < 0 meaning "a comes before b"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Merge Two Heaps

- **Difficulty:** Intermediate
- **Concepts:** concatenate then heapify, avoiding repeated pushes
- **Problem description:** Two min-heaps are stored as arrays. Return **one** new min-heap array that holds all the items of both. Do not pop one heap into the other (that costs O(m log(n + m))). Instead, join the two arrays and heapify the joined array from the bottom, which costs only O(n + m). Neither input array may change.
- **Input:** `firstHeap`, `secondHeap`: valid min-heap arrays (either may be empty).
- **Output:** A new valid min-heap array with every item of both inputs.
- **Constraints:** `0 <= length <= 1000` for each array.
- **Example:**

  ```text
  Input:  mergeHeapArrays([1, 3, 2], [0, 5, 4])
  Output: [0, 1, 2, 3, 5, 4]
  Input:  mergeHeapArrays([], [1, 2])
  Output: [1, 2]
  Input:  mergeHeapArrays([2], [1])
  Output: [1, 2]
  ```

- **Explanation:** Joining gives `[1, 3, 2, 0, 5, 4]`, which is not a heap (`0` is below `3`). Heapify sifts down at indexes 2, 1 and 0 and repairs it into `[0, 1, 2, 3, 5, 4]`.
- **Hints:**
  - **Hint 1:** How can you join two arrays into a new one without changing either? (`concat`, or a loop with `push`.)
  - **Hint 2:** You already wrote the bottom-up repair in Problem 31.
  - **Hint 3:** `joined = new array with the items of first, then second; for each parent from floor(size / 2) - 1 down to 0: sift down`. Return `joined`.
- **Starter code:**

  ```js
  function mergeHeapArrays(firstHeap, secondHeap) {
    // TODO: join the arrays, then heapify the joined copy
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Kth Largest with a Small Heap

- **Difficulty:** Intermediate
- **Concepts:** a size-k min-heap, why it holds only k items (uses the Heap kit)
- **Problem description:** Find the k-th largest number (counting duplicates) while keeping a min-heap of **at most k** numbers: the k largest seen so far. While the heap holds fewer than k numbers, push. After that, a new number matters only if it is larger than the heap's top (the smallest of the k): then pop the top and push the new number. At the end the top is the k-th largest. Also return the largest size the heap ever reached, to prove that it never grew beyond k.
- **Input:** `numbers`: an array of numbers. `k`: which largest to find.
- **Output:** An object `{ value, peakSize }`.
- **Constraints:** `1 <= k <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  kthLargestWithPeak([3, 2, 1, 5, 6, 4], 2)
  Output: { value: 5, peakSize: 2 }
  Input:  kthLargestWithPeak([3, 2, 3, 1, 2, 4, 5, 5, 6], 4)
  Output: { value: 4, peakSize: 4 }
  Input:  kthLargestWithPeak([7], 1)
  Output: { value: 7, peakSize: 1 }
  ```

- **Explanation:** In the first list the two largest numbers are 6 and 5, so the 2nd largest is 5. The heap holds at most 2 numbers: when 5 or 6 arrives and the heap is full, the smaller number leaves. In the second list the sorted order from the top is 6, 5, 5, 4, so the 4th largest is 4 (the two 5s count separately).
- **Hints:**
  - **Hint 1:** Why must the heap be a **min**-heap to keep the k **largest**? Which of the k should be easy to remove?
  - **Hint 2:** Track the peak size after every step with a variable `peakSize`.
  - **Hint 3:** `for each number: if heap.size() < k: push; otherwise if number > heap.peek(): pop, then push; update peakSize`. Return `{ value: heap.peek(), peakSize }`.
- **Starter code:**

  ```js
  function kthLargestWithPeak(numbers, k) {
    // TODO: keep a min-heap of the k largest numbers, and track its largest size
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Closest Points to the Origin

- **Difficulty:** Intermediate
- **Concepts:** a size-k **max**-heap on objects, comparator on a computed value (uses the Heap kit)
- **Problem description:** Each point is `[x, y]`. Return the `k` points closest to the origin `[0, 0]`, ordered from closest to farthest. Compare **squared** distances, `x * x + y * y`, because they order points the same way as real distances and avoid square roots. To keep the k closest, use a **max**-heap of size k with the **farthest** point on top, and pop the top whenever the heap holds more than k points. If `k` is at least the number of points, return all points, sorted.
- **Input:** `points`: an array of `[x, y]` pairs. `k`: how many to return.
- **Output:** An array of the `k` closest points, closest first.
- **Constraints:** `1 <= k`, `0 <= points.length <= 10000`. No two points have the same distance in the tests.
- **Example:**

  ```text
  Input:  kClosestPoints([[1, 3], [-2, 2], [5, 8], [0, 1]], 2)
  Output: [[0, 1], [-2, 2]]
  Input:  kClosestPoints([[3, 3], [1, 1]], 5)
  Output: [[1, 1], [3, 3]]
  Input:  kClosestPoints([], 3)
  Output: []
  ```

- **Explanation:** The squared distances are 10, 8, 89 and 1, so the closest two points are `[0, 1]` (1) and `[-2, 2]` (8). Popping the max-heap gives the farthest of the kept points first, so the popped order must be reversed at the end.
- **Hints:**
  - **Hint 1:** To keep the *closest* k, which point should be easiest to throw away? Where does it sit in the heap?
  - **Hint 2:** The comparator is `(a, b) => squaredDistance(b) - squaredDistance(a)`: the bigger distance belongs above.
  - **Hint 3:** `push each point; if size > k: pop; afterwards pop everything into a list (farthest first) and reverse the list`.
- **Starter code:**

  ```js
  function kClosestPoints(points, k) {
    // TODO: keep a max-heap of the k closest points, then return them closest first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Kth Largest in a Stream

- **Difficulty:** Intermediate
- **Concepts:** a heap kept inside a class (uses the Heap kit)
- **Problem description:** Numbers keep arriving one at a time, and after each one you must report the k-th largest number seen **so far**. Finish `KthLargestTracker`. The constructor receives `k` and some starting numbers; `add(value)` takes one new number and returns the current k-th largest, or `undefined` while fewer than `k` numbers have been seen. Keep only the k largest numbers in a min-heap, so each `add` costs O(log k).
- **Input:** The constructor receives `k` and `initialNumbers` (an array, possibly empty); `add` receives one number.
- **Output:** `add` returns the k-th largest so far, or `undefined`.
- **Constraints:** `1 <= k`. Up to 10000 numbers in total.
- **Example:**

  ```text
  Input:  const tracker = new KthLargestTracker(3, [4, 5, 8, 2]);
          tracker.add(3), tracker.add(5), tracker.add(10), tracker.add(9), tracker.add(4)
  Output: 4, 5, 5, 8, 8
  Input:  new KthLargestTracker(3, [1]).add(2)
  Output: undefined
  ```

- **Explanation:** The starting numbers `4, 5, 8, 2` have the 3rd largest `4`. Adding `3` changes nothing (still `4`). Adding `5` makes the top three `8, 5, 5`, so the answer is `5`. Adding `10` gives `10, 8, 5`: still `5`. Adding `9` gives `10, 9, 8`: now `8`. Adding `4` changes nothing. In the second example only two numbers exist, so there is no 3rd largest yet.
- **Hints:**
  - **Hint 1:** The class must remember the heap between calls: create it in the constructor.
  - **Hint 2:** The starting numbers can go through the same code as `add`.
  - **Hint 3:** `add(value)`: if heap.size() < k push; else if value > heap.peek(): pop then push. Then return `heap.peek()` if the size is k, otherwise `undefined`.
- **Starter code:**

  ```js
  class KthLargestTracker {
    constructor(k, initialNumbers) {
      // TODO: keep a min-heap holding only the k largest numbers seen so far
    }

    add(value) {
      // TODO: take in one number and return the current k-th largest (undefined if fewer than k numbers)
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Smash the Heaviest Stones

- **Difficulty:** Intermediate
- **Concepts:** repeated pop two and push one, a max-heap simulation (uses the Heap kit)
- **Problem description:** A pile of stones has weights. Each turn, take the **two heaviest** stones and smash them together. If they weigh the same, both are destroyed. Otherwise the lighter one is destroyed and the heavier one is left with the **difference** of the weights. Continue until at most one stone is left. Return the weight of the last stone, or `0` if no stone is left.
- **Input:** `stones`: an array of positive whole numbers.
- **Output:** The weight of the last stone, or `0`.
- **Constraints:** `0 <= stones.length <= 1000`.
- **Example:**

  ```text
  Input:  lastStoneWeight([2, 7, 4, 1, 8, 1])
  Output: 1
  Input:  lastStoneWeight([3, 3])
  Output: 0
  Input:  lastStoneWeight([])
  Output: 0
  ```

- **Explanation:** Smash 8 and 7: a 1 remains. Smash 4 and 2: a 2 remains. Smash 2 and 1: a 1 remains. Smash 1 and 1: both are destroyed. One stone of weight 1 is left. Each turn needs "the heaviest" twice, and new stones are added in between: a max-heap fits exactly.
- **Hints:**
  - **Hint 1:** Which heap gives you the heaviest stone first?
  - **Hint 2:** Loop while at least two stones remain; pop two, and push the difference only when it is not zero.
  - **Hint 3:** `while heap.size() > 1: first = pop; second = pop; if first != second: push(first - second)`. Afterwards return the top if the heap has a stone, otherwise `0`.
- **Starter code:**

  ```js
  function lastStoneWeight(stones) {
    // TODO: simulate the smashing with a max-heap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Sort an Almost Sorted Array

- **Difficulty:** Intermediate
- **Concepts:** a sliding window of k + 1 items in a heap (uses the Heap kit)
- **Problem description:** An array is **k-sorted** if every number is at most `k` positions away from the place it would have in the fully sorted array. Sort a k-sorted array faster than a general sort. Keep a min-heap of the most recent `k + 1` numbers: the smallest of any `k + 1` consecutive unsorted numbers must be the next number of the sorted answer, because it cannot belong more than `k` places later. Push each number; once the heap holds more than `k` numbers, pop the smallest into the result. When the input ends, pop everything that is left. Return a new array.
- **Input:** `numbers`: a k-sorted array. `k`: the maximum distance.
- **Output:** A new array with the numbers in ascending order.
- **Constraints:** `0 <= k`, `0 <= numbers.length <= 100000`. The input really is k-sorted.
- **Example:**

  ```text
  Input:  sortAlmostSorted([6, 5, 3, 2, 8, 10, 9], 3)
  Output: [2, 3, 5, 6, 8, 9, 10]
  Input:  sortAlmostSorted([2, 1], 1)
  Output: [1, 2]
  Input:  sortAlmostSorted([1, 2, 3], 0)
  Output: [1, 2, 3]
  ```

- **Explanation:** After reading `6, 5, 3` the heap holds 3 numbers. Reading `2` makes 4 (more than k = 3), so the smallest, `2`, is popped: it is the smallest overall. Then `8` arrives and `3` is popped, and so on. With `k = 0` each number is popped immediately.
- **Hints:**
  - **Hint 1:** How many numbers must you have seen before you can be sure about the smallest one of them?
  - **Hint 2:** After each push, check whether the heap now holds more than `k` numbers.
  - **Hint 3:** `for each number: push; if heap.size() > k: add heap.pop() to the result`. After the loop: `while the heap is not empty: add heap.pop()`.
- **Starter code:**

  ```js
  function sortAlmostSorted(numbers, k) {
    // TODO: slide a min-heap of size k + 1 over the array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Merge Sorted Log Files

- **Difficulty:** Medium
- **Concepts:** k-way merge with a heap, a tie rule (uses the Heap kit)
- **Problem description:** Several servers each produce a log that is already sorted by `time`. Merge the logs into one list of messages in global time order. Do not concatenate and sort. Keep **one candidate per server** in a min-heap: pop the earliest entry, then push the next entry of the same server. When two entries have the same time, the entry from the **lower-numbered server** comes first.
- **Input:** `servers`: an array of logs; each log is an array of `{ time, message }` sorted by time (it may be empty).
- **Output:** An array of all messages in merged order.
- **Constraints:** `0 <= servers.length <= 100`; at most 10000 entries in total.
- **Example:**

  ```text
  Input:  mergeLogs([
            [{ time: 1, message: 'a1' }, { time: 5, message: 'a2' }],
            [{ time: 1, message: 'b1' }, { time: 3, message: 'b2' }],
            []])
  Output: ['a1', 'b1', 'b2', 'a2']
  Input:  mergeLogs([])
  Output: []
  ```

- **Explanation:** At time 1 both server 0 and server 1 have an entry, and server 0 goes first. Then `b2` (time 3) comes before `a2` (time 5). The empty third log contributes nothing.
- **Hints:**
  - **Hint 1:** What must a heap entry remember so that, after popping it, you can fetch the next entry of the same log?
  - **Hint 2:** An entry needs the entry's `time` and `message`, its `server` number and its `position` in that log. The comparator compares `time`, then `server`.
  - **Hint 3:** `push the first entry of every non-empty log; while the heap is not empty: pop an entry, add its message, and if its log has another entry at position + 1, push that one`.
- **Starter code:**

  ```js
  function mergeLogs(servers) {
    // TODO: merge the sorted logs with a heap that holds one candidate per server
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: K Smallest Pair Sums

- **Difficulty:** Medium
- **Concepts:** a heap frontier that grows lazily (uses the Heap kit)
- **Problem description:** Two arrays are sorted ascending. Every pair `(first[i], second[j])` has a sum. Return the `k` smallest sums, in ascending order, without building all the pairs. Idea: the smallest sum is `first[0] + second[0]`; after taking the pair `(i, j)`, the next candidate in that row is `(i, j + 1)`. Seed the heap with the pairs `(i, 0)` for the first `k` rows only (a later row cannot beat them), then pop and push the next pair of the same row.
- **Input:** `first`, `second`: sorted arrays of numbers. `k`: how many sums to return.
- **Output:** An array of up to `k` sums, ascending (fewer if there are fewer pairs).
- **Constraints:** `1 <= k <= 10000`; the arrays may be empty; each has at most 10000 items.
- **Example:**

  ```text
  Input:  kSmallestPairSums([1, 7, 11], [2, 4, 6], 3)
  Output: [3, 5, 7]
  Input:  kSmallestPairSums([1, 1, 2], [1, 2, 3], 3)
  Output: [2, 2, 3]
  Input:  kSmallestPairSums([1, 2], [3], 5)
  Output: [4, 5]
  ```

- **Explanation:** In the first example `1 + 2 = 3`, `1 + 4 = 5` and `1 + 6 = 7` are the three smallest sums, because the next best, `7 + 2 = 9`, is larger. In the third example there are only two pairs, so only two sums come back.
- **Hints:**
  - **Hint 1:** Think of a table of sums with a row per item of `first`. Each row is already ascending.
  - **Hint 2:** The heap holds one entry per row: `{ sum, row, column }`. Popping an entry reveals its right-hand neighbour.
  - **Hint 3:** `seed rows 0 to min(k, length) - 1 with column 0; repeat up to k times while the heap is not empty: pop, add the sum, push the same row with column + 1 if that column exists`.
- **Starter code:**

  ```js
  function kSmallestPairSums(first, second, k) {
    // TODO: use a heap of { sum, row, column } entries, one per row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Running Median with Two Heaps

- **Difficulty:** Medium
- **Concepts:** two balanced heaps, the median of a growing list (uses the Heap kit)
- **Problem description:** Return the median after each number is added to the list. The median is the middle number of the sorted list, or the average of the two middle numbers when the count is even. Do not sort again for every step. Keep the **smaller half** in a max-heap `lower` and the **larger half** in a min-heap `upper`, so that every number in `lower` is at most every number in `upper`, and `lower` has the same number of items as `upper` or one more. Then the median is `lower`'s top (odd count) or the average of both tops (even count).
- **Input:** `numbers`: an array of numbers, added in order.
- **Output:** An array with the median after each addition.
- **Constraints:** `0 <= numbers.length <= 10000`. Duplicates and negative numbers are allowed.
- **Example:**

  ```text
  Input:  runningMedians([2, 8, 4, 10, 6, 1])
  Output: [2, 5, 4, 6, 6, 5]
  Input:  runningMedians([-1, -3])
  Output: [-1, -2]
  Input:  runningMedians([])
  Output: []
  ```

- **Explanation:** After `2, 8` the middle numbers are 2 and 8, average 5. After `2, 8, 4` the sorted list is `2, 4, 8` and the median is 4. After `2, 4, 8, 10` the middle pair is 4 and 8: average 6. After all six numbers (`1, 2, 4, 6, 8, 10`) the middle pair is 4 and 6: 5.
- **Hints:**
  - **Hint 1:** Which half should receive a new number, and how do you decide?
  - **Hint 2:** After inserting, the sizes may be off by two. Move one top across to fix it.
  - **Hint 3:** `if lower is empty or number <= lower.peek(): lower.push(number); else upper.push(number)`. Then `if lower is more than one bigger: move lower's top to upper; else if upper is bigger than lower: move upper's top to lower`.
- **Starter code:**

  ```js
  function runningMedians(numbers) {
    // TODO: keep a max-heap for the lower half and a min-heap for the upper half
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Cancel a Waiting Task

- **Difficulty:** Medium
- **Concepts:** lazy deletion, tickets for stale entries (uses the Heap kit)
- **Problem description:** A scheduler holds waiting tasks, each with an `id` and a `priority` (lower number = more urgent). `add(id, priority)` adds a task, `cancel(id)` cancels a waiting task and returns `true` (or `false` if that id is not waiting), and `next()` removes and returns the id of the most urgent waiting task (`undefined` if none). A heap cannot remove an item from the middle cheaply, so **cancel does not touch the heap**: it only forgets the task in a `Map` from id to its current **ticket** number. A stale entry stays in the heap until it reaches the top, where `next()` discards it. A task added again after a cancel gets a **new ticket**, so its old entry is not mistaken for it.
- **Input:** Ids are strings; priorities are numbers.
- **Output:** `add` returns nothing; `cancel` returns a boolean; `next` returns an id or `undefined`.
- **Constraints:** An id is never added while it is already waiting. Priorities of waiting tasks are all different. At most 10000 operations.
- **Example:**

  ```text
  Input:  const s = new TaskScheduler();
          s.add('a', 3); s.add('b', 1); s.add('c', 2);
          s.cancel('b'), s.next(), s.next(), s.next(), s.cancel('a')
  Output: true, 'c', 'a', undefined, false
  Input:  s.add('x', 1); s.cancel('x'); s.add('x', 5); s.add('y', 2);
          s.next(), s.next()
  Output: 'y', 'x'
  ```

- **Explanation:** `b` is cancelled, so the next two tasks are `c` and `a`, and then nothing is left. A cancelled task cannot be cancelled again once it has been served, so `cancel('a')` answers `false`. In the second example the first `x` entry (priority 1) is stale because `x` was re-added with priority 5: `next()` must skip it and return `y` (priority 2) before the new `x`.
- **Hints:**
  - **Hint 1:** What must `next()` check about an entry that it pops from the heap?
  - **Hint 2:** Store `{ id, priority, ticket }` in the heap and keep `this.live`, a `Map` from id to the ticket of its current entry. An entry is real only if the map still holds **its** ticket for that id.
  - **Hint 3:** `add`: new ticket, `live.set(id, ticket)`, push the entry. `cancel`: delete the id from `live` (the delete result tells you whether it existed). `next`: pop until an entry matches `live`, delete its id from `live`, return the id.
- **Starter code:**

  ```js
  class TaskScheduler {
    constructor() {
      this.heap = new Heap((a, b) => a.priority - b.priority);
      this.live = new Map(); // id -> ticket of the entry that is currently waiting
      this.nextTicket = 0;
    }

    add(id, priority) {
      // TODO: give the task a new ticket and push its entry
    }

    cancel(id) {
      // TODO: forget the task; return true if it was waiting, false otherwise
    }

    next() {
      // TODO: pop until a live entry appears; return its id, or undefined if none
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Cooldown Between Repeats

- **Difficulty:** Medium
- **Concepts:** simulation with a ready heap and a cooldown queue (uses the Heap kit)
- **Problem description:** A processor runs one task per time unit. The tasks are letters; running the same letter twice needs at least `cooldown` units in between, which the processor can fill with other tasks or leave idle. Return the **least total time** needed to finish all the tasks. Greedy plan: count how many times each letter occurs, and at every time unit run the letter with the **most** runs left that is not cooling down. Keep the ready counts in a max-heap and the cooling letters in a plain array used as a queue (oldest first).
- **Input:** `tasks`: an array of single-letter strings. `cooldown`: a whole number, `0` or more.
- **Output:** The total time units.
- **Constraints:** `0 <= tasks.length <= 10000`, `0 <= cooldown <= 100`.
- **Example:**

  ```text
  Input:  minimumTimeWithCooldown(['A', 'A', 'A', 'B', 'B', 'B'], 2)
  Output: 8
  Input:  minimumTimeWithCooldown(['A', 'A', 'A', 'B', 'B', 'B'], 0)
  Output: 6
  Input:  minimumTimeWithCooldown(['A', 'A', 'A', 'A', 'B'], 2)
  Output: 10
  ```

- **Explanation:** For the first input the best order is `A B _ A B _ A B` (one idle unit, `_`, after each pair): 8 units. With no cooldown there is no idle time: 6 units. The four As in the third input need two units between them: `A B _ A _ _ A _ _ A`, which is 10.
- **Hints:**
  - **Hint 1:** What does the processor do in a unit when every letter that still has runs left is cooling down?
  - **Hint 2:** After running a letter, if it still has runs left, it goes to the cooling queue together with the time when it becomes available again (`time + cooldown + 1`).
  - **Hint 3:** `loop while anything is ready or cooling: time = time + 1; if the oldest cooling letter is available at this time, push its count back into the max-heap; if the heap is not empty, pop a count, subtract one, and if it is above 0 add it to the cooling queue`. Return `time`.
- **Starter code:**

  ```js
  function minimumTimeWithCooldown(tasks, cooldown) {
    // TODO: simulate the processor with a max-heap of ready counts and a cooling queue
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Most Frequent Words with a Heap

- **Difficulty:** Medium
- **Concepts:** counting with a `Map`, a size-k heap with a two-key comparator (uses the Heap kit)
- **Problem description:** Return the `k` most frequent words, ordered from the most frequent to the least frequent. Words with the same count are ordered alphabetically (the earlier word first). First count the words with a `Map`. Then keep a min-heap of size `k` of `{ word, count }` entries whose top is the **weakest** of the kept words: the lowest count, and among equal counts the alphabetically **later** word (it ranks lower). Pop the top whenever the heap holds more than `k`. At the end, pop everything (weakest first) and reverse the list.
- **Input:** `words`: an array of lower-case words. `k`: how many words to return.
- **Output:** An array of `k` words, best first.
- **Constraints:** `1 <= k <=` the number of different words; at most 10000 words.
- **Example:**

  ```text
  Input:  topFrequentWords(['i', 'love', 'code', 'i', 'love', 'leetcode'], 2)
  Output: ['i', 'love']
  Input:  topFrequentWords(['the', 'day', 'is', 'sunny', 'the', 'the', 'the', 'sunny', 'is', 'is'], 2)
  Output: ['the', 'is']
  Input:  topFrequentWords(['b', 'a'], 1)
  Output: ['a']
  ```

- **Explanation:** In the first list `i` and `love` appear twice, and `code` and `leetcode` once, so the best two are `i` and `love` (and `i` comes before `love` alphabetically). In the second list `the` appears 4 times, `is` 3 times, `sunny` twice and `day` once. In the third, `a` and `b` tie, and `a` is alphabetically first.
- **Hints:**
  - **Hint 1:** Which entry should leave the heap first when it grows past `k`: the best or the weakest? So which one belongs on top?
  - **Hint 2:** The comparator has two steps: different counts decide first (the **smaller** count belongs above); equal counts fall to the words (the alphabetically **later** word belongs above). Text needs `-1`, `1` or `0`.
  - **Hint 3:** `count words in a Map; for each word: push { word, count }; if size > k: pop; then pop all into a list and reverse it`.
- **Starter code:**

  ```js
  function topFrequentWords(words, k) {
    // TODO: count the words, then keep the k best in a heap whose top is the weakest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Reorganize a String

- **Difficulty:** Medium
- **Concepts:** a max-heap with a held-back item, a greedy rule (uses the Heap kit)
- **Problem description:** Rearrange the letters of `text` so that **no two neighbouring letters are equal**, and return the result, or `''` (an empty string) if that is impossible. Count the letters, and keep `{ char, count }` entries in a max-heap (the letter with the most letters left on top). Repeatedly pop the top letter, add it to the result, and reduce its count. The letter you just used must not be used again immediately, so **hold it back** and push it into the heap only after the next letter has been chosen. If something is still held back at the end, the layout was impossible. Any valid rearrangement is accepted.
- **Input:** `text`: a string of lower-case letters.
- **Output:** A rearrangement with no equal neighbours, or `''`.
- **Constraints:** `0 <= text.length <= 500`.
- **Example:**

  ```text
  Input:  reorganizeString('aab')
  Output: 'aba'
  Input:  reorganizeString('aaab')
  Output: ''
  Input:  reorganizeString('a')
  Output: 'a'
  ```

- **Explanation:** For `aab` the only valid answer is `aba`. For `aaab` there are three As and only one letter to separate them: `a?a?a` needs two separators, so it is impossible, and the answer is the empty string.
- **Hints:**
  - **Hint 1:** Why is it greedy-safe to use the most frequent remaining letter next?
  - **Hint 2:** After using a letter, do not push it back at once; remember it in a variable `held` instead.
  - **Hint 3:** `loop while the heap is not empty: pop current; add its letter to the result; subtract one from its count; if held exists, push it back and clear it; if current still has letters, set held = current`. At the end return the result only if `held` is empty.
- **Starter code:**

  ```js
  function reorganizeString(text) {
    // TODO: use a max-heap of letter counts and hold back the letter just used
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Pick the Best Projects

- **Difficulty:** Medium
- **Concepts:** two heaps that pass items between them (uses the Heap kit)
- **Problem description:** You have `startingCapital` money and may complete **at most `k`** projects, one after another. Project `i` needs at least `capitals[i]` money to start, and earns `profits[i]`, which is added to your money when it finishes. Return the **maximum** money you can have at the end. Greedy rule: always take the most profitable project you can afford. Keep the projects you cannot afford yet in a min-heap ordered by the required capital. Before each pick, move every project that has become affordable into a max-heap ordered by profit, then pop the best one.
- **Input:** `k`: the most projects allowed. `startingCapital`: money at the start. `profits`, `capitals`: arrays of the same length.
- **Output:** The maximum final capital.
- **Constraints:** `0 <= k <= 100000`; `0 <= profits.length <= 100000`; all values are 0 or more.
- **Example:**

  ```text
  Input:  maximizeCapital(2, 0, [1, 2, 3], [0, 1, 1])
  Output: 4
  Input:  maximizeCapital(3, 0, [1, 2, 3], [0, 1, 2])
  Output: 6
  Input:  maximizeCapital(1, 0, [1, 2, 3], [1, 1, 2])
  Output: 0
  ```

- **Explanation:** In the first example only project 0 is affordable at the start (profit 1). Now the money is 1, and projects 1 and 2 both become affordable; the better one earns 3, giving 4. In the third example every project needs at least 1 and we have 0, so nothing can be done.
- **Hints:**
  - **Hint 1:** Why is picking the most profitable affordable project the best choice for the next step?
  - **Hint 2:** Put all projects into the "locked" min-heap first. In each of the `k` turns, unlock everything whose capital is at most the current money.
  - **Hint 3:** `repeat k times: while locked is not empty and locked.peek().capital <= money: move its profit into the max-heap; if the max-heap is empty: stop; money = money + the biggest profit`.
- **Starter code:**

  ```js
  function maximizeCapital(k, startingCapital, profits, capitals) {
    // TODO: a min-heap of locked projects and a max-heap of affordable profits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Assign Jobs to the Earliest Free Worker

- **Difficulty:** Medium
- **Concepts:** a min-heap of free times, event simulation (uses the Heap kit)
- **Problem description:** A factory has `workerCount` identical workers and a list of jobs, given in the order they must be started. Each job takes `durations[i]` time units. Every job is given to the worker who becomes **free first** (the job starts at the moment that worker is free; at time 0 everybody is free). Return the time when the last job finishes, or `0` if there are no jobs. Keep one entry per worker in a min-heap: the time when that worker becomes free.
- **Input:** `durations`: an array of job lengths. `workerCount`: the number of workers.
- **Output:** The finish time of the last job.
- **Constraints:** `1 <= workerCount <= 1000`; `0 <= durations.length <= 100000`; each duration is at least 1.
- **Example:**

  ```text
  Input:  finishTimeWithWorkers([5, 3, 4, 2], 2)
  Output: 7
  Input:  finishTimeWithWorkers([1, 1, 1, 1], 2)
  Output: 2
  Input:  finishTimeWithWorkers([], 2)
  Output: 0
  ```

- **Explanation:** Two workers. Job 5 goes to worker A (free at 5), job 3 to worker B (free at 3). Job 4 goes to B, who is free first: B finishes at 7. Job 2 goes to A, who is free at 5: A finishes at 7. The last job ends at time 7.
- **Hints:**
  - **Hint 1:** What do you need to know about each worker to decide who is free first?
  - **Hint 2:** Start with `workerCount` zeros in the heap. For each job, pop the smallest free time, add the duration, and push the new free time back.
  - **Hint 3:** `latest = 0; for each duration: free = heap.pop(); finish = free + duration; heap.push(finish); latest = the larger of latest and finish`. Return `latest`.
- **Starter code:**

  ```js
  function finishTimeWithWorkers(durations, workerCount) {
    // TODO: keep each worker's free time in a min-heap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a Heap with Update

- **Difficulty:** Medium
- **Concepts:** a position map, re-sifting after a priority change
- **Problem description:** Sometimes an item already inside the heap must change its priority (a task becomes more urgent). A plain heap cannot find the item without scanning, so this heap keeps a `Map` called `positions` from each id to its current index in `items`. Whenever two entries swap, **both positions must be updated**. Finish `UpdatableMinHeap`: `push(id, priority)` adds an entry; `pop()` removes and returns the entry with the lowest priority (`undefined` if empty) and forgets its id; `update(id, newPriority)` changes a stored entry's priority, moves it up **or** down as needed, and returns `true` (or `false` if the id is not stored). Entries are objects `{ id, priority }`.
- **Input:** String ids and numeric priorities.
- **Output:** `pop` returns an entry or `undefined`; `update` returns a boolean; `peek` returns the lowest entry (provided); `has` and `size` are provided.
- **Constraints:** An id is never pushed twice while it is stored. Priorities may repeat. At most 10000 entries.
- **Example:**

  ```text
  Input:  const heap = new UpdatableMinHeap();
          heap.push('a', 5); heap.push('b', 3); heap.push('c', 8);
          heap.peek().id, heap.update('c', 1), heap.peek().id
  Output: 'b', true, 'c'
  Input:  heap.update('b', 10); heap.pop().id, heap.pop().id, heap.pop().id
  Output: 'c', 'a', 'b'
  Input:  heap.update('zzz', 1), heap.has('a')
  Output: false, false
  ```

- **Explanation:** After the pushes the lowest priority is `b` (3). Updating `c` to 1 lets it climb to the top. Updating `b` to 10 pushes it down to the bottom, so the pops give `c` (1), `a` (5), `b` (10). An unknown id cannot be updated, and a popped id is forgotten.
- **Hints:**
  - **Hint 1:** What does `update` need to find the entry quickly? What breaks if a swap forgets to tell that structure?
  - **Hint 2:** Put the swap in one method that swaps the entries and sets both positions. Use it everywhere.
  - **Hint 3:** `update`: look up the index; set the new priority; sift up from that index; then sift down from where the entry is now (read it from `positions` again). `pop`: remove the top's id from `positions`, then move the last entry to the root and set its position.
- **Starter code:**

  ```js
  class UpdatableMinHeap {
    constructor() {
      this.items = []; // entries { id, priority }
      this.positions = new Map(); // id -> index of its entry in this.items
    }

    size() {
      return this.items.length;
    }

    has(id) {
      return this.positions.has(id);
    }

    peek() {
      return this.items[0];
    }

    push(id, priority) {
      // TODO: add the entry at the end, record its position, and sift up
    }

    pop() {
      // TODO: remove and return the lowest entry (undefined if empty), keeping positions correct
    }

    update(id, newPriority) {
      // TODO: change a stored entry's priority and repair the heap; return false if the id is unknown
    }

    swap(i, j) {
      // TODO: swap two entries AND update both entries' positions
    }

    siftUp(index) {
      // TODO: move the entry up while its priority is lower than its parent's
    }

    siftDown(index) {
      // TODO: move the entry down while a child has a lower priority
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can convert between a tree drawing and its array, and compute the parent and children of any index. (Problems 1-4)
- [ ] I can check the heap rule and find the first place it breaks. (Problem 5, Worked Example 2)
- [ ] I can push into and pop from an array heap by hand, naming every swap. (Problems 11-18)
- [ ] I can explain why sift down uses the smaller child, and fix code that does not. (Problems 14, 15, 19)
- [ ] I can write a complete heap class with a comparator, including the empty and one-item cases. (Problems 21, 22)
- [ ] I can make max-heaps, object heaps and priority queues with fair tie-breaking. (Problems 23-27)
- [ ] I can build a heap with heapify and compare its cost with repeated pushes. (Problems 31, 32, 35)
- [ ] I can sort with a heap and state its time, space and stability. (Problems 33, 34)
- [ ] I can solve top-k and k-th largest problems with a size-k heap that points the right way. (Problems 36-38, 46)
- [ ] I can merge sorted lists, track a running median and run a scheduler with a heap. (Problems 41-45, 47-49)
- [ ] I can cancel or update an item inside a heap, by lazy deletion and by position tracking. (Problems 44, 50)

## Solutions and Explanations

### Solution 01: Children That Exist

```js
const assert = require('node:assert/strict');

function childPositions(index, size) {
  const positions = [];
  const left = 2 * index + 1;
  const right = 2 * index + 2;
  if (left < size) {
    positions.push(left);
  }
  if (right < size) {
    positions.push(right);
  }
  return positions;
}

assert.deepEqual(childPositions(1, 6), [3, 4]);
assert.deepEqual(childPositions(2, 6), [5]);
assert.deepEqual(childPositions(4, 6), []);
assert.deepEqual(childPositions(0, 1), []); // one item: the root is a leaf
assert.deepEqual(childPositions(0, 2), [1]); // additional test: only a left child
console.log('Solution 01: all tests passed');
```

**Approach:** The two formulas give where the children would be. They exist only if their index is smaller than `size`, so each one gets its own check. We test the left child and the right child separately because a last parent can have a left child only.

**Dry run:** `childPositions(2, 6)`:

| Step | `left` | `right` | `left < 6` | `right < 6` | `positions` |
|---|---|---|---|---|---|
| start | 5 | 6 | | | `[]` |
| check left | 5 | 6 | true | | `[5]` |
| check right | 5 | 6 | | false | `[5]` |

**Time complexity:** O(1). Two comparisons and at most two pushes.

**Space complexity:** O(1) auxiliary. The returned array holds at most two numbers.

**Edge cases:** A one-item heap gives `[]`. Index 0 of a two-item heap gives `[1]`, because only the left child exists.

**Additional test:** `childPositions(0, 2)` returns `[1]` (asserted above).

### Solution 02: Steps Up to the Top

```js
const assert = require('node:assert/strict');

function stepsUpToTop(index) {
  let current = index;
  let steps = 0;
  while (current > 0) {
    current = Math.floor((current - 1) / 2);
    steps += 1;
  }
  return steps;
}

assert.equal(stepsUpToTop(0), 0);
assert.equal(stepsUpToTop(6), 2);
assert.equal(stepsUpToTop(7), 3);
assert.equal(stepsUpToTop(1000000), 19); // additional test: a million-slot heap is only about 20 levels deep
console.log('Solution 02: all tests passed');
```

**Approach:** Every move replaces the index with its parent, which is always a smaller index, so the loop must reach 0. The counter records how many moves it took. Because each step roughly halves the index, the number of steps grows like log2 of the index, which is why a push into a heap is cheap.

**Dry run:** `stepsUpToTop(7)`:

| Step | `current` | `current > 0` | `steps` after |
|---|---|---|---|
| start | 7 | true | 0 |
| trip 1 | 7 becomes 3 | true | 1 |
| trip 2 | 3 becomes 1 | true | 2 |
| trip 3 | 1 becomes 0 | true | 3 |
| check | 0 | false | return 3 |

**Time complexity:** O(log n), where n is the index: each trip halves it.

**Space complexity:** O(1) auxiliary. Two variables.

**Edge cases:** Index 0 skips the loop and returns 0. A copy of `index` is used so that the parameter keeps its meaning.

**Additional test:** `stepsUpToTop(1000000)` returns `19` (asserted above): about 20 levels for a million items.

### Solution 03: Draw the Tree Rows

```js
const assert = require('node:assert/strict');

function splitIntoRows(items) {
  const rows = [];
  let start = 0;
  let rowSize = 1;
  while (start < items.length) {
    rows.push(items.slice(start, start + rowSize));
    start += rowSize;
    rowSize *= 2;
  }
  return rows;
}

assert.deepEqual(splitIntoRows([2, 5, 3, 9, 6, 8]), [[2], [5, 3], [9, 6, 8]]);
assert.deepEqual(splitIntoRows([7]), [[7]]);
assert.deepEqual(splitIntoRows([]), []);
assert.deepEqual(splitIntoRows([1, 2, 3, 4, 5, 6, 7, 8]), [[1], [2, 3], [4, 5, 6, 7], [8]]); // additional test
const original = [4, 1, 2];
splitIntoRows(original);
assert.deepEqual(original, [4, 1, 2]); // the input is not changed
console.log('Solution 03: all tests passed');
```

**Approach:** Row `r` starts right after the previous rows and holds twice as many slots as the row above it. `slice(start, end)` copies the items from `start` up to but not including `end`, and stops at the end of the array, which handles the shorter last row for us. We then move `start` past the row and double `rowSize`.

**Dry run:** `splitIntoRows([2, 5, 3, 9, 6, 8])`:

| Step | `start` | `rowSize` | `slice(start, start + rowSize)` | `rows` |
|---|---|---|---|---|
| trip 1 | 0 | 1 | `[2]` | `[[2]]` |
| trip 2 | 1 | 2 | `[5, 3]` | `[[2], [5, 3]]` |
| trip 3 | 3 | 4 | `[9, 6, 8]` (only 3 left) | `[[2], [5, 3], [9, 6, 8]]` |
| check | 7 | 8 | `7 < 6` is false | return |

**Time complexity:** O(n), where n is the number of items: each item is copied once.

**Space complexity:** O(n) for the returned rows; O(1) auxiliary besides them.

**Edge cases:** An empty array never enters the loop and gives `[]`. A full last row (7 or 15 items) works the same way as a short one.

**Additional test:** 8 items give four rows, the last holding just `[8]` (asserted above).

### Solution 04: Where Heapify Starts

```js
const assert = require('node:assert/strict');

function lastParentIndex(size) {
  if (size < 2) {
    return -1; // zero or one item: nobody has a child
  }
  const lastIndex = size - 1;
  return Math.floor((lastIndex - 1) / 2);
}

assert.equal(lastParentIndex(6), 2);
assert.equal(lastParentIndex(8), 3);
assert.equal(lastParentIndex(1), -1);
assert.equal(lastParentIndex(0), -1);
// additional test: compare with a brute-force search for the last index that has a left child
for (let size = 0; size <= 100; size += 1) {
  let expected = -1;
  for (let index = 0; index < size; index += 1) {
    if (2 * index + 1 < size) {
      expected = index;
    }
  }
  assert.equal(lastParentIndex(size), expected);
}
console.log('Solution 04: all tests passed');
```

**Approach:** The last item sits at `size - 1`. Its parent is the last item that has any child, because every later index is a leaf: if an item after it had a child, that child would sit after the last item, which cannot be. Fewer than two items means no item has a child.

**Dry run:** `lastParentIndex(8)`:

| Step | `size` | `lastIndex` | Parent formula | Returned |
|---|---|---|---|---|
| guard | 8 | | `8 < 2` is false | |
| last index | 8 | 7 | | |
| parent | 8 | 7 | `Math.floor((7 - 1) / 2)` is 3 | 3 |

**Time complexity:** O(1). A few arithmetic operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Sizes 0 and 1 return `-1`. Size 2 returns 0 (the root has the left child).

**Additional test:** The loop above compares the formula with a search for sizes 0 to 100.

### Solution 05: Is It a Min-Heap

```js
const assert = require('node:assert/strict');

function isMinHeapArray(items) {
  for (let index = 1; index < items.length; index += 1) {
    const parent = Math.floor((index - 1) / 2);
    if (items[index] < items[parent]) {
      return false;
    }
  }
  return true;
}

assert.equal(isMinHeapArray([1, 3, 2, 7, 4]), true);
assert.equal(isMinHeapArray([1, 3, 2, 7, 2]), false);
assert.equal(isMinHeapArray([]), true);
assert.equal(isMinHeapArray([5]), true);
assert.equal(isMinHeapArray([2, 2, 2]), true); // equal values are allowed
assert.equal(isMinHeapArray([1, 5, 3]), true); // additional test: siblings may be in any order
assert.equal(isMinHeapArray([4, 6, 5, 3]), false); // 3 is smaller than its parent 6
console.log('Solution 05: all tests passed');
```

**Approach:** The rule only compares each item with its own parent, so one pass over the indexes from 1 upward is enough. The root has no parent and is skipped. We return `false` at the first child that is smaller than its parent. Checking each parent-child pair once covers the whole tree.

**Dry run:** `isMinHeapArray([1, 3, 2, 7, 2])`:

| `index` | `parent` | `items[index]` | `items[parent]` | `items[index] < items[parent]` |
|---|---|---|---|---|
| 1 | 0 | 3 | 1 | false |
| 2 | 0 | 2 | 1 | false |
| 3 | 1 | 7 | 3 | false |
| 4 | 1 | 2 | 3 | **true**: return `false` |

**Time complexity:** O(n), where n is the number of items: one check per item.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays skip the loop and return `true`. Equal values pass because the test is strict `<`.

**Additional test:** `[1, 5, 3]` is valid even though `5` comes before `3` (asserted above).

### Solution 06: Peek Without Removing

```js
const assert = require('node:assert/strict');

class TinyMinHeap {
  constructor(items) {
    this.items = items; // already a valid min-heap array
  }

  peek() {
    return this.items[0]; // the smallest item of a min-heap; undefined when empty
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }
}

const heap = new TinyMinHeap([2, 5, 3]);
assert.equal(heap.peek(), 2);
assert.equal(heap.size(), 3);
assert.equal(heap.isEmpty(), false);
assert.deepEqual(heap.items, [2, 5, 3]); // peeking removed nothing

const empty = new TinyMinHeap([]);
assert.equal(empty.peek(), undefined);
assert.equal(empty.size(), 0);
assert.equal(empty.isEmpty(), true);

assert.equal(new TinyMinHeap([0, 4]).peek(), 0); // additional test: 0 is a real value
console.log('Solution 06: all tests passed');
```

**Approach:** In a min-heap the smallest item is always the root, index 0, so `peek` is a single read. Reading index 0 of an empty array gives `undefined` without any extra code. `isEmpty` asks about the length rather than the value, so a stored `0` is not mistaken for "nothing".

**Dry run:** the calls on `[2, 5, 3]` and `[]`:

| Call | What it reads | Result |
|---|---|---|
| `heap.peek()` | `items[0]` | 2 |
| `heap.size()` | `items.length` | 3 |
| `heap.isEmpty()` | `3 === 0` | false |
| `empty.peek()` | `items[0]` of `[]` | undefined |
| `empty.isEmpty()` | `0 === 0` | true |

**Time complexity:** O(1) for all three methods.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty heap returns `undefined` and `0` and `true`. A heap whose top is `0` still reports `peek() === 0` and `isEmpty() === false`.

**Additional test:** `new TinyMinHeap([0, 4]).peek()` is `0` (asserted above).

### Solution 07: Pop Everything in Order

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function drainInOrder(numbers) {
  const heap = new Heap();
  for (const number of numbers) {
    heap.push(number);
  }
  const result = [];
  while (!heap.isEmpty()) {
    result.push(heap.pop());
  }
  return result;
}

assert.deepEqual(drainInOrder([5, 1, 4]), [1, 4, 5]);
assert.deepEqual(drainInOrder([2, 2, 1]), [1, 2, 2]);
assert.deepEqual(drainInOrder([]), []);
const original = [3, 1, 2];
drainInOrder(original);
assert.deepEqual(original, [3, 1, 2]); // additional test: the input is untouched
console.log('Solution 07: all tests passed');
```

**Approach:** A min-heap always has its smallest item at the top, so popping repeatedly returns the items from smallest to largest. We only use `push`, `pop` and `isEmpty`; the heap does the ordering. The input array is only read, so it is not changed.

**Dry run:** `drainInOrder([5, 1, 4])`:

| Step | Heap array (`items`) | Result so far |
|---|---|---|
| push 5 | `[5]` | `[]` |
| push 1 | `[1, 5]` | `[]` |
| push 4 | `[1, 5, 4]` | `[]` |
| pop | `[4, 5]` (returned 1) | `[1]` |
| pop | `[5]` (returned 4) | `[1, 4]` |
| pop | `[]` (returned 5) | `[1, 4, 5]` |

**Time complexity:** O(n log n), where n is the number of items: n pushes and n pops at O(log n) each.

**Space complexity:** O(n): the heap holds all n items. The returned array is another n.

**Edge cases:** An empty input skips both loops and returns `[]`. Duplicates are separate items.

**Additional test:** The input `[3, 1, 2]` is unchanged afterwards (asserted above).

### Solution 08: Largest Three

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function largestThree(numbers) {
  const heap = new Heap((a, b) => b - a); // bigger numbers belong above smaller ones
  for (const number of numbers) {
    heap.push(number);
  }
  const result = [];
  while (result.length < 3 && !heap.isEmpty()) {
    result.push(heap.pop());
  }
  return result;
}

assert.deepEqual(largestThree([4, 9, 1, 7, 3]), [9, 7, 4]);
assert.deepEqual(largestThree([5, 5, 2]), [5, 5, 2]);
assert.deepEqual(largestThree([8, 2]), [8, 2]);
assert.deepEqual(largestThree([]), []);
assert.deepEqual(largestThree([-5, -1, -9, -3]), [-1, -3, -5]); // additional test: negatives
console.log('Solution 08: all tests passed');
```

**Approach:** The comparator `(a, b) => b - a` is negative when `a` is the bigger number, so the bigger number "belongs above" and the heap becomes a max-heap. The first pop is the biggest, the second pop the next biggest. The loop stops when we have three answers or the heap is empty, whichever comes first.

**Dry run:** `largestThree([4, 9, 1, 7, 3])`:

| Step | Heap array | `result` |
|---|---|---|
| after all pushes | `[9, 7, 1, 4, 3]` | `[]` |
| pop 1 | `[7, 4, 1, 3]` | `[9]` |
| pop 2 | `[4, 3, 1]` | `[9, 7]` |
| pop 3 | `[3, 1]` | `[9, 7, 4]` |
| check | `result.length < 3` is false | return |

**Time complexity:** O(n log n) because of the n pushes. (Only three pops are made.)

**Space complexity:** O(n) for the heap.

**Edge cases:** Fewer than three numbers return all of them; an empty array returns `[]`; negatives work because the comparator only subtracts.

**Additional test:** `largestThree([-5, -1, -9, -3])` returns `[-1, -3, -5]` (asserted above).

### Solution 09: Run a Heap Script

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function runScript(commands) {
  const heap = new Heap();
  const answers = [];
  for (const command of commands) {
    const name = command[0];
    if (name === 'push') {
      heap.push(command[1]);
    } else if (name === 'pop') {
      answers.push(heap.pop());
    } else if (name === 'peek') {
      answers.push(heap.peek());
    } else if (name === 'size') {
      answers.push(heap.size());
    }
  }
  return answers;
}

assert.deepEqual(runScript([['push', 5], ['push', 2], ['peek'], ['pop'], ['pop'], ['pop'], ['size']]), [2, 2, 5, undefined, 0]);
assert.deepEqual(runScript([]), []);
assert.deepEqual(runScript([['pop'], ['peek']]), [undefined, undefined]); // empty heap
assert.deepEqual(runScript([['push', 3], ['push', 3], ['size'], ['pop'], ['size']]), [2, 3, 1]); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** The script is just a loop. For each command we read its name and call the matching heap method. Only `pop`, `peek` and `size` add to `answers`; `push` produces nothing. Because our heap returns `undefined` for an empty `pop` or `peek`, that value goes into the answers unchanged.

**Dry run:** `[['push', 5], ['push', 2], ['peek'], ['pop'], ['pop'], ['pop'], ['size']]`:

| Command | Heap array after | Answer added |
|---|---|---|
| push 5 | `[5]` | none |
| push 2 | `[2, 5]` | none |
| peek | `[2, 5]` | 2 |
| pop | `[5]` | 2 |
| pop | `[]` | 5 |
| pop | `[]` | undefined |
| size | `[]` | 0 |

**Time complexity:** O(c log c), where c is the number of commands: each push or pop costs at most O(log c).

**Space complexity:** O(c) for the heap and the answers.

**Edge cases:** An empty script returns `[]`. `pop` and `peek` on an empty heap answer `undefined`. Duplicate pushes count as separate items.

**Additional test:** Two pushes of `3` give size 2, a pop returns 3, and the size is then 1 (asserted above).

### Solution 10: Pop Until the Limit

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function countBelowLimit(numbers, limit) {
  const heap = new Heap();
  for (const number of numbers) {
    heap.push(number);
  }
  let count = 0;
  while (!heap.isEmpty() && heap.peek() < limit) {
    heap.pop();
    count += 1;
  }
  return count;
}

assert.equal(countBelowLimit([5, 1, 9, 3], 4), 2);
assert.equal(countBelowLimit([4, 4], 4), 0); // equal to the limit is not below it
assert.equal(countBelowLimit([], 3), 0);
assert.equal(countBelowLimit([1, 1, 1], 2), 3); // additional test: every item is below the limit
console.log('Solution 10: all tests passed');
```

**Approach:** The top of a min-heap is the smallest remaining item. If even the smallest is not below the limit, nothing else can be, so we stop. Otherwise we pop it and count it. The loop condition checks `isEmpty()` first, so `peek()` is never relied on for an empty heap. (A plain loop over the array would be O(n); the heap version is O(n log n) and is here to practise `peek` and `pop`.)

**Dry run:** `countBelowLimit([5, 1, 9, 3], 4)`:

| Step | Heap array | `peek()` | `peek() < 4` | `count` |
|---|---|---|---|---|
| after pushes | `[1, 3, 9, 5]` | 1 | true | 0 |
| pop | `[3, 5, 9]` | 3 | true | 1 |
| pop | `[5, 9]` | 5 | false | 2 |

The loop ends and the function returns 2.

**Time complexity:** O(n log n) for the pushes, plus O(m log n) for the m pops that happen.

**Space complexity:** O(n) for the heap.

**Edge cases:** An empty array returns 0. A limit at or below the smallest number returns 0 without a single pop. If every number is below the limit the heap empties and the loop ends by `isEmpty()`.

**Additional test:** `countBelowLimit([1, 1, 1], 2)` returns `3` (asserted above).

### Solution 11: Sift Up Once

```js
const assert = require('node:assert/strict');

function siftUpOnce(items, index) {
  if (index === 0) {
    return index; // the top has no parent
  }
  const parent = Math.floor((index - 1) / 2);
  if (items[index] >= items[parent]) {
    return index; // already in a legal place
  }
  const saved = items[index];
  items[index] = items[parent];
  items[parent] = saved;
  return parent;
}

const first = [3, 5, 4, 2];
assert.equal(siftUpOnce(first, 3), 1);
assert.deepEqual(first, [3, 2, 4, 5]);

const second = [3, 2, 4, 5];
assert.equal(siftUpOnce(second, 1), 0);
assert.deepEqual(second, [2, 3, 4, 5]);

const third = [2, 3, 4, 5];
assert.equal(siftUpOnce(third, 0), 0);
assert.deepEqual(third, [2, 3, 4, 5]);

const equalValues = [2, 2];
assert.equal(siftUpOnce(equalValues, 1), 1); // additional test: equal to the parent, so no swap
assert.deepEqual(equalValues, [2, 2]);
console.log('Solution 11: all tests passed');
```

**Approach:** One step needs the parent, one comparison and at most one swap. The top has no parent, so we return at once. When the item is not smaller than its parent (`>=`, so equal values do not swap), the rule already holds. Otherwise we swap with a temporary variable and report the parent's index, which is where the item now lives.

**Dry run:** `siftUpOnce([3, 5, 4, 2], 3)`:

| Step | `index` | `parent` | `items[index]` vs `items[parent]` | `items` after |
|---|---|---|---|---|
| start | 3 | | | `[3, 5, 4, 2]` |
| find parent | 3 | 1 | 2 vs 5: smaller | |
| swap | | | | `[3, 2, 4, 5]` |
| return | | | | returns 1 |

**Time complexity:** O(1). One comparison and one swap.

**Space complexity:** O(1) auxiliary. One temporary variable.

**Edge cases:** Index 0 returns 0. An item equal to its parent stays put. Calling the function again with the returned index continues the climb (Problem 12 does that in one loop).

**Additional test:** `[2, 2]` at index 1 is not changed and returns 1 (asserted above).

### Solution 12: Push into an Array Heap

```js
const assert = require('node:assert/strict');

function pushMin(items, value) {
  items.push(value);
  let child = items.length - 1;
  while (child > 0) {
    const parent = Math.floor((child - 1) / 2);
    if (items[child] >= items[parent]) {
      break;
    }
    const saved = items[child];
    items[child] = items[parent];
    items[parent] = saved;
    child = parent;
  }
}

const heap = [3, 5, 4];
pushMin(heap, 2);
assert.deepEqual(heap, [2, 3, 4, 5]);

const empty = [];
pushMin(empty, 7);
assert.deepEqual(empty, [7]);

const ascending = [1, 2, 3];
pushMin(ascending, 9);
assert.deepEqual(ascending, [1, 2, 3, 9]);

const withEqual = [2, 5, 3];
pushMin(withEqual, 2); // additional test: an equal value stops below its equal parent
assert.deepEqual(withEqual, [2, 2, 3, 5]);
console.log('Solution 12: all tests passed');
```

**Approach:** Appending at the end keeps the tree complete, but the new item may be smaller than its parent. So we repeat the one-step idea of Problem 11: compare with the parent, swap if smaller, move up. The loop ends at the top (`child` is 0) or when the item is not smaller than its parent; at that moment the heap rule holds along the whole path.

**Dry run:** `pushMin([3, 5, 4], 2)`:

| Step | `child` | `parent` | Compare | `items` |
|---|---|---|---|---|
| append | 3 | | | `[3, 5, 4, 2]` |
| trip 1 | 3 | 1 | 2 < 5: swap | `[3, 2, 4, 5]` |
| trip 2 | 1 | 0 | 2 < 3: swap | `[2, 3, 4, 5]` |
| check | 0 | | `child > 0` is false | stop |

**Time complexity:** O(log n), where n is the heap size: at most one swap per level.

**Space complexity:** O(1) auxiliary (the array grows by one item, which is the push itself).

**Edge cases:** An empty heap just receives the value. A value at least as large as its parent stops immediately. Equal values do not swap.

**Additional test:** Pushing `2` into `[2, 5, 3]` gives `[2, 2, 3, 5]` (asserted above).

### Solution 13: Count the Swaps of a Push

```js
const assert = require('node:assert/strict');

function countPushSwaps(heapItems, value) {
  const copy = heapItems.slice(); // never touch the caller's array
  copy.push(value);
  let swaps = 0;
  let child = copy.length - 1;
  while (child > 0) {
    const parent = Math.floor((child - 1) / 2);
    if (copy[child] >= copy[parent]) {
      break;
    }
    const saved = copy[child];
    copy[child] = copy[parent];
    copy[parent] = saved;
    swaps += 1;
    child = parent;
  }
  return swaps;
}

assert.equal(countPushSwaps([3, 5, 4, 9, 6, 8], 2), 2);
assert.equal(countPushSwaps([3, 5, 4], 10), 0);
assert.equal(countPushSwaps([5, 6, 7, 8, 9, 10, 11], 1), 3);
assert.equal(countPushSwaps([], 1), 0);
const original = [3, 5, 4];
countPushSwaps(original, 1); // additional test: the given array must not change
assert.deepEqual(original, [3, 5, 4]);
console.log('Solution 13: all tests passed');
```

**Approach:** The number of swaps is exactly what a real push would do, so we run a real push on a **copy** and count each swap. The copy keeps the caller's heap safe. The count can never exceed the number of levels above the new slot, which is why a push is O(log n).

**Dry run:** `countPushSwaps([3, 5, 4, 9, 6, 8], 2)`:

| Step | `child` | `parent` | Compare | `swaps` | `copy` |
|---|---|---|---|---|---|
| append | 6 | | | 0 | `[3, 5, 4, 9, 6, 8, 2]` |
| trip 1 | 6 | 2 | 2 < 4: swap | 1 | `[3, 5, 2, 9, 6, 8, 4]` |
| trip 2 | 2 | 0 | 2 < 3: swap | 2 | `[2, 5, 3, 9, 6, 8, 4]` |
| check | 0 | | stop | 2 | |

**Time complexity:** O(n) to copy the array plus O(log n) for the sifting, so O(n) overall, where n is the heap size.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** An empty heap gives 0. A large value gives 0. A value smaller than everything gives the number of levels above its slot.

**Additional test:** The original `[3, 5, 4]` is unchanged after the call (asserted above).

### Solution 14: Smaller Child Position

```js
const assert = require('node:assert/strict');

function smallerChildIndex(items, index) {
  const left = 2 * index + 1;
  if (left >= items.length) {
    return -1; // no left child, so no children at all
  }
  const right = left + 1;
  if (right < items.length && items[right] < items[left]) {
    return right;
  }
  return left; // the right child is missing or not strictly smaller
}

assert.equal(smallerChildIndex([2, 7, 4, 9, 8], 0), 2);
assert.equal(smallerChildIndex([2, 4, 4], 0), 1);
assert.equal(smallerChildIndex([2, 7, 4, 9, 8], 2), -1);
assert.equal(smallerChildIndex([1, 3], 0), 1);
assert.equal(smallerChildIndex([], 0), -1); // additional test: nothing to look at
assert.equal(smallerChildIndex([4, 5, 6, 8, 7, 9, 10], 1), 4); // 7 is below 8
console.log('Solution 14: all tests passed');
```

**Approach:** If the left child does not exist, there are no children, because a complete tree fills from the left. Otherwise the left child is the starting answer, and the right child replaces it only when it exists and is **strictly** smaller, so a tie keeps the left child. Checking `right < items.length` before `items[right]` keeps us from reading past the end.

**Dry run:** `smallerChildIndex([2, 7, 4, 9, 8], 0)`:

| Step | Value | Result |
|---|---|---|
| `left = 1` | `1 >= 5` is false | continue |
| `right = 2` | `2 < 5` is true | |
| compare | `items[2] = 4` vs `items[1] = 7`: 4 < 7 | return 2 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A leaf returns `-1`. A last parent with only a left child returns that child. A tie returns the left child.

**Additional test:** For `[4, 5, 6, 8, 7, 9, 10]` and index 1 the children are `8` and `7`, so the answer is 4 (asserted above).

### Solution 15: Sift Down Once

```js
const assert = require('node:assert/strict');

function siftDownOnce(items, index) {
  const left = 2 * index + 1;
  if (left >= items.length) {
    return index; // a leaf has nothing to swap with
  }
  const right = left + 1;
  let smaller = left;
  if (right < items.length && items[right] < items[left]) {
    smaller = right;
  }
  if (items[index] <= items[smaller]) {
    return index; // already not larger than its smaller child
  }
  const saved = items[index];
  items[index] = items[smaller];
  items[smaller] = saved;
  return smaller;
}

const first = [9, 3, 2, 5];
assert.equal(siftDownOnce(first, 0), 2);
assert.deepEqual(first, [2, 3, 9, 5]);

const leaf = [2, 3, 9, 5];
assert.equal(siftDownOnce(leaf, 2), 2);
assert.deepEqual(leaf, [2, 3, 9, 5]);

const oneChild = [5, 3];
assert.equal(siftDownOnce(oneChild, 0), 1);
assert.deepEqual(oneChild, [3, 5]);

const alreadyFine = [1, 3, 2];
assert.equal(siftDownOnce(alreadyFine, 0), 0); // additional test: nothing to repair
assert.deepEqual(alreadyFine, [1, 3, 2]);
console.log('Solution 15: all tests passed');
```

**Approach:** Choose the smaller child exactly as in Problem 14. If there is no child, or the item is already not larger than that child, the rule holds and we return the same index. Otherwise we swap with the **smaller** child (the larger child would end up above its smaller sibling) and return where the item went.

**Dry run:** `siftDownOnce([9, 3, 2, 5], 0)`:

| Step | `left` | `right` | `smaller` | `items[index] <= items[smaller]` | Action |
|---|---|---|---|---|---|
| find children | 1 | 2 | | | |
| right is smaller | | | 2 (value 2 < 3) | | |
| compare | | | 2 | 9 <= 2 is false | swap: `[2, 3, 9, 5]`, return 2 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Leaves and valid items return the same index. A single left child is used when there is no right child.

**Additional test:** `[1, 3, 2]` at index 0 is left alone and returns 0 (asserted above).

### Solution 16: Pop from an Array Heap

```js
const assert = require('node:assert/strict');

function popMin(items) {
  if (items.length === 0) {
    return undefined;
  }
  const smallest = items[0];
  const last = items.pop(); // removing the last slot keeps the tree complete
  if (items.length > 0) {
    items[0] = last;
    let parent = 0;
    while (2 * parent + 1 < items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let smaller = left;
      if (right < items.length && items[right] < items[left]) {
        smaller = right;
      }
      if (items[parent] <= items[smaller]) {
        break;
      }
      const saved = items[parent];
      items[parent] = items[smaller];
      items[smaller] = saved;
      parent = smaller;
    }
  }
  return smallest;
}

const heap = [1, 3, 2, 5];
assert.equal(popMin(heap), 1);
assert.deepEqual(heap, [2, 3, 5]);

const single = [4];
assert.equal(popMin(single), 4);
assert.deepEqual(single, []);

assert.equal(popMin([]), undefined);

const bigger = [1, 3, 2, 5, 4, 7, 6];
const popped = [];
while (bigger.length > 0) {
  popped.push(popMin(bigger)); // additional test: popping everything gives sorted order
}
assert.deepEqual(popped, [1, 2, 3, 4, 5, 6, 7]);
console.log('Solution 16: all tests passed');
```

**Approach:** We cannot delete the root without leaving a hole, so we remove the **last** item (which keeps the shape complete) and put it in the root. That item is probably too large, so it sifts down: at each step it swaps with the smaller child, which keeps the other child legal, and it stops when it is not larger than its smaller child. The `if (items.length > 0)` guard matters for a one-item heap, where removing the last item empties the array.

**Dry run:** `popMin([1, 3, 2, 5])`:

| Step | `items` | Notes |
|---|---|---|
| start | `[1, 3, 2, 5]` | `smallest = 1` |
| remove last | `[1, 3, 2]` | `last = 5` |
| write root | `[5, 3, 2]` | `parent = 0` |
| trip 1 | `[2, 3, 5]` | children 3 and 2: `smaller = 2` (index 2); 5 > 2: swap; `parent = 2` |
| check | `[2, 3, 5]` | `2 * 2 + 1 = 5` is not below 3: stop |

The function returns `1`.

**Time complexity:** O(log n), where n is the heap size: one path from the root down.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty heap returns `undefined`. A one-item heap becomes empty without writing a ghost value. An item with one child compares with that child only.

**Additional test:** Popping a seven-item heap until it is empty returns `1` to `7` in order (asserted above).

### Solution 17: Build a Heap by Pushing

```js
const assert = require('node:assert/strict');

function buildByPushing(numbers) {
  const heap = [];
  for (const number of numbers) {
    heap.push(number);
    let child = heap.length - 1;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (heap[child] >= heap[parent]) {
        break;
      }
      const saved = heap[child];
      heap[child] = heap[parent];
      heap[parent] = saved;
      child = parent;
    }
  }
  return heap;
}

assert.deepEqual(buildByPushing([5, 3, 8, 1]), [1, 3, 8, 5]);
assert.deepEqual(buildByPushing([7, 6, 5, 4, 3]), [3, 4, 6, 7, 5]);
assert.deepEqual(buildByPushing([1, 2, 3, 4]), [1, 2, 3, 4]);
assert.deepEqual(buildByPushing([]), []);
const input = [2, 1];
buildByPushing(input); // additional test: the input is not changed
assert.deepEqual(input, [2, 1]);
console.log('Solution 17: all tests passed');
```

**Approach:** Each number is one push: append, then sift up while smaller than the parent. The heap starts empty and is valid after every push, so it is valid at the end. The input is only read. The final array depends on the order of the pushes: `[7, 6, 5, 4, 3]` and `[3, 4, 5, 6, 7]` give different arrays.

**Dry run:** `buildByPushing([7, 6, 5, 4, 3])`:

| Push | After appending | Swaps | `heap` after |
|---|---|---|---|
| 7 | `[7]` | none | `[7]` |
| 6 | `[7, 6]` | 6 < 7: swap | `[6, 7]` |
| 5 | `[6, 7, 5]` | 5 < 6: swap | `[5, 7, 6]` |
| 4 | `[5, 7, 6, 4]` | 4 < 7, then 4 < 5 | `[4, 5, 6, 7]` |
| 3 | `[4, 5, 6, 7, 3]` | 3 < 5, then 3 < 4 | `[3, 4, 6, 7, 5]` |

**Time complexity:** O(n log n), where n is the number of numbers: n pushes, each at most one swap per level. (Problem 31 builds a heap in O(n).)

**Space complexity:** O(n) for the heap, which is the returned answer; O(1) auxiliary besides it.

**Edge cases:** An empty input returns `[]`. Ascending input never swaps, so the array comes back in the same order. Descending input makes every push climb to the top (the worst case).

**Additional test:** The input `[2, 1]` is unchanged afterwards (asserted above).

### Solution 18: Replace the Top

```js
const assert = require('node:assert/strict');

function replaceTop(items, value) {
  if (items.length === 0) {
    items.push(value);
    return undefined;
  }
  const oldTop = items[0];
  items[0] = value;
  let parent = 0;
  while (2 * parent + 1 < items.length) {
    const left = 2 * parent + 1;
    const right = left + 1;
    let smaller = left;
    if (right < items.length && items[right] < items[left]) {
      smaller = right;
    }
    if (items[parent] <= items[smaller]) {
      break;
    }
    const saved = items[parent];
    items[parent] = items[smaller];
    items[smaller] = saved;
    parent = smaller;
  }
  return oldTop;
}

const heap = [1, 3, 2, 5];
assert.equal(replaceTop(heap, 4), 1);
assert.deepEqual(heap, [2, 3, 4, 5]);

const small = [2, 3];
assert.equal(replaceTop(small, 1), 2);
assert.deepEqual(small, [1, 3]);

const empty = [];
assert.equal(replaceTop(empty, 9), undefined);
assert.deepEqual(empty, [9]);

const single = [5];
assert.equal(replaceTop(single, 8), 5); // additional test: a one-item heap
assert.deepEqual(single, [8]);
console.log('Solution 18: all tests passed');
```

**Approach:** A pop followed by a push would sift twice. Instead we overwrite the root with the new value, which keeps the shape complete, and sift that value down once. The loop is the same as in Problem 16. We saved `oldTop` first, since the overwrite destroys it. If the new value is small enough it stays at the root, so the heap may not change at all except for that one slot.

**Dry run:** `replaceTop([1, 3, 2, 5], 4)`:

| Step | `items` | Notes |
|---|---|---|
| start | `[1, 3, 2, 5]` | `oldTop = 1` |
| write root | `[4, 3, 2, 5]` | `parent = 0` |
| trip 1 | `[2, 3, 4, 5]` | children 3 and 2: `smaller = 2`; 4 > 2: swap; `parent = 2` |
| check | `[2, 3, 4, 5]` | `2 * 2 + 1 = 5` is not below 4: stop |

**Time complexity:** O(log n), where n is the heap size: one sift down.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty heap receives the value and returns `undefined`. A one-item heap simply swaps its content. A new value smaller than the children stays at the root.

**Additional test:** `replaceTop([5], 8)` returns `5` and leaves `[8]` (asserted above).

### Solution 19: Fix the Lazy Sift Down

```js
const assert = require('node:assert/strict');

function siftDownFull(items, index) {
  let parent = index;
  while (2 * parent + 1 < items.length) {
    const left = 2 * parent + 1;
    const right = left + 1;
    let smaller = left; // fix: pick the smaller of the two children first
    if (right < items.length && items[right] < items[left]) {
      smaller = right;
    }
    if (items[parent] <= items[smaller]) {
      break;
    }
    const saved = items[parent];
    items[parent] = items[smaller];
    items[smaller] = saved;
    parent = smaller;
  }
}

const first = [4, 6, 2];
siftDownFull(first, 0);
assert.deepEqual(first, [2, 6, 4]);

const deep = [10, 4, 6, 5, 7, 8, 9];
siftDownFull(deep, 0);
assert.deepEqual(deep, [4, 5, 6, 10, 7, 8, 9]);

const oneChild = [5, 3];
siftDownFull(oneChild, 0);
assert.deepEqual(oneChild, [3, 5]);

const fine = [1, 3, 2]; // additional test: a valid heap is left alone
siftDownFull(fine, 0);
assert.deepEqual(fine, [1, 3, 2]);
console.log('Solution 19: all tests passed');
```

**Approach:** The bug is a missing decision. The buggy loop compared the item with the left child only, so a smaller right child was never noticed. The fix chooses `smaller` (the right child only when it exists and is strictly smaller) before any comparison, and then compares and swaps with that child. Swapping with the smaller child is what keeps the other child legal: it ends up below a parent that is no larger than it.

**Dry run:** `siftDownFull([10, 4, 6, 5, 7, 8, 9], 0)`:

| Trip | `parent` | Children (value) | `smaller` | Action | `items` |
|---|---|---|---|---|---|
| 1 | 0 | 1 (4), 2 (6) | 1 | 10 > 4: swap | `[4, 10, 6, 5, 7, 8, 9]` |
| 2 | 1 | 3 (5), 4 (7) | 3 | 10 > 5: swap | `[4, 5, 6, 10, 7, 8, 9]` |
| check | 3 | `2 * 3 + 1 = 7` is not below 7 | | stop | |

**Time complexity:** O(log n), where n is the number of items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A leaf, an item that is already small enough, and an item with only a left child (index 0 of `[5, 3]`) all behave correctly.

**Additional test:** `[1, 3, 2]` at index 0 is already valid and is unchanged (asserted above).

### Solution 20: How Many Levels Deep

```js
const assert = require('node:assert/strict');

function countLevels(size) {
  let levels = 0;
  let capacity = 0; // how many slots the levels so far can hold
  let rowSize = 1; // how many slots the next level adds
  while (capacity < size) {
    capacity += rowSize;
    rowSize *= 2;
    levels += 1;
  }
  return levels;
}

assert.equal(countLevels(1), 1);
assert.equal(countLevels(6), 3);
assert.equal(countLevels(1000000), 20);
assert.equal(countLevels(0), 0);
assert.equal(countLevels(7), 3);
assert.equal(countLevels(8), 4);
for (let size = 1; size <= 1000; size *= 2) {
  // additional test: going from n items to 2n + 1 items adds exactly one level
  assert.equal(countLevels(2 * size + 1), countLevels(size) + 1);
}
console.log('Solution 20: all tests passed');
```

**Approach:** Each new level holds twice as many slots as the previous one, so we keep adding levels until the total capacity reaches `size`. Doubling is the key: one million items need only 20 levels, so a push or pop, which makes about one swap per level, is very cheap.

**Dry run:** `countLevels(6)`:

| Step | `capacity` | `rowSize` | `levels` | `capacity < 6` |
|---|---|---|---|---|
| start | 0 | 1 | 0 | true |
| trip 1 | 1 | 2 | 1 | true |
| trip 2 | 3 | 4 | 2 | true |
| trip 3 | 7 | 8 | 3 | false: stop |

**Time complexity:** O(log n), where n is `size`: the loop runs once per level and the number of levels grows like log2 of the size.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Size 0 never enters the loop and returns 0. A size that exactly fills the levels (1, 3, 7, 15) and one more (2, 4, 8, 16) differ by one level.

**Additional test:** For sizes 1, 2, 4, ... the loop above asserts that `2n + 1` items need one more level than `n` items.

### Solution 21: Build a MinHeap Class

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor() {
    this.items = [];
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const smallest = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return smallest;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.items[child] >= this.items[parent]) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let smaller = left;
      if (right < this.items.length && this.items[right] < this.items[left]) {
        smaller = right;
      }
      if (this.items[parent] <= this.items[smaller]) {
        break;
      }
      this.swap(parent, smaller);
      parent = smaller;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

const heap = new MinHeap();
for (const number of [6, 2, 9, 4, 7, 1, 8]) {
  heap.push(number);
}
assert.deepEqual(heap.items, [1, 4, 2, 6, 7, 9, 8]);
assert.equal(heap.peek(), 1);
assert.equal(heap.size(), 7);
assert.equal(heap.pop(), 1);
assert.deepEqual(heap.items, [2, 4, 8, 6, 7, 9]);

const drained = [];
while (!heap.isEmpty()) {
  drained.push(heap.pop());
}
assert.deepEqual(drained, [2, 4, 6, 7, 8, 9]);

const empty = new MinHeap();
assert.equal(empty.pop(), undefined);
assert.equal(empty.peek(), undefined);
assert.equal(empty.isEmpty(), true);

const duplicates = new MinHeap(); // additional test: equal values and a one-item heap
duplicates.push(2);
duplicates.push(2);
duplicates.push(2);
assert.deepEqual([duplicates.pop(), duplicates.pop(), duplicates.pop(), duplicates.pop()], [2, 2, 2, undefined]);
console.log('Solution 21: all tests passed');
```

**Approach:** The class follows the two rules of a heap: keep the shape complete by adding and removing at the **end** of the array, then repair the order along one path. `push` repairs upwards with `siftUp`; `pop` moves the last item to the root and repairs downwards with `siftDown`, always swapping with the **smaller** child. The guard `if (this.items.length > 0)` handles a heap that just became empty.

**Dry run:** `push(1)` into the heap `[2, 4, 9, 6, 7]`:

| Step | `child` | `parent` | Compare | `items` |
|---|---|---|---|---|
| append | 5 | | | `[2, 4, 9, 6, 7, 1]` |
| trip 1 | 5 | 2 | 1 < 9: swap | `[2, 4, 1, 6, 7, 9]` |
| trip 2 | 2 | 0 | 1 < 2: swap | `[1, 4, 2, 6, 7, 9]` |
| check | 0 | | `child > 0` is false | stop |

**Time complexity:** `push` and `pop` are O(log n), where n is the number of stored items. `peek`, `size` and `isEmpty` are O(1).

**Space complexity:** O(n) for the stored items; O(1) auxiliary per operation.

**Edge cases:** Empty `pop` and `peek` return `undefined`. A one-item heap empties without writing a ghost value. Duplicates are separate items.

**Additional test:** Three pushes of `2` pop as `2, 2, 2` and then `undefined` (asserted above).

### Solution 22: Plug in a Comparator

```js
const assert = require('node:assert/strict');

class FlexibleHeap {
  constructor(compare) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    let child = this.items.length - 1;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break; // the child does not belong above its parent
      }
      const saved = this.items[child];
      this.items[child] = this.items[parent];
      this.items[parent] = saved;
      child = parent;
    }
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      let parent = 0;
      while (2 * parent + 1 < this.items.length) {
        const left = 2 * parent + 1;
        const right = left + 1;
        let better = left;
        if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
          better = right;
        }
        if (this.compare(this.items[better], this.items[parent]) >= 0) {
          break;
        }
        const saved = this.items[parent];
        this.items[parent] = this.items[better];
        this.items[better] = saved;
        parent = better;
      }
    }
    return top;
  }
}

const maxHeap = new FlexibleHeap((a, b) => b - a);
for (const number of [3, 8, 5, 10]) {
  maxHeap.push(number);
}
assert.deepEqual(maxHeap.items, [10, 8, 5, 3]);
assert.equal(maxHeap.pop(), 10);
assert.equal(maxHeap.peek(), 8);

const byLength = new FlexibleHeap((a, b) => a.length - b.length);
for (const word of ['pear', 'fig', 'banana']) {
  byLength.push(word);
}
assert.equal(byLength.pop(), 'fig');
assert.equal(byLength.pop(), 'pear');

const minHeap = new FlexibleHeap((a, b) => a - b); // additional test: the min-heap behaviour is unchanged
for (const number of [5, 1, 4]) {
  minHeap.push(number);
}
assert.deepEqual([minHeap.pop(), minHeap.pop(), minHeap.pop(), minHeap.pop()], [1, 4, 5, undefined]);
console.log('Solution 22: all tests passed');
```

**Approach:** Every "is `x` smaller than `y`?" question becomes "does `x` belong above `y`?", asked as `this.compare(x, y) < 0`. The stop tests become the opposite, `>= 0`. Nothing else changes: the heap never needs to know *why* an item belongs above another, only that it does. The comparator rule matches `array.sort`: negative means "first".

**Dry run:** max-heap, `push(10)` into `[8, 3, 5]` (`compare(a, b) = b - a`):

| Step | `child` | `parent` | `compare(items[child], items[parent])` | `items` |
|---|---|---|---|---|
| append | 3 | | | `[8, 3, 5, 10]` |
| trip 1 | 3 | 1 | `3 - 10 = -7`: negative, swap | `[8, 10, 5, 3]` |
| trip 2 | 1 | 0 | `8 - 10 = -2`: negative, swap | `[10, 8, 5, 3]` |
| check | 0 | | `child > 0` is false | stop |

**Time complexity:** O(log n) per `push` and `pop`, where n is the number of items, assuming each `compare` call is O(1).

**Space complexity:** O(n) for the stored items; O(1) auxiliary per operation.

**Edge cases:** An empty heap returns `undefined` from `pop` and `peek`. Items that tie (`compare` returns 0) never swap, so their order is not guaranteed (see Problem 25).

**Additional test:** With `(a, b) => a - b` the class behaves as the original min-heap (asserted above).

### Solution 23: Max Heap from a Min Heap

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

class MaxHeapByNegation {
  constructor() {
    this.minHeap = new Heap(); // a min-heap of NEGATED numbers
  }

  push(value) {
    this.minHeap.push(0 - value);
  }

  pop() {
    if (this.minHeap.isEmpty()) {
      return undefined; // 0 - undefined would be NaN
    }
    return 0 - this.minHeap.pop();
  }

  peek() {
    if (this.minHeap.isEmpty()) {
      return undefined;
    }
    return 0 - this.minHeap.peek();
  }

  size() {
    return this.minHeap.size();
  }
}

const heap = new MaxHeapByNegation();
heap.push(3);
heap.push(9);
heap.push(1);
assert.equal(heap.peek(), 9);
assert.deepEqual([heap.pop(), heap.pop(), heap.pop(), heap.pop()], [9, 3, 1, undefined]);
assert.equal(new MaxHeapByNegation().peek(), undefined);

const mixed = new MaxHeapByNegation(); // additional test: zero and negative numbers
mixed.push(-4);
mixed.push(0);
mixed.push(-1);
assert.equal(mixed.size(), 3);
assert.deepEqual([mixed.pop(), mixed.pop(), mixed.pop()], [0, -1, -4]);
console.log('Solution 23: all tests passed');
```

**Approach:** Negating reverses the order of numbers: the largest number becomes the smallest stored value, which a min-heap keeps on top. We negate once going in and once coming out, so callers only ever see the original numbers. The two methods that read must check emptiness first, because `0 - undefined` is `NaN`, a silent wrong answer.

**Dry run:** the calls in the first assertions:

| Call | Inner min-heap array after | Returned |
|---|---|---|
| `push(3)` | `[-3]` | |
| `push(9)` | `[-9, -3]` | |
| `push(1)` | `[-9, -3, -1]` | |
| `peek()` | unchanged | `0 - (-9)` is 9 |
| `pop()` | `[-3, -1]` | `0 - (-9)` is 9 |
| `pop()` | `[-1]` | 3 |
| `pop()` | `[]` | 1 |
| `pop()` | `[]` | `undefined` (guarded) |

**Time complexity:** O(log n) for `push` and `pop`, O(1) for `peek` and `size`, where n is the number of stored numbers.

**Space complexity:** O(n) for the inner heap.

**Edge cases:** Empty `pop` and `peek` return `undefined`, not `NaN`. Zero and negative numbers work because negation is its own inverse (`0 - (0 - x)` is `x`).

**Additional test:** `-4, 0, -1` pop as `0, -1, -4` (asserted above).

#### Improved approach: a comparator

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

class MaxHeap {
  constructor() {
    this.heap = new Heap((a, b) => b - a); // bigger numbers belong above smaller ones
  }

  push(value) {
    this.heap.push(value);
  }

  pop() {
    return this.heap.pop();
  }

  peek() {
    return this.heap.peek();
  }

  size() {
    return this.heap.size();
  }
}

const heap = new MaxHeap();
heap.push(3);
heap.push(9);
heap.push(1);
assert.equal(heap.peek(), 9);
assert.deepEqual([heap.pop(), heap.pop(), heap.pop(), heap.pop()], [9, 3, 1, undefined]);
assert.equal(new MaxHeap().peek(), undefined);
console.log('Solution 23 (comparator): all tests passed');
```

**Trade-offs:** No negation and no extra `undefined` check are needed, and it works for any items you can compare (words, objects), not only numbers. The negation trick is useful only when a heap offers no comparator.

### Solution 24: Order Tasks by Priority

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function orderTasksByPriority(tasks) {
  const heap = new Heap((a, b) => a.priority - b.priority);
  for (const task of tasks) {
    heap.push(task);
  }
  const names = [];
  while (!heap.isEmpty()) {
    names.push(heap.pop().name);
  }
  return names;
}

assert.deepEqual(
  orderTasksByPriority([
    { name: 'email', priority: 3 },
    { name: 'deploy', priority: 1 },
    { name: 'lunch', priority: 2 },
  ]),
  ['deploy', 'lunch', 'email'],
);
assert.deepEqual(orderTasksByPriority([]), []);
assert.deepEqual(orderTasksByPriority([{ name: 'solo', priority: 9 }]), ['solo']);
assert.deepEqual(
  orderTasksByPriority([
    { name: 'a', priority: -1 },
    { name: 'b', priority: -5 },
    { name: 'c', priority: 0 },
  ]),
  ['b', 'a', 'c'], // additional test: negative priorities
);
console.log('Solution 24: all tests passed');
```

**Approach:** The heap stores whole task objects. The comparator reads only the `priority` field, and a smaller number gives a negative result, so the most urgent task is on top. Popping repeatedly serves the tasks in order, and we keep only the names.

**Dry run:** `email 3`, `deploy 1`, `lunch 2`:

| Step | Heap array (names) | Output so far |
|---|---|---|
| push email | `[email]` | `[]` |
| push deploy | `[deploy, email]` | `[]` |
| push lunch | `[deploy, email, lunch]` | `[]` |
| pop | `[lunch, email]` | `[deploy]` |
| pop | `[email]` | `[deploy, lunch]` |
| pop | `[]` | `[deploy, lunch, email]` |

**Time complexity:** O(n log n), where n is the number of tasks.

**Space complexity:** O(n) for the heap and the result.

**Edge cases:** No tasks gives `[]`. One task gives that task. Negative priorities work because only differences are used.

**Additional test:** Priorities `-1`, `-5`, `0` are served as `b`, `a`, `c` (asserted above).

### Solution 25: First Come First Served Among Equals

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function orderWithArrival(tasks) {
  const heap = new Heap((a, b) => {
    if (a.task.priority !== b.task.priority) {
      return a.task.priority - b.task.priority;
    }
    return a.order - b.order; // same priority: the earlier arrival wins
  });
  for (let order = 0; order < tasks.length; order += 1) {
    heap.push({ task: tasks[order], order: order });
  }
  const names = [];
  while (!heap.isEmpty()) {
    names.push(heap.pop().task.name);
  }
  return names;
}

assert.deepEqual(
  orderWithArrival([
    { name: 'a', priority: 2 },
    { name: 'b', priority: 1 },
    { name: 'c', priority: 2 },
    { name: 'd', priority: 1 },
  ]),
  ['b', 'd', 'a', 'c'],
);
assert.deepEqual(orderWithArrival([{ name: 'x', priority: 5 }, { name: 'y', priority: 5 }]), ['x', 'y']);
assert.deepEqual(orderWithArrival([]), []);
const sameForAll = [];
for (let index = 0; index < 20; index += 1) {
  sameForAll.push({ name: 'task' + index, priority: 1 });
}
// additional test: 20 tasks with equal priority must come out in arrival order
assert.deepEqual(orderWithArrival(sameForAll), sameForAll.map((task) => task.name));
console.log('Solution 25: all tests passed');
```

**Approach:** A heap does not keep equal items in arrival order, because swaps can reorder them. So every entry carries its arrival number, and the comparator uses it whenever priorities tie. Now no two entries ever compare as equal, and the order is fully decided: priority first, arrival second.

**Dry run:** `a 2`, `b 1`, `c 2`, `d 1` (arrival numbers 0 to 3). Entries are ordered by `(priority, order)`:

| Entry | `(priority, order)` |
|---|---|
| a | (2, 0) |
| b | (1, 1) |
| c | (2, 2) |
| d | (1, 3) |

| Pop | Entry returned | Reason |
|---|---|---|
| 1st | b | smallest pair: (1, 1) |
| 2nd | d | (1, 3) beats both priority-2 entries |
| 3rd | a | (2, 0) beats (2, 2) |
| 4th | c | the last one |

**Time complexity:** O(n log n), where n is the number of tasks.

**Space complexity:** O(n) for the heap entries and the result.

**Edge cases:** An empty list returns `[]`. All-equal priorities return the arrival order. The input array is only read.

**Additional test:** Twenty tasks with the same priority come out in arrival order (asserted above).

### Solution 26: Build a PriorityQueue Class

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

class PriorityQueue {
  constructor() {
    this.heap = new Heap((a, b) => {
      if (a.priority !== b.priority) {
        return b.priority - a.priority; // the bigger priority number belongs above
      }
      return a.order - b.order; // equal priority: the earlier arrival wins
    });
    this.nextOrder = 0;
  }

  enqueue(item, priority) {
    this.heap.push({ item: item, priority: priority, order: this.nextOrder });
    this.nextOrder += 1;
  }

  dequeue() {
    const entry = this.heap.pop();
    return entry === undefined ? undefined : entry.item;
  }

  peek() {
    const entry = this.heap.peek();
    return entry === undefined ? undefined : entry.item;
  }

  size() {
    return this.heap.size();
  }

  isEmpty() {
    return this.heap.isEmpty();
  }
}

const queue = new PriorityQueue();
queue.enqueue('write report', 2);
queue.enqueue('fix outage', 9);
queue.enqueue('lunch', 2);
queue.enqueue('call mom', 5);
assert.equal(queue.peek(), 'fix outage');
assert.equal(queue.size(), 4);
assert.deepEqual([queue.dequeue(), queue.dequeue(), queue.dequeue(), queue.dequeue()], ['fix outage', 'call mom', 'write report', 'lunch']);
assert.equal(queue.isEmpty(), true);
assert.equal(queue.dequeue(), undefined);
assert.equal(queue.peek(), undefined);

const numbers = new PriorityQueue(); // additional test: items may be any value, even 0 and ''
numbers.enqueue(0, 1);
numbers.enqueue('', 2);
assert.equal(numbers.dequeue(), '');
assert.equal(numbers.dequeue(), 0);
console.log('Solution 26: all tests passed');
```

**Approach:** The queue is a thin wrapper: it stores entries `{ item, priority, order }` in a `Heap` and unwraps them on the way out. The comparator decides in two steps: the bigger priority number goes first; on a tie, the smaller `order` (earlier arrival) goes first. The `entry === undefined` check, not `!entry`, keeps falsy items such as `0` or `''` working, because the check is on the entry object, not the item.

**Dry run:** the first example:

| Call | Heap holds (item: priority, order) | Returned |
|---|---|---|
| enqueue write report 2 | write report (2, 0) | |
| enqueue fix outage 9 | fix outage (9, 1) on top | |
| enqueue lunch 2 | lunch (2, 2) | |
| enqueue call mom 5 | call mom (5, 3) | |
| peek | unchanged | fix outage |
| dequeue | fix outage removed | fix outage |
| dequeue | call mom removed | call mom |
| dequeue | write report (2, 0) beats lunch (2, 2) | write report |
| dequeue | lunch removed | lunch |

**Time complexity:** O(log n) for `enqueue` and `dequeue`, O(1) for `peek`, `size` and `isEmpty`, where n is the number of waiting items.

**Space complexity:** O(n) for the stored entries.

**Edge cases:** An empty queue returns `undefined` from `dequeue` and `peek`. Equal priorities keep arrival order because of the counter.

**Additional test:** Items `0` and `''` are returned correctly (asserted above).

### Solution 27: Alphabetical Waiting List

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function alphabeticalNames(names) {
  const heap = new Heap((a, b) => {
    const first = a.toLowerCase();
    const second = b.toLowerCase();
    if (first < second) {
      return -1;
    }
    if (first > second) {
      return 1;
    }
    return 0;
  });
  for (const name of names) {
    heap.push(name);
  }
  const result = [];
  while (!heap.isEmpty()) {
    result.push(heap.pop());
  }
  return result;
}

assert.deepEqual(alphabeticalNames(['bob', 'Alice', 'carol']), ['Alice', 'bob', 'carol']);
assert.deepEqual(alphabeticalNames(['Zed', 'amy', 'Bea']), ['amy', 'Bea', 'Zed']);
assert.deepEqual(alphabeticalNames([]), []);
assert.deepEqual(alphabeticalNames(['delta', 'Charlie', 'alpha', 'Bravo']), ['alpha', 'Bravo', 'Charlie', 'delta']); // additional test
assert.deepEqual(alphabeticalNames(['ab', 'a']), ['a', 'ab']); // a shorter prefix comes first
console.log('Solution 27: all tests passed');
```

**Approach:** `a - b` on strings gives `NaN`, and `a < b` gives a boolean, which a heap cannot use. So the comparator makes both names lower case, compares them with `<` and `>`, and returns `-1`, `1` or `0` itself. Lower-casing happens only inside the comparison, so each name keeps its original spelling in the heap and in the result.

**Dry run:** `['bob', 'Alice', 'carol']`:

| Step | Heap array | Result so far |
|---|---|---|
| push bob | `[bob]` | `[]` |
| push Alice | `[Alice, bob]` (alice < bob) | `[]` |
| push carol | `[Alice, bob, carol]` | `[]` |
| pop | `[bob, carol]` | `[Alice]` |
| pop | `[carol]` | `[Alice, bob]` |
| pop | `[]` | `[Alice, bob, carol]` |

**Time complexity:** O(n log n) comparisons, where n is the number of names; each comparison reads up to the length of the names being compared.

**Space complexity:** O(n) for the heap and the result.

**Edge cases:** An empty list returns `[]`. A prefix (`'a'` before `'ab'`) comes first. Two names that differ only in case would compare as equal and could come out in either order, which is why the problem rules them out.

**Additional test:** Mixed-case words come out in alphabetical order (asserted above).

### Solution 28: Serve One Per Round

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function serveOnePerRound(rounds) {
  const waiting = new Heap((a, b) => a.priority - b.priority);
  const served = [];
  for (const arrivals of rounds) {
    for (const request of arrivals) {
      waiting.push(request);
    }
    if (!waiting.isEmpty()) {
      served.push(waiting.pop().name);
    }
  }
  while (!waiting.isEmpty()) {
    served.push(waiting.pop().name);
  }
  return served;
}

assert.deepEqual(
  serveOnePerRound([
    [{ name: 'A', priority: 3 }, { name: 'B', priority: 2 }],
    [{ name: 'C', priority: 1 }],
    [],
  ]),
  ['B', 'C', 'A'],
);
assert.deepEqual(serveOnePerRound([]), []);
assert.deepEqual(serveOnePerRound([[], [], []]), []); // rounds with nobody waiting serve nobody
assert.deepEqual(
  serveOnePerRound([[{ name: 'A', priority: 1 }, { name: 'B', priority: 2 }, { name: 'C', priority: 3 }]]),
  ['A', 'B', 'C'], // additional test: the leftovers are served after the last round
);
console.log('Solution 28: all tests passed');
```

**Approach:** The heap is the waiting room, and it must live across all the rounds, so it is created once outside the loop. Each round does two things in a fixed order: let everyone arrive (push), then serve one (pop). After the rounds, the same pop loop empties the room. A request that arrives in a later round can be more urgent than one already waiting, and the heap puts it on top without any re-sorting.

**Dry run:** the first example:

| Round | Arrivals | Waiting after pushes (by priority) | Served this round |
|---|---|---|---|
| 1 | A (3), B (2) | B (2), A (3) | B |
| 2 | C (1) | C (1), A (3) | C |
| 3 | none | A (3) | A |
| after the rounds | | empty | nothing more |

**Time complexity:** O(n log n), where n is the total number of requests: each is pushed and popped once.

**Space complexity:** O(n) for the heap in the worst case, plus the answer.

**Edge cases:** No rounds returns `[]`. Empty rounds with an empty heap serve nobody. Leftover requests are served after the last round.

**Additional test:** One round with three requests serves `A` in the round and then `B`, `C` afterwards (asserted above).

### Solution 29: Searching a Heap Is Slow

```js
const assert = require('node:assert/strict');

function searchMinHeap(items, target) {
  const pruned = [];
  let inspected = 0;
  for (let index = 0; index < items.length; index += 1) {
    const parent = Math.floor((index - 1) / 2);
    if (index > 0 && pruned[parent]) {
      pruned[index] = true; // below a pruned item: skipped, never inspected
      continue;
    }
    inspected += 1;
    if (items[index] === target) {
      return { found: true, inspected: inspected };
    }
    pruned[index] = items[index] > target; // everything below a larger item is larger still
  }
  return { found: false, inspected: inspected };
}

const heap = [1, 3, 2, 7, 4, 5, 6];
assert.deepEqual(searchMinHeap(heap, 4), { found: true, inspected: 5 });
assert.deepEqual(searchMinHeap(heap, 0), { found: false, inspected: 1 });
assert.deepEqual(searchMinHeap(heap, 10), { found: false, inspected: 7 });
assert.deepEqual(searchMinHeap([], 3), { found: false, inspected: 0 });
assert.deepEqual(searchMinHeap(heap, 3), { found: true, inspected: 2 });
const levels = [];
for (let value = 1; value <= 15; value += 1) {
  levels.push(value); // additional test: 1..15 is a valid heap, and the last item needs every look
}
assert.deepEqual(searchMinHeap(levels, 15), { found: true, inspected: 15 });
console.log('Solution 29: all tests passed');
```

**Approach:** If an item is larger than the target, every item below it is at least as large, so none of them can equal the target: we mark it pruned. A child of a pruned item is also marked pruned and skipped without counting. We scan the array in index order, so a parent is always handled before its children. When nothing is pruned (for example the target is bigger than everything) all n items are inspected. A heap therefore has no O(log n) search; a BST does.

**Dry run:** `searchMinHeap([1, 3, 2, 7, 4, 5, 6], 4)`:

| `index` | Value | Parent pruned? | `inspected` | Action |
|---|---|---|---|---|
| 0 | 1 | (root) | 1 | 1 > 4 is false |
| 1 | 3 | false | 2 | not larger |
| 2 | 2 | false | 3 | not larger |
| 3 | 7 | false | 4 | 7 > 4: mark pruned |
| 4 | 4 | false | 5 | equals the target: return |

**Time complexity:** O(n) in the worst case, where n is the number of items, because the target may be absent or deep in the tree and nothing gets pruned.

**Space complexity:** O(n) for the `pruned` list.

**Edge cases:** An empty heap returns `{ found: false, inspected: 0 }`. A target below the root prunes everything after one look. Duplicates of the target are found at the first one in index order.

**Additional test:** In `[1, ..., 15]` the target `15` is the last item and needs all 15 looks (asserted above); a balanced BST of 15 values needs at most 4.

### Solution 30: The Largest Hides in a Leaf

```js
const assert = require('node:assert/strict');

function largestInMinHeap(items) {
  if (items.length === 0) {
    return { largest: undefined, checked: 0 };
  }
  const firstLeaf = Math.floor(items.length / 2); // every index from here on has no children
  let largest = items[firstLeaf];
  let checked = 1;
  for (let index = firstLeaf + 1; index < items.length; index += 1) {
    checked += 1;
    if (items[index] > largest) {
      largest = items[index];
    }
  }
  return { largest: largest, checked: checked };
}

assert.deepEqual(largestInMinHeap([1, 3, 2, 7, 4, 5, 6]), { largest: 7, checked: 4 });
assert.deepEqual(largestInMinHeap([5]), { largest: 5, checked: 1 });
assert.deepEqual(largestInMinHeap([]), { largest: undefined, checked: 0 });
assert.deepEqual(largestInMinHeap([1, 2]), { largest: 2, checked: 1 });
const bigger = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]; // additional test: agrees with a full scan
assert.equal(largestInMinHeap(bigger).largest, 10);
assert.equal(largestInMinHeap(bigger).checked, 5);
console.log('Solution 30: all tests passed');
```

**Approach:** Take any item that has a child. The child is at least as large, so this item is never strictly larger than every other item: the maximum is always found among the items without children, the **leaves**. The first leaf is the item after the last parent, at index `Math.floor(size / 2)`, and every later index is a leaf as well. So we scan only about half of the array.

**Dry run:** `[1, 3, 2, 7, 4, 5, 6]` (size 7):

| Step | `index` | Value | `largest` | `checked` |
|---|---|---|---|---|
| start | 3 (`Math.floor(7 / 2)`) | 7 | 7 | 1 |
| trip 1 | 4 | 4 | 7 | 2 |
| trip 2 | 5 | 5 | 7 | 3 |
| trip 3 | 6 | 6 | 7 | 4 |

**Time complexity:** O(n) where n is the number of items: about n / 2 items are checked, which is still linear. (Without the leaf idea you would check all n.)

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty heap returns `undefined` and `0`. A one-item heap's only item is a leaf. With two items the root has a child, so only the second item is a leaf.

**Additional test:** For ten items the leaves are indexes 5 to 9, so `checked` is 5 and the largest is 10 (asserted above).

### Solution 31: Heapify in Place

```js
const assert = require('node:assert/strict');

function heapifyMin(items) {
  for (let start = Math.floor(items.length / 2) - 1; start >= 0; start -= 1) {
    let parent = start;
    while (2 * parent + 1 < items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let smaller = left;
      if (right < items.length && items[right] < items[left]) {
        smaller = right;
      }
      if (items[parent] <= items[smaller]) {
        break;
      }
      const saved = items[parent];
      items[parent] = items[smaller];
      items[smaller] = saved;
      parent = smaller;
    }
  }
  return items;
}

function isMinHeap(items) {
  for (let index = 1; index < items.length; index += 1) {
    if (items[index] < items[Math.floor((index - 1) / 2)]) {
      return false;
    }
  }
  return true;
}

assert.deepEqual(heapifyMin([8, 5, 6, 2, 1, 7]), [1, 2, 6, 8, 5, 7]);
assert.deepEqual(heapifyMin([5, 4, 3, 2, 1]), [1, 2, 3, 5, 4]);
assert.deepEqual(heapifyMin([]), []);
assert.deepEqual(heapifyMin([4]), [4]);

let seed = 42; // additional test: pseudo-random data keeps the same items and becomes a valid heap
const data = [];
for (let count = 0; count < 200; count += 1) {
  seed = (seed * 16807) % 2147483647;
  data.push(seed % 50);
}
const sortedBefore = data.slice().sort((a, b) => a - b);
heapifyMin(data);
assert.equal(isMinHeap(data), true);
assert.deepEqual(data.slice().sort((a, b) => a - b), sortedBefore);
console.log('Solution 31: all tests passed');
```

**Approach:** Start at the last parent and go backwards. When we reach an index, both of its subtrees are already valid heaps (we repaired everything after it), so only the item itself may be out of place, and one sift down puts it right. Leaves are heaps of size one, so we skip them. Most items sit near the bottom, where sifting is short, which is why the total is O(n).

**Dry run:** `heapifyMin([8, 5, 6, 2, 1, 7])` (6 items, so the last parent is index 2):

| `start` | Item | Smaller child | Action | `items` after |
|---|---|---|---|---|
| 2 | 6 | index 5 (value 7) | 6 <= 7: stop | `[8, 5, 6, 2, 1, 7]` |
| 1 | 5 | index 4 (value 1) | 5 > 1: swap; the item reaches a leaf | `[8, 1, 6, 2, 5, 7]` |
| 0 | 8 | index 1 (value 1) | 8 > 1: swap | `[1, 8, 6, 2, 5, 7]` |
| 0, continued | 8 at index 1 | index 3 (value 2) | 8 > 2: swap; reaches a leaf | `[1, 2, 6, 8, 5, 7]` |

**Time complexity:** O(n), where n is the number of items.

**Space complexity:** O(1) auxiliary: the array is rearranged in place.

**Edge cases:** Empty and one-item arrays skip the loop (the start index is below 0). An array that is already a heap makes no swaps.

**Additional test:** 200 pseudo-random numbers end as a valid min-heap with the same items (asserted above).

### Solution 32: Heapify vs Many Pushes

```js
const assert = require('node:assert/strict');

function countPushBuildSwaps(numbers) {
  const heap = [];
  let swaps = 0;
  for (const number of numbers) {
    heap.push(number);
    let child = heap.length - 1;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (heap[child] >= heap[parent]) {
        break;
      }
      const saved = heap[child];
      heap[child] = heap[parent];
      heap[parent] = saved;
      swaps += 1;
      child = parent;
    }
  }
  return swaps;
}

function countHeapifySwaps(numbers) {
  const items = numbers.slice(); // do not change the input
  let swaps = 0;
  for (let start = Math.floor(items.length / 2) - 1; start >= 0; start -= 1) {
    let parent = start;
    while (2 * parent + 1 < items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let smaller = left;
      if (right < items.length && items[right] < items[left]) {
        smaller = right;
      }
      if (items[parent] <= items[smaller]) {
        break;
      }
      const saved = items[parent];
      items[parent] = items[smaller];
      items[smaller] = saved;
      swaps += 1;
      parent = smaller;
    }
  }
  return swaps;
}

function compareBuildCosts(numbers) {
  return { pushSwaps: countPushBuildSwaps(numbers), heapifySwaps: countHeapifySwaps(numbers) };
}

assert.deepEqual(compareBuildCosts([5, 4, 3, 2, 1]), { pushSwaps: 6, heapifySwaps: 3 });
assert.deepEqual(compareBuildCosts([9, 8, 7, 6, 5, 4, 3, 2, 1]), { pushSwaps: 16, heapifySwaps: 7 });
assert.deepEqual(compareBuildCosts([1, 2, 3, 4, 5]), { pushSwaps: 0, heapifySwaps: 0 });
assert.deepEqual(compareBuildCosts([]), { pushSwaps: 0, heapifySwaps: 0 });
const descending = [];
for (let value = 100; value >= 1; value -= 1) {
  descending.push(value);
}
const costs = compareBuildCosts(descending); // additional test: the gap grows with n
assert.equal(costs.pushSwaps, 480);
assert.equal(costs.heapifySwaps, 96);
console.log('Solution 32: all tests passed');
```

**Approach:** Two small builders each keep a swap counter, and `compareBuildCosts` runs both on the same numbers. Pushing is the Problem 17 loop; heapify is the Problem 31 loop on a copy, so the input is never changed. For descending numbers every pushed item is a new minimum and climbs all the way to the top, so pushing costs about n log n swaps, while heapify costs under n swaps.

**Dry run:** `[5, 4, 3, 2, 1]`:

| Builder | Steps | Swaps |
|---|---|---|
| pushes | push 5: 0; push 4: 1 (`[4, 5]`); push 3: 1 (`[3, 5, 4]`); push 2: 2 (`[2, 3, 4, 5]`); push 1: 2 (`[1, 2, 4, 5, 3]`) | 6 |
| heapify | last parent is index 1: `4` swaps with `1` (`[5, 1, 3, 2, 4]`); index 0: `5` swaps with `1`, then with `2` (`[1, 2, 3, 5, 4]`) | 3 |

**Time complexity:** O(n log n) for the push builder and O(n) for the heapify builder, where n is the number of numbers.

**Space complexity:** O(n) auxiliary for the push heap and for the copy.

**Edge cases:** Empty input gives zeros. Ascending input gives zeros for both builders. Descending input is the worst case for pushing.

**Additional test:** For 100 descending numbers the counts are 480 and 96 (asserted above), about five times apart, and the gap keeps growing with n.

### Solution 33: In-Place Heap Sort

```js
const assert = require('node:assert/strict');

function swap(items, i, j) {
  const saved = items[i];
  items[i] = items[j];
  items[j] = saved;
}

// Push the item at `start` down inside the first `end` slots of a max-heap.
function siftDownMax(items, start, end) {
  let parent = start;
  while (2 * parent + 1 < end) {
    const left = 2 * parent + 1;
    const right = left + 1;
    let bigger = left;
    if (right < end && items[right] > items[left]) {
      bigger = right;
    }
    if (items[bigger] <= items[parent]) {
      break;
    }
    swap(items, parent, bigger);
    parent = bigger;
  }
}

function heapSortAscending(items) {
  for (let start = Math.floor(items.length / 2) - 1; start >= 0; start -= 1) {
    siftDownMax(items, start, items.length); // heapify into a max-heap
  }
  for (let end = items.length - 1; end > 0; end -= 1) {
    swap(items, 0, end); // the largest item reaches its final slot
    siftDownMax(items, 0, end); // repair the shorter heap
  }
  return items;
}

assert.deepEqual(heapSortAscending([6, 2, 9, 4, 7]), [2, 4, 6, 7, 9]);
assert.deepEqual(heapSortAscending([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3]);
assert.deepEqual(heapSortAscending([]), []);
assert.deepEqual(heapSortAscending([1]), [1]);

let seed = 7; // additional test: 300 pseudo-random numbers agree with the built-in sort
const data = [];
for (let count = 0; count < 300; count += 1) {
  seed = (seed * 16807) % 2147483647;
  data.push((seed % 1000) - 500);
}
assert.deepEqual(heapSortAscending(data.slice()), data.slice().sort((a, b) => a - b));
console.log('Solution 33: all tests passed');
```

**Approach:** A max-heap keeps the largest item at index 0. Swapping it with the last heap slot puts it in its final position, and the heap becomes one slot shorter: the sorted part grows from the right while the heap shrinks on the left. `siftDownMax` takes an `end` so that it never looks at the sorted part. The built-in `sort` appears only in the test, as a trusted answer to compare with.

**Dry run:** `heapSortAscending([6, 2, 9, 4, 7])`:

| Phase | `end` | After the swap | After the sift down |
|---|---|---|---|
| heapify | | | `[9, 7, 6, 4, 2]` |
| sort | 4 | `[2, 7, 6, 4, 9]` | `[7, 4, 6, 2, 9]` |
| sort | 3 | `[2, 4, 6, 7, 9]` | `[6, 4, 2, 7, 9]` |
| sort | 2 | `[2, 4, 6, 7, 9]` | `[4, 2, 6, 7, 9]` |
| sort | 1 | `[2, 4, 6, 7, 9]` | `[2, 4, 6, 7, 9]` |

**Time complexity:** O(n log n), where n is the number of items: heapify is O(n), then n - 1 sift downs of O(log n) each. This holds for every input order.

**Space complexity:** O(1) auxiliary: everything happens inside the array.

**Edge cases:** Empty and one-item arrays do nothing. Duplicates sort correctly. Heap sort is not stable, which only matters for records with equal keys (Problem 34).

**Additional test:** 300 pseudo-random numbers match the built-in sort (asserted above).

### Solution 34: Heap Sort by a Key

```js
const assert = require('node:assert/strict');

function heapSortRecords(records, compare) {
  function swap(i, j) {
    const saved = records[i];
    records[i] = records[j];
    records[j] = saved;
  }

  // The item that comes LAST in the final order belongs on top of this heap.
  function siftDown(start, end) {
    let parent = start;
    while (2 * parent + 1 < end) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let later = left;
      if (right < end && compare(records[right], records[left]) > 0) {
        later = right;
      }
      if (compare(records[later], records[parent]) <= 0) {
        break;
      }
      swap(parent, later);
      parent = later;
    }
  }

  for (let start = Math.floor(records.length / 2) - 1; start >= 0; start -= 1) {
    siftDown(start, records.length);
  }
  for (let end = records.length - 1; end > 0; end -= 1) {
    swap(0, end);
    siftDown(0, end);
  }
  return records;
}

const byAge = (a, b) => a.age - b.age;
const people = [{ name: 'Cy', age: 30 }, { name: 'Al', age: 25 }, { name: 'Bo', age: 35 }];
assert.deepEqual(heapSortRecords(people, byAge).map((person) => person.name), ['Al', 'Cy', 'Bo']);
assert.deepEqual(heapSortRecords([], byAge), []);

const wordsByLength = ['pear', 'fig', 'banana', 'kiwi', 'plum', 'apple'];
const sortedWords = heapSortRecords(wordsByLength, (a, b) => a.length - b.length);
assert.deepEqual(sortedWords.map((word) => word.length), [3, 4, 4, 4, 5, 6]); // only the keys are checked

const equalKeys = [{ key: 1, label: 'a' }, { key: 1, label: 'b' }, { key: 1, label: 'c' }];
heapSortRecords(equalKeys, (a, b) => a.key - b.key);
// additional test: heap sort is not stable, so equal keys can be reordered
assert.deepEqual(equalKeys.map((record) => record.label), ['b', 'c', 'a']);
console.log('Solution 34: all tests passed');
```

**Approach:** This is Problem 33 with the numeric comparisons replaced by `compare`. The heap keeps the item that comes **last** in the final order on top, so each comparison asks "does this child come later than its parent?", which is `compare(child, parent) > 0`. The top is swapped to the end and the heap shrinks. The two helper functions live inside so that they can see `records` and `compare`.

**Dry run:** `Cy 30, Al 25, Bo 35` (by age):

| Phase | `end` | Array of ages after |
|---|---|---|
| heapify (parent 0: children 25 and 35; the later one, 35, beats 30) | | `[35, 25, 30]` |
| sort | 2 | swap: `[30, 25, 35]`; sift down: 25 is not later than 30, stop |
| sort | 1 | swap: `[25, 30, 35]`; the heap has one item |

**Time complexity:** O(n log n) comparisons, where n is the number of records, assuming `compare` is O(1).

**Space complexity:** O(1) auxiliary: the helper functions use a few variables and no recursion.

**Edge cases:** An empty array is returned as it is. Equal keys can swap places: three records with the same key come out as `b, c, a` here, so heap sort is **not stable**. If you need stability, add the original position as a second key.

**Additional test:** The equal-key example above shows the instability on purpose (asserted above).

### Solution 35: Merge Two Heaps

```js
const assert = require('node:assert/strict');

function mergeHeapArrays(firstHeap, secondHeap) {
  const joined = firstHeap.concat(secondHeap); // a new array; the inputs stay untouched
  for (let start = Math.floor(joined.length / 2) - 1; start >= 0; start -= 1) {
    let parent = start;
    while (2 * parent + 1 < joined.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let smaller = left;
      if (right < joined.length && joined[right] < joined[left]) {
        smaller = right;
      }
      if (joined[parent] <= joined[smaller]) {
        break;
      }
      const saved = joined[parent];
      joined[parent] = joined[smaller];
      joined[smaller] = saved;
      parent = smaller;
    }
  }
  return joined;
}

assert.deepEqual(mergeHeapArrays([1, 3, 2], [0, 5, 4]), [0, 1, 2, 3, 5, 4]);
assert.deepEqual(mergeHeapArrays([], [1, 2]), [1, 2]);
assert.deepEqual(mergeHeapArrays([2], [1]), [1, 2]);
assert.deepEqual(mergeHeapArrays([], []), []);
const first = [1, 3, 2];
const second = [0, 5, 4];
mergeHeapArrays(first, second); // additional test: the inputs are not changed
assert.deepEqual(first, [1, 3, 2]);
assert.deepEqual(second, [0, 5, 4]);
console.log('Solution 35: all tests passed');
```

**Approach:** Two valid heaps joined end to end are not a valid heap, because the second array's items sit below the wrong parents. But the joined array still has the shape of a complete tree, so heapify (sift down from the last parent to the root) repairs it in O(n + m). Popping one heap into the other would cost O(m log(n + m)), so joining first is cheaper. `concat` creates the new array, so both inputs survive.

**Dry run:** `mergeHeapArrays([1, 3, 2], [0, 5, 4])`:

| Step | `start` | Item | Action | `joined` |
|---|---|---|---|---|
| join | | | | `[1, 3, 2, 0, 5, 4]` |
| 1 | 2 | 2 | child 4 is larger: stop | `[1, 3, 2, 0, 5, 4]` |
| 2 | 1 | 3 | children 0 and 5: swap with 0 | `[1, 0, 2, 3, 5, 4]` |
| 3 | 0 | 1 | children 0 and 2: swap with 0; then children 3 and 5 are larger: stop | `[0, 1, 2, 3, 5, 4]` |

**Time complexity:** O(n + m), where n and m are the sizes of the two heaps: one copy and one heapify.

**Space complexity:** O(n + m) for the new array.

**Edge cases:** Two empty heaps give `[]`. One empty heap gives a copy of the other, unchanged.

**Additional test:** The input arrays are the same after the call (asserted above).

### Solution 36: Kth Largest with a Small Heap

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function kthLargestWithPeak(numbers, k) {
  const keep = new Heap(); // a min-heap holding the k largest numbers seen so far
  let peakSize = 0;
  for (const number of numbers) {
    if (keep.size() < k) {
      keep.push(number);
    } else if (number > keep.peek()) {
      keep.pop(); // the weakest of the k leaves before the newcomer joins
      keep.push(number);
    }
    if (keep.size() > peakSize) {
      peakSize = keep.size();
    }
  }
  return { value: keep.peek(), peakSize: peakSize };
}

assert.deepEqual(kthLargestWithPeak([3, 2, 1, 5, 6, 4], 2), { value: 5, peakSize: 2 });
assert.deepEqual(kthLargestWithPeak([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), { value: 4, peakSize: 4 });
assert.deepEqual(kthLargestWithPeak([7], 1), { value: 7, peakSize: 1 });
assert.deepEqual(kthLargestWithPeak([5, 5, 5], 3), { value: 5, peakSize: 3 });

let seed = 99; // additional test: 500 pseudo-random numbers agree with sorting, and the heap stays at k
const data = [];
for (let count = 0; count < 500; count += 1) {
  seed = (seed * 16807) % 2147483647;
  data.push(seed % 100);
}
const descending = data.slice().sort((a, b) => b - a);
const result = kthLargestWithPeak(data, 10);
assert.equal(result.value, descending[9]);
assert.equal(result.peakSize, 10);
console.log('Solution 36: all tests passed');
```

**Approach:** The heap holds the k largest numbers seen so far. Its top is the smallest of those k, so a new number can only matter if it beats the top. When it does, the top is the one to drop: we pop it **before** pushing the newcomer, so the heap never holds more than k items. After the last number, the top of the heap is the k-th largest overall. Duplicates are separate items, so two 5s count twice.

**Dry run:** `kthLargestWithPeak([3, 2, 1, 5, 6, 4], 2)`:

| Number | `size() < 2`? | `number > peek()`? | Heap after (sorted view) | `peakSize` |
|---|---|---|---|---|
| 3 | yes | | 3 | 1 |
| 2 | yes | | 2, 3 | 2 |
| 1 | no | 1 > 2: no | 2, 3 | 2 |
| 5 | no | 5 > 2: yes, pop 2 and push 5 | 3, 5 | 2 |
| 6 | no | 6 > 3: yes, pop 3 and push 6 | 5, 6 | 2 |
| 4 | no | 4 > 5: no | 5, 6 | 2 |

The top is `5`, the 2nd largest.

**Time complexity:** O(n log k), where n is the number of numbers: each number costs at most one pop and one push on a heap of size k. Sorting would cost O(n log n).

**Space complexity:** O(k) for the heap.

**Edge cases:** With `k` equal to the length, the heap keeps everything and the top is the minimum. With `k = 1` the heap holds just the maximum.

**Additional test:** For 500 pseudo-random numbers the 10th largest matches a full sort and the heap never exceeded 10 items (asserted above).

### Solution 37: Closest Points to the Origin

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function squaredDistance(point) {
  return point[0] * point[0] + point[1] * point[1];
}

function kClosestPoints(points, k) {
  // A max-heap on distance: the farthest of the kept points is on top, ready to be thrown out.
  const heap = new Heap((a, b) => squaredDistance(b) - squaredDistance(a));
  for (const point of points) {
    heap.push(point);
    if (heap.size() > k) {
      heap.pop();
    }
  }
  const farthestFirst = [];
  while (!heap.isEmpty()) {
    farthestFirst.push(heap.pop());
  }
  return farthestFirst.reverse();
}

assert.deepEqual(kClosestPoints([[1, 3], [-2, 2], [5, 8], [0, 1]], 2), [[0, 1], [-2, 2]]);
assert.deepEqual(kClosestPoints([[3, 3], [1, 1]], 5), [[1, 1], [3, 3]]);
assert.deepEqual(kClosestPoints([], 3), []);
assert.deepEqual(kClosestPoints([[2, 2]], 1), [[2, 2]]);
assert.deepEqual(kClosestPoints([[3, 4], [0, 2], [-1, 0], [6, 8]], 3), [[-1, 0], [0, 2], [3, 4]]); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** To keep the **closest** k points we need to throw away the **farthest** one whenever the heap is too big, so the farthest must be on top: a max-heap on distance. The comparator puts the point with the bigger squared distance above. Popping the finished heap gives the kept points farthest first, so we reverse that list to get closest first. Squared distances give the same order as real distances, with no square roots.

**Dry run:** `[[1, 3], [-2, 2], [5, 8], [0, 1]]`, `k = 2` (squared distances 10, 8, 89, 1):

| Point added | Heap by distance (farthest first) | Action |
|---|---|---|
| `[1, 3]` (10) | 10 | size 1 |
| `[-2, 2]` (8) | 10, 8 | size 2 |
| `[5, 8]` (89) | 89, 10, 8 | size 3 > 2: pop 89 |
| `[0, 1]` (1) | 10, 8, 1 | size 3 > 2: pop 10 |

The heap now holds distances 8 and 1; popping gives 8 then 1, and reversing gives `[[0, 1], [-2, 2]]`.

**Time complexity:** O(n log k) for the heap work, where n is the number of points, plus O(k log k) to drain it.

**Space complexity:** O(k) for the heap and the answer.

**Edge cases:** `k` larger than the number of points returns every point, sorted. An empty list returns `[]`.

**Additional test:** Three of four points are returned, closest first (asserted above).

### Solution 38: Kth Largest in a Stream

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

class KthLargestTracker {
  constructor(k, initialNumbers) {
    this.k = k;
    this.heap = new Heap(); // a min-heap of the k largest numbers seen so far
    for (const number of initialNumbers) {
      this.add(number);
    }
  }

  add(value) {
    if (this.heap.size() < this.k) {
      this.heap.push(value);
    } else if (value > this.heap.peek()) {
      this.heap.pop();
      this.heap.push(value);
    }
    return this.heap.size() === this.k ? this.heap.peek() : undefined;
  }
}

const tracker = new KthLargestTracker(3, [4, 5, 8, 2]);
assert.equal(tracker.add(3), 4);
assert.equal(tracker.add(5), 5);
assert.equal(tracker.add(10), 5);
assert.equal(tracker.add(9), 8);
assert.equal(tracker.add(4), 8);
assert.equal(new KthLargestTracker(3, [1]).add(2), undefined);
assert.equal(new KthLargestTracker(1, []).add(5), 5); // additional test: k = 1 tracks the maximum
const maximum = new KthLargestTracker(1, [3]);
assert.equal(maximum.add(1), 3);
assert.equal(maximum.add(7), 7);
console.log('Solution 38: all tests passed');
```

**Approach:** The class keeps one min-heap alive between calls. The heap holds the k largest numbers so far, so its top is the k-th largest. A new number is pushed while the heap is not full; after that it replaces the top only if it is larger. The starting numbers go through the same `add`, so there is one code path. Until k numbers have been seen there is no k-th largest, so we return `undefined`.

**Dry run:** `new KthLargestTracker(3, [4, 5, 8, 2])`, then `add(3)`, `add(5)`, `add(10)`:

| Step | Heap content (sorted view) | Returned |
|---|---|---|
| start with 4, 5, 8 | 4, 5, 8 | |
| start with 2 | 2 > 4? no: unchanged | |
| `add(3)` | 3 > 4? no: 4, 5, 8 | 4 |
| `add(5)` | 5 > 4: pop 4, push 5: 5, 5, 8 | 5 |
| `add(10)` | 10 > 5: pop 5, push 10: 5, 8, 10 | 5 |

**Time complexity:** O(log k) per `add`, where k is the tracked rank. The constructor costs O(m log k) for m starting numbers.

**Space complexity:** O(k) for the heap.

**Edge cases:** Fewer than k numbers so far returns `undefined`. With `k = 1` the answer is the maximum. A number smaller than the current k-th largest changes nothing.

**Additional test:** `new KthLargestTracker(1, []).add(5)` is `5`, and a tracker for the maximum follows `3, 1, 7` correctly (asserted above).

### Solution 39: Smash the Heaviest Stones

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function lastStoneWeight(stones) {
  const heap = new Heap((a, b) => b - a); // the heaviest stone on top
  for (const stone of stones) {
    heap.push(stone);
  }
  while (heap.size() > 1) {
    const first = heap.pop();
    const second = heap.pop();
    if (first !== second) {
      heap.push(first - second); // the survivor keeps the difference
    }
  }
  return heap.isEmpty() ? 0 : heap.peek();
}

assert.equal(lastStoneWeight([2, 7, 4, 1, 8, 1]), 1);
assert.equal(lastStoneWeight([3, 3]), 0);
assert.equal(lastStoneWeight([]), 0);
assert.equal(lastStoneWeight([1]), 1);
assert.equal(lastStoneWeight([9, 3, 2, 10]), 0); // additional test: 10 & 9 -> 1, 3 & 2 -> 1, 1 & 1 -> 0
console.log('Solution 39: all tests passed');
```

**Approach:** Every turn needs the two heaviest stones, and the new stone joins the pile before the next turn: exactly what a max-heap does well. Pop twice; if the weights differ, push the difference back. The loop ends when at most one stone remains, and we return its weight, or `0` for an empty pile.

**Dry run:** `[2, 7, 4, 1, 8, 1]` (the heap holds the stones; shown largest first):

| Turn | Popped | Pushed back | Heap now |
|---|---|---|---|
| start | | | 8, 7, 4, 2, 1, 1 |
| 1 | 8 and 7 | 1 | 4, 2, 1, 1, 1 |
| 2 | 4 and 2 | 2 | 2, 1, 1, 1 |
| 3 | 2 and 1 | 1 | 1, 1, 1 |
| 4 | 1 and 1 | nothing (equal) | 1 |

One stone of weight 1 is left.

**Time complexity:** O(n log n), where n is the number of stones: at most n turns, each with three heap operations.

**Space complexity:** O(n) for the heap.

**Edge cases:** An empty pile returns 0. One stone returns its weight. Two equal stones destroy each other.

**Additional test:** `[9, 3, 2, 10]` ends with 0 (asserted above).

### Solution 40: Sort an Almost Sorted Array

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function sortAlmostSorted(numbers, k) {
  const recent = new Heap(); // holds at most k + 1 numbers
  const result = [];
  for (const number of numbers) {
    recent.push(number);
    if (recent.size() > k) {
      result.push(recent.pop()); // the smallest of k + 1 numbers cannot belong later
    }
  }
  while (!recent.isEmpty()) {
    result.push(recent.pop());
  }
  return result;
}

assert.deepEqual(sortAlmostSorted([6, 5, 3, 2, 8, 10, 9], 3), [2, 3, 5, 6, 8, 9, 10]);
assert.deepEqual(sortAlmostSorted([2, 1], 1), [1, 2]);
assert.deepEqual(sortAlmostSorted([1, 2, 3], 0), [1, 2, 3]);
assert.deepEqual(sortAlmostSorted([], 2), []);

const blocks = []; // additional test: reverse every block of four numbers, so each moves at most 3 places
for (let start = 0; start < 200; start += 4) {
  blocks.push(start + 3, start + 2, start + 1, start);
}
const expected = [];
for (let value = 0; value < 200; value += 1) {
  expected.push(value);
}
assert.deepEqual(sortAlmostSorted(blocks, 3), expected);
console.log('Solution 40: all tests passed');
```

**Approach:** If every number is at most `k` places from its sorted position, then among any `k + 1` consecutive unsorted numbers the smallest is the next number of the answer: it cannot belong later than `k` places after where we are reading. So a min-heap over a window of `k + 1` numbers always has the next answer on top. We push each number, and as soon as the heap holds more than `k` we pop the smallest into the result. At the end of the input we drain the rest. The heap never holds more than `k + 1` numbers.

**Dry run:** `sortAlmostSorted([6, 5, 3, 2, 8, 10, 9], 3)`:

| Number read | Heap after the push (sorted view) | Size > 3? | Popped to the result |
|---|---|---|---|
| 6 | 6 | no | |
| 5 | 5, 6 | no | |
| 3 | 3, 5, 6 | no | |
| 2 | 2, 3, 5, 6 | yes | 2 |
| 8 | 3, 5, 6, 8 | yes | 3 |
| 10 | 5, 6, 8, 10 | yes | 5 |
| 9 | 6, 8, 9, 10 | yes | 6 |
| end | drain | | 8, 9, 10 |

**Time complexity:** O(n log k), where n is the number of numbers: each push and pop is on a heap of at most k + 1 items. A general sort is O(n log n).

**Space complexity:** O(k) for the heap, plus the result.

**Edge cases:** `k = 0` pops each number right after pushing it, so the array is copied. An array shorter than `k + 1` is simply drained at the end. The input must really be k-sorted; otherwise the result can be wrong.

**Additional test:** An array of reversed blocks of four (each number moves at most 3 places) sorts correctly with `k = 3` (asserted above).

### Solution 41: Merge Sorted Log Files

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function mergeLogs(servers) {
  const heap = new Heap((a, b) => {
    if (a.time !== b.time) {
      return a.time - b.time;
    }
    return a.server - b.server; // same time: the lower-numbered server first
  });
  for (let server = 0; server < servers.length; server += 1) {
    if (servers[server].length > 0) {
      const entry = servers[server][0];
      heap.push({ time: entry.time, message: entry.message, server: server, position: 0 });
    }
  }
  const merged = [];
  while (!heap.isEmpty()) {
    const current = heap.pop();
    merged.push(current.message);
    const nextPosition = current.position + 1;
    if (nextPosition < servers[current.server].length) {
      const entry = servers[current.server][nextPosition];
      heap.push({ time: entry.time, message: entry.message, server: current.server, position: nextPosition });
    }
  }
  return merged;
}

assert.deepEqual(
  mergeLogs([
    [{ time: 1, message: 'a1' }, { time: 5, message: 'a2' }],
    [{ time: 1, message: 'b1' }, { time: 3, message: 'b2' }],
    [],
  ]),
  ['a1', 'b1', 'b2', 'a2'],
);
assert.deepEqual(mergeLogs([]), []);
assert.deepEqual(mergeLogs([[], []]), []);
assert.deepEqual(mergeLogs([[{ time: 4, message: 'only' }]]), ['only']);
assert.deepEqual(
  mergeLogs([
    [{ time: 2, message: 'x' }, { time: 2, message: 'y' }],
    [{ time: 2, message: 'z' }],
  ]),
  ['x', 'y', 'z'], // additional test: equal times follow the server order, and a server keeps its own order
);
console.log('Solution 41: all tests passed');
```

**Approach:** The next message overall is always the first not-yet-used entry of one of the logs, so the heap only needs **one candidate per log**. Each heap entry remembers its server and position; after popping it we push the same server's next entry. Comparing the server number when the times are equal gives the required tie rule, and since a server's entries are pushed one at a time, its own order is kept. The heap never holds more than one entry per server.

**Dry run:** the first example:

| Step | Heap holds (server: time) | Popped | Pushed next |
|---|---|---|---|
| start | 0: 1, 1: 1 | | |
| 1 | 0: 1, 1: 1 | `a1` (time 1, server 0) | server 0: time 5 |
| 2 | 1: 1, 0: 5 | `b1` | server 1: time 3 |
| 3 | 1: 3, 0: 5 | `b2` | none (log ends) |
| 4 | 0: 5 | `a2` | none |

The merged order is `a1, b1, b2, a2`.

**Time complexity:** O(n log s), where n is the total number of entries and s is the number of servers: the heap never holds more than s entries.

**Space complexity:** O(s) for the heap, plus the merged result.

**Edge cases:** No servers, or only empty logs, give `[]`. One log is copied in order. Equal times across servers use the server number.

**Additional test:** Entries with equal times come out as `x, y, z` (asserted above).

### Solution 42: K Smallest Pair Sums

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function kSmallestPairSums(first, second, k) {
  const sums = [];
  if (first.length === 0 || second.length === 0) {
    return sums;
  }
  const frontier = new Heap((a, b) => a.sum - b.sum);
  const seedRows = Math.min(k, first.length); // a later row cannot beat the first k rows' first pairs
  for (let row = 0; row < seedRows; row += 1) {
    frontier.push({ sum: first[row] + second[0], row: row, column: 0 });
  }
  while (sums.length < k && !frontier.isEmpty()) {
    const best = frontier.pop();
    sums.push(best.sum);
    const nextColumn = best.column + 1;
    if (nextColumn < second.length) {
      frontier.push({ sum: first[best.row] + second[nextColumn], row: best.row, column: nextColumn });
    }
  }
  return sums;
}

assert.deepEqual(kSmallestPairSums([1, 7, 11], [2, 4, 6], 3), [3, 5, 7]);
assert.deepEqual(kSmallestPairSums([1, 1, 2], [1, 2, 3], 3), [2, 2, 3]);
assert.deepEqual(kSmallestPairSums([1, 2], [3], 5), [4, 5]);
assert.deepEqual(kSmallestPairSums([], [1], 2), []);
assert.deepEqual(kSmallestPairSums([1, 2, 3], [], 2), []);

const rows = []; // additional test: compare with building every pair and sorting
const columns = [];
for (let value = 0; value < 30; value += 1) {
  rows.push(value * 3);
  columns.push(value * 5);
}
const everySum = [];
for (const a of rows) {
  for (const b of columns) {
    everySum.push(a + b);
  }
}
everySum.sort((a, b) => a - b);
assert.deepEqual(kSmallestPairSums(rows, columns, 40), everySum.slice(0, 40));
console.log('Solution 42: all tests passed');
```

**Approach:** Picture a table where row `i` holds `first[i] + second[j]` for every `j`; each row is ascending because `second` is. The smallest unused sum is always at the front of some row, so the heap holds one front entry per row, and popping an entry reveals its right-hand neighbour. We seed only the first `k` rows: the pairs `(0, 0)` to `(k - 1, 0)` are already `k` sums that are no larger than any pair in a later row. We never build the whole table.

**Dry run:** `kSmallestPairSums([1, 7, 11], [2, 4, 6], 3)`:

| Step | Heap holds (sum at row, column) | Popped | Pushed | `sums` |
|---|---|---|---|---|
| seed | 3 (0,0), 9 (1,0), 13 (2,0) | | | `[]` |
| 1 | 3, 9, 13 | 3 (0,0) | 5 (0,1) | `[3]` |
| 2 | 5, 9, 13 | 5 (0,1) | 7 (0,2) | `[3, 5]` |
| 3 | 7, 9, 13 | 7 (0,2) | none (row ends) | `[3, 5, 7]` |

**Time complexity:** O(k log k), where k is the number of requested sums: at most k rows are seeded and at most k pops happen.

**Space complexity:** O(k) for the heap and the answer.

**Edge cases:** An empty array gives `[]`. If `k` is larger than the number of pairs, all sums are returned. Equal sums from different pairs are separate entries.

**Additional test:** For two 30-item arrays the 40 smallest sums equal the first 40 of the sorted list of all 900 sums (asserted above).

### Solution 43: Running Median with Two Heaps

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function runningMedians(numbers) {
  const lower = new Heap((a, b) => b - a); // the smaller half: a max-heap
  const upper = new Heap(); // the larger half: a min-heap
  const medians = [];
  for (const number of numbers) {
    if (lower.isEmpty() || number <= lower.peek()) {
      lower.push(number);
    } else {
      upper.push(number);
    }
    if (lower.size() > upper.size() + 1) {
      upper.push(lower.pop());
    } else if (upper.size() > lower.size()) {
      lower.push(upper.pop());
    }
    if (lower.size() > upper.size()) {
      medians.push(lower.peek());
    } else {
      medians.push((lower.peek() + upper.peek()) / 2);
    }
  }
  return medians;
}

assert.deepEqual(runningMedians([2, 8, 4, 10, 6, 1]), [2, 5, 4, 6, 6, 5]);
assert.deepEqual(runningMedians([-1, -3]), [-1, -2]);
assert.deepEqual(runningMedians([]), []);
assert.deepEqual(runningMedians([7]), [7]);
assert.deepEqual(runningMedians([1, 1, 1]), [1, 1, 1]);

let seed = 5; // additional test: 120 pseudo-random numbers agree with sorting a prefix every time
const data = [];
for (let count = 0; count < 120; count += 1) {
  seed = (seed * 16807) % 2147483647;
  data.push((seed % 200) - 100);
}
const expected = [];
for (let length = 1; length <= data.length; length += 1) {
  const sorted = data.slice(0, length).sort((a, b) => a - b);
  const middle = Math.floor(length / 2);
  expected.push(length % 2 === 1 ? sorted[middle] : (sorted[middle - 1] + sorted[middle]) / 2);
}
assert.deepEqual(runningMedians(data), expected);
console.log('Solution 43: all tests passed');
```

**Approach:** Splitting the numbers into a smaller half and a larger half puts the median at the border between them, and each half exposes its border item on top: the **largest** of the lower half (a max-heap) and the **smallest** of the upper half (a min-heap). A new number goes to the half it belongs to, comparing it with `lower`'s top. Then one top moves across if the sizes drift: `lower` may be at most one item larger than `upper`, never smaller. With an odd count the median is `lower`'s top; with an even count it is the average of both tops.

**Dry run:** `runningMedians([2, 8, 4, 10, 6, 1])`:

| Number | Where it goes | `lower` after rebalancing | `upper` after rebalancing | Median |
|---|---|---|---|---|
| 2 | `lower` is empty: `lower` | 2 | | 2 |
| 8 | 8 > 2: `upper` | 2 | 8 | (2 + 8) / 2 = 5 |
| 4 | 4 > 2: `upper`; then `upper` is bigger, so its top 4 moves to `lower` | 2, 4 | 8 | 4 |
| 10 | 10 > 4: `upper` | 2, 4 | 8, 10 | (4 + 8) / 2 = 6 |
| 6 | 6 > 4: `upper`; then `upper` is bigger, so 6 moves to `lower` | 2, 4, 6 | 8, 10 | 6 |
| 1 | 1 <= 6: `lower`; then `lower` is too big, so its top 6 moves to `upper` | 1, 2, 4 | 6, 8, 10 | (4 + 6) / 2 = 5 |

**Time complexity:** O(n log n), where n is the number of numbers: each number costs O(log n) heap work and the median is read in O(1).

**Space complexity:** O(n) for the two heaps and the answer.

**Edge cases:** An empty input gives `[]`. One number is its own median. Duplicates may go to either half without harm. Averages of two integers can end in `.5`.

**Additional test:** For 120 pseudo-random numbers every running median equals the median of the sorted prefix (asserted above).

### Solution 44: Cancel a Waiting Task

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

class TaskScheduler {
  constructor() {
    this.heap = new Heap((a, b) => a.priority - b.priority);
    this.live = new Map(); // id -> ticket of the entry that is currently waiting
    this.nextTicket = 0;
  }

  add(id, priority) {
    const ticket = this.nextTicket;
    this.nextTicket += 1;
    this.live.set(id, ticket);
    this.heap.push({ id: id, priority: priority, ticket: ticket });
  }

  cancel(id) {
    return this.live.delete(id); // true when the id was waiting; the heap is not touched
  }

  next() {
    while (!this.heap.isEmpty()) {
      const entry = this.heap.pop();
      if (this.live.get(entry.id) === entry.ticket) {
        this.live.delete(entry.id);
        return entry.id;
      }
      // otherwise the entry is stale (cancelled or replaced): throw it away and look again
    }
    return undefined;
  }
}

const scheduler = new TaskScheduler();
scheduler.add('a', 3);
scheduler.add('b', 1);
scheduler.add('c', 2);
assert.equal(scheduler.cancel('b'), true);
assert.equal(scheduler.next(), 'c');
assert.equal(scheduler.next(), 'a');
assert.equal(scheduler.next(), undefined);
assert.equal(scheduler.cancel('a'), false);

scheduler.add('x', 1);
scheduler.cancel('x');
scheduler.add('x', 5);
scheduler.add('y', 2);
assert.equal(scheduler.next(), 'y');
assert.equal(scheduler.next(), 'x');

const empty = new TaskScheduler(); // additional test: cancelling twice, and an unknown id
empty.add('only', 1);
assert.equal(empty.cancel('only'), true);
assert.equal(empty.cancel('only'), false);
assert.equal(empty.cancel('never added'), false);
assert.equal(empty.next(), undefined);
console.log('Solution 44: all tests passed');
```

**Approach:** Removing an arbitrary item from a heap would need to know where it is. **Lazy deletion** avoids that: cancelling only forgets the task in `live`, and the stale entry stays in the heap until it reaches the top. Then `next()` checks the entry against `live` and throws it away if it does not match. The ticket makes the check exact: a task re-added after a cancel has a new ticket, so the old entry no longer matches, while the new one does. Each stale entry is popped at most once, so the extra work is paid for by the `add` that created it.

**Dry run:** the second example (`add x 1`, `cancel x`, `add x 5`, `add y 2`, then two `next()` calls):

| Step | Heap entries (id priority ticket) | `live` | Result |
|---|---|---|---|
| `add('x', 1)` | x 1 t0 | x: 0 | |
| `cancel('x')` | x 1 t0 (stays) | empty | `true` |
| `add('x', 5)` | x 1 t0, x 5 t1 | x: 1 | |
| `add('y', 2)` | x 1 t0, x 5 t1, y 2 t2 | x: 1, y: 2 | |
| `next()`: pop x 1 t0 | x 5 t1, y 2 t2 | x: 1, y: 2 | `live` holds x: 1, not 0: stale, discard |
| `next()` continues: pop y 2 t2 | x 5 t1 | x: 1 | matches: return `'y'` |
| `next()`: pop x 5 t1 | empty | empty | matches: return `'x'` |

**Time complexity:** `add` is O(log n), `cancel` is O(1), and `next` is O(log n) amortized (each stale entry is popped once), where n is the number of entries in the heap.

**Space complexity:** O(n): stale entries stay in the heap until they are popped.

**Edge cases:** Cancelling an unknown or already-served id returns `false`. `next()` on a scheduler with only cancelled tasks returns `undefined`. A cancelled and re-added id is not confused with its old entry.

**Additional test:** A second `cancel('only')` returns `false` and `next()` finds nothing (asserted above).

### Solution 45: Cooldown Between Repeats

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function minimumTimeWithCooldown(tasks, cooldown) {
  const counts = new Map();
  for (const task of tasks) {
    counts.set(task, (counts.get(task) || 0) + 1);
  }
  const ready = new Heap((a, b) => b - a); // runs left per letter, the biggest first
  for (const count of counts.values()) {
    ready.push(count);
  }
  const cooling = []; // { count, availableAt }, in the order they started cooling
  let time = 0;
  while (!ready.isEmpty() || cooling.length > 0) {
    time += 1;
    if (cooling.length > 0 && cooling[0].availableAt <= time) {
      ready.push(cooling.shift().count);
    }
    if (!ready.isEmpty()) {
      const remaining = ready.pop() - 1;
      if (remaining > 0) {
        cooling.push({ count: remaining, availableAt: time + cooldown + 1 });
      }
    }
    // if nothing was ready, this time unit stays idle
  }
  return time;
}

assert.equal(minimumTimeWithCooldown(['A', 'A', 'A', 'B', 'B', 'B'], 2), 8);
assert.equal(minimumTimeWithCooldown(['A', 'A', 'A', 'B', 'B', 'B'], 0), 6);
assert.equal(minimumTimeWithCooldown(['A', 'A', 'A', 'A', 'B'], 2), 10);
assert.equal(minimumTimeWithCooldown([], 3), 0);
assert.equal(minimumTimeWithCooldown(['A'], 5), 1);
assert.equal(minimumTimeWithCooldown(['A', 'B', 'C', 'D'], 3), 4); // additional test: different letters never wait
console.log('Solution 45: all tests passed');
```

**Approach:** At every time unit we want to run the letter with the most runs left that is allowed to run, because the most frequent letter is the one that causes the most idle time if we neglect it. A max-heap holds the counts of the letters that are allowed. After a run, a letter with runs left goes to the `cooling` queue with the time it becomes available again (`time + cooldown + 1`). Each time unit adds at most one entry, with a later time than the one before, so only the **oldest** entry can be ready: `cooling[0]` is the only one to check. If nothing is ready, the time unit is idle.

**Dry run:** `['A', 'A', 'A', 'B', 'B', 'B']`, `cooldown = 2` (counts `3, 3`):

| `time` | Back from cooling | Cooling after this unit (runs left, available at) | What happens |
|---|---|---|---|
| 1 | | (2, 4) | run a letter, 2 runs left |
| 2 | | (2, 4), (2, 5) | run the other letter, 2 runs left |
| 3 | none (4 > 3) | (2, 4), (2, 5) | nothing ready: idle |
| 4 | (2, 4) | (2, 5), (1, 7) | run, 1 run left |
| 5 | (2, 5) | (1, 7), (1, 8) | run, 1 run left |
| 6 | none (7 > 6) | (1, 7), (1, 8) | idle |
| 7 | (1, 7) | (1, 8) | run, finished |
| 8 | (1, 8) | | run, finished |

Both lists are empty, so the loop ends and the answer is 8.

**Time complexity:** O(T log k + n), where T is the answer (the number of time units), k is the number of different letters and n the number of tasks. T is at most about n * (cooldown + 1).

**Space complexity:** O(k) for the counts, the heap and the cooling queue.

**Edge cases:** An empty task list returns 0 (the loop never starts). A cooldown of 0 gives one unit per task. One letter repeated needs idle time in between.

**Additional test:** Four different letters need 4 units even with a cooldown of 3 (asserted above).

### Solution 46: Most Frequent Words with a Heap

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function topFrequentWords(words, k) {
  const counts = new Map();
  for (const word of words) {
    counts.set(word, (counts.get(word) || 0) + 1);
  }
  // The weakest kept word is on top: the lowest count, and among equal counts the alphabetically later word.
  const weakestOnTop = new Heap((a, b) => {
    if (a.count !== b.count) {
      return a.count - b.count;
    }
    if (a.word > b.word) {
      return -1;
    }
    if (a.word < b.word) {
      return 1;
    }
    return 0;
  });
  for (const word of counts.keys()) {
    weakestOnTop.push({ word: word, count: counts.get(word) });
    if (weakestOnTop.size() > k) {
      weakestOnTop.pop();
    }
  }
  const weakestFirst = [];
  while (!weakestOnTop.isEmpty()) {
    weakestFirst.push(weakestOnTop.pop().word);
  }
  return weakestFirst.reverse();
}

assert.deepEqual(topFrequentWords(['i', 'love', 'code', 'i', 'love', 'leetcode'], 2), ['i', 'love']);
const sentence = ['the', 'day', 'is', 'sunny', 'the', 'the', 'the', 'sunny', 'is', 'is'];
assert.deepEqual(topFrequentWords(sentence, 2), ['the', 'is']);
assert.deepEqual(topFrequentWords(sentence, 4), ['the', 'is', 'sunny', 'day']);
assert.deepEqual(topFrequentWords(['b', 'a'], 1), ['a']);
assert.deepEqual(topFrequentWords(['x', 'y', 'z', 'z'], 3), ['z', 'x', 'y']); // additional test: ties are alphabetical
console.log('Solution 46: all tests passed');
```

**Approach:** After counting, we keep the best `k` words in a heap that can throw away its **weakest** entry, so the weakest is on top. "Weakest" means the lowest count, and among equal counts the alphabetically later word, because the earlier word ranks higher. When the heap grows past `k`, the top is the word that leaves. The words come out weakest first, so one reverse gives best first. The comparator needs two steps and uses explicit `-1`, `1` and `0` for the text part.

**Dry run:** the sentence with `k = 2` (counts: the 4, day 1, is 3, sunny 2):

| Word pushed | Heap holds (weakest first) | Size > 2: pop the top |
|---|---|---|
| the (4) | the 4 | no |
| day (1) | day 1, the 4 | no |
| is (3) | day 1, is 3, the 4 | yes: pop `day` |
| sunny (2) | sunny 2, is 3, the 4 | yes: pop `sunny` |

The heap holds `is` and `the`; popping gives `is` then `the`, and reversing gives `['the', 'is']`.

**Time complexity:** O(n + m log k), where n is the number of words and m the number of different words: one pass to count, then m heap operations on at most k + 1 entries. (Comparing two words costs up to their length.)

**Space complexity:** O(m) for the counts, plus O(k) for the heap.

**Edge cases:** `k` equal to the number of different words returns every word in rank order. Ties are broken alphabetically. A single word returns itself.

**Additional test:** `x`, `y`, `z`, `z` give `z` first and then `x`, `y` alphabetically (asserted above).

### Solution 47: Reorganize a String

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function reorganizeString(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) || 0) + 1);
  }
  const heap = new Heap((a, b) => {
    if (a.count !== b.count) {
      return b.count - a.count; // the letter with the most left on top
    }
    return a.char < b.char ? -1 : 1; // letters in the heap are all different
  });
  for (const letter of counts.keys()) {
    heap.push({ char: letter, count: counts.get(letter) });
  }
  let result = '';
  let held = null; // the letter used last: it must wait one round
  while (!heap.isEmpty()) {
    const current = heap.pop();
    result += current.char;
    current.count -= 1;
    if (held !== null) {
      heap.push(held);
      held = null;
    }
    if (current.count > 0) {
      held = current;
    }
  }
  return held === null ? result : '';
}

function hasNoEqualNeighbours(word) {
  for (let index = 1; index < word.length; index += 1) {
    if (word[index] === word[index - 1]) {
      return false;
    }
  }
  return true;
}

assert.equal(reorganizeString('aab'), 'aba');
assert.equal(reorganizeString('aaab'), '');
assert.equal(reorganizeString('a'), 'a');
assert.equal(reorganizeString(''), '');
for (const text of ['aaabbc', 'vvvlo', 'abcabcabc', 'zzzzyyyxx']) {
  // additional test: the answer is valid and uses exactly the same letters
  const answer = reorganizeString(text);
  assert.equal(hasNoEqualNeighbours(answer), true);
  assert.equal(answer.split('').sort().join(''), text.split('').sort().join(''));
}
assert.equal(reorganizeString('aaaabc'), ''); // four As cannot be separated by only two other letters
console.log('Solution 47: all tests passed');
```

**Approach:** The most frequent letter is the hardest to place, so we always use the letter with the most copies left, except the one we just used: that letter is **held back** in `held` until the next letter has been chosen, and only then goes back into the heap. If, at the very end, a letter is still held back, it has copies left but nothing to separate them, so the layout is impossible. If the heap becomes empty and nothing is held, every letter was placed with different neighbours.

**Dry run:** `reorganizeString('aaabbc')` (counts a 3, b 2, c 1):

| Step | Popped | `result` | `held` | Heap after |
|---|---|---|---|---|
| 1 | a | `a` | a (2 left) | b 2, c 1 |
| 2 | b | `ab` | b (1 left); a is pushed back | a 2, c 1 |
| 3 | a | `aba` | a (1 left); b is pushed back | b 1, c 1 |
| 4 | b | `abab` | none (b is used up); a is pushed back | a 1, c 1 |
| 5 | a | `ababa` | none | c 1 |
| 6 | c | `ababac` | none | empty |

**Time complexity:** O(n log k), where n is the length of the text and k the number of different letters (at most 26): n heap operations on at most k entries.

**Space complexity:** O(k) for the counts and the heap, plus the result string.

**Edge cases:** An empty string returns `''`. One letter returns that letter. When the most frequent letter appears more than `Math.ceil(n / 2)` times the answer is `''`.

**Additional test:** Four different texts give valid answers with the same letters, and `aaaabc` is rejected (asserted above).

### Solution 48: Pick the Best Projects

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function maximizeCapital(k, startingCapital, profits, capitals) {
  const locked = new Heap((a, b) => a.capital - b.capital); // not affordable yet: smallest requirement on top
  for (let index = 0; index < profits.length; index += 1) {
    locked.push({ capital: capitals[index], profit: profits[index] });
  }
  const affordable = new Heap((a, b) => b - a); // profits of affordable projects: biggest on top
  let money = startingCapital;
  for (let turn = 0; turn < k; turn += 1) {
    while (!locked.isEmpty() && locked.peek().capital <= money) {
      affordable.push(locked.pop().profit);
    }
    if (affordable.isEmpty()) {
      break; // nothing more can be started
    }
    money += affordable.pop();
  }
  return money;
}

assert.equal(maximizeCapital(2, 0, [1, 2, 3], [0, 1, 1]), 4);
assert.equal(maximizeCapital(3, 0, [1, 2, 3], [0, 1, 2]), 6);
assert.equal(maximizeCapital(1, 0, [1, 2, 3], [1, 1, 2]), 0);
assert.equal(maximizeCapital(2, 5, [], []), 5);
assert.equal(maximizeCapital(0, 3, [9], [0]), 3); // additional test: no projects allowed
assert.equal(maximizeCapital(5, 1, [4, 10], [1, 100]), 5); // the expensive project is never affordable
console.log('Solution 48: all tests passed');
```

**Approach:** Two heaps hold the two groups of projects. `locked` has the projects we cannot afford, with the cheapest requirement on top, so we can check in O(1) whether anything unlocks. Before each pick we move every project whose requirement is at most our money into `affordable`, a max-heap of profits, and take the best. Taking a project raises our money, which may unlock more projects for the next turn. The greedy choice is safe because a bigger profit now never hurts later: it only unlocks at least as many projects.

**Dry run:** `maximizeCapital(2, 0, [1, 2, 3], [0, 1, 1])` (projects as capital / profit: 0/1, 1/2, 1/3):

| Turn | `money` before | Unlocked into `affordable` | Picked | `money` after |
|---|---|---|---|---|
| 1 | 0 | project 0/1 (profit 1) | 1 | 1 |
| 2 | 1 | projects 1/2 and 1/3 (profits 2, 3) | 3 | 4 |

The loop ends after `k = 2` turns and returns 4.

**Time complexity:** O((n + k) log n), where n is the number of projects: each project moves between heaps once and each turn pops once.

**Space complexity:** O(n) for the two heaps.

**Edge cases:** `k = 0` returns the starting money. If nothing is affordable the loop stops early. Projects that cost more than we can ever have are never picked.

**Additional test:** With 5 turns allowed but only one affordable project, the money is 5 (asserted above).

### Solution 49: Assign Jobs to the Earliest Free Worker

```js
const assert = require('node:assert/strict');

class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare; // compare(a, b) < 0 means a belongs above b
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    this.items.push(value);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      this.siftDown(0);
    }
    return top;
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.compare(this.items[child], this.items[parent]) >= 0) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let better = left;
      if (right < this.items.length && this.compare(this.items[right], this.items[left]) < 0) {
        better = right;
      }
      if (this.compare(this.items[better], this.items[parent]) >= 0) {
        break;
      }
      this.swap(parent, better);
      parent = better;
    }
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
  }
}

function finishTimeWithWorkers(durations, workerCount) {
  const freeAt = new Heap(); // one entry per worker: the time when that worker is free
  for (let worker = 0; worker < workerCount; worker += 1) {
    freeAt.push(0);
  }
  let latest = 0;
  for (const duration of durations) {
    const start = freeAt.pop(); // the worker who is free first takes the job
    const finish = start + duration;
    freeAt.push(finish);
    if (finish > latest) {
      latest = finish;
    }
  }
  return latest;
}

assert.equal(finishTimeWithWorkers([5, 3, 4, 2], 2), 7);
assert.equal(finishTimeWithWorkers([1, 1, 1, 1], 2), 2);
assert.equal(finishTimeWithWorkers([], 2), 0);
assert.equal(finishTimeWithWorkers([4], 3), 4);
assert.equal(finishTimeWithWorkers([2, 3, 4], 1), 9); // additional test: one worker does everything in turn
assert.equal(finishTimeWithWorkers([2, 3, 4], 10), 4); // more workers than jobs: the longest job decides
console.log('Solution 49: all tests passed');
```

**Approach:** Each worker is represented only by the time when they become free. The earliest free worker is the smallest value, which a min-heap gives in O(log w). We pop that time, add the job's length to get the finish time, and push the new free time back. The answer is the largest finish time seen. Jobs are handled in the given order, as required.

**Dry run:** `finishTimeWithWorkers([5, 3, 4, 2], 2)`:

| Job | Heap before (free times) | Popped (start) | Finish | Heap after | `latest` |
|---|---|---|---|---|---|
| start | 0, 0 | | | | 0 |
| 5 | 0, 0 | 0 | 5 | 0, 5 | 5 |
| 3 | 0, 5 | 0 | 3 | 3, 5 | 5 |
| 4 | 3, 5 | 3 | 7 | 5, 7 | 7 |
| 2 | 5, 7 | 5 | 7 | 7, 7 | 7 |

**Time complexity:** O((w + n) log w), where w is the number of workers and n the number of jobs: w initial pushes and one pop and push per job.

**Space complexity:** O(w) for the heap.

**Edge cases:** No jobs returns 0. One worker gives the sum of the durations. More workers than jobs gives the longest job.

**Additional test:** `[2, 3, 4]` with one worker takes 9, and with ten workers takes 4 (asserted above).

### Solution 50: Design a Heap with Update

```js
const assert = require('node:assert/strict');

class UpdatableMinHeap {
  constructor() {
    this.items = []; // entries { id, priority }
    this.positions = new Map(); // id -> index of its entry in this.items
  }

  size() {
    return this.items.length;
  }

  has(id) {
    return this.positions.has(id);
  }

  peek() {
    return this.items[0];
  }

  push(id, priority) {
    this.items.push({ id: id, priority: priority });
    this.positions.set(id, this.items.length - 1);
    this.siftUp(this.items.length - 1);
  }

  pop() {
    if (this.items.length === 0) {
      return undefined;
    }
    const top = this.items[0];
    const last = this.items.pop();
    this.positions.delete(top.id);
    if (this.items.length > 0) {
      this.items[0] = last;
      this.positions.set(last.id, 0);
      this.siftDown(0);
    }
    return top;
  }

  update(id, newPriority) {
    if (!this.positions.has(id)) {
      return false;
    }
    const index = this.positions.get(id);
    this.items[index].priority = newPriority;
    this.siftUp(index);
    this.siftDown(this.positions.get(id)); // the entry may have moved up: read where it is now
    return true;
  }

  swap(i, j) {
    const saved = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = saved;
    this.positions.set(this.items[i].id, i); // both positions must follow the entries
    this.positions.set(this.items[j].id, j);
  }

  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (this.items[child].priority >= this.items[parent].priority) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  siftDown(index) {
    let parent = index;
    while (2 * parent + 1 < this.items.length) {
      const left = 2 * parent + 1;
      const right = left + 1;
      let smaller = left;
      if (right < this.items.length && this.items[right].priority < this.items[left].priority) {
        smaller = right;
      }
      if (this.items[parent].priority <= this.items[smaller].priority) {
        break;
      }
      this.swap(parent, smaller);
      parent = smaller;
    }
  }
}

const heap = new UpdatableMinHeap();
heap.push('a', 5);
heap.push('b', 3);
heap.push('c', 8);
assert.equal(heap.peek().id, 'b');
assert.equal(heap.update('c', 1), true);
assert.equal(heap.peek().id, 'c');
assert.equal(heap.update('b', 10), true);
assert.deepEqual([heap.pop().id, heap.pop().id, heap.pop().id], ['c', 'a', 'b']);
assert.equal(heap.update('zzz', 1), false);
assert.equal(heap.has('a'), false);
assert.equal(heap.pop(), undefined);

// additional test: 60 entries, 40 random updates; the positions map must always match the array
function checkPositions(h) {
  for (let index = 0; index < h.items.length; index += 1) {
    assert.equal(h.positions.get(h.items[index].id), index);
  }
  assert.equal(h.positions.size, h.items.length);
}
let seed = 11;
function nextNumber() {
  seed = (seed * 16807) % 2147483647;
  return seed % 1000;
}
const big = new UpdatableMinHeap();
for (let id = 0; id < 60; id += 1) {
  big.push('id' + id, nextNumber());
}
checkPositions(big);
for (let count = 0; count < 40; count += 1) {
  big.update('id' + (nextNumber() % 60), nextNumber());
  checkPositions(big);
}
let previous = -1;
while (big.size() > 0) {
  const entry = big.pop();
  assert.equal(entry.priority >= previous, true); // priorities come out in non-decreasing order
  previous = entry.priority;
  checkPositions(big);
}
console.log('Solution 50: all tests passed');
```

**Approach:** The extra `positions` map answers "where is this id?" in O(1), which a plain heap cannot do. The price is discipline: **every** change of position must update the map, so all movement goes through one `swap` method, and `pop` sets the moved last entry's position by hand. `update` changes the priority and then repairs in **both** directions: sifting up helps if the priority fell, and sifting down helps if it rose; at most one of the two does anything. Reading `positions` again before the sift down is needed because the sift up may have moved the entry.

**Dry run:** `update('c', 1)` on the heap `a 5, b 3, c 8` (array: `[b 3, a 5, c 8]`, positions: b 0, a 1, c 2):

| Step | `items` (id priority) | `positions` |
|---|---|---|
| start | `[b 3, a 5, c 8]` | b: 0, a: 1, c: 2 |
| set priority | `[b 3, a 5, c 1]` | unchanged |
| sift up: c (1) < parent b (3), `swap(2, 0)` | `[c 1, a 5, b 3]` | c: 0, a: 1, b: 2 |
| sift down from c's position 0: children 5 and 3 are larger | unchanged | unchanged |

`peek().id` is now `'c'`.

**Time complexity:** O(log n) for `push`, `pop` and `update`; O(1) for `has`, `peek` and `size`, where n is the number of stored entries.

**Space complexity:** O(n) for the entries and the map.

**Edge cases:** Updating an unknown id returns `false`. Updating to the same priority changes nothing. Popping the last entry empties both `items` and `positions`. A popped id can be pushed again later.

**Additional test:** 60 entries and 40 random updates keep the map consistent after every operation, and the pops come out in non-decreasing priority (asserted above).

