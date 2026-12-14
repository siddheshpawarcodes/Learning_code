# Phase 5 Checkpoint: Core Data Structures

> **Time:** about 4 hours · **Pass mark:** 36 out of 45 points, and every coding task attempted
> **Covers:** all 11 topics of [Phase 5](../05-data-structures/README.md)
> **Back to:** [all assessments](phase-assessments.md)

## How this checkpoint works

1. Do **Part A** on paper without looking at the lessons. Wherever a question involves a structure, draw it (boxes and arrows, or a tree, or an array with indexes) and redraw it after every step. Where a question asks for a number, work it out by hand.
2. Do **Part B** in your editor and terminal. Save each task in its own file (for example `my-practice/phase-5/task-1.js`). Write your `assert` lines **before** the code: use the examples, and always add the empty structure, a one-item structure and operations at both ends. Run the file with `node`.
3. Only then open the [answer key](#answer-key) and mark yourself.
4. Be honest when marking. Phase 6 and everything after it use these structures as tools, so a weak spot found now is cheap to fix.

## Part A: Knowledge check (15 points, 1 point each)

1. A `DynamicArray` starts with capacity 1 and doubles its capacity whenever a push finds it full. After 9 pushes, what is the capacity, and how many items have been copied by resizes in total? Why is a push called O(1) amortized, and what does `insertAt(0, x)` cost in an array of `n` items?
2. Why does `const s = 'cat'; s[0] = 'b';` leave `s` unchanged? A loop runs `result += 'x'` 1000 times: under the copy model, about how many characters are written in all, and what do you do instead? How many start positions does naive search try for a pattern of length 3 in a text of length 10?
3. A singly linked list holds `10 -> 20 -> 40`. To insert 30 after 20 you write `node30.next = node20.next` and `node20.next = node30`. Why must they run in that order? Why is `removeLast` O(n) in a singly list but O(1) in a doubly list? Name two things a list does better than an array, and one it does worse.
4. What does LIFO mean, and which end of a JavaScript array should be a stack's top? Are `'{[()]}'` and `'([)]'` balanced, and what happens at the point of failure? Evaluate the postfix expression `6 2 3 + -`, showing the stack after each token.
5. Why is `shift()` a poor choice for a big, busy array queue, and name two ways around it. A linked queue holds one item: after `dequeue()`, which two fields must be `null`? A circular queue has capacity 5, `head = 3` and `count = 4`: where does the next `enqueue` write, at which index is the back item, and how do you tell full from empty?
6. A table has 8 buckets and hashes a word by adding up its letter codes (`a` is 97, `b` is 98, `c` is 99). Which bucket does `'cab'` go to? Name another word in the same bucket and say what a chaining table does when two keys share a bucket. Why is this hash weak, and what does multiplying by 31 at each step fix?
7. What is the load factor of a table with 12 entries in 8 buckets, and what should the table do about it? Why must every entry be rehashed after a resize? Why does deleting from a linear-probing table need a tombstone? What triggers the O(n) worst case of a lookup?
8. For the tree below, write the preorder, inorder, postorder and level-order lists. Give its height, its number of leaves and the depth of node 5.

   ```text
           4
         /   \
        9     2
       / \     \
      6   1     8
         /
        5
   ```

9. What is the height of a one-node tree, and what height does this course give the empty tree? Describe the recursive "number of nodes" function in words (base case and combine step). How many nodes does a perfect tree of height 4 have? Why can a recursive walk of a tree with 100,000 nodes crash with a `RangeError`, and how do you avoid it?
10. Insert 6, 3, 9, 1, 4, 8 in that order into an empty BST and draw it. What does an inorder walk give? If you delete 6, which value takes its place and what does the tree look like afterwards? What shape do you get if the same values arrive as 1, 3, 4, 6, 8, 9, and what does a search cost then?
11. Is the tree `10(5(2, 12), 15)` a valid BST (root 10, whose left child 5 has children 2 and 12, and whose right child is 15)? Why does comparing only each node with its parent miss the problem, and what must a correct check pass down? How do you find the 3rd smallest value of a BST without sorting? What is the inorder successor of 4 in the tree you drew for question 10?
12. Write the index formulas for the parent, the left child and the right child of index `i` in an array heap. In the min-heap `[2, 5, 3, 9, 6, 8, 4]`, which values are the children of index 1, and what is the parent of index 6? Push 1 and show the array after every swap. Why is a valid heap not necessarily sorted?
13. Pop from the heap you just built, `[1, 2, 3, 5, 6, 8, 4, 9]`, showing the array after the last item moves to the root and after each swap. Why does pop move the last item to the root, and why does it sift down towards the smaller child? Give the cost of push, pop, peek and heapify. Which kind of heap, of which size, keeps the 3 largest values of a stream?
14. An undirected graph on vertices 0 to 4 has the edges `[0, 1]`, `[0, 2]`, `[1, 2]`, `[2, 3]`. Give every degree and check them with the handshake rule, write the adjacency list, and compute the density. If the same pairs are arrows (a directed graph), what are the out-degree and in-degree of vertex 2? When is an adjacency matrix a better choice than an adjacency list?
15. Choose a structure for each job and say what you give up: (a) find a customer by id among a million; (b) an editor's undo; (c) a print queue served in arrival order; (d) always run the most urgent task next; (e) list the words starting with `ca` in sorted order, when the word list rarely changes; (f) record who is friends with whom. When is a plain array the right answer even though searching it is O(n)?

## Part B: Coding tasks (30 points, 5 points each)

For every task, write your test cases (as `assert` lines) **before** you write the code.

### Task 1: A growing array

Write a class `DynamicArray` that keeps its items in a fixed-size `storage` array made with `new Array(capacity)`, and has the properties `size` (items stored) and `capacity` (slots available). It starts with size 0 and capacity 1. Do not use `push`, `splice` or `slice` on `storage`.

- `push(value)` adds at the end. If the array is full, first move everything into new storage of **double** the capacity.
- `insertAt(index, value)` puts the value at `index` (0 to `size`, where `size` means "at the end"), sliding the later items one place right, and grows first when full. Any other index throws a `RangeError`.
- `get(index)` returns the item, and throws a `RangeError` unless the index is a whole number from 0 to `size - 1`. The spare slots must not be readable.
- `toArray()` returns the stored items as a plain array.

```text
three pushes ('a', 'b', 'c')     ->  size 3, capacity 4
insertAt(1, 'X')                 ->  toArray() is ['a', 'X', 'b', 'c'], capacity 4
insertAt(9, 'Z')                 ->  throws RangeError
get(4)                           ->  throws RangeError
```

### Task 2: Clean a list

Use this node class:

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}
```

Write `removeAll(head, value)` that removes **every** node holding `value` from a singly linked list and returns the new head. Relink the existing nodes; do not copy the list.

```text
removeAll(1 -> 2 -> 1 -> 3, 1)   ->  2 -> 3
removeAll(4 -> 4 -> 4, 4)        ->  null (an empty list)
removeAll(5 -> 6, 9)             ->  5 -> 6
removeAll(null, 1)               ->  null
```

### Task 3: How deep do the brackets go

Write `maxNesting(text)`. The brackets are `()`, `[]` and `{}`; every other character is ignored. Return the greatest number of brackets that are open at the same moment, or `-1` if the brackets are not balanced. Use an array as a stack.

```text
maxNesting('(a[b]{c})')   ->  2
maxNesting('((()))')      ->  3
maxNesting('abc')         ->  0
maxNesting('(]')          ->  -1
maxNesting('(()')         ->  -1
maxNesting(')(')          ->  -1
```

### Task 4: Round robin

Write `roundRobin(jobs, quantum)`. Each job is an object `{ name, time }`. A scheduler takes the job at the front of the line and runs it for at most `quantum` time units. If the job still has time left it goes to the back of the line; otherwise it is finished. Return the names in the order the jobs finish. Do not change the objects in `jobs`. If `quantum` is not a whole number of at least 1, throw a `RangeError`.

```text
roundRobin([{ name: 'A', time: 5 }, { name: 'B', time: 2 }, { name: 'C', time: 4 }], 2)   ->  ['B', 'C', 'A']
roundRobin([{ name: 'X', time: 1 }], 5)                                                    ->  ['X']
roundRobin([], 3)                                                                          ->  []
roundRobin([{ name: 'X', time: 1 }], 0)                                                    ->  throws RangeError
```

### Task 5: A hash map from scratch

Write a class `SimpleMap` for string keys, using **separate chaining**: it has 8 buckets, and each bucket holds a list of `[key, value]` pairs. Do not use `Map`, `Set` or object keys inside it. It must have:

- `bucketIndex(key)`: the hash `hash = (hash * 31 + code) % 8`, repeated for every character `code` of the key, starting from 0.
- `set(key, value)`: adds the pair, or overwrites the value if the key is already stored.
- `get(key)`: the value, or `undefined` if the key is missing. `has(key)`: `true` or `false`.
- `delete(key)`: removes the pair and returns `true`, or returns `false` if the key was missing.
- `size`: the number of stored keys.

The keys `'a'`, `'i'` and `'q'` share a bucket, so they test your chains.

```text
set('a', 1), set('i', 2), set('a', 10)    ->  size is 2, get('a') is 10, get('i') is 2
get('q')                                  ->  undefined (same bucket as 'a', but not stored)
delete('a')                               ->  true, then has('a') is false and get('i') is still 2
delete('zz')                              ->  false
```

### Task 6: A tree as a graph

Use this node class:

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}
```

