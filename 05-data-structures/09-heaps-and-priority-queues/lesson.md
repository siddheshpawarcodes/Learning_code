# Heaps and Priority Queues

> **Phase 5 · Topic 9 of 11 · Level 3 · Estimated time: 12 hours**
> **Prerequisites:** [Binary Search Trees](../08-binary-search-trees/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Picture a hospital waiting room. Patients arrive all day, and the nurse never needs the whole line in perfect order. She needs one answer, again and again: **who is the most urgent person right now?** A structure that supports "add an item" and "give me the best item" is a **priority queue**, and the standard way to build one is a **heap**.

You will meet this idea in real programs:

- **Schedulers.** An operating system picks the next process to run; a game engine picks the next timer to fire.
- **Top-k lists.** The 10 highest scores out of 50 million: keep 10 items, never sort 50 million.
- **Merging and streams.** Combining sorted log files from many servers, or reporting the median of response times while new numbers keep arriving.

Interviewers like heaps because they combine tree thinking, array index arithmetic and one small repair loop (the "sift"). Questions that mention "k-th", "top k", "merge k" or "median of a stream" usually hide a heap.

## B. Prerequisites

- Arrays, and the class primer (`class`, `constructor`, `this`, methods): [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md).
- Trees, levels and the idea of a complete binary tree: [Trees and Binary Trees](../07-trees-and-binary-trees/lesson.md).
- The BST ordering rule, which a heap deliberately does **not** follow: [Binary Search Trees](../08-binary-search-trees/lesson.md).
- Comparator functions (negative means "a goes first"): [Sorting Basics](../../03-javascript-for-dsa/03-sorting-basics/lesson.md).
- Big O and logarithms as "how many times can we halve": [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).
- Dry runs and edge cases: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md), [Edge Cases](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).

## C. Explanation from zero

### The question a heap answers

Many programs repeat one loop: **take the smallest (or most urgent) item, use it, and add new items as they appear.** What should the waiting items live in?

| Structure | Add one item | Read the best | Remove the best | Build from n items |
|---|---|---|---|---|
| Unsorted array | O(1) | O(n) (scan everything) | O(n) | O(n) |
| Sorted array (best at the end) | O(n) (items shift) | O(1) | O(1) | O(n log n) (sort first) |
| **Heap** | **O(log n)** | **O(1)** | **O(log n)** | **O(n)** (heapify, below) |

Each array makes one side cheap and the other expensive. A heap keeps **both** sides cheap by keeping the items only **partly** ordered: just enough to know where the best one is. JavaScript has no built-in heap or priority queue, so you write one.

### The organisation chart

Think of a company chart where **every manager earns at least as much as each direct report**. The best-paid person is at the top, guaranteed. But two reports of one manager are not ordered against each other, and a manager in one department may earn less than a worker in another. Only the parent-child relation is promised. That partial order is a **heap**: a **min-heap** when "smaller is higher up", a **max-heap** when "bigger is higher up".

### A tree that has no gaps

A **complete binary tree** has at most two children per node, every level full except possibly the last, and the last level filled **from the left** with no gaps. Because there are no gaps, we need no node objects and no arrows: write the values **level by level, left to right** into an array.

```text
Tree of values            Same tree, showing array indexes       The array

        2                            0                           index:  0  1  2  3  4  5
      /   \                        /   \                         value:  2  5  3  9  6  8
     5     3                      1     2
    / \   /                      / \   /
   9   6 8                      3   4 5
```

Family relations become arithmetic (indexes start at 0):

| Relation | Formula | For index 1 | For index 2 |
|---|---|---|---|
| Left child | `2 * index + 1` | 3 | 5 |
| Right child | `2 * index + 2` | 4 | 6 (does not exist: only 6 items) |
| Parent | `Math.floor((index - 1) / 2)` | 0 | 0 |

A child exists only if its index is smaller than the array's length. A node with no children is a **leaf**; above, indexes 3, 4 and 5 are leaves.

### The heap rule, and what it does not promise

- **Min-heap rule:** every item is **less than or equal to** both its children.
- **Max-heap rule:** every item is **greater than or equal to** both its children.

The array above is a valid min-heap (`2 <= 5, 3`; `5 <= 9, 6`; `3 <= 8`). The smallest value sits at index 0, so **peek** (look at the best without removing it) is O(1).

