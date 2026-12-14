# Linked Lists: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Strings as Data Structures](../02-strings-as-data-structures/lesson.md) and everything before it. Read the [Linked Lists lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Create nodes and connect them into a singly linked list, and say what every `next` arrow points at.
- Walk a list safely with `current`, `previous` and counters, including the empty list and the one-node list.
- Add and remove nodes at the front, at the back, at an index, after a node you hold, and by value, keeping the head (and tail) correct.
- Use a **dummy head** (sentinel) so that the first node needs no special case.
- Reverse a list, or part of it, by turning arrows around without losing the rest of the list.
- Merge, split, partition, rotate and re-order lists by changing arrows instead of copying values.
- Build and use **doubly linked lists** and explain exactly when `prev` arrows help.
- Wrap nodes in a class that tracks `head`, `tail` and `size`.
- Compare a linked list with an array for each operation and state the cost honestly.

## The concept in brief

A linked list is a chain of **nodes**. Each node holds a `value` and a `next` reference to the following node. The last node's `next` is `null`. You keep only the **head**, the first node, and reach everything else by following arrows.

```text
head
 |
 v
+----+------+      +----+------+      +----+------+
| 10 |  *---+----> | 20 |  *---+----> | 30 | null |
+----+------+      +----+------+      +----+------+
```

Changing the list means changing arrows. Inserting a node needs two arrow changes, and removing a node needs one, as long as you are standing at the right node. Standing at the right node costs a walk from the head, so reading by index is O(n), while front changes are O(1). A **doubly** linked list adds a `prev` arrow to every node so that you can also step backwards and remove a held node in O(1).

## Syntax and important rules

```text
node.value                 the data
node.next                  the next node, or null at the end
while (current !== null)   visit every node (safe for the empty list)
while (last.next !== null) stop ON the last node (the list must not be empty)
new ListNode(v, nextNode)  create a node that already points forward
```

Rules that prevent most bugs:

1. **Check the empty list first.** `head === null` means there is nothing to read.
2. **Save before you overwrite.** Store `current.next` in a variable before you change `current.next`.
3. **Connect forward first.** When inserting, set the new node's `next` before changing the earlier node's `next`.
4. **Deleting needs the node before.** Keep a `previous` node, or use a dummy head.
5. **Functions that might change the head return the new head.** Always write `head = someFunction(head, ...)`.
6. **The last node must point at `null`.** Make sure no removed or moved node is still reachable.
7. **Test the edge cases every time:** empty list, one node, first node, last node, value or index not present.
8. **Compare values with `node.value`, and nodes with `===`.** A node and a value are never equal.

## Worked examples

### Worked Example 1: Count the nodes above a limit

**Restate the task.** Given the head of a list of numbers and a number `limit`, return how many nodes hold a value **greater than** `limit`.

**Inputs and outputs.** Input: `head` (a list or `null`) and `limit` (a number). Output: a whole number, `0` or more.

**Solve it by hand first.** For `3 -> 9 -> 4 -> 12 -> 7 -> null` and `limit = 5`, point a finger at each node in turn and keep a tally. 3 is not above 5. 9 is, tally 1. 4 is not. 12 is, tally 2. 7 is, tally 3. We ran out of nodes, so the answer is `3`. An empty list has no nodes to count, so the answer is `0`.

**Pseudocode.**

```text
count = 0
current = head
while current is not null:
    if current.value > limit: count = count + 1
    current = current.next
return count
```

**Code, with its verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function countAbove(head, limit) {
  let count = 0;
  let current = head;
  while (current !== null) {
    if (current.value > limit) {
      count += 1;
    }
    current = current.next;
  }
  return count;
}

const sample = arrayToList([3, 9, 4, 12, 7]);
console.log(countAbove(sample, 5));
console.log(countAbove(sample, 20));
console.log(countAbove(null, 5));
```

```output
3
0
0
```

**Test.** The three printed lines cover a typical case (`3`), a limit nothing exceeds (`0`) and the empty list (`0`). **Cost.** One pass: O(n) time, O(1) auxiliary space.

### Worked Example 2: Repeat every node

**Restate the task.** Change the list in place so that every node is immediately followed by a copy of itself: `1 -> 2 -> 3` becomes `1 -> 1 -> 2 -> 2 -> 3 -> 3`. Return the head.

**Inputs and outputs.** Input: `head`. Output: the same head (the first node does not change), now leading to the longer list. An empty list stays empty.

**Solve it by hand first.** Stand on node 1. Make a new node holding 1 that points at what node 1 points at (node 2). Then point node 1 at the new node. The list reads `1 -> 1 -> 2 -> 3`. Now where should your finger go? Not to the new node, because we would copy it again and never stop. Move to the node **after** the copy, which is node 2, and repeat.

**Pseudocode.**

```text
current = head
while current is not null:
    copy = new node with current.value, pointing at current.next    (forward first)
    current.next = copy
    current = copy.next                                             (skip over the copy)
return head
```

**Code, with its verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

function duplicateEveryNode(head) {
  let current = head;
  while (current !== null) {
    const copy = new ListNode(current.value, current.next);
    current.next = copy;
    current = copy.next;
  }
  return head;
}

console.log(listToArray(duplicateEveryNode(arrayToList([1, 2, 3]))));
console.log(listToArray(duplicateEveryNode(arrayToList([7]))));
console.log(duplicateEveryNode(null));
```

```output
[ 1, 1, 2, 2, 3, 3 ]
[ 7, 7 ]
null
```

**Test.** A three-node list, a one-node list and the empty list. **Cost.** O(n) time, and O(n) extra space because we create n new nodes (this is output space; auxiliary space besides the new nodes is O(1)).

## How to use this file

1. **Set up once.** Create a practice file, for example `practice.js`. Paste the **helper kit** below at the top. The kit gives you the node class and two helpers: `arrayToList` builds a list from an array so that you can write tests quickly, and `listToArray` reads a list back into an array so that you can compare results with `assert.deepEqual`.

   ```js
   const assert = require('node:assert/strict');

   class ListNode {
     constructor(value, next = null) {
       this.value = value;
       this.next = next;
     }
   }

   // Test helpers: build a list from an array, and read a list back into an array.
   function arrayToList(values) {
     let head = null;
     let tail = null;
     for (const value of values) {
       const node = new ListNode(value);
       if (head === null) {
         head = node;
       } else {
         tail.next = node;
       }
       tail = node;
     }
     return head;
   }

   function listToArray(head) {
     const values = [];
     let current = head;
     while (current !== null) {
       values.push(current.value);
       current = current.next;
     }
     return values;
   }
   ```

2. **Reading the notation.** In the examples, `1 -> 2 -> 3 -> null` means a list with three nodes. `null` on its own means the empty list (the head is `null`). When a problem says "Input: `head = 1 -> 2 -> 3 -> null`", the matching test is `solveIt(arrayToList([1, 2, 3]))`. When the output is a list, compare it with `assert.deepEqual(listToArray(result), [1, 2, 3])`.
3. **Try first, on paper.** Draw the boxes and arrows for the example, then for the empty list and the one-node list. Most failures are visible on paper before they are visible in code.
4. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
5. **Test with the edge cases yourself.** Empty, one node, first node, last node, missing value. Write your own `assert` lines.
6. **Compare with the solution** only after you have a passing version. Each solution is a complete program that you can run on its own, and shows a dry run and its complexity.
7. The middle of a list and the position `n` from the end are found by **counting** the nodes first. Single-pass tricks for those belong to a later topic.
8. **Classes.** Problems 38, 48, 49 and 50 ask you to complete a `class`. The class recap box in section D of the lesson explains `constructor`, `this` and methods, and the starter code already contains the constructor.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add small variations and reasoning). Problems 21-30 are Basic (combining ideas and handling edge cases). Problems 31-40 are Intermediate. Problems 41-50 are Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Link Three Nodes by Hand | Beginner | creating nodes and setting `next` |
| 2 | Peek at the Head | Beginner | reading the head, guarding the empty list |
| 3 | Count the Nodes | Beginner | traversal with a counter |
| 4 | Sum the Values | Beginner | traversal with an accumulator |
| 5 | Print a List as a String | Beginner | traversal that builds text |
| 6 | Value of the Last Node | Beginner | stopping on the last node |
| 7 | Search for a Value | Beginner | linear search with early return |
| 8 | Prepend a Value | Beginner | adding at the front and returning the new head |
| 9 | Append a Value | Beginner | walking to the tail, the empty-list case |
| 10 | Read the Value at an Index | Beginner | walking a counted number of steps |
| 11 | Index of the Last Match | Beginner | walking past matches and remembering the latest |
| 12 | Split a List at an Index | Beginner | cutting a link |
| 13 | Binary List to Number | Beginner | accumulating digits along a walk |
| 14 | Remove the First Node | Beginner | moving the head |
| 15 | Remove the Last Node | Beginner | stopping one node early |
| 16 | Build a List in Reverse Order | Beginner | repeated prepend |
| 17 | Copy a List | Beginner | new nodes versus shared nodes |
| 18 | Insert After a Given Node | Beginner | the two-arrow insert in the right order |
| 19 | Remove After a Given Node | Beginner | bypassing a node |
| 20 | Compare Two Lists | Beginner | walking two lists at once |
| 21 | Insert at an Index | Basic | general insert with edge cases |
| 22 | Delete the First Match | Basic | delete by value with a previous node |
| 23 | Delete at an Index | Basic | general delete with validation |
| 24 | Fix the Lost Tail | Basic | repairing wrong arrow order |
| 25 | Remove Odd Values with a Dummy Head | Basic | the dummy head technique and consecutive removals |
| 26 | Reverse a List Recursively | Basic | recursion on a list, turning arrows around |
| 27 | Middle Node by Counting | Basic | counting then walking half way |
| 28 | Nth Node from the End | Basic | converting "from the end" to an index |
| 29 | Palindrome via Array Copy | Basic | copying to an array, then in-place reversal |
| 30 | Build a Doubly Linked List | Basic | setting both `next` and `prev` |
| 31 | Merge Two Sorted Lists | Intermediate | dummy head and relinking |
| 32 | Remove Duplicates from a Sorted List | Intermediate | skipping equal neighbours |
| 33 | Remove the Nth Node from the End | Intermediate | counting plus dummy-head deletion |
| 34 | Partition Around a Pivot | Intermediate | two chains joined together |
| 35 | Add Two Numbers Stored Backwards | Intermediate | carry handling while building a list |
| 36 | Rotate a List to the Right | Intermediate | finding the new head and closing the cut |
| 37 | Swap Nodes in Pairs | Intermediate | rewiring three arrows per pair |
| 38 | A List Class with a Tail Pointer | Intermediate | keeping `head`, `tail` and `size` consistent |
| 39 | Unlink a Node from a Doubly Linked List | Intermediate | head, tail and middle removal in O(1) |
| 40 | The Hidden Quadratic of Index Loops | Intermediate | counting arrow-follows, then optimizing |
| 41 | Reverse a Sublist | Medium | reversing a middle section and reconnecting |
| 42 | Reverse Nodes in Groups of k | Medium | repeated segment reversal |
| 43 | Find the Intersection of Two Lists | Medium | shared nodes, length alignment |
| 44 | Insertion Sort on a List | Medium | sorted insertion by relinking |
| 45 | Merge Many Sorted Lists | Medium | combining merge operations, comparing strategies |
| 46 | Deep Copy with Random Pointers | Medium | mapping old nodes to new nodes |
| 47 | Reverse a Doubly Linked List | Medium | swapping `prev` and `next` |
| 48 | Walk from the Nearer End | Medium | using both ends of a doubly list |
| 49 | A Playlist with a Cursor | Medium | a small design with a moving position |
| 50 | Design a Linked List Class | Medium | a full class with a dummy head and size |

## Problems

### Problem 01: Link Three Nodes by Hand

- **Difficulty:** Beginner
- **Concepts:** `new ListNode`, setting `next`, returning the head
- **Problem description:** Build a list holding three given values in order. Create the three nodes yourself and connect them with `.next` assignments (no loop, no array). Return the first node, because the head is the list.
- **Input:** `first`, `second`, `third`: any three values.
- **Output:** The head of the list `first -> second -> third -> null`.
- **Constraints:** Exactly three values; they may be equal.
- **Example:**

  ```text
  Input:  buildThreeNodeChain('a', 'b', 'c')
  Output: a -> b -> c -> null
  Input:  buildThreeNodeChain(1, 1, 1)
  Output: 1 -> 1 -> 1 -> null    (three separate nodes with equal values)
  ```