Write `treeToAdjacencyList(root)`. Treat the binary tree (all values different) as an undirected graph in which every parent-child link is an edge. Return a `Map` from each value to an array of its neighbours: the parent first (if there is one), then the left child, then the right child. Add the entries in preorder. The empty tree gives an empty `Map`, and a single node maps to `[]`.

```text
tree:  1 has children 2 and 3, and 2 has the left child 4
result: 1 -> [2, 3],  2 -> [1, 4],  4 -> [2],  3 -> [1]      (in that order)
```

## Scoring and pass criteria

- **Part A:** 1 point per question answered correctly in substance. A question with several parts counts when all its parts are right in substance; if you missed one part, give yourself the point only when the rest was solid.
- **Part B:** 5 points per task: 2 for the right result on the examples, 2 for the edge cases the task names or implies (empty, one item, both ends, invalid input), 1 for being able to draw it and trace it by hand on one example.
- **Pass:** 36 or more points out of 45, with every coding task attempted.

### If you did not pass

| If you lost points on | Revisit |
|---|---|
| Question 1; Task 1 | [Arrays and Dynamic Arrays](../05-data-structures/01-arrays-and-dynamic-arrays/lesson.md) |
| Question 2; the text scan in Task 3 | [Strings as Data Structures](../05-data-structures/02-strings-as-data-structures/lesson.md) |
| Question 3; Task 2 | [Linked Lists](../05-data-structures/03-linked-lists/lesson.md) |
| Question 4; Task 3 | [Stacks](../05-data-structures/04-stacks/lesson.md) |
| Question 5; Task 4 | [Queues and Deques](../05-data-structures/05-queues-and-deques/lesson.md) |
| Questions 6, 7; Task 5 | [Hashing, Hash Tables and Sets](../05-data-structures/06-hash-tables-and-sets/lesson.md) |
| Questions 8, 9; the traversal in Task 6 | [Trees and Binary Trees](../05-data-structures/07-trees-and-binary-trees/lesson.md) |
| Questions 10, 11 | [Binary Search Trees](../05-data-structures/08-binary-search-trees/lesson.md) |
| Questions 12, 13 | [Heaps and Priority Queues](../05-data-structures/09-heaps-and-priority-queues/lesson.md) |
| Question 14; the neighbour lists in Task 6 | [Graph Fundamentals](../05-data-structures/10-graph-fundamentals/lesson.md) |
| Question 15 | [Choosing the Right Data Structure](../05-data-structures/11-choosing-data-structures/lesson.md) |
| Tests missing the empty or one-item case in Tasks 1-6 | the "Common mistakes" section of the topic behind the task |