A heap is **not sorted**: the second-smallest value, 3, sits at index 2, not index 1. And it is not a binary search tree. A BST promises left < node < right, which allows O(log n) search; a heap promises only parent versus child, so finding an arbitrary value takes O(n).

### Push: add at the end, then sift up

To keep the tree complete the new item must go into **the first free slot at the end of the array**. It might be smaller than its parent, which breaks the rule, so we repair: while the item is smaller than its parent, **swap** them. This upward walk is **sifting up**. It stops when the parent is not larger, or at the top. Each swap is safe: the old parent that moves down was already no larger than everything below its new slot, so the only item that can be out of place is the newcomer, now one level higher.

```text
Push 2 into the min-heap [3, 5, 4]

 add at the end            swap with parent 5          swap with parent 3
 (index 3)                 (2 < 5)                     (2 < 3)

       3                         3                           2
     /   \                     /   \                       /   \
    5     4                   2     4                     3     4
   /                         /                           /
  2                         5                           5

 [3, 5, 4, 2]              [3, 2, 4, 5]                [2, 3, 4, 5]
```

### Pop: take the top, move the last item up, then sift down

The best item is at index 0. Deleting it would leave a hole that splits the tree. Instead:

1. Remember the top: it is the answer.
2. Remove the **last** item of the array (the shape stays complete).
3. Put that item in the root slot. It is probably too large for the top.
4. **Sift down**: while the item is larger than one of its children, swap it with its **smaller** child (in a min-heap).

Why the **smaller** child? The child that moves up becomes the parent of its sibling. Moving the larger one up would put the smaller sibling below it and break the rule.

### How fast? Why O(log n)

Each sift step moves one level, so the cost is the number of levels. Each level holds twice as many items as the one above (1, 2, 4, 8, ...), so n items need about log2(n) + 1 levels. One million items fit in 20 levels, so a push or pop makes at most about 20 swaps. Here **n** is the number of stored items; the space is O(n).

### Heapify: building a heap from an array in O(n)

Pushing n items one by one costs O(n log n). If you already hold all the items there is a faster way. The array already has the tree's shape, so repair it from the bottom: start at the **last parent**, index `Math.floor(n / 2) - 1`, and **sift down** each item moving back to index 0. Leaves are already one-item heaps. This is **heapify**.

It is O(n) because most items are near the bottom, where sifting is cheap: half are leaves (no work), a quarter move at most one level, and so on. Section 4 of [examples.js](./examples.js) counts it: for the numbers 1 to 100 in ascending order, 100 pushes into a max-heap cost 480 swaps and heapify costs 96.

### Comparators: one class, any order

A heap needs only one question: **does `a` belong above `b`?** We pass it in as a **comparator**, like the function you give to `array.sort`: `compare(a, b)` returns a **negative** number when `a` belongs above `b`, a **positive** number when `b` does, and `0` for a tie.

```text
(a, b) => a - b               smaller numbers on top: a min-heap (the default)
(a, b) => b - a               larger numbers on top: a max-heap
(a, b) => a.cost - b.cost     objects, cheapest on top
```

So `MinHeap` and `MaxHeap` are one class with opposite comparators. A **priority queue** is the same heap with a friendlier face: `enqueue(item, priority)` and `dequeue()`. A heap is **not stable**: equal priorities may leave in either order. For "first come, first served", store an arrival number in each entry and use it to break ties (Example 3).

### Heap sort

Heapify the array into a **max-heap**, so the largest item is at index 0. Swap it with the **last** item of the heap part: the largest is now in its final place and the heap is one item shorter. Sift the new root down and repeat. O(n log n) time, O(1) extra space, not stable.

### Four patterns built on a heap

- **Top-k / k-th largest.** Keep a **min-heap of size k** of the best items seen; its top is the weakest of the best, and a better newcomer replaces it. O(n log k) time, O(k) space.
- **Merging k sorted lists.** Keep **one candidate per list** in a min-heap; pop the smallest, then push the next item of the same list.
- **Running median.** The smaller half lives in a **max-heap**, the larger half in a **min-heap**. The median is one top, or the average of both.
- **Scheduling.** Entries are tasks, the comparator is the urgency rule, and `dequeue` answers "what runs next?".

## D. Syntax and rules

The code you will write all day:

```js
const parent = Math.floor((index - 1) / 2);          // the parent's index
const left = 2 * index + 1;                           // the left child's index
const right = 2 * index + 2;                          // the right child's index
const hasChildren = 2 * index + 1 < items.length;     // no left child means no children at all
const lastParent = Math.floor(items.length / 2) - 1;  // where heapify starts
```