- **Explanation:** The first node's `next` is set to the second node, and the second node's `next` to the third. The third keeps the default `next`, `null`, so the chain ends there.
- **Hints:**
  - **Hint 1:** Create each node with `new ListNode(...)` and give each its own variable.
  - **Hint 2:** A new node starts with `next` equal to `null`. Which two nodes need their `next` changed?
  - **Hint 3:** Point node 1 at node 2, point node 2 at node 3, then return node 1.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function buildThreeNodeChain(first, second, third) {
    // TODO: create three nodes, connect them with .next, return the first node
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Peek at the Head

- **Difficulty:** Beginner
- **Concepts:** the empty list, `head === null`, `head.value`
- **Problem description:** Return the value in the first node without changing the list. An empty list has no first node, so return `null` for it. This is the guard that protects every other list function.
- **Input:** `head`: the first node, or `null` for an empty list.
- **Output:** The head's value, or `null` when the list is empty.
- **Constraints:** Stored values are numbers or strings, never `null`. A value may be `0` or `''`, and must still be returned.
- **Example:**

  ```text
  Input:  peekHeadValue(7 -> 8 -> null)
  Output: 7
  Input:  peekHeadValue(null)
  Output: null
  ```

- **Explanation:** The first call reads the head node's `7`. The second has no node, and `null.value` would throw, so we check first.
- **Hints:**
  - **Hint 1:** What is `head` for an empty list, and what does `null.value` do?
  - **Hint 2:** Put an `if` at the top that handles the empty list.
  - **Hint 3:** If the list is empty, answer `null`; otherwise answer the head node's value. Do not test the value for truthiness, because `0` is valid.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function peekHeadValue(head) {
    // TODO: return the first value, or null for an empty list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Count the Nodes

- **Difficulty:** Beginner
- **Concepts:** traversal, `while (current !== null)`, counter
- **Problem description:** An array knows its `length`; a bare list does not, because you hold only the head. Count the nodes by walking from the head to the end.
- **Input:** `head`: the first node, or `null`.
- **Output:** The number of nodes.
- **Constraints:** `0 <= nodes <= 100000`. The list has no loops.
- **Example:**

  ```text
  Input:  countNodes(4 -> 8 -> 6 -> null)
  Output: 3
  Input:  countNodes(null)
  Output: 0
  ```

- **Explanation:** Three nodes are visited. For the empty list the loop body never runs, so the counter stays `0`.
- **Hints:**
  - **Hint 1:** You need a counter and a "finger" variable that moves along the list.
  - **Hint 2:** Loop while the finger is not `null`; inside, add one and move the finger.
  - **Hint 3:** `count = 0; current = head; while current is not null: count = count + 1; current = current.next`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function countNodes(head) {
    // TODO: walk the list and count the nodes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Sum the Values

- **Difficulty:** Beginner
- **Concepts:** traversal, accumulator
- **Problem description:** Add up every value in a list of numbers. It is the same walk as counting, but you collect the values. The sum of an empty list is `0`.
- **Input:** `head`: the first node of a list of numbers, or `null`.
- **Output:** The sum of all values.
- **Constraints:** Every value is a finite number (it may be negative or zero). `0 <= nodes <= 100000`.
- **Example:**

  ```text
  Input:  sumNodeValues(5 -> 10 -> -3 -> null)
  Output: 12
  Input:  sumNodeValues(null)
  Output: 0
  ```

- **Explanation:** `5 + 10 + (-3)` is `12`. The empty list adds nothing, so the starting total `0` is returned.
- **Hints:**
  - **Hint 1:** What should a total start at so that an empty list gives the right answer?
  - **Hint 2:** Walk the list and add `current.value` at each node.
  - **Hint 3:** `total = 0; current = head; while current is not null: total = total + current.value; current = current.next`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function sumNodeValues(head) {
    // TODO: add up every node's value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Print a List as a String

- **Difficulty:** Beginner
- **Concepts:** traversal, `String(...)`, `join`
- **Problem description:** Printing a list object shows a confusing pile of nested objects. Return readable text instead: each value, an arrow, and a final `null`, as in the diagrams in this file. An empty list gives `'null'`.
- **Input:** `head`: the first node of a list of numbers or strings, or `null`.
- **Output:** A string such as `'1 -> 2 -> 3 -> null'`.
- **Constraints:** The separator is exactly `' -> '`.
- **Example:**

  ```text
  Input:  listToString(1 -> 2 -> 3 -> null)
  Output: '1 -> 2 -> 3 -> null'
  Input:  listToString(null)
  Output: 'null'
  ```

- **Explanation:** The values become `'1'`, `'2'`, `'3'`, then the piece `'null'` is added and everything is joined with `' -> '`. An empty list has only the piece `'null'`.
- **Hints:**
  - **Hint 1:** Collect the pieces in an array and join once at the end, as the strings topic suggested.
  - **Hint 2:** Push `String(current.value)` while walking, and push `'null'` after the loop.
  - **Hint 3:** `parts = []; walk and push String(value); push 'null'; return parts joined with ' -> '`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function listToString(head) {
    // TODO: return text such as '1 -> 2 -> 3 -> null'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Value of the Last Node

- **Difficulty:** Beginner
- **Concepts:** stopping on the last node, `last.next !== null`
- **Problem description:** Return the value stored in the last node. Unlike an array, a list has no `length - 1` shortcut: you must walk until the node whose `next` is `null`. For an empty list return `null`.
- **Input:** `head`: the first node, or `null`.
- **Output:** The last node's value, or `null` for an empty list.
- **Constraints:** Stored values are numbers or strings, never `null`.
- **Example:**

  ```text
  Input:  lastNodeValue(3 -> 9 -> 4 -> null)
  Output: 4
  Input:  lastNodeValue(null)
  Output: null
  ```

- **Explanation:** Starting at `3`, the node `3` has a next, so move; node `9` has a next, so move; node `4` has `next` equal to `null`, so stop and return `4`.
- **Hints:**
  - **Hint 1:** How can you recognise the last node while standing on it?
  - **Hint 2:** Use the loop that stops ON the last node: `while (last.next !== null)`. What must you check before it?
  - **Hint 3:** If the list is empty return `null`. Otherwise `last = head; while last.next is not null: last = last.next; return last.value`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function lastNodeValue(head) {
    // TODO: walk to the last node and return its value (null for an empty list)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Search for a Value

- **Difficulty:** Beginner
- **Concepts:** linear search, early `return`, comparing `current.value`
- **Problem description:** Report whether a value occurs anywhere in the list. Stop as soon as you find it, because there is no reason to keep walking.
- **Input:** `head`: the first node, or `null`. `target`: a number or string.
- **Output:** `true` if some node holds `target`, otherwise `false`.
- **Constraints:** Compare with `===`. Values are numbers or strings.
- **Example:**

  ```text
  Input:  containsValue(4 -> 8 -> 6 -> null, 8)
  Output: true
  Input:  containsValue(4 -> 8 -> 6 -> null, 5)
  Output: false
  ```

- **Explanation:** Walking `4`, then `8`, finds a match at the second node, so `true` is returned at once. For `5` every node fails, the finger reaches `null`, and the answer is `false`. An empty list is `false` too.
- **Hints:**
  - **Hint 1:** What do you compare with `target`: the node or the node's value?
  - **Hint 2:** Walk the list. Inside the loop, return `true` on a match. Where should `return false` go?
  - **Hint 3:** `while current is not null: if current.value equals target return true; current = current.next` then `return false` after the loop.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function containsValue(head, target) {
    // TODO: return true if any node holds target, otherwise false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Prepend a Value

- **Difficulty:** Beginner
- **Concepts:** adding at the front, returning the new head
- **Problem description:** Add a new node holding `value` at the front of a list and return the new head. This is the operation a linked list does best: nothing needs to move.
- **Input:** `head`: the first node, or `null`. `value`: the value to add.
- **Output:** The head of the longer list.
- **Constraints:** The old nodes must not be copied or changed.
- **Example:**

  ```text
  Input:  prependValue(2 -> 3 -> null, 1)
  Output: 1 -> 2 -> 3 -> null
  Input:  prependValue(null, 5)
  Output: 5 -> null
  ```

- **Explanation:** The new node points at the old head, so the old list becomes its tail. The new node is now the first node, so it is returned. For the empty list the new node points at `null`.
- **Hints:**
  - **Hint 1:** Which node should the new node point at?
  - **Hint 2:** The constructor takes a second argument for `next`. Does the empty list need a separate case?
  - **Hint 3:** Make a new node whose `next` is the old head. That node is the new head, so return it.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function prependValue(head, value) {
    // TODO: return a new head whose next is the old head
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Append a Value

- **Difficulty:** Beginner
- **Concepts:** walking to the tail, the empty-list case
- **Problem description:** Add a new node holding `value` at the **end** of a list and return the head. Without a tail pointer you must find the last node by walking. Handle the empty list, where the new node itself becomes the head.
- **Input:** `head`: the first node, or `null`. `value`: the value to add.
- **Output:** The head of the longer list (the same head as before, unless the list was empty).
- **Constraints:** Change the existing list in place; do not copy the old nodes.
- **Example:**

  ```text
  Input:  appendValue(1 -> 2 -> null, 3)
  Output: 1 -> 2 -> 3 -> null
  Input:  appendValue(null, 9)
  Output: 9 -> null
  ```

- **Explanation:** The walk stops on node `2`, whose `next` becomes the new node. The head is unchanged. For `null` there is no last node to attach to, so the new node is returned as the head.
- **Hints:**
  - **Hint 1:** Which existing node must change? What does it currently point at?
  - **Hint 2:** Handle `head === null` first. Then use the loop that stops ON the last node.
  - **Hint 3:** `newNode = new ListNode(value); if head is null return newNode; last = head; walk to the last node; last.next = newNode; return head`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function appendValue(head, value) {
    // TODO: attach a new node after the last node and return the head
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Read the Value at an Index

- **Difficulty:** Beginner
- **Concepts:** walking a counted number of steps, bounds
- **Problem description:** Return the value at a zero-based `index`. A list has no `list[index]`, so you must follow `index` arrows from the head. If the index is negative or past the end, return `null`.
- **Input:** `head`: the first node, or `null`. `index`: a whole number.
- **Output:** The value at that position, or `null` if there is no such node.
- **Constraints:** `-5 <= index <= 100000`. Stored values are never `null`.
- **Example:**

  ```text
  Input:  valueAtIndex(10 -> 20 -> 30 -> null, 1)
  Output: 20
  Input:  valueAtIndex(10 -> 20 -> 30 -> null, 3)
  Output: null
  ```

- **Explanation:** Index 1 means one step from the head, which lands on `20`. Index 3 would need three steps from the head, but the finger becomes `null` after the third node, so there is nothing to read.
- **Hints:**
  - **Hint 1:** Index 0 is the head itself. How many arrows must you follow for index 4?
  - **Hint 2:** Walk while the finger exists and you have taken fewer steps than `index`. What can the finger be afterwards?
  - **Hint 3:** If `index < 0` return `null`. Move `index` times, stopping early if `current` becomes `null`. Then return `null` if `current` is `null`, else its value.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function valueAtIndex(head, index) {
    // TODO: follow `index` arrows and return that node's value, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Index of the Last Match

- **Difficulty:** Beginner
- **Concepts:** walking past matches, remembering the latest index
- **Problem description:** Return the index of the **last** node whose value equals `target`, or `-1` if there is none. A singly list cannot be walked backwards, so you must look at every node and remember the most recent match.
- **Input:** `head`: the first node, or `null`. `target`: a number or string.
- **Output:** The zero-based index of the last match, or `-1`.
- **Constraints:** Compare with `===`.
- **Example:**

  ```text
  Input:  lastIndexOfValue(5 -> 2 -> 5 -> 7 -> null, 5)
  Output: 2
  Input:  lastIndexOfValue(5 -> 2 -> 5 -> 7 -> null, 9)
  Output: -1
  ```

- **Explanation:** The value `5` appears at indexes 0 and 2. Because we keep walking after the first match, the answer ends as the later one, `2`. `9` never appears.
- **Hints:**
  - **Hint 1:** If you stop at the first match you get the wrong answer. What must you do instead?
  - **Hint 2:** Keep two counters: the position of the finger, and the best answer so far (start it at `-1`).
  - **Hint 3:** Walk every node; on a match set `answer = index`; always add one to `index`; return `answer`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function lastIndexOfValue(head, target) {
    // TODO: return the index of the last node holding target, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Split a List at an Index

- **Difficulty:** Beginner
- **Concepts:** cutting a link, setting `next` to `null`
- **Problem description:** Cut a list into two separate lists. The first holds the first `firstCount` nodes and the second holds the rest. No new nodes are needed: you only cut one arrow, by setting a `next` to `null`.
- **Input:** `head`: the first node, or `null`. `firstCount`: a whole number, possibly zero or larger than the list.
- **Output:** An array `[firstHead, secondHead]` with the heads of the two lists (either may be `null`).
- **Constraints:** `0 <= firstCount <= 100000`.
- **Example:**

  ```text
  Input:  splitAtIndex(1 -> 2 -> 3 -> 4 -> null, 2)
  Output: [1 -> 2 -> null, 3 -> 4 -> null]
  Input:  splitAtIndex(1 -> 2 -> null, 5)
  Output: [1 -> 2 -> null, null]
  ```

- **Explanation:** The first call keeps nodes `1` and `2`; we cut the arrow after `2` and the node `3` becomes the second head. In the second call the list has fewer than five nodes, so everything stays in the first list.
- **Hints:**
  - **Hint 1:** Which node is the last one of the first list? Its `next` is the arrow to cut.
  - **Hint 2:** Handle `firstCount` of `0` separately. Then walk to the node number `firstCount`, stopping early if the list ends.
  - **Hint 3:** Save `secondHead = lastOfFirst.next` **before** you set `lastOfFirst.next = null`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function splitAtIndex(head, firstCount) {
    // TODO: return [firstHead, secondHead] after cutting the list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Binary List to Number

- **Difficulty:** Beginner
- **Concepts:** accumulating along a walk, place value
- **Problem description:** A list holds the binary digits of a number, most significant digit first. Return the decimal value. A binary number grows by doubling and adding the next digit, so you do not need to know the length in advance. An empty list means `0`.
- **Input:** `head`: the first node of a list of `0` and `1` values, or `null`.
- **Output:** The decimal number.
- **Constraints:** `0 <= nodes <= 30`; every value is `0` or `1`.
- **Example:**

  ```text
  Input:  binaryListToNumber(1 -> 0 -> 1 -> null)
  Output: 5
  Input:  binaryListToNumber(null)
  Output: 0
  ```

- **Explanation:** Start at `0`. Digit `1`: `0 * 2 + 1 = 1`. Digit `0`: `1 * 2 + 0 = 2`. Digit `1`: `2 * 2 + 1 = 5`.
- **Hints:**
  - **Hint 1:** In decimal, reading `4`, `7`, `2` as `472` multiplies the running number by 10 each time. What is the binary version?
  - **Hint 2:** Keep one accumulator and update it at every node.
  - **Hint 3:** `total = 0; for each node: total = total * 2 + node.value`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function binaryListToNumber(head) {
    // TODO: walk the digits and build the decimal value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Remove the First Node

- **Difficulty:** Beginner
- **Concepts:** moving the head, deletion at the front
- **Problem description:** Return the list that remains after its first node is removed. Removing the front of a linked list needs no walking and no shifting. An empty list stays empty.
- **Input:** `head`: the first node, or `null`.
- **Output:** The head of the remaining list (`null` if nothing remains).
- **Constraints:** Do not copy nodes.
- **Example:**

  ```text
  Input:  removeFirstNode(1 -> 2 -> 3 -> null)
  Output: 2 -> 3 -> null
  Input:  removeFirstNode(7 -> null)
  Output: null
  ```

- **Explanation:** The second node simply becomes the head. For a one-node list the second "node" is `null`, so the result is the empty list.
- **Hints:**
  - **Hint 1:** What does the head node's `next` hold?
  - **Hint 2:** The answer is a node you already have access to. Which one?
  - **Hint 3:** An empty list stays empty. Otherwise the answer is the node that the old head points at.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function removeFirstNode(head) {
    // TODO: return the list without its first node
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Remove the Last Node

- **Difficulty:** Beginner
- **Concepts:** stopping one node early, `next.next`
- **Problem description:** Remove the last node and return the head. To delete the last node you must change the `next` of the node **before** it, so you need to stop one node early. A list with zero or one node becomes empty.
- **Input:** `head`: the first node, or `null`.
- **Output:** The head of the shortened list (`null` if it became empty).
- **Constraints:** Change the list in place.
- **Example:**

  ```text
  Input:  removeLastNode(1 -> 2 -> 3 -> null)
  Output: 1 -> 2 -> null
  Input:  removeLastNode(8 -> null)
  Output: null
  ```

- **Explanation:** Node `2` is the one before the last. Setting its `next` to `null` drops node `3`. With one node there is no node before it, so the list simply becomes empty.
- **Hints:**
  - **Hint 1:** Can you reach the node before the last by standing on it? What does that node's `next.next` equal?
  - **Hint 2:** Guard the empty and one-node lists first, then walk while `current.next.next !== null`.
  - **Hint 3:** `if head is null or head.next is null return null; walk to the node whose next.next is null; set its next to null; return head`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function removeLastNode(head) {
    // TODO: delete the last node and return the head
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Build a List in Reverse Order

- **Difficulty:** Beginner
- **Concepts:** repeated prepend, building a list from an array
- **Problem description:** Turn an array into a list whose order is the **reverse** of the array. Do not call `reverse()` and do not walk to the end each time. Adding at the front is cheap for a list, so reading the array from left to right and prepending every value builds the reversed list as a by-product.
- **Input:** `values`: an array of numbers or strings (possibly empty).
- **Output:** The head of the list, or `null` for an empty array.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  buildReversedList([1, 2, 3])
  Output: 3 -> 2 -> 1 -> null
  Input:  buildReversedList([])
  Output: null
  ```

- **Explanation:** After `1` the list is `1`. Prepending `2` gives `2 -> 1`. Prepending `3` gives `3 -> 2 -> 1`.
- **Hints:**
  - **Hint 1:** Which end of a list is cheap to change?
  - **Hint 2:** Start with an empty list (`null`) and add each array value at the front.
  - **Hint 3:** Start with an empty list. For each value in array order, create a node that points at the list built so far and make it the new head. Return the final head.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function buildReversedList(values) {
    // TODO: return the head of a list holding the values in reverse order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Copy a List

- **Difficulty:** Beginner
- **Concepts:** new nodes versus shared nodes, aliasing
- **Problem description:** `const copy = head` does not copy anything: both names point at the same first node. Write a function that returns a **new** list with equal values in the same order, built from brand-new nodes, so that changing the copy can never change the original.
- **Input:** `head`: the first node, or `null`.
- **Output:** The head of the copy (`null` for an empty list).
- **Constraints:** Do not reuse any original node in the copy. Do not change the original list.
- **Example:**

  ```text
  Input:  copyList(1 -> 2 -> 3 -> null)
  Output: 1 -> 2 -> 3 -> null    (all new nodes)
  Input:  copyList(null)
  Output: null
  ```

- **Explanation:** The values match, but if you set the copy's first value to `99`, the original's first value must still be `1`.
- **Hints:**
  - **Hint 1:** For every original node you need to create one new node.
  - **Hint 2:** Keep a `copyHead` and a `copyTail`, as the lesson's `arrayToList` helper does.
  - **Hint 3:** Walk the original. Make a node with `current.value`; if `copyHead` is `null` it becomes the head, otherwise `copyTail.next = node`; then `copyTail = node`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function copyList(head) {
    // TODO: return a new list of new nodes holding the same values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Insert After a Given Node

- **Difficulty:** Beginner
- **Concepts:** the two-arrow insert, order of assignments
- **Problem description:** You are handed a node that is already inside a list. Insert a new node holding `value` immediately after it and return the new node. Because you are standing at the right place, no walking is needed: this is O(1), which an array cannot match.
- **Input:** `node`: a node of a list (never `null`). `value`: the value to insert.
- **Output:** The newly created node.
- **Constraints:** The rest of the list after `node` must stay connected.
- **Example:**

  ```text
  Input:  insertAfterNode(the node 10 in 10 -> 20 -> 30 -> null, 15)
  Output: the list is now 10 -> 15 -> 20 -> 30 -> null
  Input:  insertAfterNode(the node 30 in 10 -> 20 -> 30 -> null, 40)
  Output: the list is now 10 -> 20 -> 30 -> 40 -> null
  ```

- **Explanation:** The new node must first point at what `node` pointed at (`20` in the first example, `null` in the second). Only then may `node.next` be changed to the new node.
- **Hints:**
  - **Hint 1:** Which arrow carries the rest of the list? Do not overwrite it yet.
  - **Hint 2:** Create the new node already pointing at `node.next`.
  - **Hint 3:** The new node points at what `node` pointed at; then `node` points at the new node; return the new node.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function insertAfterNode(node, value) {
    // TODO: link a new node after `node` and return the new node
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Remove After a Given Node

- **Difficulty:** Beginner
- **Concepts:** bypassing a node, the detached node
- **Problem description:** Given a node inside a list, remove the node that comes right after it and return the removed node's value. If `node` is the last node there is nothing after it: return `null` and change nothing. Finish by detaching the removed node (set its `next` to `null`) so that it no longer leads back into the list.
- **Input:** `node`: a node of a list (never `null`).
- **Output:** The removed value, or `null` if `node` has no next node.
- **Constraints:** Stored values are never `null`.
- **Example:**

  ```text
  Input:  removeAfterNode(the node 10 in 10 -> 20 -> 30 -> null)
  Output: 20    (the list is now 10 -> 30 -> null)
  Input:  removeAfterNode(the node 30 in 10 -> 20 -> 30 -> null)
  Output: null  (the list is unchanged)
  ```

- **Explanation:** Node `10` skips over `20` and points at `30`. The last node has no next node, so there is nothing to remove.
- **Hints:**
  - **Hint 1:** Which node is being removed? Give it a variable name first.
  - **Hint 2:** What must `node.next` become so that the removed node is skipped?
  - **Hint 3:** Name the next node `removed`. If there is none, answer `null`. Otherwise make `node` point at what `removed` pointed at, cut `removed`'s own arrow, and return its value.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function removeAfterNode(node) {
    // TODO: bypass the node after `node` and return its value, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Compare Two Lists

- **Difficulty:** Beginner
- **Concepts:** walking two lists at once, length mismatch
- **Problem description:** Report whether two lists hold the same values in the same order. Walk both lists side by side. They differ if some pair of values differs, or if one list ends before the other. Two empty lists are equal.
- **Input:** `headA`, `headB`: heads of two lists (either may be `null`).
- **Output:** `true` if the lists are equal value by value and have the same length, otherwise `false`.
- **Constraints:** Compare values with `===`; do not compare the nodes themselves.
- **Example:**

  ```text
  Input:  listsHoldSameValues(1 -> 2 -> 3 -> null, 1 -> 2 -> 3 -> null)
  Output: true
  Input:  listsHoldSameValues(1 -> 2 -> 3 -> null, 1 -> 2 -> null)
  Output: false
  ```

- **Explanation:** In the second example both lists match for two nodes, then the second list ends while the first still has node `3`, so their lengths differ.
- **Hints:**
  - **Hint 1:** Use two fingers, one per list, and move them together.
  - **Hint 2:** Keep going while **both** fingers are on real nodes. What must be true when the loop stops?
  - **Hint 3:** Return `false` on the first different pair. After the loop, return `true` only if both fingers are `null`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function listsHoldSameValues(headA, headB) {
    // TODO: compare the two lists value by value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Insert at an Index

- **Difficulty:** Basic
- **Concepts:** general insertion, head case, invalid index
- **Problem description:** Insert `value` so that it ends up at position `index` (zero-based) and return the head. Inserting at `0` changes the head. Inserting at the length appends. Any other index (negative, or beyond the length) is a mistake by the caller: throw a `RangeError`.
- **Input:** `head`: the first node, or `null`. `index`: a whole number. `value`: the value to insert.
- **Output:** The head of the updated list.
- **Constraints:** Valid indexes run from `0` up to and including the list's length.
- **Example:**

  ```text
  Input:  insertAtIndex(1 -> 2 -> 3 -> null, 1, 9)
  Output: 1 -> 9 -> 2 -> 3 -> null
  Input:  insertAtIndex(1 -> 2 -> null, 5, 0)
  Output: throws RangeError
  ```

- **Explanation:** For index `1` we stand on node `1` (the node before the gap) and insert after it. Index `5` in a two-node list is far past the end, so there is no node to insert after.
- **Hints:**
  - **Hint 1:** Which node must change its `next`? It is the node at `index - 1`.
  - **Hint 2:** Index `0` has no node before it, so it needs its own case. For others, walk `index - 1` steps, stopping if the list ends.
  - **Hint 3:** If `before` is `null` after the walk, throw. Otherwise `before.next = new ListNode(value, before.next)`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function insertAtIndex(head, index, value) {
    // TODO: insert value at the given index; return the head; throw RangeError if invalid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Delete the First Match

- **Difficulty:** Basic
- **Concepts:** deletion by value, `previous` node, head case
- **Problem description:** Remove the first node whose value equals `target` and return the head. If the matching node is the head, the answer is a different head. If no node matches, return the list unchanged. Only the **first** match is removed.
- **Input:** `head`: the first node, or `null`. `target`: a number or string.
- **Output:** The head of the list after the removal.
- **Constraints:** Compare with `===`.
- **Example:**

  ```text
  Input:  deleteFirstMatch(4 -> 7 -> 7 -> 9 -> null, 7)
  Output: 4 -> 7 -> 9 -> null
  Input:  deleteFirstMatch(4 -> 7 -> null, 4)
  Output: 7 -> null
  ```

- **Explanation:** In the first call the node before the first `7` is `4`, which skips ahead to the second `7`. In the second call the head itself matches, so its `next` becomes the new head.
- **Hints:**
  - **Hint 1:** To skip a node you must change the arrow of the node **before** it. Which node is that for the head?
  - **Hint 2:** Check the empty list and the head first, then walk with a node that stays one step behind the node being inspected.
  - **Hint 3:** `while previous.next exists and previous.next.value differs: previous = previous.next`; then, if `previous.next` exists, `previous.next = previous.next.next`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function deleteFirstMatch(head, target) {
    // TODO: remove the first node holding target and return the head
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Delete at an Index

- **Difficulty:** Basic
- **Concepts:** deletion by position, validation, head case
- **Problem description:** Remove the node at zero-based `index` and return the head. Deleting index `0` returns a new head. If the index is negative or not smaller than the length, there is no such node: throw a `RangeError`.
- **Input:** `head`: the first node, or `null`. `index`: a whole number.
- **Output:** The head of the list after the removal.
- **Constraints:** An empty list has no valid index.
- **Example:**

  ```text
  Input:  deleteAtIndex(1 -> 2 -> 3 -> null, 1)
  Output: 1 -> 3 -> null
  Input:  deleteAtIndex(1 -> 2 -> 3 -> null, 3)
  Output: throws RangeError
  ```

- **Explanation:** Index `1` is the node `2`. The node before it, `1`, skips ahead to `3`. Index `3` would be a fourth node, but the list has three.
- **Hints:**
  - **Hint 1:** Which node's `next` changes? It is the node at `index - 1`.
  - **Hint 2:** Handle an empty list, a negative index and index `0` first. Then walk to the node before the target, but stop if the list ends too soon.
  - **Hint 3:** After the walk, if `before.next` is `null` there is no node to delete: throw. Otherwise `before.next = before.next.next`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function deleteAtIndex(head, index) {
    // TODO: remove the node at index and return the head; throw RangeError if invalid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Fix the Lost Tail

- **Difficulty:** Basic
- **Concepts:** debugging pointer order, saving the rest of the list
- **Problem description:** The function below should insert `newValue` right after the **first** node holding `target`, and keep everything that followed. A colleague's version loses the rest of the list. Read it, predict what it returns for `1 -> 2 -> 3` with target `2` and new value `9`, then fix it. If `target` is missing, the list must stay unchanged.
- **Input:** `head`: the first node, or `null`. `target`, `newValue`: numbers or strings.
- **Output:** The head of the corrected list.
- **Constraints:** Insert after the first match only.
- **Example:**

  ```text
  Input:  insertAfterValue(1 -> 2 -> 3 -> null, 2, 9)
  Output: 1 -> 2 -> 9 -> 3 -> null    (the buggy code returns 1 -> 2 -> 9 -> null)
  Input:  insertAfterValue(1 -> 2 -> 3 -> null, 7, 9)
  Output: 1 -> 2 -> 3 -> null
  ```

- **Explanation:** The buggy code sets `current.next` to the new node. The arrow to node `3` was the only record of the rest, so overwriting it drops `3`.
- **Hints:**
  - **Hint 1:** Trace the buggy lines on paper. What does node `2` point at after the assignment?
  - **Hint 2:** What did `current.next` point at before you changed it? Where should that arrow go now?
  - **Hint 3:** Create the new node already pointing at `current.next`, then set `current.next` to the new node.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function insertAfterValue(head, target, newValue) {
    let current = head;
    while (current !== null && current.value !== target) {
      current = current.next;
    }
    if (current === null) {
      return head;
    }
    const newNode = new ListNode(newValue);
    current.next = newNode; // BUG: the old rest of the list is lost
    // TODO: fix the order of the arrow changes
    return head;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Remove Odd Values with a Dummy Head

- **Difficulty:** Basic
- **Concepts:** dummy head, staying put after a bypass
- **Problem description:** Remove every node whose value is an odd whole number and return the head. Several odd nodes in a row, and an odd head, are the difficult cases without help. Use a **dummy head**: a throwaway node in front of the real head, so that the first node is treated like every other node. Remember to return `dummy.next`.
- **Input:** `head`: the first node of a list of integers, or `null`.
- **Output:** The head of the list containing only the even values, in the original order.
- **Constraints:** Values are integers and may be negative (`-3` is odd).
- **Example:**

  ```text
  Input:  removeOddValues(1 -> 2 -> 3 -> 5 -> 6 -> 7 -> null)
  Output: 2 -> 6 -> null
  Input:  removeOddValues(1 -> 3 -> 5 -> null)
  Output: null
  ```

- **Explanation:** Odd nodes `1`, `3`, `5`, `7` are bypassed, whatever their position. When every node is odd, nothing remains and the answer is the empty list.
- **Hints:**
  - **Hint 1:** What is special about the head, and how could a node placed before it remove that special case?
  - **Hint 2:** Keep `previous` on the last node you are keeping. Look at `previous.next`: delete it or move on?
  - **Hint 3:** After a bypass do **not** move `previous`, because the node that slid into place might also be odd. Use `value % 2 !== 0` for "odd" (it works for negatives).
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function removeOddValues(head) {
    // TODO: use a dummy head and remove every odd value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Reverse a List Recursively

- **Difficulty:** Basic
- **Concepts:** reversing by re-pointing arrows, recursion, base case
- **Problem description:** Reverse a list **in place** and return the new head: no new nodes, only arrows turned around. Use recursion, as the recursion lessons practised: assume the recursive call correctly reverses everything after the head, then finish the head's own arrow. (The lesson's Example 4 shows the loop version.)
- **Input:** `head`: the first node, or `null`.
- **Output:** The head of the reversed list (the old last node).
- **Constraints:** `0 <= nodes <= 1000`. Do not use loops, arrays or `reverse()` in your solution.
- **Example:**

  ```text
  Input:  reverseListRecursively(1 -> 2 -> 3 -> 4 -> null)
  Output: 4 -> 3 -> 2 -> 1 -> null
  Input:  reverseListRecursively(null)
  Output: null
  ```

- **Explanation:** For `1 -> 2 -> 3`, reversing the part after `1` gives `3 -> 2` with `2` as its last node. Now `1` must go after `2`, so `2.next` becomes `1`, and `1.next` becomes `null`.
- **Hints:**
  - **Hint 1:** What is the smallest list that is already its own reverse? That is your base case.
  - **Hint 2:** After `newHead = reverse(head.next)`, which node is the last one of the reversed part? It is still `head.next`.
  - **Hint 3:** After the recursive call, the old next node ends the reversed part: make it point back at `head`, make `head` the end (its `next` empty), and return the head of the reversed part.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function reverseListRecursively(head) {
    // TODO: base case, recursive call on head.next, then fix the two arrows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Middle Node by Counting

- **Difficulty:** Basic
- **Concepts:** two passes, counting then walking
- **Problem description:** Return the **middle node** of a list. For an even length there are two middle nodes: return the second one. A list has no length property, so count the nodes first, then walk half the length from the head. For an empty list return `null`.
- **Input:** `head`: the first node, or `null`.
- **Output:** The middle node itself (so the caller can read the list from that node onward), or `null`.
- **Constraints:** `0 <= nodes <= 100000`.
- **Example:**

  ```text
  Input:  middleNodeByCounting(1 -> 2 -> 3 -> 4 -> 5 -> null)
  Output: 3 -> 4 -> 5 -> null    (the node holding 3)
  Input:  middleNodeByCounting(1 -> 2 -> 3 -> 4 -> null)
  Output: 3 -> 4 -> null         (second of the two middles)
  ```

- **Explanation:** Five nodes: `floor(5 / 2) = 2` steps from the head reaches the node holding `3`. Four nodes: `floor(4 / 2) = 2` steps reaches the node holding `3`, the second middle.
- **Hints:**
  - **Hint 1:** If you knew the length, how many steps from the head reach the middle?
  - **Hint 2:** Do one walk to count, then a second walk of `floor(length / 2)` steps.
  - **Hint 3:** `length = count of nodes; steps = Math.floor(length / 2); move current forward steps times; return current`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function middleNodeByCounting(head) {
    // TODO: count the nodes, then walk to the middle one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Nth Node from the End

- **Difficulty:** Basic
- **Concepts:** converting "from the end" to "from the start"
- **Problem description:** Return the value of the node that is `n` places from the **end**, where `n = 1` means the last node. A singly list cannot be walked backwards, so find the length and convert: the node `n` from the end is at index `length - n` from the start. If `n` is below `1` or larger than the length, return `null`.
- **Input:** `head`: the first node, or `null`. `n`: a whole number.
- **Output:** The value `n` places from the end, or `null`.
- **Constraints:** `-5 <= n <= 100000`. Stored values are never `null`.
- **Example:**

  ```text
  Input:  nthNodeFromEnd(10 -> 20 -> 30 -> 40 -> null, 2)
  Output: 30
  Input:  nthNodeFromEnd(10 -> 20 -> 30 -> 40 -> null, 5)
  Output: null
  ```

- **Explanation:** The length is `4`, so `n = 2` is at index `4 - 2 = 2` from the start, which holds `30`. `n = 5` would be at index `-1`, which does not exist.
- **Hints:**
  - **Hint 1:** If you were told the length, which index from the start equals "`n` from the end"?
  - **Hint 2:** Count first. Reject `n < 1` and `n > length` before walking.
  - **Hint 3:** `index = length - n`; walk `index` steps from the head and return that node's value.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function nthNodeFromEnd(head, n) {
    // TODO: count the nodes, then walk to the node n places from the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Palindrome via Array Copy

- **Difficulty:** Basic
- **Concepts:** copying a list into an array, comparing from both ends
- **Problem description:** A palindrome reads the same forwards and backwards. Decide whether a list of values is a palindrome. A singly list cannot be read backwards, but an array can be indexed from either end, so copy the values into an array first and compare it with itself. An empty list and a one-node list are palindromes.
- **Input:** `head`: the first node, or `null`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 100000`. Compare values with `===`.
- **Example:**

  ```text
  Input:  isPalindromeList(1 -> 2 -> 3 -> 2 -> 1 -> null)
  Output: true
  Input:  isPalindromeList(1 -> 2 -> 3 -> null)
  Output: false
  ```

- **Explanation:** In `1 2 3 2 1` the first and last values match, and so do the second and second-to-last, and the middle needs no partner. In `1 2 3`, the first and last values differ.
- **Hints:**
  - **Hint 1:** What does an array give you that a singly list does not?
  - **Hint 2:** Walk the list once, pushing values. Then compare the item at index `i` with the item at `length - 1 - i`.
  - **Hint 3:** You only need to check the first half of the indexes. Return `false` at the first mismatch.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function isPalindromeList(head) {
    // TODO: copy the values into an array and compare from both ends
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Build a Doubly Linked List

- **Difficulty:** Basic
- **Concepts:** `DoublyNode`, setting both `next` and `prev`, head and tail
- **Problem description:** In a doubly linked list every node also points **back** at the node before it. Build such a list from an array. Return an object holding both ends, `{ head, tail }`, because with a tail you can also walk backwards from the end. The first node's `prev` and the last node's `next` must be `null`.
- **Input:** `values`: an array of numbers or strings (possibly empty).
- **Output:** An object `{ head, tail }`; both are `null` for an empty array.
- **Constraints:** `0 <= values.length <= 100000`. Create nodes with the `DoublyNode` class given in the starter code.
- **Example:**

  ```text
  Input:  buildDoublyList([1, 2, 3])
  Output: head = 1, tail = 3; forwards 1 <-> 2 <-> 3; backwards 3, 2, 1
  Input:  buildDoublyList([])
  Output: { head: null, tail: null }
  ```

- **Explanation:** Each new node is attached after the current tail in **both** directions: the old tail's `next` points at it, and its `prev` points at the old tail.
- **Hints:**
  - **Hint 1:** Two arrows connect every pair of neighbours. Which two assignments link a new node to the current tail?
  - **Hint 2:** Keep `head` and `tail` variables. The first node is both.
  - **Hint 3:** If `head` is `null`, `head = node`; otherwise `node.prev = tail; tail.next = node`. Then `tail = node`.
- **Starter code:**

  ```js
  class DoublyNode {
    constructor(value) {
      this.value = value;
      this.prev = null;
      this.next = null;
    }
  }

  function buildDoublyList(values) {
    // TODO: return { head, tail } for a doubly linked list of the values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Merge Two Sorted Lists

- **Difficulty:** Intermediate
- **Concepts:** merging, dummy head, relinking existing nodes
- **Problem description:** Two lists are each sorted in ascending order. Merge them into **one** sorted list by relinking the existing nodes (create no new nodes). When two values are equal, take the node from `headA` first. Use a dummy head and a `tail` pointer so that the first node needs no special case. Return the head of the merged list.
- **Input:** `headA`, `headB`: heads of two ascending lists (either may be `null`).
- **Output:** The head of the merged ascending list.
- **Constraints:** `0 <= nodes in each list <= 50000`. The merged list must reuse the original nodes.
- **Example:**

  ```text
  Input:  mergeSortedLists(1 -> 3 -> 5 -> null, 2 -> 4 -> 6 -> null)
  Output: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> null
  Input:  mergeSortedLists(1 -> 2 -> null, null)
  Output: 1 -> 2 -> null
  ```

- **Explanation:** At each step compare the two front nodes, append the smaller to the result, and advance that list. When one list runs out, the other's remaining nodes are already sorted, so attach them in one move.
- **Hints:**
  - **Hint 1:** Imagine two queues of people sorted by height. Who goes next into the combined line?
  - **Hint 2:** Keep `tail`, the last node of the merged list, starting on a dummy node. Which arrow must change to add a node?
  - **Hint 3:** While both lists have nodes: pick the smaller front node (A on ties), `tail.next = it`, advance that list, `tail = tail.next`. After the loop `tail.next = whichever list remains`. Return `dummy.next`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function mergeSortedLists(headA, headB) {
    // TODO: merge the two sorted lists by relinking nodes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Remove Duplicates from a Sorted List

- **Difficulty:** Intermediate
- **Concepts:** skipping equal neighbours, sorted input
- **Problem description:** In a list sorted in ascending order, equal values sit next to each other. Remove the extra copies so that every value appears once, keeping the first node of each run. Return the head. Because the first node of a run is always kept, the head itself never changes.
- **Input:** `head`: the first node of an ascending list, or `null`.
- **Output:** The head of the list without duplicates.
- **Constraints:** `0 <= nodes <= 100000`. The input is sorted.
- **Example:**

  ```text
  Input:  removeSortedDuplicates(1 -> 1 -> 2 -> 3 -> 3 -> 3 -> null)
  Output: 1 -> 2 -> 3 -> null
  Input:  removeSortedDuplicates(4 -> 4 -> 4 -> null)
  Output: 4 -> null
  ```

- **Explanation:** Whenever a node's `next` holds the same value, that `next` node is skipped. We only move forward when the next value is different.
- **Hints:**
  - **Hint 1:** Why does sortedness mean you only need to compare **neighbours**?
  - **Hint 2:** Stand on a node and look at `current.next`. If equal, skip it; should you move forward then?
  - **Hint 3:** `while current and current.next exist: if next.value equals current.value, current.next = current.next.next; else current = current.next`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function removeSortedDuplicates(head) {
    // TODO: keep one node per value in a sorted list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Remove the Nth Node from the End

- **Difficulty:** Intermediate
- **Concepts:** counting, dummy head, deleting by position
- **Problem description:** Remove the node that is `n` places from the **end** (`n = 1` is the last node) and return the head. Removing the head must work too, which is where a dummy head helps. Count the length, work out the index from the start, walk to the node before it, and bypass it.
- **Input:** `head`: the first node of a non-empty list. `n`: a whole number.
- **Output:** The head of the list after the removal.
- **Constraints:** `1 <= n <= number of nodes <= 100000`.
- **Example:**

  ```text
  Input:  removeNthFromEnd(1 -> 2 -> 3 -> 4 -> 5 -> null, 2)
  Output: 1 -> 2 -> 3 -> 5 -> null
  Input:  removeNthFromEnd(1 -> 2 -> null, 2)
  Output: 2 -> null
  ```

- **Explanation:** In the first call the length is `5`, so the node to remove is at index `5 - 2 = 3` (the value `4`); node `3` skips over it. In the second call the head itself is removed, so the dummy's `next` changes.
- **Hints:**
  - **Hint 1:** Convert "`n` from the end" to an index from the start.
  - **Hint 2:** With a dummy before the head, the node before the target is always `index` steps from the dummy, even when the target is the head.
  - **Hint 3:** `dummy.next = head; before = dummy; move before index times; before.next = before.next.next; return dummy.next`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function removeNthFromEnd(head, n) {
    // TODO: delete the node n places from the end and return the head
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Partition Around a Pivot

- **Difficulty:** Intermediate
- **Concepts:** two chains, two dummy heads, cutting the last arrow
- **Problem description:** Rearrange a list so that all nodes with a value **less than** `pivot` come first, followed by all nodes with a value **greater than or equal to** `pivot`. Inside each group keep the original relative order. Reuse the existing nodes. Build two separate chains with two dummy heads, then join them. Watch the last node of the second chain: it may still point into the old list.
- **Input:** `head`: the first node, or `null`. `pivot`: a number.
- **Output:** The head of the rearranged list.
- **Constraints:** `0 <= nodes <= 100000`. Values are numbers.
- **Example:**

  ```text
  Input:  partitionAroundPivot(1 -> 4 -> 3 -> 2 -> 5 -> 2 -> null, 3)
  Output: 1 -> 2 -> 2 -> 4 -> 3 -> 5 -> null
  Input:  partitionAroundPivot(1 -> 2 -> null, 5)
  Output: 1 -> 2 -> null
  ```

- **Explanation:** The values below `3` are `1, 2, 2` in their original order. The values `4, 3, 5` follow, also in their original order.
- **Hints:**
  - **Hint 1:** Deal each node into one of two piles as you walk. Which node is the end of each pile?
  - **Hint 2:** Keep a `smallTail` and a `bigTail`, each starting on its own dummy node.
  - **Hint 3:** After the walk set `bigTail.next = null` (otherwise the list can loop back), then `smallTail.next = bigDummy.next`. Return `smallDummy.next`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function partitionAroundPivot(head, pivot) {
    // TODO: build a "small" chain and a "big" chain, then join them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Add Two Numbers Stored Backwards

- **Difficulty:** Intermediate
- **Concepts:** digit lists, carry, building a list with a dummy head
- **Problem description:** Each list holds a non-negative whole number with its digits in **reverse** order: the head is the ones digit, then the tens digit, and so on. Return a new list, in the same reversed format, holding the sum. Add digit by digit with a **carry**, as in school arithmetic. The lists may have different lengths, and the sum may be one digit longer.
- **Input:** `headA`, `headB`: heads of non-empty digit lists (each digit `0` to `9`).
- **Output:** The head of a new list holding the sum's digits, ones digit first.
- **Constraints:** Each list has between 1 and 1000 nodes. No leading zeros, except the number `0` itself.
- **Example:**

  ```text
  Input:  addDigitLists(2 -> 4 -> 3 -> null, 5 -> 6 -> 4 -> null)
  Output: 7 -> 0 -> 8 -> null    (342 + 465 = 807)
  Input:  addDigitLists(9 -> 9 -> null, 1 -> null)
  Output: 0 -> 0 -> 1 -> null    (99 + 1 = 100)
  ```

- **Explanation:** `2 + 5 = 7`, `4 + 6 = 10` (write `0`, carry `1`), `3 + 4 + 1 = 8`. In the second example the carry survives past both lists and becomes a final `1`.
- **Hints:**
  - **Hint 1:** The reversed order means you meet the digits in exactly the order you want to add them.
  - **Hint 2:** Keep going while either list has a node **or** a carry remains. A finished list contributes `0`.
  - **Hint 3:** `sum = digitA + digitB + carry; new node holds sum % 10; carry = Math.floor(sum / 10)`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function addDigitLists(headA, headB) {
    // TODO: add the two numbers digit by digit and return the sum as a new list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Rotate a List to the Right

- **Difficulty:** Intermediate
- **Concepts:** length and tail in one pass, `k % length`, cutting and rejoining
- **Problem description:** Rotate a list to the right by `k` places: the last `k` nodes move to the front, in the same order. `k` may be larger than the list, and rotating by the length gives the original list back. Do it by relinking: cut the list at the right place and join the old tail to the old head. Return the new head.
- **Input:** `head`: the first node, or `null`. `k`: a whole number.
- **Output:** The head of the rotated list.
- **Constraints:** `0 <= k <= 1000000000`; `0 <= nodes <= 100000`.
- **Example:**

  ```text
  Input:  rotateListRight(1 -> 2 -> 3 -> 4 -> 5 -> null, 2)
  Output: 4 -> 5 -> 1 -> 2 -> 3 -> null
  Input:  rotateListRight(1 -> 2 -> 3 -> null, 4)
  Output: 3 -> 1 -> 2 -> null
  ```

- **Explanation:** Rotating `1 2 3 4 5` by `2` moves `4 5` to the front. Rotating a three-node list by `4` equals rotating by `4 % 3 = 1`, which moves `3` to the front.
- **Hints:**
  - **Hint 1:** Rotating by the length changes nothing. What does that say about large `k`?
  - **Hint 2:** After finding the length and the tail, the new tail is the node at index `length - k - 1`. Its `next` becomes the new head.
  - **Hint 3:** `k = k % length`; if `0`, return `head`. Find `newTail` (index `length - k - 1`), then `newHead = newTail.next; newTail.next = null; tail.next = head`, and return `newHead`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function rotateListRight(head, k) {
    // TODO: move the last k nodes to the front and return the new head
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Swap Nodes in Pairs

- **Difficulty:** Intermediate
- **Concepts:** rewiring three arrows per pair, dummy head
- **Problem description:** Swap every two adjacent **nodes** (not their values): `1 -> 2 -> 3 -> 4` becomes `2 -> 1 -> 4 -> 3`. If there is an odd node left at the end it stays where it is. Change arrows only, so the original node objects are reused. A dummy head keeps the first pair from being special.
- **Input:** `head`: the first node, or `null`.
- **Output:** The head of the list after swapping pairs.
- **Constraints:** `0 <= nodes <= 100000`. Do not change any `value`.
- **Example:**

  ```text
  Input:  swapNodePairs(1 -> 2 -> 3 -> 4 -> null)
  Output: 2 -> 1 -> 4 -> 3 -> null
  Input:  swapNodePairs(1 -> 2 -> 3 -> null)
  Output: 2 -> 1 -> 3 -> null
  ```

- **Explanation:** Each pair is flipped in place. In the second example the node `3` has no partner and stays last.
- **Hints:**
  - **Hint 1:** For a pair `first, second` with a node `before` in front, three arrows change. Which ones?
  - **Hint 2:** Order matters: `first` must point past the pair **before** `second` points back at `first`.
  - **Hint 3:** In this order: `first` skips over the pair, `second` points back at `first`, and `before` points at `second`. Then move `before` onto `first` and repeat while a full pair exists.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function swapNodePairs(head) {
    // TODO: swap each adjacent pair of nodes by changing arrows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: A List Class with a Tail Pointer

- **Difficulty:** Intermediate
- **Concepts:** `head`, `tail`, `size` kept consistent; `reverse` as a method
- **Problem description:** Complete the class `TailedList`. It remembers `head`, `tail` and `size`. `append` and `prepend` must take O(1) steps. `removeLast` returns the removed value (or `undefined` for an empty list). `reverse` turns the list around in place and must also swap the roles of `head` and `tail`. After **every** operation, including the one that empties the list, `size`, `head`, `tail` and the final `null` arrow must all agree.
- **Input:** Method calls on a new `TailedList`.
- **Output:** `toArray()` returns the values in order; `removeLast()` returns the removed value or `undefined`.
- **Constraints:** Values are numbers or strings. `0 <= operations <= 100000`.
- **Example:**

  ```text
  Input:  append(1), append(2), prepend(0), toArray()
  Output: [0, 1, 2]     (size 3, tail value 2)
  Input:  removeLast() twice on a list holding only 1, then append(9)
  Output: first call 1, second call undefined; toArray() is [9]
  ```

- **Explanation:** After the first `removeLast` empties the list, `head` and `tail` must both be `null`. If `tail` still pointed at the removed node, the later `append(9)` would attach to it and `9` would be lost.
- **Hints:**
  - **Hint 1:** Which fields describe the list? Which operations can change more than one of them?
  - **Hint 2:** `removeLast` needs the node **before** the tail, so it must walk. Treat the one-node list separately.
  - **Hint 3:** For `reverse`: remember the old head, turn every arrow around with `previous`/`current`/`nextNode`, then `head = previous` and `tail = old head`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  class TailedList {
    constructor() {
      this.head = null;
      this.tail = null;
      this.size = 0;
    }

    append(value) {
      // TODO: add at the back in O(1)
    }

    prepend(value) {
      // TODO: add at the front in O(1)
    }

    removeLast() {
      // TODO: remove the last node; return its value, or undefined if empty
    }

    reverse() {
      // TODO: reverse in place and swap the roles of head and tail
    }

    toArray() {
      // TODO: return the values from head to tail as an array
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Unlink a Node from a Doubly Linked List

- **Difficulty:** Intermediate
- **Concepts:** O(1) removal, `prev` and `next`, head and tail updates
- **Problem description:** `list` is an object `{ head, tail }` describing a doubly linked list, and `node` is a node inside it. Remove `node` **without walking**: its own `prev` and `next` tell you its neighbours. Update `list.head` if the head was removed and `list.tail` if the tail was removed. Clear the removed node's arrows and return its value. A singly list cannot do this in O(1), because it cannot reach the node before.
- **Input:** `list`: `{ head, tail }`. `node`: a node that belongs to that list.
- **Output:** The removed node's value.
- **Constraints:** The node is in the list. Create no nodes.
- **Example:**

  ```text
  Input:  unlinkDoublyNode(list for 1 <-> 2 <-> 3, the node 2)
  Output: 2    (forwards 1, 3; backwards 3, 1)
  Input:  unlinkDoublyNode(list for 5, the node 5)
  Output: 5    (list.head and list.tail are now null)
  ```

- **Explanation:** For a middle node the two neighbours are pointed at each other. For the only node, neither neighbour exists, so both ends of the list become `null`.
- **Hints:**
  - **Hint 1:** What are the three kinds of position a node can have?
  - **Hint 2:** If `node.prev` is `null` the head must move; otherwise `node.prev.next` must change. What is the mirror rule for `node.next`?
  - **Hint 3:** `if node.prev is null: list.head = node.next, else node.prev.next = node.next`; the same for the tail side; then `node.prev = null; node.next = null`.
- **Starter code:**

  ```js
  class DoublyNode {
    constructor(value) {
      this.value = value;
      this.prev = null;
      this.next = null;
    }
  }

  function unlinkDoublyNode(list, node) {
    // TODO: remove node in O(1), fix list.head and list.tail, return node.value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: The Hidden Quadratic of Index Loops

- **Difficulty:** Intermediate
- **Concepts:** counting operations, accidental O(n²), optimizing by walking once
- **Problem description:** A tempting way to add up a list is `for (index = 0; index < length; ...)` reading `valueAtIndex(head, index)` each time. Every read starts again at the head, so reading index `i` costs `i` arrow-follows. Write a function that adds up the values **both ways** and counts the arrow-follows (moves from one node to the next) each way costs: once reading every index separately, and once walking the list a single time. You may count the length first without counting those moves.
- **Input:** `head`: the first node of a list of numbers, or `null`.
- **Output:** An object `{ sum, indexedHops, walkingHops }`.
- **Constraints:** `0 <= nodes <= 5000`.
- **Example:**

  ```text
  Input:  compareReadingStrategies(4 -> 8 -> 6 -> null)
  Output: { sum: 18, indexedHops: 3, walkingHops: 2 }
  Input:  compareReadingStrategies(null)
  Output: { sum: 0, indexedHops: 0, walkingHops: 0 }
  ```

- **Explanation:** Reading indexes 0, 1, 2 costs `0 + 1 + 2 = 3` hops. One walk over three nodes follows `2` arrows (between the nodes). For `n` nodes the first way costs `n(n - 1) / 2`, the second `n - 1`.
- **Hints:**
  - **Hint 1:** Where does the "start again from the head" cost come from?
  - **Hint 2:** For the indexed way use a nested loop and add one to a counter at each `node = node.next`.
  - **Hint 3:** For the walk, count one hop each time `current.next` is not `null`, then move.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function compareReadingStrategies(head) {
    // TODO: return { sum, indexedHops, walkingHops }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Reverse a Sublist

- **Difficulty:** Medium
- **Concepts:** reversing a middle section, reconnecting both ends, dummy head
- **Problem description:** Reverse only the nodes from position `left` to position `right` (1-based, inclusive) and leave the rest in place. You must reconnect the reversed section to the node before it and to the node after it. A dummy head makes `left = 1` work like any other position.
- **Input:** `head`: the first node of a non-empty list. `left`, `right`: positions.
- **Output:** The head of the list after reversing that section.
- **Constraints:** `1 <= left <= right <= number of nodes <= 100000`.
- **Example:**

  ```text
  Input:  reverseBetween(1 -> 2 -> 3 -> 4 -> 5 -> null, 2, 4)
  Output: 1 -> 4 -> 3 -> 2 -> 5 -> null
  Input:  reverseBetween(1 -> 2 -> 3 -> null, 1, 3)
  Output: 3 -> 2 -> 1 -> null
  ```

- **Explanation:** In the first call, nodes `2 3 4` are reversed. Node `1` must now point at `4`, and the old first node of the section, `2`, must point at `5`.
- **Hints:**
  - **Hint 1:** Which two arrows connect the section to the rest of the list before and after the reversal?
  - **Hint 2:** Stop `beforeSegment` on the node in front of position `left` (the dummy when `left` is 1). Remember `segmentStart = beforeSegment.next`.
  - **Hint 3:** Reverse `right - left + 1` nodes with `previous`/`current`/`nextNode`. Then `beforeSegment.next = previous` and `segmentStart.next = current`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function reverseBetween(head, left, right) {
    // TODO: reverse positions left..right and reconnect the ends
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Reverse Nodes in Groups of k

- **Difficulty:** Medium
- **Concepts:** repeated segment reversal, checking that a full group exists
- **Problem description:** Reverse the list `k` nodes at a time. Each complete group of `k` consecutive nodes is reversed in place. A final group with fewer than `k` nodes stays as it is. Use relinking only; do not change any `value`. With `k = 1` nothing changes.
- **Input:** `head`: the first node, or `null`. `k`: a positive whole number.
- **Output:** The head of the regrouped list.
- **Constraints:** `1 <= k <= 100000`; `0 <= nodes <= 100000`.
- **Example:**

  ```text
  Input:  reverseInGroups(1 -> 2 -> 3 -> 4 -> 5 -> null, 2)
  Output: 2 -> 1 -> 4 -> 3 -> 5 -> null
  Input:  reverseInGroups(1 -> 2 -> 3 -> 4 -> 5 -> null, 3)
  Output: 3 -> 2 -> 1 -> 4 -> 5 -> null
  ```

- **Explanation:** With `k = 3` the first group `1 2 3` is reversed. The remaining `4 5` has only two nodes, fewer than `k`, so it is untouched.
- **Hints:**
  - **Hint 1:** Before reversing a group, how can you find out whether `k` nodes are really there?
  - **Hint 2:** Reversing with `previous` starting at the node **after** the group makes the old first node point onward automatically.
  - **Hint 3:** Per group: scout `k` nodes ahead (stop if the list ends); set `previous = scout`; reverse `k` nodes; `beforeGroup.next = previous`; then `beforeGroup = old first node of the group`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function reverseInGroups(head, k) {
    // TODO: reverse every complete group of k nodes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Find the Intersection of Two Lists

- **Difficulty:** Medium
- **Concepts:** node identity, shared tails, length alignment
- **Problem description:** Two lists may **share** their last part: from some node onward both lists continue through the very same node objects. Return that first shared node, or `null` if the lists never meet. Equal values do not count; the nodes must be identical objects. Solve it with a `Set` of visited nodes (a node is a valid `Set` member), then think about how to avoid the extra memory.
- **Input:** `headA`, `headB`: heads of two lists (either may be `null`). The lists contain no loops.
- **Output:** The first node that is in both lists, or `null`.
- **Constraints:** `0 <= nodes <= 100000` in each list. Do not change the lists.
- **Example:**

  ```text
  Input:  A = 1 -> 2 -> (8 -> 9 -> null),  B = 5 -> (8 -> 9 -> null)   where 8 -> 9 is the same node chain
  Output: the node holding 8
  Input:  A = 1 -> 2 -> null,  B = 1 -> 2 -> null   (equal values, separate nodes)
  Output: null
  ```

- **Explanation:** In the first example both lists reach the same `8` node. In the second, every value matches, but the lists never share a node object, so they do not intersect.
- **Hints:**
  - **Hint 1:** Compare nodes with `===`, not values. How can you remember which nodes of A you have seen?
  - **Hint 2:** Put all of A's nodes in a `Set`, then walk B and stop at the first node the set contains.
  - **Hint 3:** Without a set: after the meeting point both lists have the same remaining length, so first move the longer list forward by the difference in lengths, then walk both together.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function findIntersection(headA, headB) {
    // TODO: return the first node shared by both lists, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Insertion Sort on a List

- **Difficulty:** Medium
- **Concepts:** sorted insertion by relinking, dummy head, stability
- **Problem description:** Sort a list in ascending order by **insertion sort**: take the nodes one at a time and insert each into its correct place in a growing sorted list. Relink the existing nodes; create no new ones. Equal values must keep their original order (insert after any existing equal values). Return the head of the sorted list.
- **Input:** `head`: the first node of a list of numbers, or `null`.
- **Output:** The head of the sorted list.
- **Constraints:** `0 <= nodes <= 2000`.
- **Example:**

  ```text
  Input:  insertionSortList(4 -> 2 -> 1 -> 3 -> null)
  Output: 1 -> 2 -> 3 -> 4 -> null
  Input:  insertionSortList(null)
  Output: null
  ```

- **Explanation:** The sorted list starts empty. Node `4` goes in. Node `2` goes before `4`. Node `1` goes before `2`. Node `3` goes between `2` and `4`.
- **Hints:**
  - **Hint 1:** Keep the sorted result behind a dummy head. For each node, find the node **before** its place.
  - **Hint 2:** Save `current.next` first, because inserting `current` into the sorted list overwrites its `next`.
  - **Hint 3:** Walk `before` while `before.next` exists and `before.next.value <= current.value`; then `current.next = before.next; before.next = current`.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function insertionSortList(head) {
    // TODO: sort by inserting each node into a growing sorted list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Merge Many Sorted Lists

- **Difficulty:** Medium
- **Concepts:** repeated merging, comparing strategies
- **Problem description:** You receive an array of heads, each leading to an ascending list (some may be `null`). Return one ascending list holding all the nodes. You know how to merge **two** sorted lists (Problem 31), so write a small merge helper and combine the lists with it. First merge them one after another into a growing result. Then think about why merging them in pairs is cheaper.
- **Input:** `heads`: an array of heads of ascending lists (possibly empty).
- **Output:** The head of the merged ascending list, or `null` if there are no nodes.
- **Constraints:** `0 <= heads.length <= 1000`; the total number of nodes is at most `100000`.
- **Example:**

  ```text
  Input:  mergeManySortedLists([1 -> 4 -> null, 2 -> 3 -> null, 0 -> 5 -> null])
  Output: 0 -> 1 -> 2 -> 3 -> 4 -> 5 -> null
  Input:  mergeManySortedLists([])
  Output: null
  ```

- **Explanation:** Merging lists one by one gives a sorted result after each step. Merging the first two gives `1 2 3 4`, and merging that with `0 5` gives the final list.
- **Hints:**
  - **Hint 1:** Start from `null` (an empty sorted list) and merge each list into the result.
  - **Hint 2:** Merging an already long result again and again re-walks the same nodes. How could you avoid that?
  - **Hint 3:** Better: repeatedly merge lists in pairs (list 0 with list 1, list 2 with list 3, ...) until one list remains. The number of rounds is about the logarithm of the list count.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function mergeManySortedLists(heads) {
    // TODO: combine all the sorted lists into one sorted list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Deep Copy with Random Pointers

- **Difficulty:** Medium
- **Concepts:** deep copy, mapping old nodes to new nodes with a `Map`
- **Problem description:** Each `RandomNode` has a `value`, a `next` arrow and a `random` arrow that points at **any** node of the same list (or `null`). Return a **deep copy**: a new list of new nodes whose `next` and `random` arrows connect the **new** nodes in exactly the same pattern. No new node may point at an original node. Copying `random` straight across would be wrong, because it would point into the old list. Use a `Map` from each old node to its copy.
- **Input:** `head`: the first `RandomNode`, or `null`.
- **Output:** The head of the copy (`null` for an empty list).
- **Constraints:** `0 <= nodes <= 100000`. Do not change the original list.
- **Example:**

  ```text
  Input:  3 -> 7 -> 9, with 3.random = 9, 7.random = null, 9.random = 3
  Output: a new list 3 -> 7 -> 9 with copy3.random = copy9, copy7.random = null, copy9.random = copy3
  Input:  null
  Output: null
  ```

- **Explanation:** The copy of node `3` must point at the copy of node `9`, not at the original `9`. To find "the copy of a node" you need a lookup from old node to new node.
- **Hints:**
  - **Hint 1:** Can you set `random` while you are still creating nodes? What may not exist yet?
  - **Hint 2:** Make two passes. Pass one creates a copy of every node and stores `old -> copy` in a `Map`. Pass two sets the arrows.
  - **Hint 3:** In pass two, for every old node: `copy.next = map.get(old.next)` and `copy.random = map.get(old.random)`, treating `null` as `null` (`map.get(null)` is `undefined`).
- **Starter code:**

  ```js
  class RandomNode {
    constructor(value) {
      this.value = value;
      this.next = null;
      this.random = null;
    }
  }

  function cloneWithRandom(head) {
    // TODO: return a deep copy whose next and random arrows use only new nodes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Reverse a Doubly Linked List

- **Difficulty:** Medium
- **Concepts:** swapping `prev` and `next`, no `previous` variable needed
- **Problem description:** Reverse a doubly linked list in place and return the new head (the old tail). Every node already stores both neighbours, so reversing means swapping each node's `prev` and `next`. Be careful to read the original `next` **before** you overwrite it, or you will lose your place.
- **Input:** `head`: the first `DoublyNode` of a well-formed doubly linked list, or `null`.
- **Output:** The head of the reversed list. Both directions must be consistent afterwards.
- **Constraints:** `0 <= nodes <= 100000`. Create no nodes.
- **Example:**

  ```text
  Input:  reverseDoublyList(1 <-> 2 <-> 3)
  Output: head is 3; forwards 3, 2, 1; backwards (from the old head) 1, 2, 3
  Input:  reverseDoublyList(null)
  Output: null
  ```

- **Explanation:** Node `2` had `prev = 1`, `next = 3`. After the swap it has `prev = 3`, `next = 1`. The old head `1` ends with `next = null` (its old `prev`), so it is the new last node.
- **Hints:**
  - **Hint 1:** In a singly reversal you need `previous`. Why does a doubly node not need it?
  - **Hint 2:** Walk with `current`. Save `originalNext = current.next` first.
  - **Hint 3:** For each node, give `next` the old `prev` and give `prev` the saved old `next`, remember the node as the latest head candidate, and move on to the saved next node. The last node visited is the new head.
- **Starter code:**

  ```js
  class DoublyNode {
    constructor(value) {
      this.value = value;
      this.prev = null;
      this.next = null;
    }
  }

  function reverseDoublyList(head) {
    // TODO: swap prev and next in every node; return the new head
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Walk from the Nearer End

- **Difficulty:** Medium
- **Concepts:** using both ends of a doubly list, counting hops, a first optimization
- **Problem description:** In a doubly linked list with a `head` and a `tail`, reading index `i` does not have to start at the head. Complete `get(index)` in `NearestEndList`: walk from the **nearer** end (from the head if it takes no more steps than from the tail), and return `{ value, hops }`, where `hops` is the number of arrows followed. An invalid index throws a `RangeError`.
- **Input:** `index`: a whole number.
- **Output:** `{ value, hops }` for a valid index.
- **Constraints:** Valid indexes are `0` to `size - 1`. `append` is already written for you.
- **Example:**

  ```text
  Input:  list of 0, 1, ..., 9 (size 10); get(2)
  Output: { value: 2, hops: 2 }     (walked from the head)
  Input:  the same list; get(8)
  Output: { value: 8, hops: 1 }     (walked from the tail)
  ```

- **Explanation:** Index `8` is 8 steps from the head but only `10 - 1 - 8 = 1` step from the tail, so we start at the tail and follow `prev` once. At most about half the nodes are ever walked.
- **Hints:**
  - **Hint 1:** How many steps is `index` from the head? From the tail?
  - **Hint 2:** Compute `stepsFromHead = index` and `stepsFromTail = size - 1 - index`, then pick the smaller (head on a tie).
  - **Hint 3:** From the head follow `next` `stepsFromHead` times; from the tail follow `prev` `stepsFromTail` times; count each arrow followed.
- **Starter code:**

  ```js
  class DoublyNode {
    constructor(value) {
      this.value = value;
      this.prev = null;
      this.next = null;
    }
  }

  class NearestEndList {
    constructor() {
      this.head = null;
      this.tail = null;
      this.size = 0;
    }

    append(value) {
      const node = new DoublyNode(value);
      if (this.tail === null) {
        this.head = node;
      } else {
        node.prev = this.tail;
        this.tail.next = node;
      }
      this.tail = node;
      this.size += 1;
    }

    get(index) {
      // TODO: walk from the nearer end; return { value, hops }; RangeError if invalid
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: A Playlist with a Cursor

- **Difficulty:** Medium
- **Concepts:** a small design, doubly linked nodes, a moving cursor
- **Problem description:** Build a `Playlist` stored as a doubly linked list of `Track` nodes, with a `current` cursor. `add(title)` inserts a new track **right after** the current one (or as the first track when the playlist is empty) and moves the cursor onto it. `next()` and `previous()` move the cursor one step if possible and return the current title either way. `removeCurrent()` removes the current track and returns its title; the cursor then moves to the next track, or if there is none to the previous one. An empty playlist has `null` as its current title.
- **Input:** Method calls on a new `Playlist`.
- **Output:** `next`, `previous` and `currentTitle` return the current title (or `null`); `removeCurrent` returns the removed title (or `null`); `titles()` returns all titles from first to last.
- **Constraints:** Titles are strings. Keep `head`, `tail` and every `prev`/`next` arrow correct.
- **Example:**

  ```text
  Input:  add('A'), add('B'), previous(), add('C'), titles()
  Output: ['A', 'C', 'B']    (the cursor is on 'C')
  Input:  (continuing) next(), next(), removeCurrent(), currentTitle()
  Output: 'B', 'B' (already on the last track), then 'B' removed, then 'C'
  ```

- **Explanation:** After `add('A')` and `add('B')` the list is `A, B` with the cursor on `B`. `previous()` moves to `A`. `add('C')` goes right after `A`, giving `A, C, B`. Removing the last track moves the cursor back to `C`.
- **Hints:**
  - **Hint 1:** Inserting after a node you hold is the doubly version of "insert after a given node". Which four arrows are involved?
  - **Hint 2:** If `current.next` is `null`, the new track becomes the `tail`; if you remove the head or the tail, update `head` or `tail`.
  - **Hint 3:** On removal choose the new cursor **before** clearing the removed track's arrows: `current.next` if it exists, otherwise `current.prev`.
- **Starter code:**

  ```js
  class Track {
    constructor(title) {
      this.title = title;
      this.prev = null;
      this.next = null;
    }
  }

  class Playlist {
    constructor() {
      this.head = null;
      this.tail = null;
      this.current = null;
    }

    add(title) {
      // TODO: insert after the current track and move the cursor onto it
    }

    next() {
      // TODO: move forward if possible; return the current title or null
    }

    previous() {
      // TODO: move backward if possible; return the current title or null
    }

    removeCurrent() {
      // TODO: remove the current track; return its title or null if empty
    }

    currentTitle() {
      // TODO: return the current title, or null for an empty playlist
    }

    titles() {
      // TODO: return all titles from head to tail
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a Linked List Class

- **Difficulty:** Medium
- **Concepts:** a complete class, dummy head, `size`, validation
- **Problem description:** Complete `MyLinkedList`, a singly linked list that keeps a **dummy head** and a `size`. With the dummy in place, inserting and deleting at index `0` follow the same code as any other index. `get(index)` returns the value, or `-1` if the index is invalid. `addAtHead`, `addAtTail` and `addAtIndex(index, value)` insert (valid indexes for insertion run from `0` to `size`); `addAtIndex` returns `true` if it inserted and `false` otherwise. `deleteAtIndex(index)` returns `true` if it deleted and `false` for an invalid index. `toArray()` returns all values in order.
- **Input:** Method calls on a new `MyLinkedList`.
- **Output:** As described for each method.
- **Constraints:** Stored values are non-negative integers (so `-1` safely means "invalid"). `0 <= size <= 5000`. Do not store a `tail`.
- **Example:**

  ```text
  Input:  addAtHead(1), addAtTail(3), addAtIndex(1, 2), get(1)
  Output: 2    (the list is 1 -> 2 -> 3)
  Input:  deleteAtIndex(1), get(1), addAtIndex(9, 5)
  Output: true, 3, false
  ```

- **Explanation:** The three insertions build `1 -> 2 -> 3`; `get(1)` reads `2`. Deleting index `1` leaves `1 -> 3`, so `get(1)` is `3`. Index `9` is beyond the size, so nothing is inserted.
- **Hints:**
  - **Hint 1:** Which node's `next` changes when you insert at index `i`? What is that node when `i` is `0`?
  - **Hint 2:** Walk `before` from the dummy exactly `index` steps. It then sits just in front of position `index`.
  - **Hint 3:** Insert: the new node points at `before`'s old next, then `before` points at the new node. Delete: `before` skips over its next node. Check the index range first and keep `size` updated.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  class MyLinkedList {
    constructor() {
      this.dummy = new ListNode(null);
      this.size = 0;
    }

    get(index) {
      // TODO: return the value at index, or -1 if the index is invalid
    }

    addAtHead(value) {
      // TODO: insert at index 0
    }

    addAtTail(value) {
      // TODO: insert at index size
    }

    addAtIndex(index, value) {
      // TODO: insert so the value ends up at index; return true or false
    }

    deleteAtIndex(index) {
      // TODO: delete the node at index; return true or false
    }

    toArray() {
      // TODO: return all values in order
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can draw a list of five nodes with `head`, every `next` arrow and the final `null`, and say what each arrow points at.
- [ ] I can walk a list with `while (current !== null)` and explain why it is safe for an empty list. (Problems 1-10)
- [ ] I can add a node at the front and at the back, and say which one needs a walk. (Problems 8, 9)
- [ ] I can insert after a node I hold using the two arrow changes in the correct order. (Problems 18, 21, 24)
- [ ] I can delete the first node, the last node, a node by value and a node by index, including the empty and one-node lists. (Problems 14, 15, 22, 23)
- [ ] I can use a dummy head so that the first node needs no special case. (Problems 25, 31, 33, 37, 50)
- [ ] I can reverse a whole list, a sublist and groups of `k` nodes without losing the rest of the list. (Problems 26, 41, 42)
- [ ] I can merge, split, partition and rotate lists by changing arrows instead of copying values. (Problems 12, 31, 34, 36)
- [ ] I can find the middle or the `n`-th node from the end by counting, and say what the extra pass costs. (Problems 27, 28, 33)
- [ ] I can build and repair a doubly linked list, keeping `prev`, `next`, `head` and `tail` consistent. (Problems 30, 39, 47)
- [ ] I can keep `head`, `tail` and `size` correct in a class, including when the list becomes empty. (Problems 38, 49, 50)
- [ ] I can compare a linked list with an array for a given operation and give the real cost of each. (Problems 29, 40, 44)

## Solutions and Explanations

### Solution 01: Link Three Nodes by Hand

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function buildThreeNodeChain(first, second, third) {
  const firstNode = new ListNode(first);
  const secondNode = new ListNode(second);
  const thirdNode = new ListNode(third);
  firstNode.next = secondNode;
  secondNode.next = thirdNode;
  return firstNode;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const head = buildThreeNodeChain('a', 'b', 'c');
assert.deepEqual(listToArray(head), ['a', 'b', 'c']);
assert.equal(head.next.next.next, null); // the third node ends the list

const equalValues = buildThreeNodeChain(1, 1, 1);
assert.deepEqual(listToArray(equalValues), [1, 1, 1]);
assert.notEqual(equalValues, equalValues.next); // three separate nodes, not one reused

const withZero = buildThreeNodeChain(0, 0, 0); // additional test: falsy values
assert.equal(withZero.next.next.value, 0);
console.log('Solution 01: all tests passed');
```

**Approach:** Each `new ListNode(...)` makes a separate node with `next` equal to `null`. The two assignments store references to the following nodes, so following `next` from the first node visits all three. We return the first node because the head is the only handle on the list.

**Dry run:** `buildThreeNodeChain('a', 'b', 'c')`:

| After | `firstNode.next` | `secondNode.next` | `thirdNode.next` |
|---|---|---|---|
| three `new ListNode` lines | null | null | null |
| `firstNode.next = secondNode` | node b | null | null |
| `secondNode.next = thirdNode` | node b | node c | null |

The caller receives node `a`.

**Time complexity:** O(1). A fixed number of steps.

**Space complexity:** O(1) auxiliary. The three nodes are the output.

**Edge cases:** Equal values still get separate nodes, and falsy values such as `0` are stored normally.

**Additional test:** `buildThreeNodeChain(0, 0, 0)` has `0` as its third value (asserted above).

### Solution 02: Peek at the Head

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function peekHeadValue(head) {
  if (head === null) {
    return null; // an empty list has no first node to read
  }
  return head.value;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(peekHeadValue(arrayToList([7, 8])), 7);
assert.equal(peekHeadValue(null), null);
assert.equal(peekHeadValue(arrayToList([0, 5])), 0); // additional test: 0 is a real value
assert.equal(peekHeadValue(arrayToList([''])), ''); // so is the empty string
assert.equal(peekHeadValue(arrayToList(['only'])), 'only'); // one node
console.log('Solution 02: all tests passed');
```

**Approach:** The only question is whether a first node exists. `head === null` is exactly the empty-list test, so we check it before touching `head.value`. We compare `head`, not the value, so falsy values like `0` still come back. (An array's `values[0]` quietly gives `undefined` when empty; a list needs the explicit guard because `null.value` throws.)

**Dry run:**

| Call | `head` | `head === null` | Returned |
|---|---|---|---|
| `peekHeadValue(7 -> 8)` | node 7 | false | `7` |
| `peekHeadValue(null)` | null | true | `null` |

**Time complexity:** O(1). One comparison and one property read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list gives `null`; a head holding `0` or `''` is returned as is; a one-node list works like any other.

**Additional test:** `peekHeadValue(arrayToList([0, 5]))` returns `0` (asserted above).

### Solution 03: Count the Nodes

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function countNodes(head) {
  let count = 0;
  let current = head;
  while (current !== null) {
    count += 1;
    current = current.next;
  }
  return count;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(countNodes(arrayToList([4, 8, 6])), 3);
assert.equal(countNodes(null), 0);
assert.equal(countNodes(arrayToList([42])), 1); // one node
const longValues = [];
for (let value = 0; value < 1000; value += 1) {
  longValues.push(value);
}
assert.equal(countNodes(arrayToList(longValues)), 1000); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** Put a finger (`current`) on the head and keep a tally. Each time the finger is on a real node, add one and move along `next`. When the finger reaches `null`, every node was visited exactly once. Because the loop condition is `current !== null`, the empty list needs no special case.

**Dry run:** `4 -> 8 -> 6 -> null`:

| Step | `current` | `count` after |
|---|---|---|
| setup | node 4 | 0 |
| trip 1 | node 4 | 1 |
| trip 2 | node 8 | 2 |
| trip 3 | node 6 | 3 |
| check | null | return 3 |

**Time complexity:** O(n), where n is the number of nodes. An array stores its length (O(1)); a list class that stores `size` (Problem 38) can too.

**Space complexity:** O(1) auxiliary: two variables.

**Edge cases:** Empty list gives `0`; one node gives `1`.

**Additional test:** A 1000-node list gives `1000` (asserted above).

### Solution 04: Sum the Values

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function sumNodeValues(head) {
  let total = 0;
  let current = head;
  while (current !== null) {
    total += current.value;
    current = current.next;
  }
  return total;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(sumNodeValues(arrayToList([5, 10, -3])), 12);
assert.equal(sumNodeValues(null), 0);
assert.equal(sumNodeValues(arrayToList([-4])), -4); // one negative node
assert.equal(sumNodeValues(arrayToList([0.5, 0.25, 0.25])), 1); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** The same walk as Problem 03, but the accumulator adds `current.value` instead of `1`. Starting `total` at `0` makes the empty list return `0`, because no additions happen.

**Dry run:** `5 -> 10 -> -3 -> null`:

| Step | `current` | `total` after |
|---|---|---|
| setup | node 5 | 0 |
| trip 1 | node 5 | 5 |
| trip 2 | node 10 | 15 |
| trip 3 | node -3 | 12 |
| check | null | return 12 |

**Time complexity:** O(n): one visit per node.

**Space complexity:** O(1) auxiliary: one total and one finger.

**Edge cases:** Empty list gives `0`; negatives are added normally; decimals follow ordinary floating-point rules (the test uses values that are exactly representable).

**Additional test:** `0.5 + 0.25 + 0.25` is exactly `1` (asserted above).

### Solution 05: Print a List as a String

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function listToString(head) {
  const parts = [];
  let current = head;
  while (current !== null) {
    parts.push(String(current.value));
    current = current.next;
  }
  parts.push('null'); // the end sign is always the last piece
  return parts.join(' -> ');
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(listToString(arrayToList([1, 2, 3])), '1 -> 2 -> 3 -> null');
assert.equal(listToString(null), 'null');
assert.equal(listToString(arrayToList(['x'])), 'x -> null'); // one node
assert.equal(listToString(arrayToList([0, -1, 2.5])), '0 -> -1 -> 2.5 -> null'); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** Walk the list, store each value as text in an array of pieces, add the piece `'null'`, then `join` with `' -> '`. One final `join` is cleaner than many small concatenations, as in the strings topic. Adding `'null'` after the loop makes the empty list give exactly `'null'`.

**Dry run:** `1 -> 2 -> null`:

| Step | `current` | `parts` after |
|---|---|---|
| setup | node 1 | `[]` |
| trip 1 | node 1 | `['1']` |
| trip 2 | node 2 | `['1', '2']` |
| after loop, `push('null')` | null | `['1', '2', 'null']` |

`join(' -> ')` returns `'1 -> 2 -> null'`.

**Time complexity:** O(n) for the walk plus the join.

**Space complexity:** O(n) auxiliary: the `parts` array and the result string (the input list is not counted).

**Edge cases:** Empty list gives `'null'`; `String(0)` is `'0'`, so zeros print. A stored string `'null'` would look like the end sign, which is a limit of the display format.

**Additional test:** `0 -> -1 -> 2.5` prints as `'0 -> -1 -> 2.5 -> null'` (asserted above).

### Solution 06: Value of the Last Node

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function lastNodeValue(head) {
  if (head === null) {
    return null; // nothing to read, and last.next below would throw
  }
  let last = head;
  while (last.next !== null) {
    last = last.next;
  }
  return last.value;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(lastNodeValue(arrayToList([3, 9, 4])), 4);
assert.equal(lastNodeValue(null), null);
assert.equal(lastNodeValue(arrayToList([5])), 5); // one node is both first and last
assert.equal(lastNodeValue(arrayToList(['a', 'b'])), 'b'); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** The last node is the only one whose `next` is `null`, so we move the finger while `last.next` exists and stop **on** the last node. The guard comes first: `last.next` on an empty list would throw. An array reads its last item in O(1) with `values[values.length - 1]`; a bare list must walk, unless the class stores a `tail` (Problem 38).

**Dry run:** `3 -> 9 -> 4 -> null`:

| Step | `last` | `last.next !== null` | Action |
|---|---|---|---|
| setup | node 3 | | `last = head` |
| 1 | node 3 | true (next is 9) | move to node 9 |
| 2 | node 9 | true (next is 4) | move to node 4 |
| 3 | node 4 | false (next is null) | stop, return `4` |

**Time complexity:** O(n): the walk visits every node once.

**Space complexity:** O(1) auxiliary: one variable.

**Edge cases:** Empty list returns `null` through the guard. A one-node list stops at once, because the head's `next` is already `null`.

**Additional test:** `a -> b` returns `'b'` (asserted above).

### Solution 07: Search for a Value

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function containsValue(head, target) {
  let current = head;
  while (current !== null) {
    if (current.value === target) {
      return true; // found: no need to look further
    }
    current = current.next;
  }
  return false; // the finger fell off the end without a match
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(containsValue(arrayToList([4, 8, 6]), 8), true);
assert.equal(containsValue(arrayToList([4, 8, 6]), 5), false);
assert.equal(containsValue(null, 1), false);
assert.equal(containsValue(arrayToList([4, 8, 6]), 6), true); // additional test: match in the last node
assert.equal(containsValue(arrayToList(['1']), 1), false); // strict comparison: string is not number
console.log('Solution 07: all tests passed');
```

**Approach:** Walk the list and compare each node's **value** (never the node itself) with `target`. Return `true` the moment one matches. Only after the loop has visited every node can we say `false`. The array equivalent `includes` is also O(n), so a list loses nothing on searching but gains nothing either.

**Dry run:** target `8` in `4 -> 8 -> 6`:

| Step | `current` | `current.value === 8` | Action |
|---|---|---|---|
| setup | node 4 | | |
| 1 | node 4 | false | move on |
| 2 | node 8 | true | `return true` |

For target `5` all three comparisons are false, `current` becomes `null`, and `false` is returned.

**Time complexity:** O(n) worst case (target absent or last); O(1) if it is the head.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list gives `false`. A match in the last node is found. `===` keeps `'1'` and `1` different.

**Additional test:** Target `6` (the last node) returns `true` (asserted above).

### Solution 08: Prepend a Value

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function prependValue(head, value) {
  return new ListNode(value, head); // the new node points at the old first node
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const oldHead = arrayToList([2, 3]);
const newHead = prependValue(oldHead, 1);
assert.deepEqual(listToArray(newHead), [1, 2, 3]);
assert.equal(newHead.next, oldHead); // the old list was reused, not copied
assert.deepEqual(listToArray(prependValue(null, 5)), [5]);
assert.deepEqual(listToArray(prependValue(arrayToList([7]), 7)), [7, 7]); // additional test: equal values
console.log('Solution 08: all tests passed');
```

**Approach:** The new node must point at the old head, and then it becomes the head. The constructor's second argument does the "point at the old head" part when the node is created, so the rest of the list is safe from the first moment. The caller must keep the returned head. For an empty list the old head is `null`, so the new node correctly points at `null`.

**Dry run:** `prependValue(2 -> 3, 1)`:

| Step | New node's `value` | New node's `next` | Result |
|---|---|---|---|
| `new ListNode(1, head)` | 1 | node 2 | |
| `return` | 1 | node 2 | head is node 1: `1 -> 2 -> 3 -> null` |

**Time complexity:** O(1), whatever the length. Inserting at the front of an array is O(n) because every item slides.

**Space complexity:** O(1) auxiliary: one new node.

**Edge cases:** Empty list gives a one-node list. The old nodes are untouched.

**Additional test:** Prepending `7` to `7` gives `7 -> 7` (asserted above).

### Solution 09: Append a Value

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function appendValue(head, value) {
  const newNode = new ListNode(value);
  if (head === null) {
    return newNode; // the new node is the whole list
  }
  let last = head;
  while (last.next !== null) {
    last = last.next;
  }
  last.next = newNode;
  return head;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const first = arrayToList([1, 2]);
const result = appendValue(first, 3);
assert.deepEqual(listToArray(result), [1, 2, 3]);
assert.equal(result, first); // the head did not change
assert.deepEqual(listToArray(appendValue(null, 9)), [9]);
assert.deepEqual(listToArray(appendValue(arrayToList([4]), 4)), [4, 4]); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Create the new node first (its `next` is already `null`, which is right for a last node). If the list is empty it is returned as the head. Otherwise walk to the last node and set its `next` to the new node. Only one old arrow changes, and it changes from `null` to the new node, so nothing can be lost.

**Dry run:** `appendValue(1 -> 2, 3)`:

| Step | `last` | `last.next !== null` | Action |
|---|---|---|---|
| setup | node 1 | | `newNode` holds 3 |
| 1 | node 1 | true | move to node 2 |
| 2 | node 2 | false | stop |
| link | node 2 | | `node2.next = newNode`, return head (node 1) |

**Time complexity:** O(n): the walk finds the last node. Array `push` is O(1) amortized, and a list class with a `tail` pointer is also O(1) (Problem 38).

**Space complexity:** O(1) auxiliary: one new node.

**Edge cases:** Empty list returns the new node as head. A one-node list stops immediately and links after the head.

**Additional test:** Appending `4` to `4` gives `4 -> 4` (asserted above).

### Solution 10: Read the Value at an Index

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function valueAtIndex(head, index) {
  if (index < 0) {
    return null;
  }
  let current = head;
  let steps = 0;
  while (current !== null && steps < index) {
    current = current.next;
    steps += 1;
  }
  if (current === null) {
    return null; // ran off the end: the index is too large
  }
  return current.value;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const list = arrayToList([10, 20, 30]);
assert.equal(valueAtIndex(list, 1), 20);
assert.equal(valueAtIndex(list, 3), null);
assert.equal(valueAtIndex(list, 0), 10);
assert.equal(valueAtIndex(list, -1), null);
assert.equal(valueAtIndex(null, 0), null); // additional test: empty list
console.log('Solution 10: all tests passed');
```

**Approach:** Follow `index` arrows from the head. The loop stops when we have taken enough steps or when the finger falls off the end (`current` becomes `null`). Afterwards, `null` means the index was too large. Negative indexes are rejected first, because no number of forward steps can reach them. An array reads `values[index]` in O(1); this walk is the price of a list's cheap front changes.

**Dry run:** `valueAtIndex(10 -> 20 -> 30, 2)`:

| Step | `current` | `steps` | Loop condition `current !== null && steps < 2` |
|---|---|---|---|
| setup | node 10 | 0 | true |
| after trip 1 | node 20 | 1 | true |
| after trip 2 | node 30 | 2 | false (`steps < 2` fails) |

`current` is node 30, so `30` is returned. For index 3 the third trip makes `current` equal `null`, and `null` is returned.

**Time complexity:** O(index), at most O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Index 0 returns the head's value without moving. Negative and too-large indexes return `null`. An empty list returns `null` for every index.

**Additional test:** `valueAtIndex(null, 0)` is `null` (asserted above).

### Solution 11: Index of the Last Match

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function lastIndexOfValue(head, target) {
  let answer = -1;
  let index = 0;
  let current = head;
  while (current !== null) {
    if (current.value === target) {
      answer = index; // remember it, but keep walking: a later match may exist
    }
    current = current.next;
    index += 1;
  }
  return answer;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(lastIndexOfValue(arrayToList([5, 2, 5, 7]), 5), 2);
assert.equal(lastIndexOfValue(arrayToList([5, 2, 5, 7]), 9), -1);
assert.equal(lastIndexOfValue(null, 5), -1);
assert.equal(lastIndexOfValue(arrayToList([4, 4, 4]), 4), 2); // additional test: all match
assert.equal(lastIndexOfValue(arrayToList([6]), 6), 0); // one node
console.log('Solution 11: all tests passed');
```

**Approach:** Because a singly list can only be walked forward, the last match cannot be found by starting at the end. We visit every node and overwrite `answer` on each match, so the final value is the latest one. An array can use `lastIndexOf` and scan from the back, and a doubly list with a tail could walk backwards and stop at the first match.

**Dry run:** target `5` in `5 -> 2 -> 5 -> 7`:

| Step | `current.value` | match? | `index` after | `answer` |
|---|---|---|---|---|
| setup | | | 0 | -1 |
| 1 | 5 | yes | 1 | 0 |
| 2 | 2 | no | 2 | 0 |
| 3 | 5 | yes | 3 | 2 |
| 4 | 7 | no | 4 | 2 |

The loop ends and `2` is returned.

**Time complexity:** O(n): every node is visited, with no early exit.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list gives `-1`. When every node matches, the answer is the last index.

**Additional test:** `4 -> 4 -> 4` with target `4` returns `2` (asserted above).

### Solution 12: Split a List at an Index

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function splitAtIndex(head, firstCount) {
  if (firstCount <= 0) {
    return [null, head]; // the first list gets nothing
  }
  let lastOfFirst = head;
  let steps = 1;
  while (lastOfFirst !== null && steps < firstCount) {
    lastOfFirst = lastOfFirst.next;
    steps += 1;
  }
  if (lastOfFirst === null) {
    return [head, null]; // the list is shorter than firstCount: nothing is left over
  }
  const secondHead = lastOfFirst.next; // save the rest BEFORE cutting
  lastOfFirst.next = null;
  return [head, secondHead];
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const [front, back] = splitAtIndex(arrayToList([1, 2, 3, 4]), 2);
assert.deepEqual(listToArray(front), [1, 2]);
assert.deepEqual(listToArray(back), [3, 4]);
const [whole, nothing] = splitAtIndex(arrayToList([1, 2]), 5);
assert.deepEqual(listToArray(whole), [1, 2]);
assert.equal(nothing, null);
const [none, everything] = splitAtIndex(arrayToList([9, 8]), 0); // additional test
assert.equal(none, null);
assert.deepEqual(listToArray(everything), [9, 8]);
assert.deepEqual(splitAtIndex(null, 3), [null, null]); // empty list
console.log('Solution 12: all tests passed');
```

**Approach:** Walk to the last node that belongs in the first list (the one at position `firstCount`). The arrow leaving it is the cut. Save that arrow in `secondHead` first, then set it to `null`; doing it the other way round would lose the second list. The special cases are `firstCount <= 0` (the first list is empty) and a list shorter than `firstCount` (the second list is empty).

**Dry run:** `1 -> 2 -> 3 -> 4`, `firstCount = 2`:

| Step | `lastOfFirst` | `steps` | Condition `steps < 2` |
|---|---|---|---|
| setup | node 1 | 1 | true |
| after trip 1 | node 2 | 2 | false, stop |
| cut | node 2 | 2 | `secondHead` = node 3, then `node2.next = null` |

The result is `[1 -> 2, 3 -> 4]`.

**Time complexity:** O(firstCount), at most O(n).

**Space complexity:** O(1) auxiliary; no nodes are created.

**Edge cases:** `0` gives `[null, head]`. A count at or past the length gives `[head, null]`. The empty list gives `[null, null]`.

**Additional test:** Splitting `9 -> 8` at `0` gives an empty first list and the whole list second (asserted above).

### Solution 13: Binary List to Number

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function binaryListToNumber(head) {
  let total = 0;
  let current = head;
  while (current !== null) {
    total = total * 2 + current.value; // shift everything left one place, then add the digit
    current = current.next;
  }
  return total;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(binaryListToNumber(arrayToList([1, 0, 1])), 5);
assert.equal(binaryListToNumber(null), 0);
assert.equal(binaryListToNumber(arrayToList([0])), 0);
assert.equal(binaryListToNumber(arrayToList([1, 1, 1, 1])), 15);
assert.equal(binaryListToNumber(arrayToList([1, 0, 0, 0, 0, 0, 0, 0])), 128); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Reading digits left to right, each new digit pushes the number built so far one binary place to the left (multiply by 2) and then adds itself. This works without knowing the length, which matters because a list cannot tell us its length without a walk. The shape is the same accumulator as Problem 04, with a different update rule.

**Dry run:** `1 -> 0 -> 1`:

| Step | `current.value` | `total` before | `total * 2 + value` | `total` after |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 * 2 + 1 | 1 |
| 2 | 0 | 1 | 1 * 2 + 0 | 2 |
| 3 | 1 | 2 | 2 * 2 + 1 | 5 |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty list gives `0`. Leading zeros do not change the answer (`0 -> 1` is `1`).

**Additional test:** `1` followed by seven `0`s is `128` (asserted above).

### Solution 14: Remove the First Node

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function removeFirstNode(head) {
  if (head === null) {
    return null; // nothing to remove
  }
  return head.next; // the second node (or null) is the new head
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const list = arrayToList([1, 2, 3]);
const second = list.next;
const shorter = removeFirstNode(list);
assert.deepEqual(listToArray(shorter), [2, 3]);
assert.equal(shorter, second); // the same node object, not a copy
assert.equal(removeFirstNode(arrayToList([7])), null);
assert.equal(removeFirstNode(null), null); // additional test: empty list stays empty
console.log('Solution 14: all tests passed');
```

**Approach:** The new head is whatever the old head pointed at. The old head node is simply no longer reachable from the returned head, so nothing else needs to change. Compare with an array's `shift`, which has to slide every remaining item left (O(n) as an idea).

**Dry run:** `1 -> 2 -> 3`:

| Step | `head` | `head === null` | Returned |
|---|---|---|---|
| call | node 1 | false | `head.next`, which is node 2 |

The returned list is `2 -> 3 -> null`. For `7 -> null`, `head.next` is `null`, so the empty list is returned.

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list stays empty; a one-node list becomes empty.

**Additional test:** `removeFirstNode(null)` is `null` (asserted above).

### Solution 15: Remove the Last Node

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function removeLastNode(head) {
  if (head === null || head.next === null) {
    return null; // zero or one node: nothing remains
  }
  let beforeLast = head;
  while (beforeLast.next.next !== null) {
    beforeLast = beforeLast.next;
  }
  beforeLast.next = null; // cut off the last node
  return head;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(removeLastNode(arrayToList([1, 2, 3]))), [1, 2]);
assert.equal(removeLastNode(arrayToList([8])), null);
assert.equal(removeLastNode(null), null);
assert.deepEqual(listToArray(removeLastNode(arrayToList([4, 5]))), [4]); // additional test: two nodes
console.log('Solution 15: all tests passed');
```

**Approach:** Stop on the **second-to-last** node: it is the node whose `next.next` is `null`. Setting its `next` to `null` removes the last node. The guard is needed first, because `head.next.next` throws for an empty or one-node list. A singly list must walk to find that node; an array `pop` is O(1), and a doubly list with a tail pointer reaches it through `tail.prev` in O(1).

**Dry run:** `1 -> 2 -> 3`:

| Step | `beforeLast` | `beforeLast.next.next` | Action |
|---|---|---|---|
| setup | node 1 | node 3 (not null) | move to node 2 |
| 1 | node 2 | null | stop |
| cut | node 2 | | `node2.next = null` |

The head is unchanged and the list is `1 -> 2 -> null`.

**Time complexity:** O(n): the walk reaches the end.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list and one-node list return `null`. A two-node list stops immediately at the head.

**Additional test:** `4 -> 5` becomes `4` (asserted above).

### Solution 16: Build a List in Reverse Order

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function buildReversedList(values) {
  let head = null;
  for (const value of values) {
    head = new ListNode(value, head); // the new node points at everything built so far
  }
  return head;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(buildReversedList([1, 2, 3])), [3, 2, 1]);
assert.equal(buildReversedList([]), null);
assert.deepEqual(listToArray(buildReversedList(['x'])), ['x']); // one value
assert.deepEqual(listToArray(buildReversedList(['a', 'b', 'c', 'd'])), ['d', 'c', 'b', 'a']); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** Prepending puts the newest value in front of everything built so far. Reading the array left to right and prepending each value therefore leaves the **last** array value in front, which is the reversed order, with no separate reversal step. Each prepend is O(1), so the whole build is O(n). Building the same reversed sequence in an array would need `unshift` (O(n) each) or an extra `reverse()` pass.

**Dry run:** `[1, 2, 3]`:

| Step | `value` | `head` after `new ListNode(value, head)` |
|---|---|---|
| setup | | null |
| 1 | 1 | `1 -> null` |
| 2 | 2 | `2 -> 1 -> null` |
| 3 | 3 | `3 -> 2 -> 1 -> null` |

**Time complexity:** O(n).

**Space complexity:** O(n) total for the n new nodes (the output); O(1) auxiliary beyond them.

**Edge cases:** An empty array returns `null`; one value gives a one-node list.

**Additional test:** `['a', 'b', 'c', 'd']` becomes `d -> c -> b -> a` (asserted above).

### Solution 17: Copy a List

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function copyList(head) {
  let copyHead = null;
  let copyTail = null;
  let current = head;
  while (current !== null) {
    const node = new ListNode(current.value); // a brand-new node, never the original
    if (copyHead === null) {
      copyHead = node;
    } else {
      copyTail.next = node;
    }
    copyTail = node;
    current = current.next;
  }
  return copyHead;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const original = arrayToList([1, 2, 3]);
const copy = copyList(original);
assert.deepEqual(listToArray(copy), [1, 2, 3]);
copy.value = 99; // changing the copy...
assert.equal(original.value, 1); // ...does not touch the original
assert.notEqual(copy.next, original.next); // different node objects
assert.equal(copyList(null), null);
assert.deepEqual(listToArray(copyList(arrayToList([5]))), [5]); // additional test: one node
console.log('Solution 17: all tests passed');
```

**Approach:** Walk the original and build the copy node by node, keeping a `copyTail` so each new node is attached in O(1). Every `new ListNode` is a fresh object, so nothing is shared with the original. Plain assignment (`const copy = head`) would only copy the arrow, giving two names for one list.

**Dry run:** `1 -> 2`:

| Step | `current` | new node | `copyHead` | `copyTail` |
|---|---|---|---|---|
| setup | node 1 | | null | null |
| trip 1 | node 1 | copy of 1 | copy of 1 | copy of 1 |
| trip 2 | node 2 | copy of 2 | copy of 1 | copy of 2 (`copy1.next = copy2`) |
| end | null | | | return `copyHead` |

**Time complexity:** O(n).

**Space complexity:** O(n) total for the new nodes; O(1) auxiliary beyond them.

**Edge cases:** The empty list returns `null`. The original is only read, never changed.

**Additional test:** Copying a one-node list gives a one-node list holding `5` (asserted above); the dummy-head variant below also proves the copy is independent.

#### Improved approach: a dummy head

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function copyList(head) {
  const dummy = new ListNode(null); // a throwaway first node: no "is this the first copy?" check
  let copyTail = dummy;
  let current = head;
  while (current !== null) {
    copyTail.next = new ListNode(current.value);
    copyTail = copyTail.next;
    current = current.next;
  }
  return dummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const original = arrayToList([4, 5, 6]);
const copy = copyList(original);
assert.deepEqual(listToArray(copy), [4, 5, 6]);
copy.next.value = 0;
assert.deepEqual(listToArray(original), [4, 5, 6]);
assert.equal(copyList(null), null);
console.log('Solution 17 (dummy head): all tests passed');
```

**Trade-offs:** The `if (copyHead === null)` special case disappears because the dummy gives the first copy a node to attach to. The cost is one extra throwaway node and the need to remember `return dummy.next`. Both versions are O(n). You will use this dummy-head pattern in many later problems.

### Solution 18: Insert After a Given Node

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function insertAfterNode(node, value) {
  const newNode = new ListNode(value, node.next); // forward first: keep the rest connected
  node.next = newNode;
  return newNode;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const head = arrayToList([10, 20, 30]);
const inserted = insertAfterNode(head, 15);
assert.deepEqual(listToArray(head), [10, 15, 20, 30]);
assert.equal(inserted.value, 15);
const lastNode = head.next.next.next; // node 30
insertAfterNode(lastNode, 40);
assert.deepEqual(listToArray(head), [10, 15, 20, 30, 40]);
const single = arrayToList([1]);
insertAfterNode(single, 2); // additional test: one-node list
assert.deepEqual(listToArray(single), [1, 2]);
console.log('Solution 18: all tests passed');
```

**Approach:** The old `node.next` is the only record of the rest of the list. We create the new node already pointing at it, and only then redirect `node.next` to the new node. If the two steps were swapped, the rest would be lost. Inserting after a node you hold costs nothing like an array insert, which slides every later item.

**Dry run:** insert `15` after node `10` in `10 -> 20 -> 30`:

| Step | `newNode.next` | `node.next` | List from node 10 |
|---|---|---|---|
| before | | node 20 | `10 -> 20 -> 30` |
| `new ListNode(15, node.next)` | node 20 | node 20 | `10 -> 20 -> 30` (15 not linked yet) |
| `node.next = newNode` | node 20 | node 15 | `10 -> 15 -> 20 -> 30` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary: one new node.

**Edge cases:** After the last node, `node.next` is `null`, so the new node becomes the new last node. A one-node list works the same way.

**Additional test:** Inserting `2` after the only node of `1` gives `1 -> 2` (asserted above).

### Solution 19: Remove After a Given Node

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function removeAfterNode(node) {
  const removed = node.next;
  if (removed === null) {
    return null; // `node` is the last node: nothing follows it
  }
  node.next = removed.next; // bypass the removed node
  removed.next = null; // detach it so it keeps no arrow into the list
  return removed.value;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const head = arrayToList([10, 20, 30]);
assert.equal(removeAfterNode(head), 20);
assert.deepEqual(listToArray(head), [10, 30]);
assert.equal(removeAfterNode(head.next), null); // node 30 is last
assert.deepEqual(listToArray(head), [10, 30]);
const pair = arrayToList([1, 2]); // additional test: removes the tail of a two-node list
assert.equal(removeAfterNode(pair), 2);
assert.equal(pair.next, null);
console.log('Solution 19: all tests passed');
```

**Approach:** Give the doomed node a name (`removed`) before touching any arrow. Then point `node.next` at whatever `removed` pointed at, so the chain skips it. Setting `removed.next = null` is tidy-up: it makes sure the removed node cannot lead back into the list. The one case with nothing to remove is when `node` is the last node.

**Dry run:** `removeAfterNode(node 10)` in `10 -> 20 -> 30`:

| Step | `removed` | `node.next` | `removed.next` |
|---|---|---|---|
| start | node 20 | node 20 | node 30 |
| `node.next = removed.next` | node 20 | node 30 | node 30 |
| `removed.next = null` | node 20 | node 30 | null |

`20` is returned and the list is `10 -> 30`.

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The last node returns `null` and nothing changes. Removing the tail of a two-node list leaves a valid one-node list.

**Additional test:** `removeAfterNode` on `1 -> 2` returns `2` and leaves `1` pointing at `null` (asserted above).

### Solution 20: Compare Two Lists

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function listsHoldSameValues(headA, headB) {
  let currentA = headA;
  let currentB = headB;
  while (currentA !== null && currentB !== null) {
    if (currentA.value !== currentB.value) {
      return false;
    }
    currentA = currentA.next;
    currentB = currentB.next;
  }
  // Equal only if both lists ended together; otherwise one is longer.
  return currentA === null && currentB === null;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(listsHoldSameValues(arrayToList([1, 2, 3]), arrayToList([1, 2, 3])), true);
assert.equal(listsHoldSameValues(arrayToList([1, 2, 3]), arrayToList([1, 2])), false);
assert.equal(listsHoldSameValues(null, null), true);
assert.equal(listsHoldSameValues(null, arrayToList([1])), false);
assert.equal(listsHoldSameValues(arrayToList([1, 2, 3]), arrayToList([1, 9, 3])), false); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Move two fingers together while both lists still have nodes, returning `false` at the first pair of unequal values. When the loop ends, at least one finger is `null`. The lists are equal only if **both** are `null`: if only one is, that list was longer. We compare values, not nodes, because two separate lists never share node objects.

**Dry run:** `1 -> 2` against `1 -> 2 -> 3`:

| Step | `currentA` | `currentB` | Values equal? |
|---|---|---|---|
| 1 | node 1 | node 1 | yes, move both |
| 2 | node 2 | node 2 | yes, move both |
| end | null | node 3 | loop stops: `currentA === null && currentB === null` is false, so `false` |

**Time complexity:** O(min(n, m)) for the loop, which is O(n) in the worst case, where n and m are the two lengths.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two empty lists are equal. An empty list differs from a non-empty one. A longer list whose prefix matches is not equal.

**Additional test:** `1 -> 2 -> 3` against `1 -> 9 -> 3` is `false` (asserted above).

### Solution 21: Insert at an Index

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function insertAtIndex(head, index, value) {
  if (index < 0) {
    throw new RangeError('index must not be negative');
  }
  if (index === 0) {
    return new ListNode(value, head); // the new node becomes the head
  }
  let before = head; // will stop on the node at position index - 1
  for (let step = 0; step < index - 1 && before !== null; step += 1) {
    before = before.next;
  }
  if (before === null) {
    throw new RangeError('index is larger than the length of the list');
  }
  before.next = new ListNode(value, before.next);
  return head;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(insertAtIndex(arrayToList([1, 2, 3]), 1, 9)), [1, 9, 2, 3]);
assert.deepEqual(listToArray(insertAtIndex(arrayToList([1, 2, 3]), 0, 9)), [9, 1, 2, 3]);
assert.deepEqual(listToArray(insertAtIndex(arrayToList([1, 2, 3]), 3, 9)), [1, 2, 3, 9]); // at the length
assert.deepEqual(listToArray(insertAtIndex(null, 0, 5)), [5]);
assert.throws(() => insertAtIndex(arrayToList([1, 2]), 5, 0), RangeError);
assert.throws(() => insertAtIndex(null, 1, 0), RangeError); // additional test: empty list, index 1
assert.throws(() => insertAtIndex(arrayToList([1]), -1, 0), RangeError);
console.log('Solution 21: all tests passed');
```

**Approach:** Index `0` has no node before it, so it creates a new head. For every other index we need the node at `index - 1`, the one whose `next` will change. The `for` loop moves `before` forward but stops if the list ends (`before` becomes `null`), which means the index was beyond the length. The final line creates the new node already pointing at `before.next`, then links `before` to it, so nothing is lost. Compare with `array.splice`, which slides every later item.

**Dry run:** `insertAtIndex(1 -> 2 -> 3, 2, 9)`:

| Step | `before` | `step` | Note |
|---|---|---|---|
| setup | node 1 | 0 | loop runs while `0 < 1` and `before` exists |
| after trip 1 | node 2 | 1 | `1 < 1` is false: stop |
| link | node 2 | | new node 9 points at node 3; `node2.next = node 9` |

The list is `1 -> 2 -> 9 -> 3`.

**Time complexity:** O(index), at most O(n).

**Space complexity:** O(1) auxiliary: one new node.

**Edge cases:** Index `0` on an empty list works. Index equal to the length appends. Index `1` on an empty list throws, because `before` is `null`.

**Additional test:** `insertAtIndex(null, 1, 0)` throws a `RangeError` (asserted above).

### Solution 22: Delete the First Match

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function deleteFirstMatch(head, target) {
  if (head === null) {
    return null;
  }
  if (head.value === target) {
    return head.next; // the head itself is removed
  }
  let previous = head;
  while (previous.next !== null && previous.next.value !== target) {
    previous = previous.next;
  }
  if (previous.next !== null) {
    previous.next = previous.next.next; // bypass the matching node
  }
  return head;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(deleteFirstMatch(arrayToList([4, 7, 7, 9]), 7)), [4, 7, 9]);
assert.deepEqual(listToArray(deleteFirstMatch(arrayToList([4, 7]), 4)), [7]);
assert.deepEqual(listToArray(deleteFirstMatch(arrayToList([4, 7]), 5)), [4, 7]); // missing value
assert.deepEqual(listToArray(deleteFirstMatch(arrayToList([4, 7, 9]), 9)), [4, 7]); // additional test: last node
assert.equal(deleteFirstMatch(arrayToList([3]), 3), null);
assert.equal(deleteFirstMatch(null, 3), null);
console.log('Solution 22: all tests passed');
```

**Approach:** The head is checked separately because nothing is before it. For every other node we keep `previous` one step behind the node being inspected (`previous.next`) and stop when `previous.next` holds the target or is `null`. The condition tests `previous.next !== null` first so we never read `.value` from `null`. If we stopped on a match, bypassing it is one assignment. If the list ended, `previous.next` is `null` and nothing happens.

**Dry run:** `4 -> 7 -> 9`, target `9`:

| Step | `previous` | `previous.next` | `previous.next.value !== 9` |
|---|---|---|---|
| setup | node 4 | node 7 | true: move on |
| 1 | node 7 | node 9 | false: stop |
| bypass | node 7 | node 9 | `node7.next = node9.next`, which is `null` |

The list is `4 -> 7`.

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list returns `null`. A matching head returns `head.next`. A missing value leaves the list unchanged. A single matching node gives the empty list.

**Additional test:** Deleting the last node `9` from `4 -> 7 -> 9` leaves `4 -> 7` (asserted above).

### Solution 23: Delete at an Index

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function deleteAtIndex(head, index) {
  if (index < 0 || head === null) {
    throw new RangeError('no node at that index');
  }
  if (index === 0) {
    return head.next;
  }
  let before = head; // will stop on the node at position index - 1
  for (let step = 0; step < index - 1 && before.next !== null; step += 1) {
    before = before.next;
  }
  if (before.next === null) {
    throw new RangeError('index is past the end of the list');
  }
  before.next = before.next.next; // bypass the node at `index`
  return head;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(deleteAtIndex(arrayToList([1, 2, 3]), 1)), [1, 3]);
assert.deepEqual(listToArray(deleteAtIndex(arrayToList([1, 2, 3]), 0)), [2, 3]);
assert.deepEqual(listToArray(deleteAtIndex(arrayToList([1, 2, 3]), 2)), [1, 2]); // the last node
assert.equal(deleteAtIndex(arrayToList([5]), 0), null);
assert.throws(() => deleteAtIndex(arrayToList([1, 2, 3]), 3), RangeError);
assert.throws(() => deleteAtIndex(null, 0), RangeError); // additional test: empty list
assert.throws(() => deleteAtIndex(arrayToList([1]), -1), RangeError);
console.log('Solution 23: all tests passed');
```

**Approach:** Index `0` returns `head.next`. Otherwise we walk to the node at `index - 1`, stopping early if the list ends. If `before.next` is `null`, there is no node at `index`, so we throw. Otherwise we bypass it. Note the difference from insertion: inserting at the length is allowed, but deleting at the length is not, because there is nothing there.

**Dry run:** `deleteAtIndex(1 -> 2 -> 3, 2)`:

| Step | `before` | `step` | `before.next` |
|---|---|---|---|
| setup | node 1 | 0 | node 2 |
| after trip 1 | node 2 | 1 | node 3 |

The loop stops (`1 < 1` is false). `before.next` is node 3, so we set `before.next = before.next.next`, which is `null`. The list is `1 -> 2`.

**Time complexity:** O(index), at most O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list or a negative index throws. Deleting the only node returns `null`. Deleting the last node leaves the new last node pointing at `null`.

**Additional test:** `deleteAtIndex(null, 0)` throws a `RangeError` (asserted above).

### Solution 24: Fix the Lost Tail

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function insertAfterValue(head, target, newValue) {
  let current = head;
  while (current !== null && current.value !== target) {
    current = current.next;
  }
  if (current === null) {
    return head; // target not found: leave the list alone
  }
  current.next = new ListNode(newValue, current.next); // new node keeps the old rest
  return head;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(insertAfterValue(arrayToList([1, 2, 3]), 2, 9)), [1, 2, 9, 3]);
assert.deepEqual(listToArray(insertAfterValue(arrayToList([1, 2, 3]), 7, 9)), [1, 2, 3]);
assert.deepEqual(listToArray(insertAfterValue(arrayToList([1, 2, 3]), 3, 9)), [1, 2, 3, 9]); // after the last node
assert.deepEqual(listToArray(insertAfterValue(arrayToList([2, 2]), 2, 5)), [2, 5, 2]); // additional test: first match only
assert.equal(insertAfterValue(null, 1, 9), null);
console.log('Solution 24: all tests passed');
```

**Approach:** The bug was the order. In the buggy code, `current.next = newNode;` overwrote the only arrow leading to the rest of the list, and the new node's own `next` was `null`, so everything after the match was cut off. The fix creates the new node **already pointing at `current.next`**, then redirects `current.next` to it. Rule: connect forward first, then connect backward.

**Dry run:** `1 -> 2 -> 3`, target `2`, new value `9`. Arrows after each step of the fixed code:

| Step | `current` | `newNode.next` | `current.next` | Chain from node 1 |
|---|---|---|---|---|
| search ends | node 2 | | node 3 | `1 -> 2 -> 3` |
| `new ListNode(9, current.next)` | node 2 | node 3 | node 3 | `1 -> 2 -> 3` (9 not linked yet) |
| then `current.next` is pointed at the new node | node 2 | node 3 | node 9 | `1 -> 2 -> 9 -> 3` |

The buggy version stops after the second row's assignment with `newNode.next` still `null`, giving `1 -> 2 -> 9`.

**Time complexity:** O(n) for the search; the insertion itself is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Missing target and empty list return the list unchanged. A match in the last node appends.

**Additional test:** `2 -> 2` with target `2` and value `5` gives `2 -> 5 -> 2`: only the first match is used (asserted above).

### Solution 25: Remove Odd Values with a Dummy Head

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function removeOddValues(head) {
  const dummy = new ListNode(null, head); // fake first node: the real head now has a node before it
  let previous = dummy;
  while (previous.next !== null) {
    if (previous.next.value % 2 !== 0) {
      previous.next = previous.next.next; // bypass; stay put, the next node may be odd too
    } else {
      previous = previous.next; // keep this node and move on
    }
  }
  return dummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(removeOddValues(arrayToList([1, 2, 3, 5, 6, 7]))), [2, 6]);
assert.equal(removeOddValues(arrayToList([1, 3, 5])), null);
assert.deepEqual(listToArray(removeOddValues(arrayToList([2, 4]))), [2, 4]);
assert.deepEqual(listToArray(removeOddValues(arrayToList([-3, -2, 0, 9]))), [-2, 0]); // additional test: negatives
assert.equal(removeOddValues(null), null);
console.log('Solution 25: all tests passed');
```

**Approach:** Without a dummy, removing an odd head needs separate code. The dummy points at the real head, so every real node has a node before it and one loop handles all positions. `previous` always sits on the last node we decided to keep. We look at `previous.next`: if it is odd we bypass it and **do not advance** (the node that slid into place has not been examined); otherwise we advance. At the end `dummy.next` is the real head, which may be a different node or `null`. We test odd with `% 2 !== 0` because `-3 % 2` is `-1`, not `1`.

**Dry run:** `1 -> 2 -> 3`:

| Step | `previous` | `previous.next` | Odd? | Action |
|---|---|---|---|---|
| setup | dummy | node 1 | yes | `dummy.next = node 2` (stay) |
| 1 | dummy | node 2 | no | `previous = node 2` |
| 2 | node 2 | node 3 | yes | `node2.next = null` (stay) |
| 3 | node 2 | null | | loop ends |

`dummy.next` is node 2, so the result is `2 -> null`.

**Time complexity:** O(n): each node is examined once.

**Space complexity:** O(1) auxiliary: the dummy node and one pointer.

**Edge cases:** Odd head, consecutive odd nodes, all-odd lists (result `null`) and the empty list are all handled by the same loop.

**Additional test:** `-3 -> -2 -> 0 -> 9` gives `-2 -> 0` (asserted above).

### Solution 26: Reverse a List Recursively

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function reverseListRecursively(head) {
  if (head === null || head.next === null) {
    return head; // base case: an empty or one-node list is its own reverse
  }
  const newHead = reverseListRecursively(head.next); // reverses everything after `head`
  head.next.next = head; // the old next node now points back at `head`
  head.next = null; // `head` becomes the last node
  return newHead; // the old last node, passed up unchanged
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(reverseListRecursively(arrayToList([1, 2, 3, 4]))), [4, 3, 2, 1]);
assert.equal(reverseListRecursively(null), null);
assert.deepEqual(listToArray(reverseListRecursively(arrayToList([7]))), [7]);
assert.deepEqual(listToArray(reverseListRecursively(arrayToList([1, 2]))), [2, 1]); // additional test
const longValues = [];
for (let value = 0; value < 1000; value += 1) {
  longValues.push(value);
}
assert.equal(reverseListRecursively(arrayToList(longValues)).value, 999);
console.log('Solution 26: all tests passed');
```

**Approach:** Trust the recursion: `reverseListRecursively(head.next)` returns the reversed rest, whose last node is still `head.next`. We make that node point back at `head`, then cut `head`'s own forward arrow so it becomes the end. The head of the reversed rest is passed up unchanged, because it is the old last node. Each recursive call waits on the call stack, so the stack grows with the length (see the loop version below).

**Dry run:** `1 -> 2 -> 3`:

| Event | Call for node | Action | Result |
|---|---|---|---|
| calls nest | 1, then 2, then 3 | `reverse(3)` hits the base case | returns node 3 |
| back in call 2 | node 2 | `2.next.next = 2` (node 3 points at 2); `2.next = null` | `3 -> 2 -> null`, returns node 3 |
| back in call 1 | node 1 | `1.next.next = 1` (node 2 points at 1); `1.next = null` | `3 -> 2 -> 1 -> null`, returns node 3 |

**Time complexity:** O(n): one call per node.

**Space complexity:** O(n) auxiliary: the call stack holds n frames. Total space including the list is also O(n).

**Edge cases:** Empty and one-node lists hit the base case. A very long list (tens of thousands of nodes) can overflow the JavaScript call stack, which is why the constraint stops at 1000.

**Additional test:** `1 -> 2` becomes `2 -> 1` (asserted above).

#### Improved approach: a loop

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function reverseListWithLoop(head) {
  let previous = null;
  let current = head;
  while (current !== null) {
    const nextNode = current.next; // save the rest before cutting the arrow
    current.next = previous; // turn this arrow around
    previous = current;
    current = nextNode;
  }
  return previous;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(reverseListWithLoop(arrayToList([1, 2, 3, 4]))), [4, 3, 2, 1]);
assert.equal(reverseListWithLoop(null), null);
const hugeValues = [];
for (let value = 0; value < 50000; value += 1) {
  hugeValues.push(value);
}
assert.equal(reverseListWithLoop(arrayToList(hugeValues)).value, 49999); // no stack problem
console.log('Solution 26 (loop): all tests passed');
```

**Trade-offs:** The loop keeps three variables (`previous`, `current`, `nextNode`) instead of using the call stack, so its auxiliary space is O(1) and it works for any length. The recursive version is shorter to state but uses O(n) stack space and can overflow on long lists. Both run in O(n) time.

### Solution 27: Middle Node by Counting

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function middleNodeByCounting(head) {
  let length = 0;
  for (let current = head; current !== null; current = current.next) {
    length += 1; // first pass: count the nodes
  }
  const stepsToMiddle = Math.floor(length / 2); // the second middle when the length is even
  let middle = head;
  for (let step = 0; step < stepsToMiddle; step += 1) {
    middle = middle.next; // second pass: walk half way
  }
  return middle; // stays null for an empty list, because head was null
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(middleNodeByCounting(arrayToList([1, 2, 3, 4, 5]))), [3, 4, 5]);
assert.deepEqual(listToArray(middleNodeByCounting(arrayToList([1, 2, 3, 4]))), [3, 4]);
assert.equal(middleNodeByCounting(null), null);
assert.deepEqual(listToArray(middleNodeByCounting(arrayToList([9]))), [9]);
assert.deepEqual(listToArray(middleNodeByCounting(arrayToList([1, 2]))), [2]); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** A list cannot tell us where its middle is without knowing its length, so the first pass counts nodes. The middle is `floor(length / 2)` steps from the head (index 2 of 5, and index 2 of 4, the second middle). The second pass walks that many steps. For an empty list `stepsToMiddle` is `0` and `middle` is still `null`, which is the correct answer. An array would simply read `values[Math.floor(values.length / 2)]` in O(1).

**Dry run:** `1 -> 2 -> 3 -> 4`:

| Step | Variable | Value |
|---|---|---|
| first pass ends | `length` | 4 |
| | `stepsToMiddle` | `floor(4 / 2) = 2` |
| second pass, start | `middle` | node 1 |
| after step 0 | `middle` | node 2 |
| after step 1 | `middle` | node 3 |

The function returns node 3, so the caller sees `3 -> 4`.

**Time complexity:** O(n): n steps to count plus about n / 2 to walk.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty returns `null`. One node returns itself. Two nodes return the second.

**Additional test:** `1 -> 2` returns the node holding `2` (asserted above).

### Solution 28: Nth Node from the End

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function nthNodeFromEnd(head, n) {
  let length = 0;
  for (let current = head; current !== null; current = current.next) {
    length += 1;
  }
  if (n < 1 || n > length) {
    return null; // there is no such position
  }
  const indexFromStart = length - n; // n = 1 is the last index, n = length is index 0
  let node = head;
  for (let step = 0; step < indexFromStart; step += 1) {
    node = node.next;
  }
  return node.value;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const list = arrayToList([10, 20, 30, 40]);
assert.equal(nthNodeFromEnd(list, 2), 30);
assert.equal(nthNodeFromEnd(list, 5), null);
assert.equal(nthNodeFromEnd(list, 1), 40); // the last node
assert.equal(nthNodeFromEnd(list, 4), 10); // the first node
assert.equal(nthNodeFromEnd(list, 0), null); // additional test: 0 is not a valid position
assert.equal(nthNodeFromEnd(null, 1), null);
console.log('Solution 28: all tests passed');
```

**Approach:** "`n` from the end" is `length - n` from the start, so one pass counts the nodes and a second pass walks to that index. The range check `n < 1 || n > length` must come before the walk so the walk never leaves the list. This conversion is the usual answer when a structure can only be read forwards.

**Dry run:** `10 -> 20 -> 30 -> 40`, `n = 2`:

| Step | Variable | Value |
|---|---|---|
| after counting | `length` | 4 |
| range check | `n < 1` or `n > length` | false |
| | `indexFromStart` | `4 - 2 = 2` |
| after 2 steps | `node` | node 30 |

The function returns `30`.

**Time complexity:** O(n): at most two walks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0`, negative `n`, `n` above the length and the empty list all return `null`. `n = length` returns the head's value.

**Additional test:** `n = 0` returns `null` (asserted above).

### Solution 29: Palindrome via Array Copy

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function isPalindromeList(head) {
  const values = [];
  for (let current = head; current !== null; current = current.next) {
    values.push(current.value); // copy: an array can be read from either end
  }
  for (let left = 0; left < Math.floor(values.length / 2); left += 1) {
    const right = values.length - 1 - left;
    if (values[left] !== values[right]) {
      return false;
    }
  }
  return true;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.equal(isPalindromeList(arrayToList([1, 2, 3, 2, 1])), true);
assert.equal(isPalindromeList(arrayToList([1, 2, 3])), false);
assert.equal(isPalindromeList(null), true);
assert.equal(isPalindromeList(arrayToList([5])), true);
assert.equal(isPalindromeList(arrayToList([1, 2, 2, 1])), true); // additional test: even length
assert.equal(isPalindromeList(arrayToList(['a', 'b'])), false);
console.log('Solution 29: all tests passed');
```

**Approach:** A singly list cannot step backwards, so we copy the values into an array and compare `values[left]` with `values[right]` moving inwards. Only the first half of the indexes needs checking, because each comparison covers a pair. This costs O(n) extra memory, which the improved version avoids.

**Dry run:** `1 -> 2 -> 3 -> 2 -> 1`:

| Step | `left` | `right` | `values[left]` vs `values[right]` |
|---|---|---|---|
| copy done | | | `values = [1, 2, 3, 2, 1]`, loop runs while `left < 2` |
| 1 | 0 | 4 | 1 equals 1 |
| 2 | 1 | 3 | 2 equals 2 |
| end | 2 | | `2 < 2` is false: return `true` |

**Time complexity:** O(n).

**Space complexity:** O(n) auxiliary for the array copy.

**Edge cases:** The empty and one-node lists are palindromes (the comparison loop never runs). Even lengths pair up completely; odd lengths leave the middle unpaired.

**Additional test:** `1 -> 2 -> 2 -> 1` is a palindrome (asserted above).

#### Improved approach: reverse the second half in place

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function reverseChain(head) {
  let previous = null;
  let current = head;
  while (current !== null) {
    const nextNode = current.next;
    current.next = previous;
    previous = current;
    current = nextNode;
  }
  return previous;
}

function isPalindromeList(head) {
  let length = 0;
  for (let current = head; current !== null; current = current.next) {
    length += 1;
  }
  if (length < 2) {
    return true;
  }
  const halfLength = Math.floor(length / 2);
  let endOfFirstHalf = head;
  for (let step = 1; step < halfLength; step += 1) {
    endOfFirstHalf = endOfFirstHalf.next;
  }
  // For an odd length the middle node is skipped: it has no partner.
  const secondHalfStart = length % 2 === 0 ? endOfFirstHalf.next : endOfFirstHalf.next.next;
  const reversedSecondHalf = reverseChain(secondHalfStart);

  let isPalindrome = true;
  let front = head;
  let back = reversedSecondHalf;
  for (let pair = 0; pair < halfLength; pair += 1) {
    if (front.value !== back.value) {
      isPalindrome = false;
      break;
    }
    front = front.next;
    back = back.next;
  }
  reverseChain(reversedSecondHalf); // restore the list to its original shape
  return isPalindrome;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const odd = arrayToList([1, 2, 3, 2, 1]);
assert.equal(isPalindromeList(odd), true);
assert.deepEqual(listToArray(odd), [1, 2, 3, 2, 1]); // the list was restored
const notPalindrome = arrayToList([1, 2, 3, 4]);
assert.equal(isPalindromeList(notPalindrome), false);
assert.deepEqual(listToArray(notPalindrome), [1, 2, 3, 4]); // restored even after an early exit
assert.equal(isPalindromeList(arrayToList([1, 2, 2, 1])), true);
assert.equal(isPalindromeList(arrayToList([4])), true);
assert.equal(isPalindromeList(null), true);
console.log('Solution 29 (in place): all tests passed');
```

**Trade-offs:** This version needs only O(1) auxiliary space: it counts the nodes, reverses the second half, compares the halves pair by pair, then reverses the second half back so the caller's list is unchanged. It is longer and harder to get right than the array copy, and it temporarily changes the list, which would be unsafe if other code read the list at the same time. Time stays O(n). Choose the array copy when memory is not a concern and clarity matters.

### Solution 30: Build a Doubly Linked List

```js
const assert = require('node:assert/strict');

class DoublyNode {
  constructor(value) {
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

function buildDoublyList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new DoublyNode(value);
    if (head === null) {
      head = node; // the first node is both head and tail
    } else {
      node.prev = tail; // new node points back at the old tail
      tail.next = node; // old tail points forward at the new node
    }
    tail = node;
  }
  return { head, tail };
}

// Test helpers: read a doubly list forwards from the head, or backwards from the tail.
function forwardValues(head) {
  const values = [];
  for (let current = head; current !== null; current = current.next) {
    values.push(current.value);
  }
  return values;
}

function backwardValues(tail) {
  const values = [];
  for (let current = tail; current !== null; current = current.prev) {
    values.push(current.value);
  }
  return values;
}

const list = buildDoublyList([1, 2, 3]);
assert.deepEqual(forwardValues(list.head), [1, 2, 3]);
assert.deepEqual(backwardValues(list.tail), [3, 2, 1]);
assert.equal(list.head.prev, null); // nothing before the first node
assert.equal(list.tail.next, null); // nothing after the last node
const empty = buildDoublyList([]);
assert.equal(empty.head, null);
assert.equal(empty.tail, null);
const single = buildDoublyList(['only']); // additional test: head and tail are the same node
assert.equal(single.head, single.tail);
assert.equal(single.head.prev, null);
assert.equal(single.head.next, null);
console.log('Solution 30: all tests passed');
```

**Approach:** Keep `head` and `tail`. The first value creates a node that is both. Every later node is linked in **both** directions: `node.prev = tail` lets us walk backwards, `tail.next = node` lets us walk forwards. Then `tail` moves to the new node. Because we keep `tail`, each append is O(1), so no walking is needed.

**Dry run:** `[1, 2]`:

| Step | `head` | `tail` | Arrows set |
|---|---|---|---|
| setup | null | null | |
| value 1 | node 1 | node 1 | none (first node) |
| value 2 | node 1 | node 2 | `node2.prev = node1`, `node1.next = node2` |

The result is `{ head: node 1, tail: node 2 }`.

**Time complexity:** O(n).

**Space complexity:** O(n) total for the nodes (the output); O(1) auxiliary. Each doubly node stores one more reference than a singly node.

**Edge cases:** An empty array gives `{ head: null, tail: null }`. A one-value array gives one node that is its own head and tail, with both arrows `null`.

**Additional test:** A single node is both head and tail with `prev` and `next` equal to `null` (asserted above).

### Solution 31: Merge Two Sorted Lists

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function mergeSortedLists(headA, headB) {
  const dummy = new ListNode(null); // fake first node: the real head is found at dummy.next
  let tail = dummy;
  let a = headA;
  let b = headB;
  while (a !== null && b !== null) {
    if (b.value < a.value) {
      tail.next = b; // B's front is strictly smaller
      b = b.next;
    } else {
      tail.next = a; // A's front is smaller or equal: ties go to A
      a = a.next;
    }
    tail = tail.next;
  }
  tail.next = a !== null ? a : b; // attach the leftover list in one move
  return dummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(mergeSortedLists(arrayToList([1, 3, 5]), arrayToList([2, 4, 6]))), [1, 2, 3, 4, 5, 6]);
assert.deepEqual(listToArray(mergeSortedLists(arrayToList([1, 2]), null)), [1, 2]);
assert.equal(mergeSortedLists(null, null), null);
const listA = arrayToList([1, 1]);
const listB = arrayToList([1]);
const merged = mergeSortedLists(listA, listB); // additional test: ties go to A, nodes are reused
assert.equal(merged, listA);
assert.equal(merged.next.next, listB);
assert.deepEqual(listToArray(mergeSortedLists(arrayToList([5, 6]), arrayToList([1, 2]))), [1, 2, 5, 6]);
console.log('Solution 31: all tests passed');
```

**Approach:** Like merging two queues: repeatedly take the smaller front node and append it to the merged list. The dummy head means the first appended node needs no special case. When one list is exhausted, the other is already sorted, so its remaining nodes are attached with one assignment to `tail.next`. No new nodes are created: only `next` arrows change. An array merge would build a new array of n + m items.

**Dry run:** `1 -> 4` and `2 -> 3`:

| Step | `a` | `b` | Chosen | Merged so far |
|---|---|---|---|---|
| 1 | node 1 | node 2 | A (1) | `1` |
| 2 | node 4 | node 2 | B (2) | `1 -> 2` |
| 3 | node 4 | node 3 | B (3) | `1 -> 2 -> 3` |
| end | node 4 | null | | `tail.next = a`: `1 -> 2 -> 3 -> 4` |

**Time complexity:** O(n + m), where n and m are the two lengths.

**Space complexity:** O(1) auxiliary: the dummy node and a few pointers; the nodes are reused.

**Edge cases:** Either list empty returns the other. Both empty returns `null`. Ties come from A first, which keeps the merge stable.

**Additional test:** For `1 -> 1` and `1`, the result starts with A's nodes and ends with B's node (asserted above).

### Solution 32: Remove Duplicates from a Sorted List

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function removeSortedDuplicates(head) {
  let current = head;
  while (current !== null && current.next !== null) {
    if (current.next.value === current.value) {
      current.next = current.next.next; // skip the duplicate; stay to check the new neighbour
    } else {
      current = current.next;
    }
  }
  return head; // the first node of the first run is always kept
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(removeSortedDuplicates(arrayToList([1, 1, 2, 3, 3, 3]))), [1, 2, 3]);
assert.deepEqual(listToArray(removeSortedDuplicates(arrayToList([4, 4, 4]))), [4]);
assert.equal(removeSortedDuplicates(null), null);
assert.deepEqual(listToArray(removeSortedDuplicates(arrayToList([1, 2, 3]))), [1, 2, 3]); // no duplicates
assert.deepEqual(listToArray(removeSortedDuplicates(arrayToList([7]))), [7]);
console.log('Solution 32: all tests passed');
```

**Approach:** In a sorted list equal values are neighbours, so comparing each node with its `next` finds every duplicate. If they are equal we bypass the `next` node and stay put, because the new neighbour might be equal as well. Otherwise we move forward. The head is the first of its run and is never removed, so a dummy head is not needed here.

**Dry run:** `1 -> 1 -> 2`:

| Step | `current` | `current.next` | Equal? | Action |
|---|---|---|---|---|
| 1 | node 1 (first) | node 1 (second) | yes | `current.next = node 2` |
| 2 | node 1 (first) | node 2 | no | `current = node 2` |
| 3 | node 2 | null | | loop ends |

The result is `1 -> 2`.

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary. (A `Set`-based version works on unsorted lists too, but needs O(n) extra space.)

**Edge cases:** Empty and one-node lists are returned unchanged. A list of identical values collapses to one node.

**Additional test:** `1 -> 2 -> 3` is unchanged (asserted above).

### Solution 33: Remove the Nth Node from the End

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function removeNthFromEnd(head, n) {
  let length = 0;
  for (let current = head; current !== null; current = current.next) {
    length += 1;
  }
  const indexToRemove = length - n; // position of the doomed node from the start
  const dummy = new ListNode(null, head); // lets index 0 (the head) be treated like any other
  let before = dummy;
  for (let step = 0; step < indexToRemove; step += 1) {
    before = before.next; // after the loop, before.next is the doomed node
  }
  before.next = before.next.next;
  return dummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(removeNthFromEnd(arrayToList([1, 2, 3, 4, 5]), 2)), [1, 2, 3, 5]);
assert.deepEqual(listToArray(removeNthFromEnd(arrayToList([1, 2]), 2)), [2]); // removes the head
assert.equal(removeNthFromEnd(arrayToList([1]), 1), null);
assert.deepEqual(listToArray(removeNthFromEnd(arrayToList([1, 2, 3]), 1)), [1, 2]); // additional test: the last node
console.log('Solution 33: all tests passed');
```

**Approach:** The node `n` from the end is at index `length - n`. Standing on the dummy, the node **before** index `k` is reached after `k` steps (the dummy counts as position `-1`), including `k = 0`, where `before` stays on the dummy and `dummy.next` is the head. Then one bypass removes the node, and `dummy.next` is the real head, which changes when the head was removed. We count first because a singly list cannot be walked from the end.

**Dry run:** `1 -> 2 -> 3 -> 4 -> 5`, `n = 2`:

| Step | Variable | Value |
|---|---|---|
| after counting | `length`, `indexToRemove` | 5, `5 - 2 = 3` |
| start | `before` | dummy |
| after steps 0, 1, 2 | `before` | node 1, node 2, node 3 |
| bypass | `before.next` | `node3.next = node 5` (node 4 removed) |

The result is `1 -> 2 -> 3 -> 5`.

**Time complexity:** O(n): one counting pass and at most one walking pass.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = length` removes the head (the dummy handles it). A one-node list becomes `null`. `n = 1` removes the tail.

**Additional test:** Removing the last node of `1 -> 2 -> 3` gives `1 -> 2` (asserted above).

### Solution 34: Partition Around a Pivot

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function partitionAroundPivot(head, pivot) {
  const smallDummy = new ListNode(null);
  const bigDummy = new ListNode(null);
  let smallTail = smallDummy;
  let bigTail = bigDummy;
  let current = head;
  while (current !== null) {
    if (current.value < pivot) {
      smallTail.next = current;
      smallTail = current;
    } else {
      bigTail.next = current;
      bigTail = current;
    }
    current = current.next; // still the original next: we have not changed current.next yet
  }
  bigTail.next = null; // the last big node may still point at an old small node: cut it
  smallTail.next = bigDummy.next; // join: every small node, then every big node
  return smallDummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(partitionAroundPivot(arrayToList([1, 4, 3, 2, 5, 2]), 3)), [1, 2, 2, 4, 3, 5]);
assert.deepEqual(listToArray(partitionAroundPivot(arrayToList([1, 2]), 5)), [1, 2]);
assert.deepEqual(listToArray(partitionAroundPivot(arrayToList([6, 7]), 5)), [6, 7]); // all big
assert.deepEqual(listToArray(partitionAroundPivot(arrayToList([5, 1]), 5)), [1, 5]); // additional test: the last node is small
assert.equal(partitionAroundPivot(null, 3), null);
console.log('Solution 34: all tests passed');
```

**Approach:** Deal every node into one of two chains, each with its own dummy head so the first node of either chain is not special. Because we append in walking order, the original order inside each group is preserved. At the end, `bigTail.next = null` is essential: the last big node still points at whatever followed it originally, which may be a small node already placed in the other chain, creating a loop. Then the small chain is joined to the big chain.

**Dry run:** `1 -> 4 -> 3 -> 2` with pivot `3`:

| Step | `current` | Goes to | Small chain | Big chain |
|---|---|---|---|---|
| 1 | node 1 | small | `1` | |
| 2 | node 4 | big | `1` | `4` |
| 3 | node 3 | big | `1` | `4 -> 3` |
| 4 | node 2 | small | `1 -> 2` | `4 -> 3` |

Node 3 still points at node 2, so `bigTail.next = null` cuts that. Then `smallTail.next` becomes node 4. The result is `1 -> 2 -> 4 -> 3`.

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary: two dummy nodes and a few pointers.

**Edge cases:** All small, all big, an empty small chain (then `smallTail` is the dummy and `smallDummy.next` is the big chain) and the empty list all work with the same code.

**Additional test:** `5 -> 1` with pivot `5` gives `1 -> 5`: the last node is small, so the big tail must be cut (asserted above).

### Solution 35: Add Two Numbers Stored Backwards

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function addDigitLists(headA, headB) {
  const dummy = new ListNode(null);
  let tail = dummy;
  let a = headA;
  let b = headB;
  let carry = 0;
  while (a !== null || b !== null || carry !== 0) {
    const digitA = a !== null ? a.value : 0; // a finished list contributes 0
    const digitB = b !== null ? b.value : 0;
    const sum = digitA + digitB + carry;
    tail.next = new ListNode(sum % 10); // the ones digit of this column
    tail = tail.next;
    carry = Math.floor(sum / 10); // 0 or 1
    if (a !== null) {
      a = a.next;
    }
    if (b !== null) {
      b = b.next;
    }
  }
  return dummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(addDigitLists(arrayToList([2, 4, 3]), arrayToList([5, 6, 4]))), [7, 0, 8]);
assert.deepEqual(listToArray(addDigitLists(arrayToList([9, 9]), arrayToList([1]))), [0, 0, 1]);
assert.deepEqual(listToArray(addDigitLists(arrayToList([0]), arrayToList([0]))), [0]);
assert.deepEqual(listToArray(addDigitLists(arrayToList([5]), arrayToList([5]))), [0, 1]); // additional test: carry out
assert.deepEqual(listToArray(addDigitLists(arrayToList([1, 2, 3]), arrayToList([4]))), [5, 2, 3]);
console.log('Solution 35: all tests passed');
```

**Approach:** The reversed storage puts the ones digit first, which is where school addition starts. Each loop trip handles one column: add the two digits (a list that has ended counts as `0`) plus the carry, store `sum % 10` in a new node and keep `Math.floor(sum / 10)` as the next carry. The loop runs while either list has digits left **or** a carry remains, so a final carry becomes an extra digit. A dummy head avoids a special case for the first digit. (Converting both lists to numbers would break for numbers beyond JavaScript's safe integer range.)

**Dry run:** `9 -> 9` plus `1`:

| Column | `digitA` | `digitB` | `carry` in | `sum` | Node written | `carry` out |
|---|---|---|---|---|---|---|
| 1 | 9 | 1 | 0 | 10 | 0 | 1 |
| 2 | 9 | 0 (B finished) | 1 | 10 | 0 | 1 |
| 3 | 0 (A finished) | 0 | 1 | 1 | 1 | 0 |

The loop stops (both lists done, carry `0`). The result is `0 -> 0 -> 1`, which is `100`.

**Time complexity:** O(max(n, m)).

**Space complexity:** O(max(n, m)) for the result list (output); O(1) auxiliary.

**Edge cases:** Different lengths, a final carry, and `0 + 0` (one node holding `0`) are all handled by the loop condition.

**Additional test:** `5 + 5 = 10` gives `0 -> 1` (asserted above).

### Solution 36: Rotate a List to the Right

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function rotateListRight(head, k) {
  if (head === null || head.next === null || k === 0) {
    return head; // nothing to rotate
  }
  let length = 1;
  let tail = head;
  while (tail.next !== null) {
    tail = tail.next; // one pass finds both the length and the last node
    length += 1;
  }
  const shift = k % length; // rotating by the full length changes nothing
  if (shift === 0) {
    return head;
  }
  let newTail = head; // will stop on the node at index length - shift - 1
  for (let step = 1; step < length - shift; step += 1) {
    newTail = newTail.next;
  }
  const newHead = newTail.next;
  newTail.next = null; // cut the list here
  tail.next = head; // the old tail now leads into the old head
  return newHead;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(rotateListRight(arrayToList([1, 2, 3, 4, 5]), 2)), [4, 5, 1, 2, 3]);
assert.deepEqual(listToArray(rotateListRight(arrayToList([1, 2, 3]), 4)), [3, 1, 2]);
assert.equal(rotateListRight(null, 3), null);
assert.deepEqual(listToArray(rotateListRight(arrayToList([1, 2, 3]), 3)), [1, 2, 3]); // additional test: k = length
assert.deepEqual(listToArray(rotateListRight(arrayToList([1, 2]), 1)), [2, 1]);
assert.deepEqual(listToArray(rotateListRight(arrayToList([7]), 5)), [7]);
console.log('Solution 36: all tests passed');
```

**Approach:** Rotating right by `k` moves the last `k` nodes to the front. One pass finds the length and the tail. Reducing `k` with `k % length` handles huge `k` and a full turn. The node at index `length - shift - 1` becomes the new tail; the node after it is the new head. We cut there (`newTail.next = null`) and attach the old tail to the old head. The cut and the join together never leave the list in a loop. An array would use `slice` and concatenate, building a new array.

**Dry run:** `1 -> 2 -> 3 -> 4 -> 5`, `k = 2`:

| Step | Variable | Value |
|---|---|---|
| counting pass | `length`, `tail` | 5, node 5 |
| | `shift` | `2 % 5 = 2` |
| loop runs for `step` 1 and 2 | `newTail` | node 2, then node 3 |
| | `newHead` | node 4 |
| `newTail.next = null` | | `1 -> 2 -> 3` and `4 -> 5` |
| `tail.next = head` | | `4 -> 5 -> 1 -> 2 -> 3` |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty, one-node and `k = 0` return `head`. `k` equal to a multiple of the length returns the original list.

**Additional test:** Rotating `1 -> 2 -> 3` by `3` gives the same list (asserted above).

### Solution 37: Swap Nodes in Pairs

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function swapNodePairs(head) {
  const dummy = new ListNode(null, head);
  let before = dummy; // the node just in front of the current pair
  while (before.next !== null && before.next.next !== null) {
    const first = before.next;
    const second = first.next;
    first.next = second.next; // first now points past the pair
    second.next = first; // second points back at first
    before.next = second; // the earlier part points at second
    before = first; // first is now the last node of the swapped pair
  }
  return dummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(swapNodePairs(arrayToList([1, 2, 3, 4]))), [2, 1, 4, 3]);
assert.deepEqual(listToArray(swapNodePairs(arrayToList([1, 2, 3]))), [2, 1, 3]);
assert.equal(swapNodePairs(null), null);
assert.deepEqual(listToArray(swapNodePairs(arrayToList([9]))), [9]);
const original = arrayToList([1, 2]); // additional test: nodes are reused, values are not copied
const secondNode = original.next;
assert.equal(swapNodePairs(original), secondNode);
assert.equal(secondNode.next, original);
console.log('Solution 37: all tests passed');
```

**Approach:** For a pair `first, second` with `before` in front, three arrows change, **in this order**: `first.next` skips the pair, `second.next` points back at `first`, and `before.next` points at `second`. Changing them in another order would lose the rest of the list. Then `before` moves to `first`, which is now the end of the swapped pair, ready for the next pair. The dummy means the first pair is handled like every other. The loop condition needs two more nodes after `before`, so a leftover single node stays in place.

**Dry run:** `1 -> 2 -> 3 -> 4`:

| Step | `before` | `first`, `second` | Arrow changes | List now |
|---|---|---|---|---|
| 1 | dummy | 1, 2 | `1.next = 3`; `2.next = 1`; `dummy.next = 2` | `2 -> 1 -> 3 -> 4` |
| 2 | node 1 | 3, 4 | `3.next = null`; `4.next = 3`; `1.next = 4` | `2 -> 1 -> 4 -> 3` |
| end | node 3 | | `before.next` is `null`: stop | |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-node lists skip the loop. An odd node at the end stays. Swapping values instead of nodes would be shorter, but the problem asks for relinking, which matters when nodes hold large data or other code keeps references to the nodes.

**Additional test:** For `1 -> 2`, the returned head is the original second node, now pointing at the original first (asserted above).

### Solution 38: A List Class with a Tail Pointer

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

class TailedList {
  constructor() {
    this.head = null;
    this.tail = null;
    this.size = 0;
  }

  append(value) {
    const node = new ListNode(value);
    if (this.tail === null) {
      this.head = node; // empty list: the node is also the head
    } else {
      this.tail.next = node;
    }
    this.tail = node;
    this.size += 1;
  }

  prepend(value) {
    const node = new ListNode(value, this.head);
    this.head = node;
    if (this.tail === null) {
      this.tail = node; // empty list: the node is also the tail
    }
    this.size += 1;
  }

  removeLast() {
    if (this.head === null) {
      return undefined;
    }
    const removedValue = this.tail.value;
    if (this.head === this.tail) {
      this.head = null; // the list becomes empty: reset BOTH ends
      this.tail = null;
    } else {
      let beforeLast = this.head;
      while (beforeLast.next !== this.tail) {
        beforeLast = beforeLast.next;
      }
      beforeLast.next = null; // the new last node must end the chain
      this.tail = beforeLast;
    }
    this.size -= 1;
    return removedValue;
  }

  reverse() {
    let previous = null;
    let current = this.head;
    this.tail = this.head; // the old first node becomes the last
    while (current !== null) {
      const nextNode = current.next;
      current.next = previous;
      previous = current;
      current = nextNode;
    }
    this.head = previous;
  }

  toArray() {
    const values = [];
    for (let current = this.head; current !== null; current = current.next) {
      values.push(current.value);
    }
    return values;
  }
}

// Test helper: head, tail, size and the final null must all describe the same list.
function assertConsistent(list) {
  const values = list.toArray();
  assert.equal(list.size, values.length);
  if (values.length === 0) {
    assert.equal(list.head, null);
    assert.equal(list.tail, null);
  } else {
    assert.equal(list.head.value, values[0]);
    assert.equal(list.tail.value, values[values.length - 1]);
    assert.equal(list.tail.next, null);
  }
}

const list = new TailedList();
list.append(1);
list.append(2);
list.prepend(0);
assert.deepEqual(list.toArray(), [0, 1, 2]);
assertConsistent(list);
assert.equal(list.removeLast(), 2);
assertConsistent(list);
list.reverse();
assert.deepEqual(list.toArray(), [1, 0]);
assertConsistent(list);
assert.equal(list.removeLast(), 0);
assert.equal(list.removeLast(), 1);
assert.equal(list.removeLast(), undefined); // empty list
assertConsistent(list);
list.append(9); // additional test: reuse after becoming empty
assert.deepEqual(list.toArray(), [9]);
assertConsistent(list);
const empty = new TailedList();
empty.reverse();
assertConsistent(empty);
console.log('Solution 38: all tests passed');
```

**Approach:** The class stores three facts about the list and every method must keep all three true. `append` and `prepend` are O(1) because the head and the tail are known. Each has an empty-list branch, where the new node is both head and tail. `removeLast` is the hard one: a singly node cannot reach its predecessor, so we walk from the head to the node before the tail. A list that becomes empty must reset `head` and `tail` together. `reverse` flips every arrow and then swaps the ends. The test helper checks that `size`, `head`, `tail` and the final `null` agree, which catches the classic tail bugs.

**Dry run:** `append(1)`, `append(2)`, `removeLast()`, `removeLast()`:

| After | `head` | `tail` | `size` |
|---|---|---|---|
| `append(1)` | node 1 | node 1 | 1 |
| `append(2)` | node 1 | node 2 | 2 |
| `removeLast()` (returns 2): `beforeLast` is node 1 | node 1 | node 1 (`node1.next = null`) | 1 |
| `removeLast()` (returns 1): `head === tail` | null | null | 0 |

**Time complexity:** `append`, `prepend`: O(1). `removeLast`, `reverse`, `toArray`: O(n).

**Space complexity:** O(1) auxiliary for every method except `toArray`, which allocates O(n) for its result. The class holds O(n) nodes in total.

**Edge cases:** Empty list (`removeLast` returns `undefined`, `reverse` does nothing), one node (both ends are reset), and reuse after the list empties.

**Additional test:** After the list empties, `append(9)` works and `assertConsistent` still passes (asserted above).

### Solution 39: Unlink a Node from a Doubly Linked List

```js
const assert = require('node:assert/strict');

class DoublyNode {
  constructor(value) {
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

function unlinkDoublyNode(list, node) {
  if (node.prev === null) {
    list.head = node.next; // removing the first node: the head moves forward
  } else {
    node.prev.next = node.next; // the earlier neighbour skips the node
  }
  if (node.next === null) {
    list.tail = node.prev; // removing the last node: the tail moves back
  } else {
    node.next.prev = node.prev; // the later neighbour points back past the node
  }
  node.prev = null; // the removed node keeps no arrows into the list
  node.next = null;
  return node.value;
}

// Test helpers.
function buildDoublyList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new DoublyNode(value);
    if (head === null) {
      head = node;
    } else {
      node.prev = tail;
      tail.next = node;
    }
    tail = node;
  }
  return { head, tail };
}

function forwardValues(head) {
  const values = [];
  for (let current = head; current !== null; current = current.next) {
    values.push(current.value);
  }
  return values;
}

function backwardValues(tail) {
  const values = [];
  for (let current = tail; current !== null; current = current.prev) {
    values.push(current.value);
  }
  return values;
}

const middleList = buildDoublyList([1, 2, 3]);
assert.equal(unlinkDoublyNode(middleList, middleList.head.next), 2);
assert.deepEqual(forwardValues(middleList.head), [1, 3]);
assert.deepEqual(backwardValues(middleList.tail), [3, 1]);

const headList = buildDoublyList([1, 2, 3]); // remove the head
unlinkDoublyNode(headList, headList.head);
assert.equal(headList.head.value, 2);
assert.equal(headList.head.prev, null);

const tailList = buildDoublyList([1, 2, 3]); // remove the tail
unlinkDoublyNode(tailList, tailList.tail);
assert.equal(tailList.tail.value, 2);
assert.equal(tailList.tail.next, null);

const single = buildDoublyList([5]); // additional test: the only node
assert.equal(unlinkDoublyNode(single, single.head), 5);
assert.equal(single.head, null);
assert.equal(single.tail, null);
console.log('Solution 39: all tests passed');
```

**Approach:** A node can be in three positions: first, last, or in the middle (or both first and last). Each neighbour needs one arrow repaired, or the list's `head` / `tail` when there is no neighbour on that side. Because every node stores `prev`, we never walk to find the earlier neighbour, so removal is O(1). A singly list must walk from the head to find that earlier node, which is O(n). Clearing the removed node's arrows avoids stale references.

**Dry run:** unlink node 2 from `1 <-> 2 <-> 3`:

| Step | Check | Change |
|---|---|---|
| 1 | `node.prev` is node 1 (not null) | `node1.next = node 3` |
| 2 | `node.next` is node 3 (not null) | `node3.prev = node 1` |
| 3 | | `node2.prev = null; node2.next = null`; `list.head` and `list.tail` unchanged |

Forwards `1 -> 3`, backwards `3 -> 1`.

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Removing the head sets the new head's `prev` to `null` (through `node.next.prev = node.prev`). Removing the tail sets the new tail's `next` to `null`. Removing the only node empties both ends.

**Additional test:** Unlinking the only node returns its value and leaves `head` and `tail` null (asserted above).

### Solution 40: The Hidden Quadratic of Index Loops

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function compareReadingStrategies(head) {
  let length = 0;
  for (let current = head; current !== null; current = current.next) {
    length += 1; // counting the length is not included in either hop count
  }

  // Way 1: read every index separately. Each read starts again at the head.
  let indexedSum = 0;
  let indexedHops = 0;
  for (let index = 0; index < length; index += 1) {
    let node = head;
    for (let step = 0; step < index; step += 1) {
      node = node.next;
      indexedHops += 1;
    }
    indexedSum += node.value;
  }

  // Way 2: walk once and keep going from where we are.
  let walkingSum = 0;
  let walkingHops = 0;
  let current = head;
  while (current !== null) {
    walkingSum += current.value;
    if (current.next !== null) {
      walkingHops += 1;
    }
    current = current.next;
  }

  assert.equal(indexedSum, walkingSum); // both ways must give the same total
  return { sum: walkingSum, indexedHops, walkingHops };
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(compareReadingStrategies(arrayToList([4, 8, 6])), { sum: 18, indexedHops: 3, walkingHops: 2 });
assert.deepEqual(compareReadingStrategies(null), { sum: 0, indexedHops: 0, walkingHops: 0 });
assert.deepEqual(compareReadingStrategies(arrayToList([5])), { sum: 5, indexedHops: 0, walkingHops: 0 });
const hundredValues = []; // additional test
for (let value = 0; value < 100; value += 1) {
  hundredValues.push(value);
}
assert.deepEqual(compareReadingStrategies(arrayToList(hundredValues)), { sum: 4950, indexedHops: 4950, walkingHops: 99 });
console.log('Solution 40: all tests passed');
```

**Approach:** Reading index `i` of a list means following `i` arrows from the head, so reading all `n` indexes follows `0 + 1 + ... + (n - 1) = n(n - 1) / 2` arrows: quadratic. Walking once visits each node a single time and follows only `n - 1` arrows: linear. The optimization is to stop thinking in indexes and to keep the finger where it is. The same trap exists with `valueAtIndex` inside a `for` loop over a linked list; arrays do not have it, because `array[i]` is O(1).

**Dry run:** `4 -> 8 -> 6` (length 3):

| Way | Step | Hops added | Total |
|---|---|---|---|
| indexed | index 0: zero steps | 0 | 0 |
| indexed | index 1: one step | 1 | 1 |
| indexed | index 2: two steps | 2 | 3 |
| walking | at 4, next exists | 1 | 1 |
| walking | at 8, next exists | 1 | 2 |
| walking | at 6, next is null | 0 | 2 |

Both ways sum to `18`.

**Time complexity:** O(n²) for the indexed way (and so for this function as a whole); O(n) for the walk alone.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives zeros. A one-node list needs no hops in either way.

**Additional test:** For 100 nodes the indexed way costs `4950` hops against `99` for the walk (asserted above).

### Solution 41: Reverse a Sublist

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function reverseBetween(head, left, right) {
  const dummy = new ListNode(null, head);
  let beforeSegment = dummy; // the node in front of position `left`
  for (let step = 1; step < left; step += 1) {
    beforeSegment = beforeSegment.next;
  }
  const segmentStart = beforeSegment.next; // becomes the LAST node of the reversed section
  let previous = null;
  let current = segmentStart;
  for (let count = 0; count < right - left + 1; count += 1) {
    const nextNode = current.next; // save the rest before turning the arrow
    current.next = previous;
    previous = current;
    current = nextNode;
  }
  // previous = first node of the reversed section; current = first node after the section
  beforeSegment.next = previous;
  segmentStart.next = current;
  return dummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(reverseBetween(arrayToList([1, 2, 3, 4, 5]), 2, 4)), [1, 4, 3, 2, 5]);
assert.deepEqual(listToArray(reverseBetween(arrayToList([1, 2, 3]), 1, 3)), [3, 2, 1]);
assert.deepEqual(listToArray(reverseBetween(arrayToList([1, 2]), 1, 1)), [1, 2]); // a single node
assert.deepEqual(listToArray(reverseBetween(arrayToList([1, 2, 3, 4]), 3, 4)), [1, 2, 4, 3]); // additional test: ends at the tail
assert.deepEqual(listToArray(reverseBetween(arrayToList([1, 2, 3, 4]), 1, 2)), [2, 1, 3, 4]); // starts at the head
console.log('Solution 41: all tests passed');
```

**Approach:** Three parts: the nodes before the section, the section, the nodes after. We find `beforeSegment` (the dummy when `left` is 1), remember `segmentStart`, and reverse exactly `right - left + 1` nodes with the usual three variables. When the loop ends, `previous` is the new first node of the section and `current` is the first node after it. Two assignments reconnect everything: `beforeSegment.next = previous` and `segmentStart.next = current` (the old first node is now the section's last). The dummy makes `left = 1` need no special case.

**Dry run:** `1 -> 2 -> 3 -> 4 -> 5`, `left = 2`, `right = 4`:

| Step | `previous` | `current` | Arrow turned |
|---|---|---|---|
| after finding `beforeSegment` (node 1); `segmentStart` is node 2 | null | node 2 | |
| count 0 | node 2 | node 3 | `2.next = null` |
| count 1 | node 3 | node 4 | `3.next = 2` |
| count 2 | node 4 | node 5 | `4.next = 3` |

Then `node1.next = node 4` and `node2.next = node 5`, giving `1 -> 4 -> 3 -> 2 -> 5`.

**Time complexity:** O(right), at most O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `left = right` reverses one node (no change). `left = 1` changes the head. `right` at the last node makes `current` `null`, which correctly ends the list.

**Additional test:** Reversing positions 3 to 4 of a four-node list gives `1 -> 2 -> 4 -> 3` (asserted above).

### Solution 42: Reverse Nodes in Groups of k

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function reverseInGroups(head, k) {
  const dummy = new ListNode(null, head);
  let beforeGroup = dummy; // the node in front of the next group
  let moreGroups = true;
  while (moreGroups) {
    let afterGroup = beforeGroup.next; // scout ahead: do k nodes remain?
    let available = 0;
    while (afterGroup !== null && available < k) {
      afterGroup = afterGroup.next;
      available += 1;
    }
    if (available < k) {
      moreGroups = false; // a short last group stays as it is
    } else {
      const groupStart = beforeGroup.next;
      let previous = afterGroup; // so the old first node ends up pointing at the rest
      let current = groupStart;
      for (let count = 0; count < k; count += 1) {
        const nextNode = current.next;
        current.next = previous;
        previous = current;
        current = nextNode;
      }
      beforeGroup.next = previous; // the reversed group's new first node
      beforeGroup = groupStart; // the old first node is now the group's last node
    }
  }
  return dummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(reverseInGroups(arrayToList([1, 2, 3, 4, 5]), 2)), [2, 1, 4, 3, 5]);
assert.deepEqual(listToArray(reverseInGroups(arrayToList([1, 2, 3, 4, 5]), 3)), [3, 2, 1, 4, 5]);
assert.deepEqual(listToArray(reverseInGroups(arrayToList([1, 2, 3]), 1)), [1, 2, 3]);
assert.equal(reverseInGroups(null, 2), null);
assert.deepEqual(listToArray(reverseInGroups(arrayToList([1, 2, 3, 4]), 4)), [4, 3, 2, 1]); // additional test: one full group
assert.deepEqual(listToArray(reverseInGroups(arrayToList([1, 2, 3]), 5)), [1, 2, 3]); // k larger than the list
console.log('Solution 42: all tests passed');
```

**Approach:** For each group we first **scout** `k` nodes ahead. If the list ends early the group is incomplete and we stop. Otherwise we reverse the group, but start with `previous` set to the node **after** the group (`afterGroup`), so that the old first node automatically points onward when the group is turned around. Then `beforeGroup.next` points at the new first node, and `beforeGroup` moves to the old first node, which is the last node of the group just finished. The dummy lets the very first group be treated like the rest.

**Dry run:** `1 -> 2 -> 3 -> 4 -> 5`, `k = 2`:

| Group | `beforeGroup` | Scout finds | After reversing | `beforeGroup` becomes |
|---|---|---|---|---|
| 1 | dummy | `afterGroup` = node 3 | `2 -> 1 -> 3 -> 4 -> 5` | node 1 |
| 2 | node 1 | `afterGroup` = node 5 | `4 -> 3 -> 5` after node 1 | node 3 |
| 3 | node 3 | only 1 node left (`1 < 2`) | | stop |

The result is `2 -> 1 -> 4 -> 3 -> 5`.

**Time complexity:** O(n): each node is scouted once and reversed once (about 2n steps).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `k = 1` changes nothing. `k` larger than the length leaves the list untouched. An empty list returns `null`.

**Additional test:** `k` equal to the length reverses the whole list (asserted above).

### Solution 43: Find the Intersection of Two Lists

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function findIntersection(headA, headB) {
  const nodesOfA = new Set();
  for (let current = headA; current !== null; current = current.next) {
    nodesOfA.add(current); // a Set compares objects by identity, which is what we need
  }
  for (let current = headB; current !== null; current = current.next) {
    if (nodesOfA.has(current)) {
      return current; // the first node of B that is also in A
    }
  }
  return null;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const shared = arrayToList([8, 9]);
const listA = arrayToList([1, 2]);
listA.next.next = shared; // A: 1 -> 2 -> 8 -> 9
const listB = arrayToList([5]);
listB.next = shared; // B: 5 -> 8 -> 9
assert.equal(findIntersection(listA, listB), shared);
assert.equal(findIntersection(arrayToList([1, 2]), arrayToList([1, 2])), null); // equal values, no shared node
assert.equal(findIntersection(null, listB), null);
assert.equal(findIntersection(listA, listA), listA); // additional test: the same list twice
console.log('Solution 43: all tests passed');
```

**Approach:** A shared node is the same object reachable from both lists. We record every node of A in a `Set` (which compares objects by identity), then walk B and return the first node already in the set. Because the shared part is a common tail, the first match in B is the first shared node. Equal values in different node objects are correctly ignored.

**Dry run:** A = `1 -> 2 -> 8 -> 9`, B = `5 -> 8 -> 9` (the `8 -> 9` part is shared):

| Step | Walking | Node | In the set? |
|---|---|---|---|
| fill | A | 1, 2, 8, 9 added | |
| 1 | B | node 5 | no |
| 2 | B | node 8 | yes: return it |

**Time complexity:** O(n + m).

**Space complexity:** O(n) auxiliary for the set.

**Edge cases:** Either list empty gives `null`. Lists with equal values but no shared node give `null`. Identical heads return the head.

**Additional test:** `findIntersection(listA, listA)` returns `listA` (asserted above).

#### Improved approach: align the lengths

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function lengthOf(head) {
  let length = 0;
  for (let current = head; current !== null; current = current.next) {
    length += 1;
  }
  return length;
}

function findIntersection(headA, headB) {
  let lengthA = lengthOf(headA);
  let lengthB = lengthOf(headB);
  let a = headA;
  let b = headB;
  while (lengthA > lengthB) {
    a = a.next; // skip the extra front nodes of the longer list: they cannot be shared
    lengthA -= 1;
  }
  while (lengthB > lengthA) {
    b = b.next;
    lengthB -= 1;
  }
  while (a !== null && a !== b) { // from here both lists have equally many nodes left
    a = a.next;
    b = b.next;
  }
  return a; // the shared node, or null when both ran off the end together
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const shared = arrayToList([8, 9]);
const listA = arrayToList([1, 2, 3]);
listA.next.next.next = shared; // A: 1 -> 2 -> 3 -> 8 -> 9
const listB = arrayToList([5]);
listB.next = shared; // B: 5 -> 8 -> 9
assert.equal(findIntersection(listA, listB), shared);
assert.equal(findIntersection(listB, listA), shared);
assert.equal(findIntersection(arrayToList([1]), arrayToList([1])), null);
assert.equal(findIntersection(null, null), null);
console.log('Solution 43 (aligned): all tests passed');
```

**Trade-offs:** Everything before the shared part may differ, but the shared tail has the same length in both lists. So the longer list's extra front nodes cannot be shared; skipping them leaves two lists with equally many nodes, and walking them together meets at the shared node. This uses O(1) auxiliary space instead of O(n), and still runs in O(n + m). The set version is shorter to write and does not rely on the "common tail" property, but needs memory proportional to the list.

### Solution 44: Insertion Sort on a List

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function insertionSortList(head) {
  const dummy = new ListNode(null); // the sorted list will hang off the dummy
  let current = head;
  while (current !== null) {
    const nextToSort = current.next; // save first: relinking changes current.next
    let before = dummy;
    while (before.next !== null && before.next.value <= current.value) {
      before = before.next; // `<=` puts equal values after existing ones: stable
    }
    current.next = before.next; // forward first
    before.next = current;
    current = nextToSort;
  }
  return dummy.next;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(insertionSortList(arrayToList([4, 2, 1, 3]))), [1, 2, 3, 4]);
assert.equal(insertionSortList(null), null);
assert.deepEqual(listToArray(insertionSortList(arrayToList([5]))), [5]);
const list = arrayToList([2, 1, 2]); // additional test: equal values keep their original order
const firstTwo = list;
const secondTwo = list.next.next;
const sorted = insertionSortList(list);
assert.deepEqual(listToArray(sorted), [1, 2, 2]);
assert.equal(sorted.next, firstTwo);
assert.equal(sorted.next.next, secondTwo);
assert.deepEqual(listToArray(insertionSortList(arrayToList([3, 2, 1, 0]))), [0, 1, 2, 3]); // reversed input
console.log('Solution 44: all tests passed');
```

**Approach:** The sorted list starts empty (just the dummy). Each node of the input is detached and inserted at its place: walk `before` along the sorted list while its next value is `<=` the new value, then connect forward first (`current.next = before.next`) and backward second. The saved `nextToSort` is essential, because inserting changes `current.next`. Using `<=` leaves equal values in their original order. Unlike an array insertion sort, nothing is shifted: only two arrows change per node.

**Dry run:** `4 -> 2 -> 3`:

| Step | `current` | `before` stops on | Sorted list after |
|---|---|---|---|
| 1 | node 4 | dummy | `4` |
| 2 | node 2 | dummy (4 is not `<= 2`) | `2 -> 4` |
| 3 | node 3 | node 2 (4 is not `<= 3`) | `2 -> 3 -> 4` |

**Time complexity:** O(n²) in the worst case: an input that is already ascending makes every node walk the whole sorted part.

**Space complexity:** O(1) auxiliary: the dummy and a few pointers.

**Edge cases:** Empty and one-node lists work. For an already sorted input each node walks to the end of the sorted part (O(n²) with this tail-less search). A reverse-sorted input inserts every node at the front in O(1), giving O(n) in total.

**Additional test:** `2 -> 1 -> 2` sorts to `1 -> 2 -> 2` with the first `2` staying before the second (asserted above).

#### Improved approach: sort the nodes in an array

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function insertionSortList(head) {
  const nodes = [];
  for (let current = head; current !== null; current = current.next) {
    nodes.push(current);
  }
  nodes.sort((first, second) => first.value - second.value); // stable, so equal values keep their order
  for (let index = 0; index < nodes.length; index += 1) {
    nodes[index].next = index + 1 < nodes.length ? nodes[index + 1] : null;
  }
  return nodes.length === 0 ? null : nodes[0];
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

assert.deepEqual(listToArray(insertionSortList(arrayToList([4, 2, 1, 3]))), [1, 2, 3, 4]);
assert.equal(insertionSortList(null), null);
const list = arrayToList([2, 1, 2]);
const firstTwo = list;
const sorted = insertionSortList(list);
assert.deepEqual(listToArray(sorted), [1, 2, 2]);
assert.equal(sorted.next, firstTwo); // still the same node objects, stable order
console.log('Solution 44 (array sort): all tests passed');
```

**Trade-offs:** Collecting the nodes, sorting the array with the built-in `sort` (O(n log n) time), and relinking uses O(n) extra memory but is much faster than O(n²) for long lists. Nodes are still reused, and `Array.prototype.sort` is stable. The insertion version needs no extra memory and is fine for short or nearly sorted lists. A faster in-place list sort (merge sort) comes in a later topic.

### Solution 45: Merge Many Sorted Lists

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function mergeTwoSorted(headA, headB) {
  const dummy = new ListNode(null);
  let tail = dummy;
  let a = headA;
  let b = headB;
  while (a !== null && b !== null) {
    if (b.value < a.value) {
      tail.next = b;
      b = b.next;
    } else {
      tail.next = a;
      a = a.next;
    }
    tail = tail.next;
  }
  tail.next = a !== null ? a : b;
  return dummy.next;
}

function mergeManySortedLists(heads) {
  let merged = null; // an empty list is a valid sorted list
  for (const head of heads) {
    merged = mergeTwoSorted(merged, head); // fold each list into the growing result
  }
  return merged;
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

const lists = [arrayToList([1, 4]), arrayToList([2, 3]), arrayToList([0, 5])];
assert.deepEqual(listToArray(mergeManySortedLists(lists)), [0, 1, 2, 3, 4, 5]);
assert.equal(mergeManySortedLists([]), null);
assert.equal(mergeManySortedLists([null, null]), null);
assert.deepEqual(listToArray(mergeManySortedLists([null, arrayToList([7])])), [7]); // additional test
assert.deepEqual(listToArray(mergeManySortedLists([arrayToList([1, 1]), arrayToList([1])])), [1, 1, 1]);
console.log('Solution 45: all tests passed');
```

**Approach:** Merging two sorted lists is a solved problem (Problem 31), so we fold the lists into one result: `merged = mergeTwoSorted(merged, nextList)`. Starting from `null` is safe because merging with an empty list returns the other list. This is correct but wasteful: the growing result is walked again by every later merge.

**Dry run:** `[1 -> 4, 2 -> 3, 0 -> 5]`:

| Step | `merged` before | List merged in | `merged` after |
|---|---|---|---|
| 1 | `null` | `1 -> 4` | `1 -> 4` |
| 2 | `1 -> 4` | `2 -> 3` | `1 -> 2 -> 3 -> 4` |
| 3 | `1 -> 2 -> 3 -> 4` | `0 -> 5` | `0 -> 1 -> 2 -> 3 -> 4 -> 5` |

**Time complexity:** O(N * k), where N is the total number of nodes and k is the number of lists: each of the k merges can walk the whole result built so far.

**Space complexity:** O(1) auxiliary (nodes are relinked, not copied).

**Edge cases:** No lists gives `null`. `null` entries are skipped naturally by the merge. Equal values from different lists keep the earlier list first.

**Additional test:** `[1 -> 1, 1]` merges to three ones (asserted above).

#### Improved approach: merge in pairs

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

let loopSteps = 0; // counts how many times the merge loop compares two front nodes

function mergeTwoSorted(headA, headB) {
  const dummy = new ListNode(null);
  let tail = dummy;
  let a = headA;
  let b = headB;
  while (a !== null && b !== null) {
    loopSteps += 1;
    if (b.value < a.value) {
      tail.next = b;
      b = b.next;
    } else {
      tail.next = a;
      a = a.next;
    }
    tail = tail.next;
  }
  tail.next = a !== null ? a : b;
  return dummy.next;
}

function mergeOneByOne(heads) {
  let merged = null;
  for (const head of heads) {
    merged = mergeTwoSorted(merged, head);
  }
  return merged;
}

function mergeManySortedLists(heads) {
  let lists = heads.slice(); // do not change the caller's array
  if (lists.length === 0) {
    return null;
  }
  while (lists.length > 1) {
    const nextRound = [];
    for (let index = 0; index < lists.length; index += 2) {
      if (index + 1 < lists.length) {
        nextRound.push(mergeTwoSorted(lists[index], lists[index + 1])); // merge neighbours
      } else {
        nextRound.push(lists[index]); // an odd list out waits for the next round
      }
    }
    lists = nextRound;
  }
  return lists[0];
}

// Test helpers: build a list from an array, and read a list back into an array.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToArray(head) {
  const values = [];
  let current = head;
  while (current !== null) {
    values.push(current.value);
    current = current.next;
  }
  return values;
}

function makeEightLists() {
  const lists = [];
  for (let start = 0; start < 8; start += 1) {
    lists.push(arrayToList([start, start + 8, start + 16, start + 24])); // 8 lists of 4, fully interleaved
  }
  return lists;
}

const expected = [];
for (let value = 0; value < 32; value += 1) {
  expected.push(value);
}
loopSteps = 0;
assert.deepEqual(listToArray(mergeOneByOne(makeEightLists())), expected);
const oneByOneSteps = loopSteps;
loopSteps = 0;
assert.deepEqual(listToArray(mergeManySortedLists(makeEightLists())), expected);
const pairwiseSteps = loopSteps;
assert.equal(oneByOneSteps, 133);
assert.equal(pairwiseSteps, 84);
assert.equal(mergeManySortedLists([]), null);
assert.deepEqual(listToArray(mergeManySortedLists([arrayToList([2]), arrayToList([1]), arrayToList([3])])), [1, 2, 3]);
console.log('Solution 45 (pairs): all tests passed');
```

**Trade-offs:** Merging in pairs makes about `log2(k)` rounds, and every round touches each node at most once, so the time is O(N log k) instead of O(N * k). The test counts comparisons for eight lists of four interleaved nodes: `133` one by one against `84` in pairs, and the gap widens as `k` grows. The cost is a little more code and an array of list heads. Both versions reuse the nodes. A heap (a later topic) offers another route to O(N log k).

### Solution 46: Deep Copy with Random Pointers

```js
const assert = require('node:assert/strict');

class RandomNode {
  constructor(value) {
    this.value = value;
    this.next = null;
    this.random = null;
  }
}

function cloneWithRandom(head) {
  const copyOf = new Map(); // old node -> its copy
  for (let current = head; current !== null; current = current.next) {
    copyOf.set(current, new RandomNode(current.value)); // pass 1: every copy exists before any arrow is set
  }
  for (let current = head; current !== null; current = current.next) {
    const copy = copyOf.get(current);
    copy.next = current.next === null ? null : copyOf.get(current.next);
    copy.random = current.random === null ? null : copyOf.get(current.random); // pass 2: arrows use copies only
  }
  return head === null ? null : copyOf.get(head);
}

// Test helper: entries are [value, indexOfRandomTargetOrNull]; returns the nodes as an array.
function buildRandomList(entries) {
  const nodes = [];
  for (const entry of entries) {
    nodes.push(new RandomNode(entry[0]));
  }
  for (let index = 0; index < nodes.length; index += 1) {
    nodes[index].next = index + 1 < nodes.length ? nodes[index + 1] : null;
    nodes[index].random = entries[index][1] === null ? null : nodes[entries[index][1]];
  }
  return nodes;
}

const original = buildRandomList([[3, 2], [7, null], [9, 0]]); // 3.random = 9, 9.random = 3
const copyHead = cloneWithRandom(original[0]);
const copies = [copyHead, copyHead.next, copyHead.next.next];
assert.deepEqual([copies[0].value, copies[1].value, copies[2].value], [3, 7, 9]);
assert.equal(copies[0].random, copies[2]); // points at the COPY of 9
assert.equal(copies[1].random, null);
assert.equal(copies[2].random, copies[0]);
assert.equal(copies[2].next, null);
for (let index = 0; index < 3; index += 1) {
  assert.notEqual(copies[index], original[index]); // no node is shared
}
assert.equal(original[0].random, original[2]); // the original is untouched
assert.equal(cloneWithRandom(null), null);
const selfPointing = cloneWithRandom(buildRandomList([[1, 0]])[0]); // additional test: random points at itself
assert.equal(selfPointing.random, selfPointing);
console.log('Solution 46: all tests passed');
```

**Approach:** The difficulty is that a `random` arrow may point **forward** to a node that has no copy yet. So we work in two passes. Pass one creates a copy of every node and records `old -> copy` in a `Map` (which compares objects by identity). Pass two walks the original again and sets each copy's `next` and `random` by looking up the copies of the original's targets. Every arrow of the result therefore points at a copy. `null` arrows stay `null`.

**Dry run:** `3 -> 7 -> 9`, with `3.random = 9`, `7.random = null`, `9.random = 3`:

| Pass | Original node | Action |
|---|---|---|
| 1 | 3, 7, 9 | map gets `3 -> c3`, `7 -> c7`, `9 -> c9` |
| 2 | 3 | `c3.next = c7`; `c3.random = map.get(9) = c9` |
| 2 | 7 | `c7.next = c9`; `c7.random = null` |
| 2 | 9 | `c9.next = null`; `c9.random = map.get(3) = c3` |

The function returns `c3`.

**Time complexity:** O(n): two passes with O(1) `Map` operations on average.

**Space complexity:** O(n) auxiliary for the `Map` (the copy itself is the O(n) output). An O(1)-auxiliary variant exists, which weaves copies between the original nodes, but it is harder to get right.

**Edge cases:** Empty list returns `null`. A node whose `random` is itself, or `null`, works.

**Additional test:** A single node with `random` pointing at itself is copied as a node pointing at itself (asserted above).

### Solution 47: Reverse a Doubly Linked List

```js
const assert = require('node:assert/strict');

class DoublyNode {
  constructor(value) {
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

function reverseDoublyList(head) {
  let newHead = null;
  let current = head;
  while (current !== null) {
    const originalNext = current.next; // read it BEFORE overwriting
    current.next = current.prev;
    current.prev = originalNext;
    newHead = current; // the last node visited ends up as the head
    current = originalNext;
  }
  return newHead;
}

// Test helpers.
function buildDoublyList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new DoublyNode(value);
    if (head === null) {
      head = node;
    } else {
      node.prev = tail;
      tail.next = node;
    }
    tail = node;
  }
  return { head, tail };
}

function forwardValues(head) {
  const values = [];
  for (let current = head; current !== null; current = current.next) {
    values.push(current.value);
  }
  return values;
}

function backwardValues(tail) {
  const values = [];
  for (let current = tail; current !== null; current = current.prev) {
    values.push(current.value);
  }
  return values;
}

const list = buildDoublyList([1, 2, 3]);
const oldHead = list.head;
const newHead = reverseDoublyList(oldHead);
assert.equal(newHead, list.tail); // the old tail is the new head
assert.deepEqual(forwardValues(newHead), [3, 2, 1]);
assert.deepEqual(backwardValues(oldHead), [1, 2, 3]); // the old head is now the tail
assert.equal(newHead.prev, null);
assert.equal(oldHead.next, null);
assert.equal(reverseDoublyList(null), null);
const single = buildDoublyList([7]); // additional test: one node
assert.equal(reverseDoublyList(single.head), single.head);
const pair = buildDoublyList([1, 2]);
assert.deepEqual(forwardValues(reverseDoublyList(pair.head)), [2, 1]);
console.log('Solution 47: all tests passed');
```

**Approach:** In a doubly list every node already knows both neighbours, so reversing is "swap `prev` and `next` in every node". We need no separate `previous` variable, because `prev` plays that role. The one trap is the walk itself: after the swap, `current.next` points backwards, so we save `originalNext` first and walk with it. The last node visited, the old tail, is the new head.

**Dry run:** `1 <-> 2 <-> 3`:

| Step | `current` | `originalNext` | After the swap |
|---|---|---|---|
| 1 | node 1 | node 2 | `1.next = null`, `1.prev = 2` |
| 2 | node 2 | node 3 | `2.next = 1`, `2.prev = 3` |
| 3 | node 3 | null | `3.next = 2`, `3.prev = null` |

`current` becomes `null`, and `newHead` is node 3.

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list returns `null`. One node swaps two `null`s and returns itself.

**Additional test:** A two-node list reverses to `2 <-> 1` (asserted above).

### Solution 48: Walk from the Nearer End

```js
const assert = require('node:assert/strict');

class DoublyNode {
  constructor(value) {
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

class NearestEndList {
  constructor() {
    this.head = null;
    this.tail = null;
    this.size = 0;
  }

  append(value) {
    const node = new DoublyNode(value);
    if (this.tail === null) {
      this.head = node;
    } else {
      node.prev = this.tail;
      this.tail.next = node;
    }
    this.tail = node;
    this.size += 1;
  }

  get(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.size) {
      throw new RangeError('index ' + index + ' is not in 0..' + (this.size - 1));
    }
    const stepsFromHead = index;
    const stepsFromTail = this.size - 1 - index;
    let hops = 0;
    let node;
    if (stepsFromHead <= stepsFromTail) {
      node = this.head;
      while (hops < stepsFromHead) {
        node = node.next;
        hops += 1;
      }
    } else {
      node = this.tail;
      while (hops < stepsFromTail) {
        node = node.prev; // walk backwards: only a doubly list can do this
        hops += 1;
      }
    }
    return { value: node.value, hops };
  }
}

const list = new NearestEndList();
for (let value = 0; value < 10; value += 1) {
  list.append(value);
}
assert.deepEqual(list.get(2), { value: 2, hops: 2 });
assert.deepEqual(list.get(8), { value: 8, hops: 1 });
assert.deepEqual(list.get(0), { value: 0, hops: 0 });
assert.deepEqual(list.get(9), { value: 9, hops: 0 });
assert.deepEqual(list.get(4), { value: 4, hops: 4 }); // 4 from the head, 5 from the tail
assert.deepEqual(list.get(5), { value: 5, hops: 4 }); // 5 from the head, 4 from the tail
assert.throws(() => list.get(10), RangeError);
assert.throws(() => list.get(-1), RangeError);
let totalHops = 0; // additional test: reading every index
for (let index = 0; index < 10; index += 1) {
  totalHops += list.get(index).hops;
}
assert.equal(totalHops, 20); // a head-only walk would cost 0 + 1 + ... + 9 = 45
console.log('Solution 48: all tests passed');
```

**Approach:** Index `i` is `i` steps from the head and `size - 1 - i` steps from the tail. A doubly list can walk from either end, so we take the shorter route (the head on a tie), following `next` or `prev` and counting each arrow. The farthest any read can be is about half the list, so the average read costs roughly a quarter of the nodes instead of half. The worst case is still O(n), in the middle. A singly list cannot walk backwards, so it cannot do this.

**Dry run:** size 10, `get(8)`:

| Step | Variable | Value |
|---|---|---|
| compute | `stepsFromHead`, `stepsFromTail` | 8, `10 - 1 - 8 = 1` |
| choose | `8 <= 1`? | false: start from the tail |
| start | `node`, `hops` | node 9, 0 |
| trip 1 | `node = node.prev`, `hops` | node 8, 1 |

The loop stops (`1 < 1` is false) and `{ value: 8, hops: 1 }` is returned.

**Time complexity:** O(min(index, size - index)), which is O(n) in the worst case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Index `0` and `size - 1` need no hops. An index equal to `size`, a negative index or a non-integer throws a `RangeError`. In the exact middle of an even-sized list the head is used.

**Additional test:** Reading all ten indexes costs `20` hops in total, against `45` for head-only reads (asserted above).

### Solution 49: A Playlist with a Cursor

```js
const assert = require('node:assert/strict');

class Track {
  constructor(title) {
    this.title = title;
    this.prev = null;
    this.next = null;
  }
}

class Playlist {
  constructor() {
    this.head = null;
    this.tail = null;
    this.current = null;
  }

  add(title) {
    const track = new Track(title);
    if (this.current === null) {
      this.head = track; // empty playlist: the track is first and last
      this.tail = track;
    } else {
      track.prev = this.current;
      track.next = this.current.next;
      if (this.current.next !== null) {
        this.current.next.prev = track;
      } else {
        this.tail = track; // inserting after the last track
      }
      this.current.next = track;
    }
    this.current = track;
  }

  next() {
    if (this.current !== null && this.current.next !== null) {
      this.current = this.current.next;
    }
    return this.currentTitle();
  }

  previous() {
    if (this.current !== null && this.current.prev !== null) {
      this.current = this.current.prev;
    }
    return this.currentTitle();
  }

  removeCurrent() {
    if (this.current === null) {
      return null;
    }
    const removed = this.current;
    if (removed.prev !== null) {
      removed.prev.next = removed.next;
    } else {
      this.head = removed.next;
    }
    if (removed.next !== null) {
      removed.next.prev = removed.prev;
    } else {
      this.tail = removed.prev;
    }
    this.current = removed.next !== null ? removed.next : removed.prev; // choose before clearing arrows
    removed.prev = null;
    removed.next = null;
    return removed.title;
  }

  currentTitle() {
    return this.current === null ? null : this.current.title;
  }

  titles() {
    const result = [];
    for (let track = this.head; track !== null; track = track.next) {
      result.push(track.title);
    }
    return result;
  }
}

const playlist = new Playlist();
assert.equal(playlist.currentTitle(), null); // empty playlist
assert.equal(playlist.next(), null);
assert.equal(playlist.removeCurrent(), null);
playlist.add('A');
playlist.add('B');
assert.equal(playlist.previous(), 'A');
playlist.add('C'); // goes right after A
assert.deepEqual(playlist.titles(), ['A', 'C', 'B']);
assert.equal(playlist.currentTitle(), 'C');
assert.equal(playlist.next(), 'B');
assert.equal(playlist.next(), 'B'); // already on the last track
assert.equal(playlist.removeCurrent(), 'B'); // removes the tail
assert.equal(playlist.currentTitle(), 'C');
assert.equal(playlist.tail.title, 'C');
assert.equal(playlist.tail.next, null);
assert.equal(playlist.previous(), 'A'); // additional test: removing the head
assert.equal(playlist.removeCurrent(), 'A');
assert.equal(playlist.currentTitle(), 'C');
assert.equal(playlist.head.title, 'C');
assert.equal(playlist.head.prev, null);
assert.equal(playlist.removeCurrent(), 'C'); // removing the only track
assert.equal(playlist.head, null);
assert.equal(playlist.tail, null);
assert.equal(playlist.currentTitle(), null);
console.log('Solution 49: all tests passed');
```

**Approach:** The playlist is a doubly linked list plus a cursor. `add` is "insert after a node you hold" with four arrows, plus the special cases of an empty playlist (the track is first and last) and insertion after the last track (the `tail` moves). `removeCurrent` is the O(1) unlink from Problem 39, followed by choosing the new cursor, which must happen before the removed track's arrows are cleared. The cursor moves only if a neighbour exists, so `next()` stays on the last track. Because every move and removal starts from a node we already hold, nothing needs a search or a walk.

**Dry run:** `add('A')`, `add('B')`, `previous()`, `add('C')`:

| After | `titles()` | `current` | Arrows touched |
|---|---|---|---|
| `add('A')` | A | A | `head` and `tail` set |
| `add('B')` | A, B | B | `B.prev = A`, `A.next = B`, `tail = B` |
| `previous()` | A, B | A | none |
| `add('C')` | A, C, B | C | `C.prev = A`, `C.next = B`, `B.prev = C`, `A.next = C` |

**Time complexity:** O(1) for `add`, `next`, `previous`, `removeCurrent` and `currentTitle`; O(n) for `titles`.

**Space complexity:** O(1) auxiliary per operation (one node per `add`).

**Edge cases:** Every operation on an empty playlist returns `null` and changes nothing. Removing the head, the tail and the only track all update `head` and `tail`.

**Additional test:** Removing the head moves the cursor to the next track and leaves the new head's `prev` as `null` (asserted above).

### Solution 50: Design a Linked List Class

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

class MyLinkedList {
  constructor() {
    this.dummy = new ListNode(null); // the real first node is dummy.next
    this.size = 0;
  }

  get(index) {
    if (index < 0 || index >= this.size) {
      return -1;
    }
    let node = this.dummy.next;
    for (let step = 0; step < index; step += 1) {
      node = node.next;
    }
    return node.value;
  }

  addAtHead(value) {
    this.addAtIndex(0, value);
  }

  addAtTail(value) {
    this.addAtIndex(this.size, value);
  }

  addAtIndex(index, value) {
    if (index < 0 || index > this.size) {
      return false;
    }
    let before = this.dummy; // after `index` steps it sits just in front of position `index`
    for (let step = 0; step < index; step += 1) {
      before = before.next;
    }
    before.next = new ListNode(value, before.next);
    this.size += 1;
    return true;
  }

  deleteAtIndex(index) {
    if (index < 0 || index >= this.size) {
      return false;
    }
    let before = this.dummy;
    for (let step = 0; step < index; step += 1) {
      before = before.next;
    }
    before.next = before.next.next;
    this.size -= 1;
    return true;
  }

  toArray() {
    const values = [];
    for (let current = this.dummy.next; current !== null; current = current.next) {
      values.push(current.value);
    }
    return values;
  }
}

const list = new MyLinkedList();
list.addAtHead(1);
list.addAtTail(3);
assert.equal(list.addAtIndex(1, 2), true);
assert.equal(list.get(1), 2);
assert.deepEqual(list.toArray(), [1, 2, 3]);
assert.equal(list.deleteAtIndex(1), true);
assert.equal(list.get(1), 3);
assert.equal(list.addAtIndex(9, 5), false);
assert.equal(list.get(5), -1);
assert.equal(list.get(-1), -1);
assert.equal(new MyLinkedList().deleteAtIndex(0), false); // empty list

// Additional test: compare against a plain array through a long, deterministic series of operations.
const model = [];
const checked = new MyLinkedList();
for (let step = 0; step < 300; step += 1) {
  const index = (step * 7) % (model.length + 2); // sometimes just past the valid range
  if (step % 3 === 0) {
    const inserted = checked.addAtIndex(index, step);
    assert.equal(inserted, index <= model.length);
    if (inserted) {
      model.splice(index, 0, step);
    }
  } else if (step % 3 === 1) {
    const deleted = checked.deleteAtIndex(index);
    assert.equal(deleted, index < model.length);
    if (deleted) {
      model.splice(index, 1);
    }
  } else {
    assert.equal(checked.get(index), index < model.length ? model[index] : -1);
  }
  assert.deepEqual(checked.toArray(), model);
  assert.equal(checked.size, model.length);
}
console.log('Solution 50: all tests passed');
```

**Approach:** The dummy head is the key. Walking `before` from the dummy exactly `index` steps puts it just in front of position `index`, including `index = 0`, where `before` is the dummy itself. So insertion (`before.next = new ListNode(value, before.next)`) and deletion (`before.next = before.next.next`) need no special case for the head, and `addAtHead` and `addAtTail` are just `addAtIndex` with `0` and `size`. `size` is updated beside every arrow change and validates the index before any walking. Without a `tail`, `addAtTail` is O(n); the class from Problem 38 shows the tail version.

**Dry run:** `addAtHead(1)`, `addAtTail(3)`, `addAtIndex(1, 2)`, `deleteAtIndex(1)`:

| Call | `before` stops on | List after | `size` |
|---|---|---|---|
| `addAtHead(1)` | dummy (0 steps) | `1` | 1 |
| `addAtTail(3)` | node 1 (1 step) | `1 -> 3` | 2 |
| `addAtIndex(1, 2)` | node 1 (1 step) | `1 -> 2 -> 3` | 3 |
| `deleteAtIndex(1)` | node 1 (1 step) | `1 -> 3` | 2 |

**Time complexity:** `get`, `addAtIndex`, `deleteAtIndex`, `addAtTail`: O(index), at most O(n). `addAtHead`: O(1). `toArray`: O(n).

**Space complexity:** O(1) auxiliary per operation; the list holds O(n) nodes. Compared with an array-backed list, the head operations are cheaper and indexed reads are dearer.

**Edge cases:** Index `0` and index `size` for insertion, an empty list, a negative index and an index beyond the size are all handled by the range checks and the same walk.

**Additional test:** 300 mixed operations match a plain array after every step (asserted above).