Redo problems 21-40 of those topics without hints, wait a couple of days, and retake only the questions you missed.

## Answer Key

### Part A answers

1. After 9 pushes the capacity is 16 and 15 items have been copied. The resizes happen on pushes 2, 3, 5 and 9 (sizes 1, 2, 4 and 8 are copied, capacities 2, 4, 8 and 16): 1 + 2 + 4 + 8 = 15. A push is O(1) amortized because the copies of all resizes add up to less than 2n, so the average cost per push is a constant; a single push can still cost O(n). `insertAt(0, x)` slides all `n` items one place right, so it is O(n).
2. A string cannot be changed in place; `s[0] = 'b'` does nothing in a normal file (it throws a `TypeError` in a strict one), and an edit builds a new string (or goes through an array of characters). Every `+=` copies the whole old text plus one character, so the loop writes 1 + 2 + ... + 1000 = 1000 x 1001 / 2 = 500,500 characters, which is O(n²). Push the pieces into an array and `join` once, which writes about n characters. Naive search tries `n - m + 1 = 10 - 3 + 1 = 8` start positions (0 to 7).
3. `node30.next = node20.next` first makes 30 point at 40 while 20 still does too. If you set `node20.next = node30` first, nothing points at 40 any more except `node20.next`, which you have just overwritten, so the rest of the list is lost (and the second line would then make 30 point at itself). Removing the last node needs the node **before** it. A singly list has to walk `n - 1` steps to find it; a doubly list reads `tail.prev` directly. A list is better at adding or removing at the front, and after a node you already hold (no sliding), and it never copies everything to grow. It is worse at reading by index (`i` steps instead of one) and uses more memory per item.
4. LIFO is "last in, first out": only the newest item is reachable. Use the end of the array as the top, so `push` and `pop` do the work. `'{[()]}'` is balanced: every closer meets the matching opener on top of the stack and the stack is empty at the end. `'([)]'` is not: when `)` arrives the top is `[`, which does not match. For `6 2 3 + -`: push 6, 2, 3 gives `[6, 2, 3]`; `+` pops 3 and 2 and pushes 5, giving `[6, 5]`; `-` pops 5 (the right operand), then 6 (the left), and pushes `6 - 5 = 1`. The answer is 1.
5. `shift()` slides every other item one place, so each dequeue costs O(n). Alternatives: a head index that moves forward, a linked list with `head` and `tail`, or a circular array. After the last `dequeue()` of a linked queue both `head` and `tail` must be `null`; forgetting `tail` leaves a stale node. The next `enqueue` writes at `(head + count) % capacity = (3 + 4) % 5 = 2`, and the back item is at `(3 + 4 - 1) % 5 = 1`. With a `count`, the queue is full when `count === capacity` and empty when `count === 0` (comparing `head` and `tail` alone cannot tell them apart).
6. `'cab'` is 99 + 97 + 98 = 294, and 294 % 8 = 6, so bucket 6. Any anagram, such as `'abc'`, gives the same sum, so it collides. A chaining table keeps both pairs in the bucket's list and compares the keys to find the right one. Adding up the codes ignores the order of the letters (every anagram collides) and the sums bunch into a narrow range. Multiplying by 31 at each step makes the position of a letter matter and spreads the values.
7. 12 / 8 = 1.5, above the usual limit of about 0.75, so the table should double to 16 buckets and rehash. The index is `hashCode % capacity`, which changes when the capacity changes, so an entry left in its old bucket would be looked for in a different one and reported missing. If a deletion emptied a slot, a probe for a later key in the same cluster would stop at the gap and wrongly say "not here"; a tombstone says "something was here, keep walking". The worst case appears when many keys land in one bucket or cluster (a poor hash function or a table that is too full), so a lookup scans about `n` entries.
8. Preorder 4 9 6 1 5 2 8; inorder 6 9 5 1 4 2 8; postorder 6 5 1 9 8 2 4; level-order 4 9 2 6 1 8 5. The longest path is 4, 9, 1, 5, which is 3 edges, so the height is 3. The leaves are 6, 5 and 8, so there are 3. Node 5 is 3 steps below the root, so its depth is 3.
9. One node: height 0 (a leaf). The empty tree: height -1, so that `1 + max(-1, -1)` gives a leaf 0. Size: an empty tree has 0 nodes; otherwise it is 1 plus the size of the left subtree plus the size of the right subtree. A perfect tree of height 4 has `2^(4+1) - 1 = 31` nodes. If the tree is a long chain, the recursion goes 100,000 calls deep and overflows the call stack. Keep your own stack (or queue) in an array and loop instead.
10. The tree is 6 at the root; 3 on the left with children 1 and 4; 9 on the right with the left child 8. Inorder gives 1 3 4 6 8 9 (sorted). Deleting 6, which has two children, copies the inorder successor (the smallest value in the right subtree, 8) into the root and then deletes that 8 from the right subtree, where it is a leaf and can simply be unlinked. The tree is now 8 at the root; 3 (with 1 and 4) on the left; 9 on the right. Inserting 1, 3, 4, 6, 8, 9 in sorted order makes every node the right child of the previous one: a chain of height 5. Searching costs O(n), not O(log n).
11. It is not valid: 12 is in the left subtree of 10 but is larger than 10. Comparing only with the parent passes, because 12 > 5. A correct check passes limits down: going left sets an upper limit (the node's value), going right sets a lower limit, and every node must lie strictly between the two. For the 3rd smallest value, do an inorder walk, count the nodes as you visit them and stop at the third, which costs O(h + k). The node 4 has no right subtree, so its successor is the nearest ancestor of which it lies in the left subtree: 6.
12. Parent `Math.floor((i - 1) / 2)`, left child `2i + 1`, right child `2i + 2`. The children of index 1 are at indexes 3 and 4: the values 9 and 6. The parent of index 6 is at `Math.floor(5 / 2) = 2`: the value 3. Push 1: append, giving `[2, 5, 3, 9, 6, 8, 4, 1]`; its parent (index 3) is 9, so swap: `[2, 5, 3, 1, 6, 8, 4, 9]`; the new parent (index 1) is 5, so swap: `[2, 1, 3, 5, 6, 8, 4, 9]`; the new parent (index 0) is 2, so swap: `[1, 2, 3, 5, 6, 8, 4, 9]`; it is now the root, so stop. The heap rule only says every parent is at most its children, so siblings and cousins are unordered: 8 comes before 4 in the result.
13. Remove 1, move the last item (9) to the root: `[9, 2, 3, 5, 6, 8, 4]`. Its children are 2 and 3; swap with the smaller (2): `[2, 9, 3, 5, 6, 8, 4]`. Its children are 5 and 6; swap with 5: `[2, 5, 3, 9, 6, 8, 4]`. It has no children now, so stop. Moving the last item keeps the tree complete with no gap; sifting towards the smaller child keeps the rule true, because the smaller child can safely become the parent of its sibling. Push and pop are O(log n), peek is O(1), heapify is O(n). To keep the 3 largest, use a **min**-heap of size 3: its root is the smallest of the three, so a new value that beats the root replaces it.
14. Degrees: vertex 0 has 2, vertex 1 has 2, vertex 2 has 3, vertex 3 has 1, vertex 4 has 0. They add up to 8, which is twice the 4 edges, as the handshake rule says. Adjacency list: `0: [1, 2]`, `1: [0, 2]`, `2: [0, 1, 3]`, `3: [2]`, `4: []`. With 5 vertices the most possible edges is `5 x 4 / 2 = 10`, so the density is 4 / 10 = 0.4. As arrows (0 to 1, 0 to 2, 1 to 2, 2 to 3), vertex 2 has out-degree 1 (the arrow to 3) and in-degree 2 (from 0 and 1). A matrix is better for a small or dense graph, or when "is there an edge from u to v?" must be O(1); for a sparse graph the list's O(V + E) memory wins.
15. (a) A `Map` keyed by id: O(1) average lookup; you give up sorted order. (b) A stack: only the newest action is ever needed. (c) A queue (a linked queue or a head-index array, not `shift`): first in, first out; you give up reading by position. (d) A heap (priority queue): O(log n) to add and to take the most urgent; you give up searching by key and sorted order. (e) A sorted array (or a balanced BST if inserts are frequent): the words with a given prefix sit side by side; you give up cheap inserts, which are O(n) in a sorted array. (f) A graph, stored as an adjacency list. A plain array is right when `n` is small: a scan of eight items is fast and simple, and a fancier structure only adds code and memory.

A check of the arithmetic in these answers (verified by running it):

```js
let capacity = 1;
let size = 0;
let copies = 0;
for (let push = 1; push <= 9; push += 1) {
  if (size === capacity) {
    copies += size;
    capacity *= 2;
  }
  size += 1;
}
console.log(capacity, copies, (1000 * 1001) / 2, 294 % 8);
console.log(12 / 8, 2 ** 5 - 1, (3 + 4) % 5, (3 + 4 - 1) % 5, Math.floor((6 - 1) / 2));
```

```output
16 15 500500 6
1.5 31 2 1 2
```

### Part B solutions

Each solution is a complete program with assertions. The validator runs them all.

**Task 1.** `size` and `capacity` are separate: loops and bounds checks use `size`, and growth is decided by comparing the two. Grow **before** writing, and slide from the back when inserting:

```js
const assert = require('node:assert/strict');

class DynamicArray {
  constructor() {
    this.size = 0;
    this.capacity = 1;
    this.storage = new Array(this.capacity);
  }

  resize(newCapacity) {
    const bigger = new Array(newCapacity);
    for (let i = 0; i < this.size; i += 1) {
      bigger[i] = this.storage[i];
    }
    this.storage = bigger;
    this.capacity = newCapacity;
  }

  push(value) {
    if (this.size === this.capacity) {
      this.resize(this.capacity * 2);
    }
    this.storage[this.size] = value;
    this.size += 1;
  }

  insertAt(index, value) {
    if (!Number.isInteger(index) || index < 0 || index > this.size) {
      throw new RangeError(`index must be from 0 to ${this.size}, got ${index}`);
    }
    if (this.size === this.capacity) {
      this.resize(this.capacity * 2);
    }
    for (let i = this.size; i > index; i -= 1) {
      this.storage[i] = this.storage[i - 1];
    }
    this.storage[index] = value;
    this.size += 1;
  }

  get(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.size) {
      throw new RangeError(`index must be from 0 to ${this.size - 1}, got ${index}`);
    }
    return this.storage[index];
  }

  toArray() {
    const items = [];
    for (let i = 0; i < this.size; i += 1) {
      items.push(this.storage[i]);
    }
    return items;
  }
}

const list = new DynamicArray();
assert.equal(list.size, 0);
assert.equal(list.capacity, 1);
assert.deepEqual(list.toArray(), []);
list.push('a');
assert.equal(list.capacity, 1);
list.push('b');
assert.equal(list.capacity, 2);
list.push('c');
assert.equal(list.size, 3);
assert.equal(list.capacity, 4);
list.insertAt(1, 'X');
assert.deepEqual(list.toArray(), ['a', 'X', 'b', 'c']);
assert.equal(list.capacity, 4);
list.insertAt(4, 'Z');
assert.deepEqual(list.toArray(), ['a', 'X', 'b', 'c', 'Z']);
assert.equal(list.capacity, 8);
list.insertAt(0, 'F');
assert.equal(list.get(0), 'F');
assert.equal(list.get(5), 'Z');
assert.throws(() => list.get(6), RangeError);
assert.throws(() => list.get(-1), RangeError);
assert.throws(() => list.get(1.5), RangeError);
assert.throws(() => list.insertAt(7, 'Q'), RangeError);
assert.throws(() => list.insertAt(-1, 'Q'), RangeError);
console.log('Task 1 passed');
```

```output
Task 1 passed
```

**Task 2.** A dummy head in front of the list means the first node needs no special case. `previous` stays on the last kept node; when the node after it must go, link past it **without** moving `previous`, so that two doomed nodes in a row are both removed:

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function fromArray(values) {
  let head = null;
  for (let i = values.length - 1; i >= 0; i -= 1) {
    head = new ListNode(values[i], head);
  }
  return head;
}

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function removeAll(head, value) {
  const dummy = new ListNode(null, head);
  let previous = dummy;
  while (previous.next !== null) {
    if (previous.next.value === value) {
      previous.next = previous.next.next;
    } else {
      previous = previous.next;
    }
  }
  return dummy.next;
}

assert.deepEqual(toArray(removeAll(fromArray([1, 2, 1, 3]), 1)), [2, 3]);
assert.equal(removeAll(fromArray([4, 4, 4]), 4), null);
assert.deepEqual(toArray(removeAll(fromArray([5, 6]), 9)), [5, 6]);
assert.equal(removeAll(null, 1), null);
assert.deepEqual(toArray(removeAll(fromArray([7, 8, 7, 7]), 7)), [8]);
assert.deepEqual(toArray(removeAll(fromArray([0, 1, 0]), 0)), [1]);
const kept = fromArray([2, 3]);
assert.equal(removeAll(new ListNode(1, kept), 1), kept);
console.log('Task 2 passed');
```

```output
Task 2 passed
```

**Task 3.** Push each opener; the stack's length is the current depth. A closer must meet its partner on top: `pop()` on an empty stack gives `undefined`, which never matches, so a closer with nothing open also returns -1. At the end, anything left on the stack was never closed:

```js
const assert = require('node:assert/strict');

function maxNesting(text) {
  const partner = { ')': '(', ']': '[', '}': '{' };
  const stack = [];
  let deepest = 0;
  for (const char of text) {
    if (char === '(' || char === '[' || char === '{') {
      stack.push(char);
      if (stack.length > deepest) {
        deepest = stack.length;
      }
    } else if (partner[char] !== undefined) {
      if (stack.pop() !== partner[char]) {
        return -1;
      }
    }
  }
  return stack.length === 0 ? deepest : -1;
}

assert.equal(maxNesting('(a[b]{c})'), 2);
assert.equal(maxNesting('((()))'), 3);
assert.equal(maxNesting('abc'), 0);
assert.equal(maxNesting(''), 0);
assert.equal(maxNesting('(]'), -1);
assert.equal(maxNesting('(()'), -1);
assert.equal(maxNesting(')('), -1);
assert.equal(maxNesting('([)]'), -1);
assert.equal(maxNesting('()[]{}'), 1);
assert.equal(maxNesting('{[()()]}'), 3);
console.log('Task 3 passed');
```

```output
Task 3 passed
```

**Task 4.** Copy the jobs first, so the caller's objects are left alone. Take the front job, give it one turn, and either send it to the back or record it as finished. An array with `shift` is fine at this size; a head index would avoid the slide for a very long line:

```js
const assert = require('node:assert/strict');

function roundRobin(jobs, quantum) {
  if (!Number.isInteger(quantum) || quantum < 1) {
    throw new RangeError(`quantum must be a whole number of at least 1, got ${quantum}`);
  }
  const line = jobs.map((job) => ({ name: job.name, left: job.time }));
  const finished = [];
  while (line.length > 0) {
    const current = line.shift();
    current.left -= quantum;
    if (current.left > 0) {
      line.push(current);
    } else {
      finished.push(current.name);
    }
  }
  return finished;
}

const jobs = [{ name: 'A', time: 5 }, { name: 'B', time: 2 }, { name: 'C', time: 4 }];
assert.deepEqual(roundRobin(jobs, 2), ['B', 'C', 'A']);
assert.deepEqual(jobs, [{ name: 'A', time: 5 }, { name: 'B', time: 2 }, { name: 'C', time: 4 }]);
assert.deepEqual(roundRobin([{ name: 'X', time: 1 }], 5), ['X']);
assert.deepEqual(roundRobin([], 3), []);
assert.deepEqual(roundRobin([{ name: 'A', time: 2 }, { name: 'B', time: 1 }], 1), ['B', 'A']);
assert.deepEqual(roundRobin(jobs, 10), ['A', 'B', 'C']);
assert.throws(() => roundRobin([{ name: 'X', time: 1 }], 0), RangeError);
assert.throws(() => roundRobin([], 1.5), RangeError);
console.log('Task 4 passed');
```

```output
Task 4 passed
```

**Task 5.** Every bucket is its own array (never `fill([])`, which would share one). A shared bucket does not prove a matching key, so every lookup compares the keys. Overwriting must not change `size`:

```js
const assert = require('node:assert/strict');

class SimpleMap {
  constructor() {
    this.buckets = Array.from({ length: 8 }, () => []);
    this.size = 0;
  }

  bucketIndex(key) {
    let hash = 0;
    for (let i = 0; i < key.length; i += 1) {
      hash = (hash * 31 + key.charCodeAt(i)) % 8;
    }
    return hash;
  }

  findPair(key) {
    return this.buckets[this.bucketIndex(key)].find((pair) => pair[0] === key);
  }

  set(key, value) {
    const pair = this.findPair(key);
    if (pair !== undefined) {
      pair[1] = value;
      return;
    }
    this.buckets[this.bucketIndex(key)].push([key, value]);
    this.size += 1;
  }

  get(key) {
    const pair = this.findPair(key);
    return pair === undefined ? undefined : pair[1];
  }

  has(key) {
    return this.findPair(key) !== undefined;
  }

  delete(key) {
    const bucket = this.buckets[this.bucketIndex(key)];
    const at = bucket.findIndex((pair) => pair[0] === key);
    if (at === -1) {
      return false;
    }
    bucket.splice(at, 1);
    this.size -= 1;
    return true;
  }
}

const map = new SimpleMap();
assert.equal(map.bucketIndex('a'), map.bucketIndex('i'));
assert.equal(map.bucketIndex('a'), map.bucketIndex('q'));
assert.notEqual(map.bucketIndex('a'), map.bucketIndex('b'));
map.set('a', 1);
map.set('i', 2);
map.set('a', 10);
assert.equal(map.size, 2);
assert.equal(map.get('a'), 10);
assert.equal(map.get('i'), 2);
assert.equal(map.get('q'), undefined);
assert.equal(map.has('q'), false);
assert.equal(map.delete('a'), true);
assert.equal(map.has('a'), false);
assert.equal(map.get('i'), 2);
assert.equal(map.delete('zz'), false);
assert.equal(map.size, 1);
map.set('b', 0);
assert.equal(map.get('b'), 0);
assert.equal(map.has('b'), true);
assert.equal(map.buckets[map.bucketIndex('b')].length, 1);
console.log('Task 5 passed');
```

```output
Task 5 passed
```

**Task 6.** Every node is handed the value of its parent (`null` for the root), builds its neighbour list, and recurses on both children. The check `parentValue !== null` is used instead of a truthiness test so that a parent with the value 0 still counts. The neighbour lists have `2 x (n - 1)` entries in total: the handshake rule for a tree:

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function treeToAdjacencyList(root) {
  const graph = new Map();

  function visit(node, parentValue) {
    if (node === null) {
      return;
    }
    const neighbours = [];
    if (parentValue !== null) {
      neighbours.push(parentValue);
    }
    if (node.left !== null) {
      neighbours.push(node.left.value);
    }
    if (node.right !== null) {
      neighbours.push(node.right.value);
    }
    graph.set(node.value, neighbours);
    visit(node.left, node.value);
    visit(node.right, node.value);
  }

  visit(root, null);
  return graph;
}

const tree = new TreeNode(1, new TreeNode(2, new TreeNode(4)), new TreeNode(3));
const graph = treeToAdjacencyList(tree);
assert.deepEqual([...graph], [[1, [2, 3]], [2, [1, 4]], [4, [2]], [3, [1]]]);
let entries = 0;
for (const neighbours of graph.values()) {
  entries += neighbours.length;
}
assert.equal(entries, 2 * (graph.size - 1));
assert.deepEqual([...treeToAdjacencyList(null)], []);
assert.deepEqual([...treeToAdjacencyList(new TreeNode(7))], [[7, []]]);
assert.deepEqual([...treeToAdjacencyList(new TreeNode(0, new TreeNode(1)))], [[0, [1]], [1, [0]]]);
console.log('Task 6 passed');
```

```output
Task 6 passed
```

### Marking Part B

For each task, award 2 points if all the examples give the right result, 2 if your edge cases (empty, one item, both ends, invalid input) behave like the key's, and 1 if you can draw the structure and trace your code by hand on one example. Add up Parts A and B and compare with the pass mark.

**Next:** [Phase 6: Searching and Sorting Algorithms](../06-searching-and-sorting/README.md)