Piece by piece: `Math.floor` removes the fraction, because `(index - 1) / 2` is not whole for even indexes (index 2 gives 0.5, and its parent is 0). The leaf test checks only the left child, because a complete tree fills the left side first.

The class skeleton. `compare = (a, b) => a - b` is a **default parameter** holding an arrow function: with no argument you get a min-heap of numbers, and `new Heap((a, b) => b - a)` swaps in the max-heap rule.

```js
class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare;
  }
}
```

The two operations in plain pseudocode:

```text
push(value):
    add value at the end of items
    child = the last index
    while child > 0:
        parent = floor((child - 1) / 2)
        if items[child] does not belong above items[parent]: stop
        swap them
        child = parent
```

```text
pop():
    if items is empty: return undefined
    top = items[0]
    last = remove the last item
    if items is not empty:
        items[0] = last
        parent = 0
        while parent has a left child:
            better = the child that belongs higher (the right one only if it exists and is better)
            if items[better] does not belong above items[parent]: stop
            swap them
            parent = better
    return top
```

Rules, each with its reason:

1. **Shape first, order second.** Add at the end and remove from the end so the tree stays complete, then repair along one path.
2. **Sift down uses the better of the two children,** so the sibling left behind is never above the child that moved up.
3. **Check that the right child exists** (`right < items.length`) before reading it.
4. **Take the last item out before writing the root.** In a one-item heap there is nothing to put back.
5. **Empty heaps:** `pop` and `peek` return `undefined`, unless a problem says to throw an error.
6. **Only the top is guaranteed.** Never read the array as sorted, and never change a stored item's priority (the heap cannot notice).
7. **A comparator returns a number, not a boolean.** Equal priorities may leave in any order; add an arrival number if that matters.

## E. Code examples

### Example 1: A tree stored in an array

**Problem.** For `[2, 5, 3, 9, 6, 8]`, print each item's parent and children using the index formulas, and check the min-heap rule.

**Plan.** For every index compute `parent`, `left` and `right`, and print a value only when its index exists (`< length`). For the check, compare every item except the first with its parent.

**Code and verified output.**

```js
const heap = [2, 5, 3, 9, 6, 8];

function parentOf(index) {
  return Math.floor((index - 1) / 2);
}

function leftChildOf(index) {
  return 2 * index + 1;
}

function rightChildOf(index) {
  return 2 * index + 2;
}

for (let index = 0; index < heap.length; index += 1) {
  const left = leftChildOf(index);
  const right = rightChildOf(index);
  const parentText = index === 0 ? 'none' : String(heap[parentOf(index)]);
  const leftText = left < heap.length ? String(heap[left]) : 'none';
  const rightText = right < heap.length ? String(heap[right]) : 'none';
  console.log('index ' + index + ' holds ' + heap[index] + ': parent ' + parentText + ', left ' + leftText + ', right ' + rightText);
}

function isMinHeap(items) {
  for (let index = 1; index < items.length; index += 1) {
    if (items[index] < items[parentOf(index)]) {
      return false;
    }
  }
  return true;
}

console.log(isMinHeap(heap));
console.log(isMinHeap([2, 5, 3, 1, 6, 8]));
console.log(isMinHeap([1, 5, 3]));
```

```output
index 0 holds 2: parent none, left 5, right 3
index 1 holds 5: parent 2, left 9, right 6
index 2 holds 3: parent 2, left 8, right none
index 3 holds 9: parent 5, left none, right none
index 4 holds 6: parent 5, left none, right none
index 5 holds 8: parent 3, left none, right none
true
false
true
```

**Line-by-line explanation.**

1. `left < heap.length` is the "does this child exist?" test. Index 2 has a left child (index 5), but its right child would be index 6, past the end.
2. The root is special-cased: `parentOf(0)` would be `Math.floor(-0.5)`, which is `-1`, not an index.
3. `isMinHeap` starts at index 1 because the root has no parent. The second array fails: the `1` at index 3 sits below the `5`. The third is valid even though `5` comes before `3`: siblings need no order.

### Example 2: A MinHeap class with push, pop and peek

**Problem.** Build `MinHeap` for numbers; push 5, 3, 8, 1, 9, 2 one by one, printing the array after each push, then pop everything.

**Plan.** `push` adds at the end and calls `siftUp`. `pop` saves the top, removes the last item, puts it at the root (only if items remain) and calls `siftDown`. `siftUp` swaps with the parent while smaller; `siftDown` swaps with the smaller child while larger.

**Code and verified output.**

```js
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
      if (this.items[smaller] >= this.items[parent]) {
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
for (const number of [5, 3, 8, 1, 9, 2]) {
  heap.push(number);
  console.log('push ' + number + ' -> ' + heap.items.join(' '));
}
console.log('peek ' + heap.peek() + ', size ' + heap.size());
while (!heap.isEmpty()) {
  const removed = heap.pop();
  console.log('pop ' + removed + ' -> ' + heap.items.join(' '));
}
console.log(heap.pop(), heap.peek());
```

```output
push 5 -> 5
push 3 -> 3 5
push 8 -> 3 5 8
push 1 -> 1 3 8 5
push 9 -> 1 3 8 5 9
push 2 -> 1 3 2 5 9 8
peek 1, size 6
pop 1 -> 2 3 8 5 9
pop 2 -> 3 5 8 9
pop 3 -> 5 9 8
pop 5 -> 8 9
pop 8 -> 9
pop 9 -> 
undefined undefined
```

**Line-by-line explanation.**

1. `items` is the whole structure: an ordinary array used as a tree. `peek` is `items[0]`, which is `undefined` for an empty heap.
2. `siftUp` stops with `break` as soon as the child is not smaller (`>=`). Watch `push 1`: appended at index 3 below `5`, it swaps with `5`, then with `3`, and reaches the top: `1 3 8 5`.
3. `pop` removes the last item first and writes it to the root only `if (this.items.length > 0)`. For the final `pop 9` the guard stops a ghost value being written into an empty array.
4. `siftDown` loops while the parent has a left child, picks `smaller` (the right child only if it exists and is smaller), and stops when the parent is not larger than it.
5. The pops come out sorted, because each returns the smallest item left. An empty heap gives `undefined`.

### Example 3: A comparator heap, a max-heap and a PriorityQueue

**Problem.** Make one `Heap` that accepts a comparator and use it as a min-heap and a max-heap. Then build a `PriorityQueue` for hospital patients: a **lower** number is more urgent, and equal urgency is served in arrival order.

**Plan.** Every `a < b` in the heap becomes `this.compare(a, b) < 0`. The queue stores `{ item, priority, order }` and compares priority first, then `order`.

**Code and verified output.**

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

const minHeap = new Heap();
const maxHeap = new Heap((a, b) => b - a);
for (const number of [4, 9, 1, 7]) {
  minHeap.push(number);
  maxHeap.push(number);
}
console.log(minHeap.items.join(' ') + ' | top ' + minHeap.peek());
console.log(maxHeap.items.join(' ') + ' | top ' + maxHeap.peek());

class PriorityQueue {
  constructor() {
    this.heap = new Heap((a, b) => {
      if (a.priority !== b.priority) {
        return a.priority - b.priority;
      }
      return a.order - b.order;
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

  isEmpty() {
    return this.heap.isEmpty();
  }
}

const waiting = new PriorityQueue();
waiting.enqueue('sprained ankle', 3);
waiting.enqueue('chest pain', 1);
waiting.enqueue('mild fever', 3);
waiting.enqueue('broken arm', 2);
waiting.enqueue('cardiac arrest', 1);

const served = [];
while (!waiting.isEmpty()) {
  served.push(waiting.dequeue());
}
console.log(served.join(', '));
console.log(waiting.dequeue());
```

```output
1 7 4 9 | top 1
9 7 1 4 | top 9
chest pain, cardiac arrest, broken arm, sprained ankle, mild fever
undefined
```

**Line-by-line explanation.**

1. This is Example 2's heap with one change: every comparison goes through `this.compare(x, y) < 0` ("does x belong above y?"), and `>= 0` is the stop test.
2. The same four pushes give `1 7 4 9` (smallest on top) and `9 7 1 4` (largest on top).
3. The `PriorityQueue` comparator has two steps: different priorities decide first; equal priorities fall back to `order`. So `chest pain` is served before `cardiac arrest`: same priority, earlier arrival.
4. `dequeue` unwraps the entry and returns only the `item`, or `undefined` when the queue is empty.

### Example 4: Heapify and heap sort in place

**Problem.** Without a second array, turn `[4, 10, 3, 5, 1, 8]` into a max-heap, then sort it ascending.

**Plan.** `siftDownMax(items, start, end)` treats only the first `end` slots as the heap. `heapifyMax` calls it for every parent from the last parent down to 0. `heapSort` heapifies, then swaps the root with the last heap slot, shrinks `end` and sifts the new root down.

**Code and verified output.**

```js
function swap(items, i, j) {
  const saved = items[i];
  items[i] = items[j];
  items[j] = saved;
}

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

function heapifyMax(items) {
  for (let index = Math.floor(items.length / 2) - 1; index >= 0; index -= 1) {
    siftDownMax(items, index, items.length);
  }
  return items;
}

function heapSort(items) {
  heapifyMax(items);
  for (let end = items.length - 1; end > 0; end -= 1) {
    swap(items, 0, end);
    siftDownMax(items, 0, end);
  }
  return items;
}

console.log(heapifyMax([4, 10, 3, 5, 1, 8]).join(' '));
console.log(heapSort([4, 10, 3, 5, 1, 8]).join(' '));
console.log(heapSort([]).length, heapSort([7]).join(' '));
```

```output
10 5 8 4 1 3
1 3 4 5 8 10
0 7
```

**Line-by-line explanation.**

1. `siftDownMax` is sift down for a max-heap with an extra parameter `end`: slots from `end` onward are outside the heap (already sorted), so the loop must not read them.
2. `heapifyMax` starts at `Math.floor(6 / 2) - 1 = 2` and walks to index 0. The leaves (indexes 3 to 5) need no work. The result `10 5 8 4 1 3` obeys the max-heap rule.
3. In `heapSort`, `swap(items, 0, end)` puts the largest item in its final slot and `siftDownMax(items, 0, end)` repairs the heap, now one slot shorter. The loop stops at `end > 0` because one item is already in place.
4. Extra space: O(1). Time: heapify O(n) plus n - 1 sift downs of O(log n) each, so O(n log n).

### Example 5: Three patterns on one heap

**Problem.** Using `Heap`: (a) find the k-th largest number; (b) merge several sorted lists; (c) report the median after each new number.

**Plan.** (a) A min-heap of at most k numbers; pop the smallest when it grows past k. (b) Push each list's first item as `{ value, listIndex, position }`; pop the smallest, then push the next item of that list. (c) Keep `lower` (max-heap) and `upper` (min-heap), with `lower.size()` equal to `upper.size()` or one larger.

**Code and verified output.**

```js
class Heap {
  constructor(compare = (a, b) => a - b) {
    this.items = [];
    this.compare = compare;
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

function kthLargest(numbers, k) {
  const keep = new Heap();
  for (const number of numbers) {
    keep.push(number);
    if (keep.size() > k) {
      keep.pop();
    }
  }
  return keep.peek();
}

function mergeSortedLists(lists) {
  const frontier = new Heap((a, b) => a.value - b.value);
  for (let listIndex = 0; listIndex < lists.length; listIndex += 1) {
    if (lists[listIndex].length > 0) {
      frontier.push({ value: lists[listIndex][0], listIndex: listIndex, position: 0 });
    }
  }
  const merged = [];
  while (!frontier.isEmpty()) {
    const entry = frontier.pop();
    merged.push(entry.value);
    const nextPosition = entry.position + 1;
    if (nextPosition < lists[entry.listIndex].length) {
      frontier.push({
        value: lists[entry.listIndex][nextPosition],
        listIndex: entry.listIndex,
        position: nextPosition,
      });
    }
  }
  return merged;
}

class MedianTracker {
  constructor() {
    this.lower = new Heap((a, b) => b - a);
    this.upper = new Heap();
  }

  add(number) {
    if (this.lower.isEmpty() || number <= this.lower.peek()) {
      this.lower.push(number);
    } else {
      this.upper.push(number);
    }
    if (this.lower.size() > this.upper.size() + 1) {
      this.upper.push(this.lower.pop());
    } else if (this.upper.size() > this.lower.size()) {
      this.lower.push(this.upper.pop());
    }
  }

  median() {
    if (this.lower.isEmpty()) {
      return undefined;
    }
    if (this.lower.size() > this.upper.size()) {
      return this.lower.peek();
    }
    return (this.lower.peek() + this.upper.peek()) / 2;
  }
}

console.log(kthLargest([7, 2, 9, 4, 10, 6], 3));
console.log(mergeSortedLists([[1, 4, 9], [2, 3], [], [0, 8]]).join(' '));
const tracker = new MedianTracker();
const medians = [];
for (const number of [5, 15, 1, 3, 8]) {
  tracker.add(number);
  medians.push(tracker.median());
}
console.log(medians.join(' '));
```

```output
7
0 1 2 3 4 8 9
5 10 5 4 5
```

**Line-by-line explanation.**

1. `kthLargest`: after each push, a heap bigger than `k` pops its smallest, so only the k largest survive, and the top of that min-heap is the k-th largest. For `[7, 2, 9, 4, 10, 6]` the survivors are `7, 9, 10`: the answer is `7`. Time O(n log k), space O(k).
2. `mergeSortedLists`: the heap holds at most one entry per list. Each entry remembers its list (`listIndex`) and place (`position`), so after popping it we can push that list's next item. Empty lists are skipped. For `n` items in `m` lists the time is O(n log m).
3. `MedianTracker.add` sends the number to the half it belongs to, then rebalances so that `lower.size()` equals `upper.size()` or is one larger. An odd count has the median at `lower.peek()`; an even count averages both tops. `add` is O(log n) and `median` is O(1).

## F. Manual dry runs

### Dry run 1: Push 2 into the min-heap [3, 5, 4, 9, 6, 8]

The array is a valid min-heap:

```text
        3                  index:  0  1  2  3  4  5
      /   \                value:  3  5  4  9  6  8
     5     4
    / \   /
   9   6 8
```

`push(2)` appends the 2 at index 6, the right child of index 2 (the `4`).

| Step | `child` | `parent` | Compare | Action | Array |
|---|---|---|---|---|---|
| append | 6 | | | add 2 at the end | `3 5 4 9 6 8 2` |
| 1 | 6 | 2 | 2 vs 4: smaller | swap | `3 5 2 9 6 8 4` |
| 2 | 2 | 0 | 2 vs 3: smaller | swap | `2 5 3 9 6 8 4` |
| 3 | 0 | none | `child > 0` is false | stop | `2 5 3 9 6 8 4` |

```text
        2
      /   \
     5     3
    / \   / \
   9   6 8   4
```

Two swaps, one per level climbed.

### Dry run 2: Pop from [2, 5, 3, 9, 6, 8, 4]

`pop()` saves `top = 2`, removes the last item `4`, writes it at the root, then sifts down.

| Step | `parent` | Children (index: value) | Smaller child | Action | Array |
|---|---|---|---|---|---|
| remove the last item | | | | `top = 2`, `last = 4` | `2 5 3 9 6 8` |
| write the root | 0 | | | `items[0] = 4` | `4 5 3 9 6 8` |
| 1 | 0 | 1: 5, 2: 3 | index 2 (value 3) | 3 < 4: swap | `3 5 4 9 6 8` |
| 2 | 2 | 5: 8 (index 6 does not exist) | index 5 (value 8) | 8 >= 4: stop | `3 5 4 9 6 8` |

It returns `2`, and the array is the one we started with in Dry run 1: a push followed by a pop of the new minimum undoes itself, a handy test for your code.

### Dry run 3: Heapify [9, 4, 7, 1, 3, 2] into a min-heap

Six items, so the last parent is at index `Math.floor(6 / 2) - 1 = 2`. We sift down at indexes 2, 1, 0.

| Step | Sift down from | Item | Children | Action | Array after |
|---|---|---|---|---|---|
| 1 | index 2 | 7 | index 5: 2 | 2 < 7: swap | `9 4 2 1 3 7` |
| 2 | index 1 | 4 | index 3: 1, index 4: 3 | smaller child 1 < 4: swap (item reaches leaf index 3) | `9 1 2 4 3 7` |
| 3a | index 0 | 9 | index 1: 1, index 2: 2 | smaller child 1 < 9: swap | `1 9 2 4 3 7` |
| 3b | index 1 | 9 | index 3: 4, index 4: 3 | smaller child 3 < 9: swap (item reaches leaf index 4) | `1 3 2 4 9 7` |

Check: `1 <= 3, 2`; `3 <= 4, 9`; `2 <= 7`. Four swaps repaired six items.

## G. Common mistakes

### Mistake 1: Using the wrong parent formula

**What you will see.** The heap breaks for some items, usually right-hand ones.

```js
// WRONG: this formula is for arrays that start at index 1
const parent = Math.floor(index / 2);
```

**Why.** For index 2 it gives `1`, but the parent of index 2 is `0`.

**Fix.** Use `Math.floor((index - 1) / 2)`, and check on paper: the parents of indexes 0 to 6 are `-, 0, 0, 1, 1, 2, 2`.

### Mistake 2: Swapping with the left child instead of the smaller child

**What you will see.** After a few pops, `peek()` returns a value that is not the smallest.

```js
// WRONG: ignores the right child
if (this.items[left] < this.items[parent]) {
  this.swap(parent, left);
}
```

**Why.** Pop on `[1, 3, 2, 5]`: the last item `5` goes to the root, giving `[5, 3, 2]`. Swapping with the left child `3` gives `[3, 5, 2]`, which leaves the smaller `2` below the larger `3`.

**Fix.** Choose the better child first (the right one only if it exists and is better), then compare the parent with it. Here that swaps with `2` and gives `[2, 3, 5]`.

### Mistake 3: Writing the root after the heap became empty

**What you will see.** The last item never leaves: you pop `7` from a one-item heap and the next `pop()` returns `7` again.

```js
class BrokenHeap {
  // WRONG: no guard for an empty array
  pop() {
    const top = this.items[0];
    const last = this.items.pop();
    this.items[0] = last;
    this.siftDown(0);
    return top;
  }
}
```

**Why.** With one item, `this.items.pop()` empties the array, and `this.items[0] = last` puts the item straight back.

**Fix.** Write the root only `if (this.items.length > 0)`, and return `undefined` early for an empty heap.

### Mistake 4: Reading the heap array as if it were sorted

**What you will see.** The "second smallest" is wrong, or `heap.items` looks scrambled.

**Why.** Only index 0 is guaranteed: in `[1, 3, 2]` the second smallest is `2`, but `items[1]` is `3`.

**Fix.** Pop items one by one to read them in order, or sort a copy of the array.

### Mistake 5: A comparator that returns a boolean

**What you will see.** A "min-heap" that behaves like a plain list: `peek()` returns the first item pushed.

```js
// WRONG: returns true or false, never a negative number
const broken = new Heap((a, b) => a < b);
```

**Why.** `true` becomes `1` and `false` becomes `0`; the heap moves an item up only when `compare(...) < 0`, which never happens.

**Fix.** Return a number: `a - b`, or `-1`, `0`, `1` for text.

### Mistake 6: Changing a stored item's priority

**What you will see.** After `task.priority = 1`, the queue still serves that task late.

**Why.** The heap placed the object when it was pushed and cannot know that a field changed.

**Fix.** Never mutate a field the comparator reads while the item is inside. Push a fresh entry and ignore the stale one later (Problem 44), or build a heap that tracks positions and re-sifts (Problem 50).

## H. Guided exercises

### Guided exercise 1: Is it a heap?

Is each array a valid min-heap? Draw the tree first: (a) `[2, 7, 4, 9, 8, 5, 6]` (b) `[2, 7, 4, 9, 3, 5, 6]`.

<details><summary>Check your answer</summary>

Compare every item with its parent. In (a): `7` and `4` are at least `2`; `9` and `8` are at least `7`; `5` and `6` are at least `4`. **Valid.** In (b): the `3` at index 4 has the parent `7` at index 1, and `3 < 7`, so the rule is **broken**. Only parent-child pairs matter: in (a), `5 < 7` across different branches is fine.

</details>

### Guided exercise 2: Predict the array

Starting from an empty min-heap, push `5, 7, 3, 9`, then pop once. Write the array after every step.

<details><summary>Check your answer</summary>

Push 5: `[5]`. Push 7: `[5, 7]`. Push 3: it lands at index 2 below `5` and swaps: `[3, 7, 5]`. Push 9: index 3, parent `7`, no swap: `[3, 7, 5, 9]`. Pop: return `3`; the last item `9` moves to the root: `[9, 7, 5]`; the smaller child is `5`, so swap: `[5, 7, 9]`.

</details>

### Guided exercise 3: Write the comparator

Tasks look like `{ name, urgency }`. Higher `urgency` comes out first; on equal urgency the earlier name in alphabetical order comes first. Write the comparator.

<details><summary>Check your answer</summary>

```js
const compareTasks = (a, b) => {
  if (a.urgency !== b.urgency) {
    return b.urgency - a.urgency;
  }
  if (a.name < b.name) {
    return -1;
  }
  if (a.name > b.name) {
    return 1;
  }
  return 0;
};
```

"Belongs above" means a negative result: if `a` has the bigger urgency, `b.urgency - a.urgency` is negative. Text cannot be subtracted, so for names we return `-1`, `1` or `0`.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They begin with index formulas, move to writing sift up, sift down, push and pop yourself, then comparators, priority queues, heapify and heap sort, and finish with top-k, merging, running medians and scheduling.

Suggested pacing: **problems 1-10** after sections C to E (draw every array as a tree first); **11-20**, then re-read section G; **21-30** after redoing dry runs 1 and 2 by hand; **31-40** after Example 4; then one of **41-50** per sitting.

## J. Mastery checklist

- [ ] I can draw an array as a complete binary tree, and read an indexed tree back into an array.
- [ ] I can write the parent, left-child and right-child index formulas from memory and check them on paper.
- [ ] I can state the min-heap and max-heap rules and say what a heap does not promise.
- [ ] I can push and pop by hand, naming every swap of the sift up or sift down.
- [ ] I can explain why pop moves the last item to the root and why the smaller child moves up.
- [ ] I can write `push`, `pop`, `peek`, `siftUp` and `siftDown` in a class with a comparator, including for empty and one-item heaps.
- [ ] I can explain why push and pop are O(log n), peek is O(1) and heapify is O(n).
- [ ] I can sort an array with heap sort and state its time, space and stability.
- [ ] I can choose the heap size and direction for top-k, merge-k and running-median problems.

## K. Revision

### Recap

A heap is a complete binary tree stored in an array and ordered only between parent and child, so the best item is always at index 0. Push appends and sifts up; pop moves the last item to the root and sifts down past the better child. Both walk one path of about log2(n) levels (O(log n)), and peek is O(1). A comparator makes one class a min-heap, a max-heap or a priority queue. Heapify builds a heap in O(n), and heaps drive heap sort, top-k, merging, running medians and schedulers.

### Rules to remember

- Children of `i`: `2i + 1` and `2i + 2`. Parent: `Math.floor((i - 1) / 2)`. Last parent: `Math.floor(n / 2) - 1`.
- Push: add at the end, sift up. Pop: last item to the root, sift down past the **better** child.
- Guard the empty heap, and check the right child exists before reading it.
- Only the top is guaranteed: a heap is not sorted, and not searchable in O(log n).
- A comparator returns a negative number for "a belongs above b", never a boolean.
- Heaps are not stable, and a stored item's priority must never change in place.
- Top-k keeps a size-k heap that points the **opposite** way (a min-heap to keep the largest).

### Self-test

1. For `[1, 4, 2, 7, 5]`, which indexes are the children of index 1, and what is the parent of index 4?

<details><summary>Answer</summary>

The children of index 1 are `2 * 1 + 1 = 3` and `2 * 1 + 2 = 4` (values 7 and 5). The parent of index 4 is `Math.floor((4 - 1) / 2) = 1` (value 4).

</details>

2. Why does pop move the **last** item to the root instead of deleting the root and shifting everything left?

<details><summary>Answer</summary>

Removing the last slot keeps the tree complete and costs O(1); shifting would cost O(n) and break the index arithmetic. The moved item may be too large, so it is sifted down one path of about log n levels.

</details>

3. When sifting down in a min-heap, why swap with the smaller child?

<details><summary>Answer</summary>

The child that moves up becomes the parent of its sibling. If the larger child moved up, the smaller sibling would sit below it and break the rule.

</details>

4. You need the 5 largest of 10 million numbers. Which heap, how large, and what time complexity?

<details><summary>Answer</summary>

A **min-heap of size 5**: push each number, and pop the smallest whenever the size passes 5. O(n log k) time and O(k) space, against O(n log n) for sorting everything.

</details>

5. What is wrong with `new Heap((a, b) => a > b)` as a max-heap?

<details><summary>Answer</summary>

The comparator returns `true` or `false`, which become `1` and `0`: never negative, so nothing ever moves. A max-heap comparator must return a number such as `b - a`.

</details>

**Previous:** [Binary Search Trees](../08-binary-search-trees/lesson.md) · **Next:** [Graph Fundamentals](../10-graph-fundamentals/lesson.md)
