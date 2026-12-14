# Trees and Binary Trees: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Hashing, Hash Tables and Sets](../06-hash-tables-and-sets/lesson.md) and everything before it. Read the [Trees and Binary Trees lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Create `TreeNode` objects, connect them, and name every part of a tree: root, parent, child, leaf, depth, height and level.
- Write recursive functions that follow the shape of a tree: a base case for `null` and a step that combines the answers for the two subtrees.
- Measure trees: size, sum, leaf count, height, largest value, nodes at a depth, minimum depth and diameter.
- Produce preorder, inorder, postorder and level-order lists with recursion, with an explicit stack and with a queue.
- Compare and transform trees: same tree, subtree, symmetric, mirror and flatten.
- Report paths: root-to-leaf paths, path sums, the depth of a value and a lowest common ancestor.
- Build trees from level-order arrays, index arrays and preorder plus inorder lists, and turn a tree into text and back.
- Recognise full, complete and perfect trees and use their node-count formulas.
- Work with general trees (folders) and state costs in terms of `n` (nodes) and `h` (height).

## The concept in brief

A **tree** is a set of nodes joined by edges, with one **root** at the top and every other node hanging below exactly one **parent**. In a **binary tree** each node has at most two children, `left` and `right`, and a missing child is `null`. The empty tree is `null`.

```text
        1            root, level 0
       / \
      2   3          level 1
     / \   \
    4   5   6        level 2: 4, 5, 6 (leaves 4 and 6; 5 has a left child)
       /
      7              level 3
```

Every subtree is itself a tree, so most tree functions have the same shape: if the node is `null`, return the answer for an empty tree; otherwise ask the same question of `node.left` and `node.right`, and combine those answers with the node's own value. Walking order comes from where the node is handled: **preorder** (node, left, right), **inorder** (left, node, right), **postorder** (left, right, node). **Level-order** reads row by row with a queue. Time is usually O(n); extra space is O(h) for recursion or a stack and O(w) waiting nodes for a queue, where `w` is the widest level.

## Syntax and important rules

```text
node.value                    the data
node.left, node.right         the children, or null when there is none
if (node === null) ...        the base case of nearly every tree function
f(node.left), f(node.right)   trust the recursive calls on the two subtrees
```

1. **Base case first.** Check `node === null` before any `node.` access.
2. **Return a combined answer** on every path. Every call hands its result to the call above it.
3. **Depth and height count edges.** The root has depth `0`, a leaf has height `0`, the empty tree has height `-1`. A problem that counts nodes says so.
4. **Order = where you visit.** The line that uses `node.value` goes before, between or after the two recursive calls.
5. **Stack for depth-first loops, queue for level loops.** Push the right child before the left. Take the level size before you process a level.
6. **`===` on nodes means "the very same node".** Comparing shapes and values needs recursion.
7. **Always test** the empty tree, a single node, a chain (every node has one child) and a perfect tree.
8. **Tall trees.** Recursion needs one call per level. A chain of 100,000 nodes overflows the call stack, so problems that allow such inputs say so.

## Worked examples

### Worked Example 1: Count the odd values

**Restate the task.** Given the root of a tree of whole numbers, return how many nodes hold an **odd** value.

**Inputs and outputs.** Input: `root` (a node, or `null`). Output: a whole number, `0` or more.

**Solve it by hand first.** For the tree `1, 2, 3, 4, 5, 6, 7` (values listed level by level in our test tree), touch each node: 1 odd, 2 even, 3 odd, 4 even, 5 odd, 6 even, 7 odd. Four odd values. The empty tree has no nodes, so its answer is `0`.

**Pseudocode.**

```text
countOdd(node):
    if node is null: return 0
    here = 1 if node.value is odd, else 0
    return here + countOdd(node.left) + countOdd(node.right)
```

**Code, with its verified output.**

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

function countOddValues(node) {
  if (node === null) {
    return 0;
  }
  const here = node.value % 2 !== 0 ? 1 : 0;
  return here + countOddValues(node.left) + countOddValues(node.right);
}

const sample = buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7]);
console.log(countOddValues(sample));
console.log(countOddValues(buildTree([8])));
console.log(countOddValues(null));
```

```output
4
0
0
```

**Test.** A typical tree (`4`), a single even node (`0`) and the empty tree (`0`). `value % 2 !== 0` also works for negative values, because `-3 % 2` is `-1`, which is not `0`. **Cost.** Each node is visited once: O(n) time and O(h) call-stack space.

### Worked Example 2: The widest level

**Restate the task.** The **width** of a level is how many nodes it has. Return the largest width in the tree (`0` for the empty tree).

**Inputs and outputs.** Input: `root`. Output: a whole number.

**Solve it by hand first.** In the sample tree the levels hold 1, 2, 3 and 1 nodes, so the answer is `3`. Counting level by level needs a queue: at the start of each round, the nodes waiting in the queue are exactly one level.

**Pseudocode.**

```text
if root is null: return 0
queue = [root], widest = 0
while the queue is not empty:
    levelSize = number of nodes waiting now
    widest = max(widest, levelSize)
    repeat levelSize times: take the front node, add its children to the back
return widest
```

**Code, with its verified output.**

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

function widestLevel(root) {
  if (root === null) {
    return 0;
  }
  const queue = [root];
  let front = 0;
  let widest = 0;
  while (front < queue.length) {
    const levelSize = queue.length - front;
    if (levelSize > widest) {
      widest = levelSize;
    }
    for (let count = 0; count < levelSize; count += 1) {
      const node = queue[front];
      front += 1;
      if (node.left !== null) {
        queue.push(node.left);
      }
      if (node.right !== null) {
        queue.push(node.right);
      }
    }
  }
  return widest;
}

console.log(widestLevel(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])));
console.log(widestLevel(buildTree([5])));
console.log(widestLevel(null));
```

```output
3
1
0
```

**Test.** A typical tree (`3`), one node (`1`) and the empty tree (`0`). **Cost.** Each node enters and leaves the queue once: O(n) time. At most `w` nodes (the widest level) are waiting at a time, but this queue array keeps served nodes too, so its memory is O(n).

## How to use this file

1. **Set up once.** Create `practice.js` and paste this **helper kit** at the top. `buildTree` creates a tree from a level-order array so that tests are quick to write, and `treeToLevelArray` reads a tree back into an array so that results can be compared with `assert.deepEqual`. Problem 32 asks you to write `buildTree` yourself.

   ```js
   const assert = require('node:assert/strict');

   class TreeNode {
     constructor(value, left = null, right = null) {
       this.value = value;
       this.left = left;
       this.right = right;
     }
   }

   // Test helper: build a tree from a level-order array (null marks a missing child).
   function buildTree(levelOrder) {
     if (levelOrder.length === 0 || levelOrder[0] === null) {
       return null;
     }
     const root = new TreeNode(levelOrder[0]);
     const queue = [root];
     let front = 0;
     let index = 1;
     while (front < queue.length && index < levelOrder.length) {
       const parent = queue[front];
       front += 1;
       if (index < levelOrder.length && levelOrder[index] !== null) {
         parent.left = new TreeNode(levelOrder[index]);
         queue.push(parent.left);
       }
       index += 1;
       if (index < levelOrder.length && levelOrder[index] !== null) {
         parent.right = new TreeNode(levelOrder[index]);
         queue.push(parent.right);
       }
       index += 1;
     }
     return root;
   }

   // Test helper: read a tree back into a level-order array (the reverse of buildTree).
   function treeToLevelArray(root) {
     const result = [];
     if (root === null) {
       return result;
     }
     const queue = [root];
     let front = 0;
     while (front < queue.length) {
       const node = queue[front];
       front += 1;
       if (node === null) {
         result.push(null);
       } else {
         result.push(node.value);
         queue.push(node.left);
         queue.push(node.right);
       }
     }
     while (result[result.length - 1] === null) {
       result.pop();
     }
     return result;
   }
   ```

2. **Reading the notation.** `[1, 2, 3, null, 4]` lists the values level by level. The first value is the root, then come the two children of each node in turn (left, then right), with `null` for a missing child. Children of a missing node are **not** listed.

   ```text
   [1, 2, 3, null, 4]           1
                               / \
                              2   3
                               \
                                4
   ```

   Values are numbers or strings, never `null` (that marks a gap). `[]` is the empty tree.
3. **Try first, on paper.** Draw the tree, then the empty tree, a single node and a chain. Most mistakes are visible on paper before they are visible in code.
4. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
5. **Compare with the solution** only after you have a passing version. Each solution is a complete program with a dry run and its complexity.
6. **Tests.** Compare numbers and booleans with `assert.equal`, arrays with `assert.deepEqual`. For functions that change a tree in place, check the result with `treeToLevelArray`.
7. **General trees.** Problems 30 and 40 use plain objects with a `children` array (any number of children) instead of `TreeNode`.
8. **Classes.** Problem 50 asks you to complete a `class`; the starter code already contains the constructor.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add variations and reasoning). Problems 21-30 are Basic. Problems 31-40 are Intermediate. Problems 41-50 are Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Link a Root and Two Children | Beginner | creating nodes and setting `left` and `right` |
| 2 | Is It a Leaf | Beginner | testing for two `null` children |
| 3 | Count the Children | Beginner | reading both child slots |
| 4 | Follow the Left Edge | Beginner | walking down a tree with a loop |
| 5 | Count Every Node | Beginner | the recursive skeleton: size |
| 6 | Add Up the Values | Beginner | recursive sum |
| 7 | Count the Leaves | Beginner | a leaf check besides the `null` base case |
| 8 | Height of a Tree | Beginner | `1 + max` and the empty tree's `-1` |
| 9 | Preorder Values | Beginner | node, then left, then right |
| 10 | Postorder Values | Beginner | children before the parent |
| 11 | Inorder Values | Beginner | left, node, right |
| 12 | Largest Value in a Tree | Beginner | a base answer that never wins |
| 13 | Is This Value in the Tree | Beginner | recursive search with early exit |
| 14 | Count Nodes with Two Children | Beginner | testing a structural condition |
| 15 | Count Nodes at a Depth | Beginner | passing the depth down the recursion |
| 16 | Find the Depth of a Value | Beginner | returning a "not found" signal upwards |
| 17 | Fix the Tree Crash | Beginner | repairing a missing base case |
| 18 | Collect the Leaf Values | Beginner | gathering values in left-to-right order |
| 19 | Is It a Chain | Beginner | recognising a skewed tree |
| 20 | Perfect Tree Counts | Beginner | level sizes that double |
| 21 | Mirror a Tree | Basic | swapping children in place |
| 22 | Same Tree | Basic | recursion on two trees at once |
| 23 | Symmetric Tree | Basic | comparing a tree with its mirror image |
| 24 | Root-to-Leaf Paths | Basic | building paths on the way down |
| 25 | Path Sum to a Leaf | Basic | a stopping rule that only accepts leaves |
| 26 | Level-Order Values | Basic | traversal with a queue |
| 27 | Sum Each Level | Basic | the level-size snapshot |
| 28 | Preorder With a Stack | Basic | an explicit stack on a very tall tree |
| 29 | Inorder With a Stack | Basic | the dive-left loop with an early stop |
| 30 | Total Size of a Folder Tree | Basic | recursion over a `children` array |
| 31 | Build from an Index Array | Intermediate | children at `2i + 1` and `2i + 2` |
| 32 | Build from a Level-Order Array | Intermediate | a queue of nodes waiting for children |
| 33 | Postorder With a Stack | Intermediate | reversing a node-right-left walk |
| 34 | Right Side View | Intermediate | the last node of each level |
| 35 | Is the Tree Full | Intermediate | every node has 0 or 2 children |
| 36 | Is the Tree Perfect | Intermediate | node count against the `2^(h+1) - 1` bound |
| 37 | Minimum Depth to a Leaf | Intermediate | one-child nodes are not leaves |
| 38 | Are They Cousins | Intermediate | depth and parent tracking, `===` on nodes |
| 39 | Count the Recursive Calls | Intermediate | counting operations: `2n + 1` |
| 40 | Draw the Outline | Intermediate | preorder with depth on a general tree |
| 41 | Is the Tree Complete | Medium | level order with a gap flag |
| 42 | Count Nodes of a Complete Tree | Medium | perfect subtrees let us skip work |
| 43 | Diameter of a Tree | Medium | combining heights in postorder |
| 44 | Is It a Subtree | Medium | traversal plus same-tree |
| 45 | Lowest Common Ancestor of Two Values | Medium | postorder with a found / not-found signal |
| 46 | Build from Preorder and Inorder | Medium | splitting ranges around the root |
| 47 | Serialize and Deserialize | Medium | preorder text with null markers |
| 48 | Flatten to a Right Chain | Medium | relinking nodes in place |
| 49 | Maximum Path Sum | Medium | the best downward gain at each node |
| 50 | Design a Binary Tree Class | Medium | a class with level-order insertion |

## Problems

### Problem 01: Link a Root and Two Children

- **Difficulty:** Beginner
- **Concepts:** `new TreeNode`, the `left` and `right` slots, returning the root
- **Problem description:** Build a tiny tree: a root with a left child and a right child. Create the three nodes yourself and connect them with `.left` and `.right` assignments (no array, no loop). Return the root, because the root is the whole tree.
- **Input:** `rootValue`, `leftValue`, `rightValue`: any three values.
- **Output:** The root node. Its `left` child holds `leftValue`, its `right` child holds `rightValue`, and both children are leaves.
- **Constraints:** Exactly three values; they may be equal.
- **Example:**

  ```text
  Input:  makeSmallTree(1, 2, 3)
  Output: root 1 with left child 2 and right child 3   (level order [1, 2, 3])
  Input:  makeSmallTree('a', 'a', 'a')
  Output: three separate nodes that all hold 'a'
  ```

- **Explanation:** The root's `left` is set to the second node and its `right` to the third. The two children keep the default `null` in their own slots, so they are leaves.
- **Hints:**
  - **Hint 1:** Create each node with `new TreeNode(...)` and give each its own variable.
  - **Hint 2:** A new node starts with `left` and `right` equal to `null`. Which node needs which slot changed?
  - **Hint 3:** Set the root's `left` to the left node, the root's `right` to the right node, then return the root.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function makeSmallTree(rootValue, leftValue, rightValue) {
    // TODO: create three nodes, connect them with .left and .right, return the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Is It a Leaf

- **Difficulty:** Beginner
- **Concepts:** leaf, `null` children, boolean result
- **Problem description:** A **leaf** is a node with no children: both `left` and `right` are `null`. Return `true` for a leaf and `false` for a node that has at least one child.
- **Input:** `node`: a real node (never `null`).
- **Output:** `true` or `false`.
- **Constraints:** The stored value can be anything, including `0` or `''`; it does not affect the answer.
- **Example:**

  ```text
  Input:  isLeafNode(a node holding 5 with no children)
  Output: true
  Input:  isLeafNode(a node holding 1 whose only child is a right child 2)
  Output: false
  ```

- **Explanation:** The first node has `null` in both slots. The second has a right child, so it is not a leaf, even though its left slot is `null`.
- **Hints:**
  - **Hint 1:** What do the `left` and `right` slots of a leaf contain?
  - **Hint 2:** Both slots must be empty, not just one. Which operator joins two conditions that must both hold?
  - **Hint 3:** The node is a leaf exactly when its left slot is `null` and its right slot is `null`: answer that condition.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isLeafNode(node) {
    // TODO: return true when node has no children
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Count the Children

- **Difficulty:** Beginner
- **Concepts:** the two child slots, counting with a variable
- **Problem description:** A binary-tree node can have zero, one or two children. Return how many children the given node has. Look only at this node, not at the nodes below it.
- **Input:** `node`: a real node (never `null`).
- **Output:** `0`, `1` or `2`.
- **Constraints:** A single child may be on the left or on the right.
- **Example:**

  ```text
  Input:  countChildren(a leaf)
  Output: 0
  Input:  countChildren(a node with only a right child)
  Output: 1
  Input:  countChildren(a node with a left and a right child)
  Output: 2
  ```

- **Explanation:** Each non-`null` slot counts one. The left and right slots are checked separately, so a lone right child still counts.
- **Hints:**
  - **Hint 1:** Start a counter at `0`.
  - **Hint 2:** Check the left slot and the right slot with two separate `if` statements.
  - **Hint 3:** `count = 0; if node.left is not null: count = count + 1; if node.right is not null: count = count + 1; return count`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function countChildren(node) {
    // TODO: return how many of node.left and node.right are not null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Follow the Left Edge

- **Difficulty:** Beginner
- **Concepts:** walking down a tree with a loop, `current`, `null` as the end
- **Problem description:** Start at the root and keep stepping to the left child until there is none, writing down each value you pass. The result is the **left edge** of the tree. Use a loop, like walking a linked list.
- **Input:** `root`: the root node, or `null` for the empty tree.
- **Output:** An array of the values on the left edge, from the root down.
- **Constraints:** `0 <= nodes <= 100000`. Only `left` links are followed, even where a right child exists.
- **Example:**

  ```text
  Input:  leftEdgeValues(tree [1, 2, 3, 4, 5])
  Output: [1, 2, 4]
  Input:  leftEdgeValues(tree [1, null, 3])
  Output: [1]
  ```

- **Explanation:** In the first tree, 1 has left child 2, which has left child 4, which has no left child. In the second tree the root has no left child, so the edge is just the root.
- **Hints:**
  - **Hint 1:** The walk is the same as walking a list, but the arrow you follow is `left`.
  - **Hint 2:** Loop while the finger is not `null`; push the value, then move the finger to its left child.
  - **Hint 3:** `current = root; while current is not null: add current.value; current = current.left`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function leftEdgeValues(root) {
    // TODO: walk down the left children and collect the values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Count Every Node

- **Difficulty:** Beginner
- **Concepts:** the recursive skeleton, base case, combining two answers
- **Problem description:** A tree does not store its size, so count the nodes by recursion: an empty tree has `0` nodes, and any other tree has one node (the root) plus the nodes in its left subtree plus the nodes in its right subtree.
- **Input:** `root`: the root node, or `null`.
- **Output:** The number of nodes.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  countAllNodes(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: 7
  Input:  countAllNodes(null)
  Output: 0
  ```

- **Explanation:** The root counts `1`, its left subtree (2, 4, 5, 7) counts `4`, its right subtree (3, 6) counts `2`: `1 + 4 + 2 = 7`.
- **Hints:**
  - **Hint 1:** What is the answer for the empty tree? That is your base case.
  - **Hint 2:** Trust the function on `node.left` and `node.right`; you only add the root.
  - **Hint 3:** `if node is null: return 0; return 1 + count(node.left) + count(node.right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function countAllNodes(root) {
    // TODO: return the number of nodes, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Add Up the Values

- **Difficulty:** Beginner
- **Concepts:** recursion, base case, combining answers
- **Problem description:** Return the sum of every value in a tree of numbers. This is the same recursion as counting nodes, except that each node contributes its own value instead of `1`. The sum of an empty tree is `0`.
- **Input:** `root`: the root node of a tree of numbers, or `null`.
- **Output:** The sum of all values.
- **Constraints:** Every value is a finite number (it may be negative or zero). `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  totalOfValues(tree [5, 2, -1, 4])
  Output: 10
  Input:  totalOfValues(null)
  Output: 0
  ```

- **Explanation:** `5 + 2 + (-1) + 4 = 10`. For the empty tree there is nothing to add, so the base case `0` is the answer.
- **Hints:**
  - **Hint 1:** What should the empty tree add? Think of what leaves a sum unchanged.
  - **Hint 2:** The answer for a node is its own value plus the sums of its two subtrees.
  - **Hint 3:** `if node is null: return 0; return node.value + total(node.left) + total(node.right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function totalOfValues(root) {
    // TODO: return the sum of all values, using recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Count the Leaves

- **Difficulty:** Beginner
- **Concepts:** leaf check, a second base case
- **Problem description:** Return how many leaves the tree has. A leaf is a node whose `left` and `right` are both `null`. This recursion needs two stopping rules: the empty tree has no leaves, and a leaf counts as exactly one.
- **Input:** `root`: the root node, or `null`.
- **Output:** The number of leaves.
- **Constraints:** `0 <= nodes <= 10000`. A single-node tree has one leaf: the root itself.
- **Example:**

  ```text
  Input:  numberOfLeaves(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: 3
  Input:  numberOfLeaves(tree [8])
  Output: 1
  ```

- **Explanation:** The leaves are 4, 7 and 6. In the second tree the only node has no children, so it is a leaf.
- **Hints:**
  - **Hint 1:** Which nodes contribute `1`? Which only pass answers along?
  - **Hint 2:** Test for a leaf **before** recursing. If you recurse on a leaf's `null` children you add `0 + 0`.
  - **Hint 3:** `if node is null: return 0; if node is a leaf: return 1; return leaves(node.left) + leaves(node.right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function numberOfLeaves(root) {
    // TODO: count the nodes that have no children
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Height of a Tree

- **Difficulty:** Beginner
- **Concepts:** height in edges, `Math.max`, the empty tree's `-1`
- **Problem description:** Return the **height** of the tree: the number of edges on the longest path from the root down to a leaf. A single node has height `0`, and by this course's convention the empty tree has height `-1`. The recursion takes the taller of the two subtrees and adds one for the edge down to it.
- **Input:** `root`: the root node, or `null`.
- **Output:** The height in edges.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  heightInEdges(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: 3
  Input:  heightInEdges(tree [8])
  Output: 0
  Input:  heightInEdges(null)
  Output: -1
  ```

- **Explanation:** The longest path is 1, 2, 5, 7: three edges. A lone node has no edge below it. The empty tree returns `-1` so that a leaf comes out as `1 + max(-1, -1) = 0`.
- **Hints:**
  - **Hint 1:** The height of a node depends on the heights of its two children.
  - **Hint 2:** Use `Math.max` to take the taller child, then add `1`.
  - **Hint 3:** `if node is null: return -1; return 1 + max(height(node.left), height(node.right))`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function heightInEdges(root) {
    // TODO: return the height of the tree in edges (-1 for the empty tree)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Preorder Values

- **Difficulty:** Beginner
- **Concepts:** preorder traversal (node, left, right), collecting into an array
- **Problem description:** Return the values of the tree in **preorder**: the node first, then everything in its left subtree, then everything in its right subtree. A parent always comes before its children. Use recursion, and collect the values in one array.
- **Input:** `root`: the root node, or `null`.
- **Output:** An array of the values in preorder.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  preorderList(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: [1, 2, 4, 5, 7, 3, 6]
  Input:  preorderList(null)
  Output: []
  ```

- **Explanation:** Visit 1, then the whole left subtree (2, then 4, then 5 with its child 7), then the right subtree (3, then 6).
- **Hints:**
  - **Hint 1:** Create the result array once, outside the recursion.
  - **Hint 2:** Write a small inner function `visit(node)` that adds to that array, and call it on the root.
  - **Hint 3:** `visit(node): if node is null: return; add node.value; visit(node.left); visit(node.right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function preorderList(root) {
    // TODO: return the values in preorder
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Postorder Values

- **Difficulty:** Beginner
- **Concepts:** postorder traversal (left, right, node)
- **Problem description:** Return the values in **postorder**: everything in the left subtree, then everything in the right subtree, then the node itself. Every node comes after all of its descendants, which is the order needed to delete a tree or to total up a folder. Predict the result on paper first, then check it.
- **Input:** `root`: the root node, or `null`.
- **Output:** An array of the values in postorder.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  postorderList(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: [4, 7, 5, 2, 6, 3, 1]
  Input:  postorderList(tree [4])
  Output: [4]
  ```

- **Explanation:** The left subtree of 1 gives 4, 7, 5, 2 (each child before its parent). The right subtree gives 6, 3. The root 1 is last.
- **Hints:**
  - **Hint 1:** Compare with Problem 09: only the position of one line changes.
  - **Hint 2:** The line that adds the node's value moves after both recursive calls.
  - **Hint 3:** `visit(node): if node is null: return; visit(node.left); visit(node.right); add node.value`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function postorderList(root) {
    // TODO: return the values in postorder
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Inorder Values

- **Difficulty:** Beginner
- **Concepts:** inorder traversal (left, node, right)
- **Problem description:** Return the values in **inorder**: everything in the left subtree, then the node, then everything in the right subtree. Inorder reads the tree left to right, like reading the picture. Do not expect sorted output: this is a plain binary tree, and sorted order only appears in a binary search tree (the next topic).
- **Input:** `root`: the root node, or `null`.
- **Output:** An array of the values in inorder.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  inorderList(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: [4, 2, 7, 5, 1, 3, 6]
  Input:  inorderList(tree [1, 2, 3])
  Output: [2, 1, 3]
  ```

- **Explanation:** In the first tree, node 2's left part gives 4, then 2 itself, then its right part (7, then 5). Then comes the root 1, then 3 and 6. The second tree has root 1 between its children, so the output is not sorted.
- **Hints:**
  - **Hint 1:** Compare with Problems 09 and 10: where does the line that records the value go now?
  - **Hint 2:** It goes **between** the two recursive calls.
  - **Hint 3:** `visit(node): if node is null: return; visit(node.left); add node.value; visit(node.right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function inorderList(root) {
    // TODO: return the values in inorder
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Largest Value in a Tree

- **Difficulty:** Beginner
- **Concepts:** recursion with `Math.max`, a base answer that never wins
- **Problem description:** Return the largest value in a tree of numbers, or `null` for the empty tree. Think about what the empty tree should answer so that it never beats a real value, and be careful when all the values are negative.
- **Input:** `root`: the root node of a tree of numbers, or `null`.
- **Output:** The largest value, or `null` if the tree is empty.
- **Constraints:** Values are finite numbers and may be negative. `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  largestValue(tree [3, 9, -2])
  Output: 9
  Input:  largestValue(tree [-5, -2, -9])
  Output: -2
  Input:  largestValue(null)
  Output: null
  ```

- **Explanation:** In the second tree every value is negative. Starting the answer at `0` would wrongly return `0`, which is not in the tree.
- **Hints:**
  - **Hint 1:** The largest value of a tree is the largest of three things: this value, the left subtree's largest and the right subtree's largest.
  - **Hint 2:** What number loses every comparison? JavaScript has `-Infinity`.
  - **Hint 3:** Let a helper return `-Infinity` for `null`, and otherwise the largest of this node's value and the helper's answers for the left and right subtrees. The main function returns `null` when `root` is `null`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function largestValue(root) {
    // TODO: return the largest value, or null for the empty tree
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Is This Value in the Tree

- **Difficulty:** Beginner
- **Concepts:** recursive search, `||` stops early, boolean result
- **Problem description:** Return `true` if some node holds `target`, otherwise `false`. A plain binary tree has no order, so the value may be anywhere, and you must be prepared to look in both subtrees. Once the value is found, there is no need to look further.
- **Input:** `root`: the root node, or `null`. `target`: the value to find.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 10000`. Compare with `===`. A value such as `0` must be found like any other.
- **Example:**

  ```text
  Input:  containsValue(tree [1, 2, 3, 4, 5], 5)
  Output: true
  Input:  containsValue(tree [1, 2, 3, 4, 5], 9)
  Output: false
  Input:  containsValue(null, 1)
  Output: false
  ```

- **Explanation:** The value 5 sits in the left subtree of the root. The value 9 is nowhere, and the empty tree contains nothing.
- **Hints:**
  - **Hint 1:** What does the empty tree answer? What does a node holding `target` answer?
  - **Hint 2:** Otherwise ask both subtrees. The answer is true if **either** one says yes.
  - **Hint 3:** `if node is null: return false; if node.value is target: return true; return contains(left) or contains(right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function containsValue(root, target) {
    // TODO: return true when some node holds target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Count Nodes with Two Children

- **Difficulty:** Beginner
- **Concepts:** a structural condition, recursion with a conditional contribution
- **Problem description:** Count the nodes that have **both** a left child and a right child. A leaf, a node with only a left child and a node with only a right child do not count. The nodes can be anywhere in the tree, so every node must be examined.
- **Input:** `root`: the root node, or `null`.
- **Output:** The number of nodes with two children.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  countTwoChildNodes(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: 2
  Input:  countTwoChildNodes(tree [1, 2, null, 3])
  Output: 0
  ```

- **Explanation:** In the first tree, 1 has children 2 and 3, and 2 has children 4 and 5. Node 3 has only a right child and node 5 only a left child, so the answer is `2`. The second tree is a chain.
- **Hints:**
  - **Hint 1:** Each node contributes `1` or `0`, then you add the contributions of the two subtrees.
  - **Hint 2:** A node contributes `1` only when `left` and `right` are both not `null`.
  - **Hint 3:** `if node is null: return 0; here = 1 if both children exist else 0; return here + count(left) + count(right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function countTwoChildNodes(root) {
    // TODO: count the nodes whose left and right are both present
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Count Nodes at a Depth

- **Difficulty:** Beginner
- **Concepts:** depth, passing a number down the recursion
- **Problem description:** The root has depth `0`, its children depth `1`, and so on. Return how many nodes are at exactly the given `depth` (the size of that level). Instead of measuring each node's depth, hand the remaining distance down the recursion: each step down reduces it by one.
- **Input:** `root`: the root node, or `null`. `depth`: a whole number, `0` or more.
- **Output:** The number of nodes at that depth (`0` if the tree is not that deep).
- **Constraints:** `0 <= nodes <= 10000`, `0 <= depth <= 10000`.
- **Example:**

  ```text
  Input:  countAtDepth(tree [1, 2, 3, 4, 5, null, 6, null, null, 7], 2)
  Output: 3
  Input:  countAtDepth(tree [1, 2, 3, 4, 5, null, 6, null, null, 7], 4)
  Output: 0
  ```

- **Explanation:** Depth 2 holds 4, 5 and 6. The tree has nothing at depth 4, so the answer is `0`.
- **Hints:**
  - **Hint 1:** When the remaining distance is `0`, you are standing on the right level.
  - **Hint 2:** Otherwise ask both children with a distance one smaller, and add the answers.
  - **Hint 3:** `if node is null: return 0; if depth is 0: return 1; return count(left, depth - 1) + count(right, depth - 1)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function countAtDepth(root, depth) {
    // TODO: count the nodes whose depth equals the given depth
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Find the Depth of a Value

- **Difficulty:** Beginner
- **Concepts:** depth, passing depth down, returning `-1` for "not found"
- **Problem description:** Return the depth of the node that holds `target`: the number of edges from the root down to it (the root has depth `0`). If no node holds `target`, return `-1`. The recursion carries the current depth downward, and a "not found" answer travels back up.
- **Input:** `root`: the root node, or `null`. `target`: the value to look for.
- **Output:** The depth of the node holding `target`, or `-1`.
- **Constraints:** `0 <= nodes <= 10000`. All values in the tree are different, so at most one node matches.
- **Example:**

  ```text
  Input:  depthOfValue(tree [1, 2, 3, 4, 5, null, 6, null, null, 7], 7)
  Output: 3
  Input:  depthOfValue(tree [1, 2, 3, 4, 5, null, 6, null, null, 7], 99)
  Output: -1
  ```

- **Explanation:** The path to 7 is 1, 2, 5, 7: three edges. No node holds 99, so both subtrees report `-1` all the way up.
- **Hints:**
  - **Hint 1:** Write an inner function `search(node, depth)` that knows how deep `node` is.
  - **Hint 2:** If `node` holds the target, answer `depth`. Otherwise search the left subtree with `depth + 1`, and only if that fails, the right.
  - **Hint 3:** `if node is null: return -1; if node.value is target: return depth; found = search(left, depth + 1); if found is not -1: return found; return search(right, depth + 1)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function depthOfValue(root, target) {
    // TODO: return the depth of the node holding target, or -1 if there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Fix the Tree Crash

- **Difficulty:** Beginner
- **Concepts:** missing base case, reading an error message
- **Problem description:** This function should return the sum of the squares of all values in a tree, and `0` for the empty tree. Instead it crashes with `TypeError: Cannot read properties of null (reading 'value')`, even on a tree with one node. Find out which call fails and why, then repair the function.
- **Input:** `root`: the root node of a tree of numbers, or `null`.
- **Output:** The sum of `value * value` over all nodes.
- **Constraints:** Values are finite numbers (possibly negative). `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  sumOfSquares(tree [1, 2, 3])
  Output: 14
  Input:  sumOfSquares(null)
  Output: 0
  ```

- **Explanation:** `1 + 4 + 9 = 14`. In the broken version, the leaf `2` calls the function on its `left`, which is `null`, and `null.value` throws.
- **Hints:**
  - **Hint 1:** Which value does the function receive when it recurses below a leaf?
  - **Hint 2:** Every recursive tree function needs a rule for the empty tree, placed before any `root.` access.
  - **Hint 3:** Add `if root is null: return 0` as the first line.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function sumOfSquares(root) {
    // BUG: crashes when root is null. TODO: fix it so that it returns 0 for the empty tree.
    return root.value * root.value + sumOfSquares(root.left) + sumOfSquares(root.right);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Collect the Leaf Values

- **Difficulty:** Beginner
- **Concepts:** leaf test, collecting values in left-to-right order
- **Problem description:** Return the values stored in the leaves, in the order you meet them from left to right. Nodes with children are skipped, but you must still look below them. Walk the left subtree before the right one, so the result follows the picture from left to right.
- **Input:** `root`: the root node, or `null`.
- **Output:** An array of the leaf values, left to right.
- **Constraints:** `0 <= nodes <= 10000`. A single-node tree has one leaf: the root.
- **Example:**

  ```text
  Input:  leafValuesLeftToRight(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: [4, 7, 6]
  Input:  leafValuesLeftToRight(tree [9])
  Output: [9]
  ```

- **Explanation:** Node 4 is the leftmost leaf, then 7 (below 5), then 6 on the right. Nodes 1, 2, 3 and 5 have children, so they are not recorded.
- **Hints:**
  - **Hint 1:** Use one result array and an inner function, as in the traversal problems.
  - **Hint 2:** Record a value only when both children are `null`; otherwise recurse left, then right.
  - **Hint 3:** `visit(node): if node is null: return; if node is a leaf: add node.value; return; visit(node.left); visit(node.right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function leafValuesLeftToRight(root) {
    // TODO: return the values of the leaves, from left to right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Is It a Chain

- **Difficulty:** Beginner
- **Concepts:** skewed trees, one child per node, walking down
- **Problem description:** A **chain** is a tree where every node has at most one child, so the nodes form a single path that may turn left or right at any point. Chains are the worst case for recursion depth: they behave like linked lists. Return `true` if the tree is a chain. The empty tree and a single node count as chains.
- **Input:** `root`: the root node, or `null`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 100000`.
- **Example:**

  ```text
  Input:  isStraightChain(tree [1, 2, null, 3])
  Output: true
  Input:  isStraightChain(tree [1, null, 2, 3])
  Output: true     (1 goes right to 2, 2 goes left to 3)
  Input:  isStraightChain(tree [1, 2, 3])
  Output: false
  ```

- **Explanation:** The first two trees have one node per level. In the third, the root has two children, so the path splits.
- **Hints:**
  - **Hint 1:** Walk down from the root. What makes you answer `false` immediately?
  - **Hint 2:** A node with two children means "not a chain". Otherwise move to the one child that exists (or stop if there is none).
  - **Hint 3:** `current = root; while current is not null: if both children exist: return false; current = left if it exists, else right; return true`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isStraightChain(root) {
    // TODO: return true when no node has two children
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Perfect Tree Counts

- **Difficulty:** Beginner
- **Concepts:** perfect tree, level sizes that double, predict then implement
- **Problem description:** In a **perfect** tree every level is completely filled: level 0 has 1 node, level 1 has 2, level 2 has 4, and so on. Given the height `h` (in edges), return an object `{ nodes, leaves, internal }` with the total number of nodes, the number of leaves and the number of internal nodes (nodes with children). Predict the answer for height 3 on paper first, then write the function without building any tree.
- **Input:** `height`: a whole number, `0` or more.
- **Output:** An object `{ nodes, leaves, internal }`.
- **Constraints:** `0 <= height <= 30`.
- **Example:**

  ```text
  Input:  perfectTreeCounts(3)
  Output: { nodes: 15, leaves: 8, internal: 7 }
  Input:  perfectTreeCounts(0)
  Output: { nodes: 1, leaves: 1, internal: 0 }
  ```

- **Explanation:** For height 3 the levels hold 1, 2, 4 and 8 nodes: `1 + 2 + 4 + 8 = 15`. The last level is all leaves (8), and every other node is internal (7).
- **Hints:**
  - **Hint 1:** Write down the number of nodes on each level and look at how it changes from one level to the next.
  - **Hint 2:** Keep a running total and a `levelSize` that doubles after each level. The leaves are the nodes of the last level.
  - **Hint 3:** `nodes = 0; levelSize = 1; repeat for levels 0..height: nodes = nodes + levelSize; levelSize = levelSize * 2`. The last level's size is `levelSize / 2` after the loop; `internal = nodes - leaves`.
- **Starter code:**

  ```js
  function perfectTreeCounts(height) {
    // TODO: return { nodes, leaves, internal } for a perfect tree of this height
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Mirror a Tree

- **Difficulty:** Basic
- **Concepts:** swapping `left` and `right`, recursion that changes the tree in place
- **Problem description:** Turn the tree into its mirror image: at every node, the left and right subtrees trade places. Change the **existing nodes** (do not create new ones), and return the root. A mirrored tree reads like the original seen in a mirror held beside it.
- **Input:** `root`: the root node, or `null`.
- **Output:** The same root node, after the tree has been mirrored in place (`null` for the empty tree).
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  mirrorTree(tree [1, 2, 3, 4, 5])
  Output: tree [1, 3, 2, null, null, 5, 4]
  Input:  mirrorTree(null)
  Output: null
  ```

- **Explanation:** The root swaps 2 and 3. Node 2 (now on the right) swaps its children 4 and 5, giving 5 then 4. Node 3 is a leaf, so nothing changes below it.
- **Hints:**
  - **Hint 1:** Swapping two variables needs a temporary box so that neither value is lost.
  - **Hint 2:** Swap the two children of this node, then mirror each subtree. The order of those two steps does not matter.
  - **Hint 3:** `if node is null: return null; save = node.left; node.left = node.right; node.right = save; mirror(node.left); mirror(node.right); return node`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function mirrorTree(root) {
    // TODO: swap the children of every node, in place, and return the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Same Tree

- **Difficulty:** Basic
- **Concepts:** recursion on two trees at once, shape and values
- **Problem description:** Two trees are the **same** when they have exactly the same shape and every pair of matching nodes holds the same value. Return `true` if the two given trees are the same. Two separately built trees are different objects, so `===` on the roots is not enough: compare node by node.
- **Input:** `treeA`, `treeB`: root nodes, either may be `null`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 10000` in each tree. Compare values with `===`.
- **Example:**

  ```text
  Input:  isIdenticalTree(tree [1, 2, 3], tree [1, 2, 3])
  Output: true
  Input:  isIdenticalTree(tree [1, 2], tree [1, null, 2])
  Output: false
  ```

- **Explanation:** In the second pair both trees hold 1 and 2, but 2 is the left child in one and the right child in the other, so the shapes differ.
- **Hints:**
  - **Hint 1:** What do two empty trees answer? What if only one is empty?
  - **Hint 2:** If both nodes exist, their values must match **and** both pairs of subtrees must be the same.
  - **Hint 3:** `if both null: true; if exactly one null: false; return a.value is b.value and same(a.left, b.left) and same(a.right, b.right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isIdenticalTree(treeA, treeB) {
    // TODO: return true when both trees have the same shape and values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Symmetric Tree

- **Difficulty:** Basic
- **Concepts:** comparing a left subtree with a right subtree, mirror images
- **Problem description:** A tree is **symmetric** if its left half is the mirror image of its right half, like a butterfly. Return `true` for a symmetric tree. The empty tree and a single node are symmetric. Compare the two halves in a "crossed" way: the outside child of one half must match the outside child of the other.
- **Input:** `root`: the root node, or `null`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 10000`. Values are compared with `===`.
- **Example:**

  ```text
  Input:  isSymmetricTree(tree [1, 2, 2, 3, 4, 4, 3])
  Output: true
  Input:  isSymmetricTree(tree [1, 2, 2, null, 3, null, 3])
  Output: false
  ```

- **Explanation:** In the first tree the left half (2 with 3 and 4) reflects into the right half (2 with 4 and 3). In the second tree both halves have the 3 on the same side, which is a copy, not a reflection.
- **Hints:**
  - **Hint 1:** Write a helper that takes two nodes and asks "are these two mirror images of each other?".
  - **Hint 2:** Two nodes mirror each other if their values match, the first one's **left** mirrors the other's **right**, and the first one's **right** mirrors the other's **left**.
  - **Hint 3:** `mirrors(a, b): both null: true; one null: false; return a.value is b.value and mirrors(a.left, b.right) and mirrors(a.right, b.left)`. Start with `mirrors(root.left, root.right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isSymmetricTree(root) {
    // TODO: return true when the left half mirrors the right half
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Root-to-Leaf Paths

- **Difficulty:** Basic
- **Concepts:** paths, building text on the way down, leaves as the end of a path
- **Problem description:** A **root-to-leaf path** starts at the root and follows child links down to a leaf. Return every such path as a string of values joined by `->`, for example `"1->2->5"`. List the paths in left-to-right order of their leaves. The recursion carries the path built so far down to the children.
- **Input:** `root`: the root node, or `null`.
- **Output:** An array of strings, one per leaf (empty for the empty tree).
- **Constraints:** `0 <= nodes <= 10000`. Values are numbers or strings.
- **Example:**

  ```text
  Input:  rootToLeafPaths(tree [1, 2, 3, null, 5])
  Output: ["1->2->5", "1->3"]
  Input:  rootToLeafPaths(tree [7])
  Output: ["7"]
  ```

- **Explanation:** Node 1 has children 2 and 3. Node 2 has only a right child 5, so the path through 2 ends at 5. Node 3 is a leaf. A single node is both the root and a leaf, so its path is just its value.
- **Hints:**
  - **Hint 1:** Give your inner function the text that comes **before** this node's value.
  - **Hint 2:** At a leaf, add the finished text to the result. At any other node, extend the text with this value and `"->"`, and continue left then right.
  - **Hint 3:** `walk(node, before): if node is null: return; if leaf: add before + node.value; return; walk(left, before + node.value + "->"); walk(right, before + node.value + "->")`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function rootToLeafPaths(root) {
    // TODO: return an array of strings such as "1->2->5"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Path Sum to a Leaf

- **Difficulty:** Basic
- **Concepts:** leaf-only stopping rule, passing a remaining amount downward
- **Problem description:** Return `true` if some **root-to-leaf** path has values that add up to `target`. The path must end at a leaf: stopping at a node that still has children does not count. Instead of adding up a growing total, subtract each value from `target` as you go down and see whether you land on exactly `0` at a leaf.
- **Input:** `root`: the root node of a tree of numbers, or `null`. `target`: a number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 10000`. Values may be negative or zero. The empty tree has no paths, so the answer is `false`.
- **Example:**

  ```text
  Input:  hasPathSum(tree [5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], 22)
  Output: true     (5 + 4 + 11 + 2)
  Input:  hasPathSum(tree [1, 2], 1)
  Output: false
  ```

- **Explanation:** The path 5, 4, 11, 2 ends at a leaf and sums to 22. In the second example, the root holds 1 but is not a leaf (it has the child 2), so `1` is not a valid path; the only path, 1 then 2, sums to 3.
- **Hints:**
  - **Hint 1:** What is left to find after you step onto a node with value `v`? `target - v`.
  - **Hint 2:** Only a leaf may answer yes, and only if the remaining amount equals its own value.
  - **Hint 3:** `if node is null: return false; remaining = target - node.value; if node is a leaf: return remaining is 0; return hasPathSum(left, remaining) or hasPathSum(right, remaining)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function hasPathSum(root, target) {
    // TODO: return true when a root-to-leaf path adds up to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Level-Order Values

- **Difficulty:** Basic
- **Concepts:** level-order traversal, queue, moving `front` index
- **Problem description:** Return the values level by level, from the top level down, and from left to right inside each level. Recursion dives down one branch first, so it cannot produce this order. Use a queue: take a node from the front, record it, and add its children to the back.
- **Input:** `root`: the root node, or `null`.
- **Output:** An array of the values in level order.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  levelOrderValues(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: [1, 2, 3, 4, 5, 6, 7]
  Input:  levelOrderValues(tree [3, 9, 20, null, null, 15, 7])
  Output: [3, 9, 20, 15, 7]
  Input:  levelOrderValues(null)
  Output: []
  ```

- **Explanation:** In the first tree, level 0 is 1, level 1 is 2 and 3, level 2 is 4, 5 and 6, and level 3 is 7. A preorder walk would dive into the subtree of 2 first and give `1, 2, 4, 5, 7, 3, 6`.
- **Hints:**
  - **Hint 1:** Keep the nodes that are waiting their turn in an array, and a number `front` that says which one is next.
  - **Hint 2:** Each round: take `queue[front]`, move `front` forward, record the value, push the existing children.
  - **Hint 3:** `queue = [root]; front = 0; while front < queue.length: node = queue[front]; front = front + 1; add node.value; push node.left if present; push node.right if present`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function levelOrderValues(root) {
    // TODO: return the values level by level, using a queue
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Sum Each Level

- **Difficulty:** Basic
- **Concepts:** the level-size snapshot, processing one level per round
- **Problem description:** Return an array whose item `d` is the sum of the values on level `d`. To know where one level ends and the next begins, note how many nodes are waiting in the queue at the start of a round: those nodes are exactly one level, and the children you add belong to the next.
- **Input:** `root`: the root node of a tree of numbers, or `null`.
- **Output:** An array of level sums, top level first (empty for the empty tree).
- **Constraints:** `0 <= nodes <= 10000`. Values may be negative.
- **Example:**

  ```text
  Input:  levelSums(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: [1, 5, 15, 7]
  Input:  levelSums(null)
  Output: []
  ```

- **Explanation:** Level 1 holds 2 and 3 (sum 5), level 2 holds 4, 5 and 6 (sum 15), and level 3 holds only 7.
- **Hints:**
  - **Hint 1:** At the start of every round, `queue.length - front` is the size of the current level.
  - **Hint 2:** Process exactly that many nodes with a `for` loop, adding their values to a `sum` that starts at `0` for each round.
  - **Hint 3:** `while front < queue.length: size = queue.length - front; sum = 0; repeat size times: take a node, add its value to sum, push its children; add sum to the answer`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function levelSums(root) {
    // TODO: return the sum of the values on each level
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Preorder With a Stack

- **Difficulty:** Basic
- **Concepts:** explicit stack, pop-record-push, very tall trees
- **Problem description:** Return the values in preorder **without recursion**. Keep your own stack of nodes still to do: pop one, record it, and push its children so that the left child will be popped first. This version must work for a chain of 100,000 nodes, where recursion would overflow the call stack.
- **Input:** `root`: the root node, or `null`.
- **Output:** An array of the values in preorder.
- **Constraints:** `0 <= nodes <= 100000`. Do not use recursion.
- **Example:**

  ```text
  Input:  preorderUsingStack(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: [1, 2, 4, 5, 7, 3, 6]
  Input:  preorderUsingStack(null)
  Output: []
  ```

- **Explanation:** Pop 1 and record it; push 3 and then 2, so 2 is on top. Pop 2, push 5 then 4, and so on. The right child waits underneath until the whole left subtree is done.
- **Hints:**
  - **Hint 1:** A stack gives back the item pushed **last**. Which child do you want back first?
  - **Hint 2:** Push the right child before the left child, and only when they exist.
  - **Hint 3:** `stack = [root]; while stack is not empty: node = pop; add node.value; push node.right if present; push node.left if present`. Handle the empty tree first.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function preorderUsingStack(root) {
    // TODO: return the values in preorder using an array as a stack
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Inorder With a Stack

- **Difficulty:** Basic
- **Concepts:** the dive-left loop, stopping early, `|| stack.length > 0`
- **Problem description:** Return the **first `count` values** of the inorder traversal, using a stack and no recursion. Dive left pushing every node you pass, pop one and record it, then move to its right child and dive left again. Stop as soon as you have `count` values: this is something the loop version does easily and the recursive version does not.
- **Input:** `root`: the root node, or `null`. `count`: a whole number, `0` or more.
- **Output:** An array with the first `count` inorder values (all of them if the tree has fewer than `count` nodes).
- **Constraints:** `0 <= nodes <= 100000`, `0 <= count <= 100000`. Do not use recursion.
- **Example:**

  ```text
  Input:  firstInorderValues(tree [1, 2, 3, 4, 5, null, 6, null, null, 7], 3)
  Output: [4, 2, 7]
  Input:  firstInorderValues(tree [1, 2, 3], 10)
  Output: [2, 1, 3]
  ```

- **Explanation:** The inorder order of the first tree is 4, 2, 7, 5, 1, 3, 6. The first three are 4, 2, 7. The second tree has only three nodes, so all three are returned.
- **Hints:**
  - **Hint 1:** The outer loop must continue while there is a current node **or** the stack still holds nodes.
  - **Hint 2:** After popping and recording a node, set the current node to its right child. Check the count after every record.
  - **Hint 3:** `current = root; while (current is not null or stack not empty) and result is not full: while current is not null: push current; current = current.left; current = pop; add its value; current = current.right`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function firstInorderValues(root, count) {
    // TODO: return the first count inorder values, using a stack
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Total Size of a Folder Tree

- **Difficulty:** Basic
- **Concepts:** general tree, a `children` array, postorder-style totals
- **Problem description:** Folders form a **general tree**: each folder has a `size` (the files directly inside it, in kilobytes) and a `children` array of sub-folders, which may be empty. Return the total size of a folder: its own size plus the totals of all its sub-folders. A folder's total needs its children's totals first.
- **Input:** `folder`: an object `{ name, size, children }`, where `children` is an array of folder objects.
- **Output:** The total size.
- **Constraints:** `folder` is never `null`. `0 <= folders <= 10000`. Sizes are whole numbers, `0` or more.
- **Example:**

  ```text
  Input:  totalFolderSize({ name: 'root', size: 1, children: [
            { name: 'a', size: 2, children: [] },
            { name: 'b', size: 3, children: [ { name: 'c', size: 4, children: [] } ] } ] })
  Output: 10
  Input:  totalFolderSize({ name: 'empty', size: 7, children: [] })
  Output: 7
  ```

- **Explanation:** Folder `c` totals 4, `b` totals `3 + 4 = 7`, `a` totals 2, and the root totals `1 + 2 + 7 = 10`. A folder without sub-folders just returns its own size.
- **Hints:**
  - **Hint 1:** There is no `left` and `right` here: loop over the `children` array instead.
  - **Hint 2:** Start a `total` at the folder's own size and add the total of each child.
  - **Hint 3:** `total = folder.size; for each child of folder.children: total = total + totalFolderSize(child); return total`.
- **Starter code:**

  ```js
  function totalFolderSize(folder) {
    // TODO: return folder.size plus the total size of every sub-folder
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Build from an Index Array

- **Difficulty:** Intermediate
- **Concepts:** child positions `2i + 1` and `2i + 2`, recursion on an index
- **Problem description:** A tree can be stored in an array by **position**: the node at index `i` has its left child at index `2i + 1` and its right child at index `2i + 2`. A `null` entry means "no node here". Build the tree. Entries below a `null` entry can never be reached, so they are ignored.
- **Input:** `values`: an array of values and `null`s. `[]` is the empty tree.
- **Output:** The root of the built tree, or `null`.
- **Constraints:** `0 <= values.length <= 10000`. The first entry, if there is one, is not `null`. Values are never `null` themselves.
- **Example:**

  ```text
  Input:  buildFromIndexArray([1, 2, 3, 4, null, 6])
  Output: tree [1, 2, 3, 4, null, 6]     (4 under 2 on the left; 6 under 3 on the left)
  Input:  buildFromIndexArray([1, null, 3, null, null, 6, 7])
  Output: tree [1, null, 3, 6, 7]        (in level-order notation, which skips the children of a null)
  ```

- **Explanation:** In the second array, index 2 holds 3, so its children are at indexes 5 and 6, which hold 6 and 7. The two `null`s at indexes 3 and 4 are the (missing) children of the missing node at index 1.
- **Hints:**
  - **Hint 1:** Write an inner function `build(index)` that returns the node for that position.
  - **Hint 2:** Return `null` when `index` is past the end of the array or the entry is `null`.
  - **Hint 3:** `build(i): if i >= length or values[i] is null: return null; return new TreeNode(values[i], build(2i + 1), build(2i + 2))`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function buildFromIndexArray(values) {
    // TODO: build the tree where index i has children at 2i + 1 and 2i + 2
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Build from a Level-Order Array

- **Difficulty:** Intermediate
- **Concepts:** building with a queue of nodes waiting for children
- **Problem description:** Write the `buildTree` helper yourself. The array lists values level by level with `null` for a missing child, but **children of a missing node are not listed**, so positions no longer give children by arithmetic. Keep a queue of nodes waiting for their children and hand out the array entries two at a time: the next entry is the left child of the first waiting node, the one after is its right child.
- **Input:** `values`: an array of values and `null`s. `[]` is the empty tree.
- **Output:** The root of the built tree, or `null`.
- **Constraints:** `0 <= values.length <= 10000`. The first entry, if any, is not `null`. The array may end early: nodes without entries have no children.
- **Example:**

  ```text
  Input:  buildFromLevelOrder([1, 2, 3, null, 4])
  Output: root 1; its left child 2 has only a right child 4; its right child 3 is a leaf
  Input:  buildFromLevelOrder([1, null, 3, 6, 7])
  Output: root 1 with no left child; right child 3 with children 6 and 7
  ```

- **Explanation:** In the second array, node 1 takes the entries `null` and `3`. The queue now holds only 3 (a missing node cannot have children), so the next two entries, 6 and 7, become the children of 3.
- **Hints:**
  - **Hint 1:** Create the root first and put it in the queue. Use an `index` that moves through the array.
  - **Hint 2:** For each node taken from the queue, read two entries. A non-`null` entry creates a node, attaches it, and joins the queue.
  - **Hint 3:** `while queue not empty and index < length: parent = next from queue; left = values[index], right = values[index + 1]; create and attach each non-null one, queueing it; index = index + 2`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function buildFromLevelOrder(values) {
    // TODO: build the tree from a level-order array that skips the children of null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Postorder With a Stack

- **Difficulty:** Intermediate
- **Concepts:** iterative postorder, reversing a modified preorder
- **Problem description:** Return the postorder values (left, right, node) without recursion. Postorder is the hardest order to do with a loop, because a node must wait for both of its subtrees. A neat trick: postorder is the **reverse** of a "node, right, left" walk. Run an iterative walk that visits the node, then the right subtree, then the left, and reverse the list at the end. It must work for a chain of 100,000 nodes.
- **Input:** `root`: the root node, or `null`.
- **Output:** An array of the values in postorder.
- **Constraints:** `0 <= nodes <= 100000`. Do not use recursion.
- **Example:**

  ```text
  Input:  postorderUsingStack(tree [1, 2, 3, 4, 5, null, 6, null, null, 7])
  Output: [4, 7, 5, 2, 6, 3, 1]
  Input:  postorderUsingStack(null)
  Output: []
  ```

- **Explanation:** The node-right-left walk of this tree gives 1, 3, 6, 2, 5, 7, 4. Reversed, that is 4, 7, 5, 2, 6, 3, 1, which is the postorder.
- **Hints:**
  - **Hint 1:** Compare with Problem 28. What changes if the **right** child should be handled before the left?
  - **Hint 2:** Push the left child first and the right child second, so that the right child is popped first. Collect the values, then reverse them.
  - **Hint 3:** `stack = [root]; while stack not empty: node = pop; add node.value; push node.left; push node.right (when present)`; finally reverse the collected list.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function postorderUsingStack(root) {
    // TODO: return the postorder values using a stack
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Right Side View

- **Difficulty:** Intermediate
- **Concepts:** level order, the last node of each level
- **Problem description:** Imagine standing to the right of the tree. On each level you see only the rightmost node, because the others are hidden behind it. Return those values from the top level down. The rightmost node of a level is not always a right child: if the right side is shorter, a deeper node from the left side shows through.
- **Input:** `root`: the root node, or `null`.
- **Output:** An array with one value per level.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  rightSideView(tree [1, 2, 3, null, 5, null, 4])
  Output: [1, 3, 4]
  Input:  rightSideView(tree [1, 2, null, 4])
  Output: [1, 2, 4]
  ```

- **Explanation:** In the first tree the levels are `[1]`, `[2, 3]` and `[5, 4]`; the last node of each is 1, 3, 4. In the second tree the root has only a left child, so that child is also what you see at level 1.
- **Hints:**
  - **Hint 1:** Process the tree level by level with the level-size snapshot from Problem 27.
  - **Hint 2:** Inside a level, the last node taken is the one you want.
  - **Hint 3:** `each round: size = number waiting; repeat size times: take a node, push children; after the loop, add the value of the last node taken`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function rightSideView(root) {
    // TODO: return the last node's value on every level, top to bottom
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Is the Tree Full

- **Difficulty:** Intermediate
- **Concepts:** full binary tree, every node has 0 or 2 children
- **Problem description:** A binary tree is **full** when every node has either no children or two children. No node may have exactly one child. Return `true` if the tree is full. The empty tree and a single node are full. A full tree does not need all its leaves on the same level, which is what separates it from a perfect tree.
- **Input:** `root`: the root node, or `null`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  isFullTree(tree [1, 2, 3, 4, 5])
  Output: true
  Input:  isFullTree(tree [1, 2, 3, 4])
  Output: false
  ```

- **Explanation:** In the first tree every internal node (1 and 2) has two children. In the second, node 2 has only a left child (4), so the tree is not full.
- **Hints:**
  - **Hint 1:** Decide the answer for the empty tree and for a leaf, then think about a node with exactly one child.
  - **Hint 2:** A node with exactly one child makes the answer `false` immediately. Otherwise both subtrees must be full.
  - **Hint 3:** `if node is null: true; if exactly one child is null: false; return full(left) and full(right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isFullTree(root) {
    // TODO: return true when every node has 0 or 2 children
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Is the Tree Perfect

- **Difficulty:** Intermediate
- **Concepts:** perfect tree, node count versus the maximum `2^(h+1) - 1`
- **Problem description:** A tree is **perfect** when every level is completely filled: all leaves are on one level and every other node has two children. A tree of height `h` never has more than `2^(h+1) - 1` nodes (level `d` holds at most `2^d`), and reaches that number only when every level is full. Use that: measure the height and the size, and compare. The empty tree counts as perfect.
- **Input:** `root`: the root node, or `null`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  isPerfectTree(tree [1, 2, 3, 4, 5, 6, 7])
  Output: true
  Input:  isPerfectTree(tree [1, 2, 3, 4, 5, 6])
  Output: false
  ```

- **Explanation:** The first tree has height 2 and 7 nodes, and `2^3 - 1 = 7`. The second has height 2 but only 6 nodes, so some position on the last level is empty.
- **Hints:**
  - **Hint 1:** You already know how to compute a height (Problem 08) and a size (Problem 05).
  - **Hint 2:** Compute `2 ** (height + 1) - 1`, the number of nodes a perfect tree of that height would have.
  - **Hint 3:** `if root is null: true; h = height(root); n = count(root); return n is equal to 2 ** (h + 1) - 1`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isPerfectTree(root) {
    // TODO: return true when every level is completely filled
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Minimum Depth to a Leaf

- **Difficulty:** Intermediate
- **Concepts:** nearest leaf, one-child nodes are not leaves
- **Problem description:** Return the number of edges on the shortest path from the root down to a **leaf** (a node with no children). Be careful with a node that has only one child: its missing side is not a leaf, so it must not count as a short path. The empty tree gives `-1`; a single node gives `0`.
- **Input:** `root`: the root node, or `null`.
- **Output:** The minimum depth of a leaf, or `-1` for the empty tree.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  minDepthToLeaf(tree [3, 9, 20, null, null, 15, 7])
  Output: 1
  Input:  minDepthToLeaf(tree [2, null, 3, null, 4, null, 5, null, 6])
  Output: 4
  ```

- **Explanation:** In the first tree, 9 is a leaf one edge below the root. The second tree is a chain going right; its only leaf is 6 at depth 4. If you treated the missing left child of the root as a leaf at depth 1, you would wrongly answer 1.
- **Hints:**
  - **Hint 1:** Think about three kinds of node: a leaf, a node with two children, and a node with exactly one child.
  - **Hint 2:** With exactly one child, you must follow that child; the missing side offers no leaf.
  - **Hint 3:** `if null: -1; if leaf: 0; if left is null: 1 + minDepth(right); if right is null: 1 + minDepth(left); return 1 + min(minDepth(left), minDepth(right))`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function minDepthToLeaf(root) {
    // TODO: return the number of edges from the root to the nearest leaf
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Are They Cousins

- **Difficulty:** Intermediate
- **Concepts:** depth, parent, siblings versus cousins, `===` on nodes
- **Problem description:** Two nodes are **cousins** when they are at the **same depth** but have **different parents**. Siblings share a parent, so they are not cousins, and nodes at different depths never are. Given two values, return `true` if the nodes holding them are cousins. Remember each node's parent and depth while you walk the tree, and compare parents with `===` ("the very same node?").
- **Input:** `root`: the root node. `valueA`, `valueB`: two different values that both exist in the tree.
- **Output:** `true` or `false`.
- **Constraints:** `2 <= nodes <= 10000`. All values in the tree are different.
- **Example:**

  ```text
  Input:  areCousins(tree [1, 2, 3, null, 4, null, 5], 4, 5)
  Output: true
  Input:  areCousins(tree [1, 2, 3, 4, 5], 4, 5)
  Output: false     (both are children of 2: siblings)
  Input:  areCousins(tree [1, 2, 3, 4], 4, 3)
  Output: false     (different depths)
  ```

- **Explanation:** In the first tree, 4 hangs below 2 and 5 below 3, and both are at depth 2, so they are cousins. In the second tree, 4 and 5 have the same parent. In the third, 4 is at depth 2 and 3 at depth 1.
- **Hints:**
  - **Hint 1:** For each of the two values you need two facts: its depth and its parent node.
  - **Hint 2:** Walk the whole tree, passing down the parent and the depth. When a node holds one of the values, save those two facts for it.
  - **Hint 3:** `visit(node, parent, depth): if null: return; if node.value is valueA: save depthA, parentA; if node.value is valueB: save depthB, parentB; visit(left, node, depth + 1); visit(right, node, depth + 1)`. Then compare.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function areCousins(root, valueA, valueB) {
    // TODO: return true when the two values are at the same depth with different parents
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Count the Recursive Calls

- **Difficulty:** Intermediate
- **Concepts:** counting operations, calls on `null`, the `2n + 1` pattern
- **Problem description:** A recursive traversal calls itself on both children of every node, including the `null` children of leaves. Write a recursive walk that only **counts how many times it is called**, including the calls on `null`, and return the count. Predict the answer for a 3-node tree first, then look for a pattern in `n`: it shows why a traversal is O(n).
- **Input:** `root`: the root node, or `null`.
- **Output:** The total number of calls to your walking function.
- **Constraints:** `0 <= nodes <= 10000`. The first call (on the root, possibly `null`) counts.
- **Example:**

  ```text
  Input:  countTraversalCalls(tree [1, 2, 3])
  Output: 7
  Input:  countTraversalCalls(null)
  Output: 1
  ```

- **Explanation:** Three calls are on real nodes (1, 2, 3), and each of the four empty child slots (2 and 3 have two each) gets one call on `null`: `3 + 4 = 7`. The empty tree makes just the first call.
- **Hints:**
  - **Hint 1:** Keep a counter outside the walking function and add one at the very start of every call.
  - **Hint 2:** The walk must still stop at `null`, but the call on `null` has already been counted.
  - **Hint 3:** `calls = 0; walk(node): calls = calls + 1; if node is null: return; walk(node.left); walk(node.right)`. A tree with `n` nodes has `n + 1` empty slots.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function countTraversalCalls(root) {
    // TODO: return how many times a recursive walk is called, including calls on null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Draw the Outline

- **Difficulty:** Intermediate
- **Concepts:** general tree, preorder with depth, indentation
- **Problem description:** A table of contents, a folder listing and an organisation chart are drawn as an **outline**: one item per line, indented by two spaces per level of depth, with a parent line before its children. The tree is a general tree: each node is an object `{ name, children }`. Return the lines as an array of strings (do not print).
- **Input:** `root`: an object `{ name, children }`, where `children` is an array of such objects (possibly empty).
- **Output:** An array of strings, one per node, in preorder, each indented by `2 * depth` spaces.
- **Constraints:** `root` is never `null`. `1 <= nodes <= 10000`. Children keep their given order.
- **Example:**

  ```text
  Input:  outlineLines({ name: 'docs', children: [
            { name: 'notes', children: [] },
            { name: 'photos', children: [ { name: 'trip', children: [] } ] } ] })
  Output: ['docs', '  notes', '  photos', '    trip']
  ```

- **Explanation:** `docs` is at depth 0 (no indent). `notes` and `photos` are at depth 1 (two spaces), and `trip` is below `photos` at depth 2 (four spaces). A parent line comes before its children.
- **Hints:**
  - **Hint 1:** The line for a node depends on its depth, so pass the depth down the recursion.
  - **Hint 2:** Build the indentation with `'  '.repeat(depth)`, add the line, then visit each child with `depth + 1`.
  - **Hint 3:** `visit(node, depth): add '  ' repeated depth times + node.name; for each child of node.children: visit(child, depth + 1)`.
- **Starter code:**

  ```js
  function outlineLines(root) {
    // TODO: return the indented outline lines, one per node, parents before children
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Is the Tree Complete

- **Difficulty:** Medium
- **Concepts:** complete binary tree, level order with `null` slots, a "gap seen" flag
- **Problem description:** A binary tree is **complete** when every level is full except possibly the last, and the last level is filled from the left with no gaps (the layout heaps use, in a later topic). Return `true` if the tree is complete. Walk it in level order **including the empty child slots**: once you meet an empty slot, every slot after it must be empty too. The empty tree is complete.
- **Input:** `root`: the root node, or `null`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  isCompleteTree(tree [1, 2, 3, 4, 5, 6])
  Output: true
  Input:  isCompleteTree(tree [1, 2, 3, 4, null, 6])
  Output: false
  ```

- **Explanation:** In the first tree the last level holds 4, 5, 6, filled from the left. In the second, node 2 has no right child (a gap), yet node 3 still has a left child 6 after it.
- **Hints:**
  - **Hint 1:** Put the root in a queue, but this time also push the `null` children of real nodes.
  - **Hint 2:** Keep a flag `sawGap`. When you take a `null` from the queue, set it. When you take a real node while the flag is set, the answer is `false`.
  - **Hint 3:** `queue = [root]; while queue not empty: node = take front; if node is null: sawGap = true; else: if sawGap: return false; push node.left and node.right (even if null)`; then return `true`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isCompleteTree(root) {
    // TODO: return true when every level is full except the last, which fills from the left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Count Nodes of a Complete Tree

- **Difficulty:** Medium
- **Concepts:** complete tree, perfect subtrees, skipping work, O(log² n)
- **Problem description:** Counting every node costs O(n), but a **complete** tree allows something faster. From a node, measure the leftmost path and the rightmost path. If they have the same length, the subtree is perfect and has `2^(h+1) - 1` nodes, with no need to visit them. If not, count the node plus its two subtrees. The input is always a complete tree.
- **Input:** `root`: the root of a complete binary tree, or `null`.
- **Output:** The number of nodes.
- **Constraints:** `0 <= nodes <= 100000`. The tree is complete. The function must visit far fewer than `n` nodes on large trees.
- **Example:**

  ```text
  Input:  countCompleteTreeNodes(tree [1, 2, 3, 4, 5, 6])
  Output: 6
  Input:  countCompleteTreeNodes(tree [1])
  Output: 1
  ```

- **Explanation:** At the root of the first tree the left edge (1, 2, 4) has 2 edges but the right edge (1, 3) has 1, so count the root plus both subtrees. Node 2 has one edge on each side: a perfect tree of 3 nodes. Node 3 differs again (edges 1 and 0), so it counts itself plus node 6: `1 + 1 = 2`. Total: `1 + 3 + 2 = 6`.
- **Hints:**
  - **Hint 1:** Walk from a node down `left` links only, counting edges, and again down `right` links only.
  - **Hint 2:** If the two counts are equal, the subtree is perfect: its size is `2 ** (count + 1) - 1`.
  - **Hint 3:** `if root is null: 0; leftEdge = edges going left; rightEdge = edges going right; if equal: return 2 ** (leftEdge + 1) - 1; return 1 + count(left) + count(right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function countCompleteTreeNodes(root) {
    // TODO: count the nodes of a complete tree without visiting every node
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Diameter of a Tree

- **Difficulty:** Medium
- **Concepts:** postorder, combining heights, a best-so-far variable
- **Problem description:** The **diameter** of a tree is the number of edges on the longest path between any two nodes. The path does not have to pass through the root. At each node, the longest path that bends at that node goes down the taller left branch and the taller right branch, so its length is `leftHeight + rightHeight + 2` edges (using the edge convention, where an empty side has height `-1`). The answer is the best such value over all nodes.
- **Input:** `root`: the root node, or `null`.
- **Output:** The diameter in edges (`0` for the empty tree and for a single node).
- **Constraints:** `0 <= nodes <= 10000`.
- **Example:**

  ```text
  Input:  treeDiameter(tree [1, 2, 3, 4, 5])
  Output: 3
  Input:  treeDiameter(tree [1, 2, null, 3, 4, 5, null, null, 6])
  Output: 4
  ```

- **Explanation:** In the first tree the longest path is 4, 2, 1, 3 (three edges). In the second tree the root has only a left child; the longest path 5, 3, 2, 4, 6 bends at node 2, never touching the root, and has four edges.
- **Hints:**
  - **Hint 1:** Write a recursive height function (Problem 08). At each node it already knows both subtree heights.
  - **Hint 2:** At each node, compute the path that bends here and keep the largest in a variable outside the recursion.
  - **Hint 3:** `best = 0; height(node): if null: return -1; l = height(left); r = height(right); best = max(best, l + r + 2); return 1 + max(l, r)`; the answer is `best`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function treeDiameter(root) {
    // TODO: return the number of edges on the longest path between any two nodes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Is It a Subtree

- **Difficulty:** Medium
- **Concepts:** traversal plus same-tree, matching a whole subtree
- **Problem description:** Return `true` if the tree `sub` appears inside the tree `root` as a subtree: some node of `root`, together with **everything below it**, has exactly the same shape and values as `sub`. A match that stops early (the node matches but `root` has extra nodes below it) does not count. The empty `sub` is a subtree of any tree.
- **Input:** `root`: the root node, or `null`. `sub`: the root node of the tree to look for, or `null`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= nodes <= 2000` in each tree. Values are compared with `===`.
- **Example:**

  ```text
  Input:  isSubtreeOf(tree [3, 4, 5, 1, 2], tree [4, 1, 2])
  Output: true
  Input:  isSubtreeOf(tree [3, 4, 5, 1, 2, null, null, null, null, 0], tree [4, 1, 2])
  Output: false
  ```

- **Explanation:** In the first tree, node 4 with its children 1 and 2 is exactly `sub`. In the second tree, node 2 has an extra child 0, so the subtree at 4 is bigger than `sub` and does not match.
- **Hints:**
  - **Hint 1:** You already have a function that decides whether two trees are the same (Problem 22). Reuse the idea.
  - **Hint 2:** Visit every node of `root` and ask "is the tree starting here the same as `sub`?".
  - **Hint 3:** `if sub is null: true; search(node): if node is null: false; if same(node, sub): true; return search(node.left) or search(node.right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isSubtreeOf(root, sub) {
    // TODO: return true when some node of root, with everything below it, equals sub
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Lowest Common Ancestor of Two Values

- **Difficulty:** Medium
- **Concepts:** ancestors, postorder reasoning, a found / not-found signal
- **Problem description:** The **lowest common ancestor** (LCA) of two nodes is the deepest node that has both of them as descendants. A node counts as a descendant of itself, so if one value sits above the other, that node is the answer. This is a plain binary tree with no ordering, so you must search both sides. Return the LCA **node**.
- **Input:** `root`: the root node. `valueA`, `valueB`: two different values that both exist in the tree.
- **Output:** The lowest common ancestor node.
- **Constraints:** `2 <= nodes <= 10000`. All values in the tree are different.
- **Example:**

  ```text
  Input:  lowestCommonAncestor(tree [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 5, 1)
  Output: the node holding 3
  Input:  lowestCommonAncestor(tree [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], 5, 4)
  Output: the node holding 5
  ```

- **Explanation:** 5 and 1 are in different subtrees of 3, so 3 is their lowest shared ancestor. Node 4 is below 5, and a node counts as its own ancestor, so for 5 and 4 the answer is 5 itself.
- **Hints:**
  - **Hint 1:** Ask each subtree "do you contain either value?". A subtree can answer with a node, or with `null` for "neither".
  - **Hint 2:** If a node holds one of the values, return it at once. If **both** subtrees return something, this node is the meeting point.
  - **Hint 3:** `if null: null; if node.value is A or B: return node; l = lca(left); r = lca(right); if l and r are both not null: return node; return whichever is not null (or null)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function lowestCommonAncestor(root, valueA, valueB) {
    // TODO: return the lowest node that has both values below it (or equal to it)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Build from Preorder and Inorder

- **Difficulty:** Medium
- **Concepts:** preorder gives the root, inorder splits left from right, recursion on ranges
- **Problem description:** A tree with all-different values is determined by its preorder and inorder lists together. The **first** preorder value is the root. In the inorder list, everything left of the root belongs to the left subtree and everything right of it to the right subtree. Rebuild the tree, using a `Map` to find the root's inorder position in O(1).
- **Input:** `preorder`, `inorder`: two arrays holding the same different values.
- **Output:** The root of the rebuilt tree, or `null` for empty arrays.
- **Constraints:** `0 <= length <= 10000`. All values are different. The two lists are consistent (they come from one real tree).
- **Example:**

  ```text
  Input:  buildFromPreAndIn([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
  Output: tree [3, 9, 20, null, null, 15, 7]
  Input:  buildFromPreAndIn([1, 2, 3], [3, 2, 1])
  Output: tree [1, 2, null, 3]     (a chain going left)
  ```

- **Explanation:** 3 comes first in the preorder, so it is the root. In the inorder list, 9 is left of 3 (the left subtree) and 15, 20, 7 are right of it. The next preorder value, 9, roots the left part, and so on.
- **Hints:**
  - **Hint 1:** Keep a position `preIndex` that moves through `preorder` one value at a time: every new subtree takes the next value as its root.
  - **Hint 2:** Write `build(inLeft, inRight)` for a range of the inorder list. Take the root, find its inorder position, then build the **left** range first and the right range second (that is the order of the preorder list).
  - **Hint 3:** `build(l, r): if l > r: null; value = preorder[preIndex]; preIndex = preIndex + 1; split = position of value in inorder; node.left = build(l, split - 1); node.right = build(split + 1, r); return node`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function buildFromPreAndIn(preorder, inorder) {
    // TODO: rebuild the tree from its preorder and inorder lists
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Serialize and Deserialize

- **Difficulty:** Medium
- **Concepts:** preorder with null markers, a position that moves through the text
- **Problem description:** To save a tree in a file, turn it into text and back. `serializeTree` returns a string: the values in **preorder**, separated by commas, with `#` wherever a child is missing. `deserializeTree` reads such a string and rebuilds the tree. The `#` markers make the shape unambiguous, so no second list is needed.
- **Input:** `serializeTree(root)`: the root node of a tree of numbers, or `null`. `deserializeTree(text)`: a string made by `serializeTree`.
- **Output:** A string (for `serializeTree`); the root node, or `null` (for `deserializeTree`).
- **Constraints:** `0 <= nodes <= 10000`. Values are whole numbers (possibly negative).
- **Example:**

  ```text
  Input:  serializeTree(tree [1, 2, 3])
  Output: "1,2,#,#,3,#,#"
  Input:  serializeTree(null)
  Output: "#"
  Input:  deserializeTree("1,2,#,#,3,#,#")
  Output: tree [1, 2, 3]
  ```

- **Explanation:** Write 1, then the left subtree (`2,#,#`: node 2 followed by two missing children), then the right subtree (`3,#,#`). Reading it back, a `#` means `null`, and any number creates a node whose left and right trees are read next, in the same order.
- **Hints:**
  - **Hint 1:** For serializing, use a preorder walk that pushes `'#'` for `null` and the value as text for a node.
  - **Hint 2:** For deserializing, split the text on commas and keep a `position` that moves one token forward every time you read.
  - **Hint 3:** `build(): token = tokens[position]; position = position + 1; if token is '#': null; node = new node(Number(token)); node.left = build(); node.right = build(); return node`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function serializeTree(root) {
    // TODO: return the preorder text with '#' for missing children
  }

  function deserializeTree(text) {
    // TODO: rebuild the tree from the text made by serializeTree
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Flatten to a Right Chain

- **Difficulty:** Medium
- **Concepts:** relinking nodes in place, preorder order, a `previous` pointer
- **Problem description:** Rearrange the tree **in place** into a chain that uses only `right` links: every node's `left` is `null`, and following `right` from the root visits the nodes in the original **preorder**. Create no new nodes. The result is a linked list built from tree nodes. Return the same root.
- **Input:** `root`: the root node, or `null`.
- **Output:** The same root node, with the tree relinked into a right-only chain (`null` for the empty tree).
- **Constraints:** `0 <= nodes <= 100000`. Work in place. The tree may be very tall, so do not use recursion.
- **Example:**

  ```text
  Input:  flattenToChain(tree [1, 2, 5, 3, 4, null, 6])
  Output: tree [1, null, 2, null, 3, null, 4, null, 5, null, 6]
  Input:  flattenToChain(null)
  Output: null
  ```

- **Explanation:** The preorder of the first tree is 1, 2, 3, 4, 5, 6. After flattening, each node's right link points at the next node in that order and every left link is `null`.
- **Hints:**
  - **Hint 1:** Walk the tree in preorder with a stack (Problem 28) and remember the `previous` node you visited.
  - **Hint 2:** Each time you pop a node, first push its children, and **then** link: `previous.right = node` and `previous.left = null`.
  - **Hint 3:** `stack = [root]; previous = null; while stack not empty: node = pop; push node.right, node.left (if present); if previous exists: previous.left = null; previous.right = node; previous = node`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function flattenToChain(root) {
    // TODO: relink the nodes into a chain of right links in preorder; return the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Maximum Path Sum

- **Difficulty:** Medium
- **Concepts:** best downward gain, bending at a node, ignoring negative branches
- **Problem description:** A **path** is a sequence of nodes where each neighbouring pair is a parent and its child, using each node at most once. It may start and end at **any** nodes and need not pass through the root, so it can go up and then down. Return the largest sum over all non-empty paths. Values may be negative, so a negative branch is better left out: the best path bending at a node takes the node plus the best non-negative gain from each side.
- **Input:** `root`: the root node of a non-empty tree of numbers.
- **Output:** The maximum path sum.
- **Constraints:** `1 <= nodes <= 10000`. Values are whole numbers between `-1000` and `1000`.
- **Example:**

  ```text
  Input:  maxPathSum(tree [-10, 9, 20, null, null, 15, 7])
  Output: 42     (15 + 20 + 7)
  Input:  maxPathSum(tree [-3])
  Output: -3
  ```

- **Explanation:** In the first tree the best path goes 15, 20, 7: it bends at 20 and never touches the root (-10). In the second, the only possible path is the single node.
- **Hints:**
  - **Hint 1:** Define the **gain** of a node as the best sum of a path that starts at the node and only goes down.
  - **Hint 2:** The gain from a child is only worth taking if it is positive, so use `Math.max(0, gain)`. A path bending at this node adds this value and both useful gains.
  - **Hint 3:** `gain(node): if null: 0; l = max(0, gain(left)); r = max(0, gain(right)); best = max(best, node.value + l + r); return node.value + max(l, r)`. Start `best` at `-Infinity`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function maxPathSum(root) {
    // TODO: return the largest sum of any path through parent-child links
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a Binary Tree Class

- **Difficulty:** Medium
- **Concepts:** a class that owns a tree, level-order insertion, keeping a count
- **Problem description:** Complete a `BinaryTree` class that stores a tree. `add(value)` puts a new node in the first free position in **level order** (the first node missing a left child, or else a right child), so the tree fills level by level without gaps. `size()` must be O(1): keep a count that `add` updates. `height()` is the height in edges, `contains(value)` tells whether a value is stored, and `toLevelOrder()` returns the values level by level.
- **Input:** `add(value)`: any value. `contains(value)`: the value to look for.
- **Output:** `add` returns nothing; `size()` a number; `height()` a number (`-1` when empty); `contains` a boolean; `toLevelOrder()` an array (empty when the tree is empty).
- **Constraints:** At most 10000 values are added. Duplicates are allowed.
- **Example:**

  ```text
  const tree = new BinaryTree();
  tree.add(1); tree.add(2); tree.add(3); tree.add(4);
  tree.size()          -> 4
  tree.height()        -> 2
  tree.contains(3)     -> true
  tree.toLevelOrder()  -> [1, 2, 3, 4]
  new BinaryTree().height() -> -1
  ```

- **Explanation:** 1 becomes the root, 2 its left child, 3 its right child, and 4 the left child of 2, the first free spot found in level order. The longest path (1, 2, 4) has two edges.
- **Hints:**
  - **Hint 1:** The class needs `this.root` and `this.count`, both set in the constructor (already written).
  - **Hint 2:** For `add`, scan in level order with a queue. The first node with an empty `left` or `right` slot receives the new node.
  - **Hint 3:** `add: create the node; count = count + 1; if root is null: root = node; else queue = [root]; take nodes in order: if left is empty: attach there and stop; if right is empty: attach and stop; otherwise queue both children`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  class BinaryTree {
    constructor() {
      this.root = null;
      this.count = 0;
    }

    add(value) {
      // TODO: attach a new node at the first free position in level order
    }

    size() {
      // TODO: return the number of values stored, in O(1)
    }

    height() {
      // TODO: return the height in edges (-1 when empty)
    }

    contains(value) {
      // TODO: return true when some node holds value
    }

    toLevelOrder() {
      // TODO: return the values level by level
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can create nodes, connect them with `left` and `right`, and say what every arrow points at. (Problems 1-4)
- [ ] I can write the recursive skeleton with a base answer and a combine step for size, sum, leaves, height and largest value. (Problems 5-8, 12)
- [ ] I can write preorder, inorder and postorder recursively and say where the visit line goes. (Problems 9-11)
- [ ] I can pass information down the recursion (depth, a running path, a remaining sum). (Problems 15, 16, 24, 25)
- [ ] I can mirror a tree, compare two trees and test a tree for symmetry. (Problems 21-23)
- [ ] I can traverse level by level with a queue and take a level-size snapshot. (Problems 26, 27, 34, 41)
- [ ] I can write preorder, inorder and postorder with an explicit stack, even for a very tall tree. (Problems 28, 29, 33)
- [ ] I can build a tree from an index array, a level-order array and a preorder plus inorder pair. (Problems 31, 32, 46)
- [ ] I can recognise full, perfect and complete trees and use `2^(h+1) - 1`. (Problems 20, 35, 36, 41, 42)
- [ ] I can combine heights and counts in postorder for the diameter and for path sums. (Problems 36, 43, 49)
- [ ] I can carry a parent and a depth down a recursion and use them to answer questions about relatives. (Problems 16, 38, 45)
- [ ] I can search a tree for a path, a subtree or a common ancestor. (Problems 24, 25, 44, 45)
- [ ] I can write a tree to text and back, relink nodes in place and design a small tree class. (Problems 47, 48, 50)
- [ ] I can state the time and the auxiliary space of a tree algorithm in terms of `n`, `h` and `w`. (Problems 39, 42)

## Solutions and Explanations

### Solution 01: Link a Root and Two Children

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function makeSmallTree(rootValue, leftValue, rightValue) {
  const rootNode = new TreeNode(rootValue);
  const leftNode = new TreeNode(leftValue);
  const rightNode = new TreeNode(rightValue);
  rootNode.left = leftNode;
  rootNode.right = rightNode;
  return rootNode;
}

const tree = makeSmallTree(1, 2, 3);
assert.equal(tree.value, 1);
assert.equal(tree.left.value, 2);
assert.equal(tree.right.value, 3);
assert.equal(tree.left.left, null); // the children are leaves
assert.equal(tree.right.right, null);

const same = makeSmallTree('a', 'a', 'a');
assert.notEqual(same.left, same.right); // three separate nodes even though the values are equal
assert.equal(makeSmallTree(0, 0, 0).right.value, 0); // additional test: falsy values are stored normally
console.log('Solution 01: all tests passed');
```

**Approach:** Each `new TreeNode(...)` makes a separate node whose `left` and `right` are `null`. Two assignments store references to the children in the root, so following `left` or `right` from the root reaches them. We return the root because the root is the only handle on the tree.

**Dry run:** `makeSmallTree(1, 2, 3)`:

| After | `rootNode.left` | `rootNode.right` | children's slots |
|---|---|---|---|
| three `new TreeNode` lines | null | null | all null |
| `rootNode.left = leftNode` | node 2 | null | all null |
| `rootNode.right = rightNode` | node 2 | node 3 | all null |

The caller receives node 1.

**Time complexity:** O(1). A fixed number of steps.

**Space complexity:** O(1) auxiliary. The three nodes are the output.

**Edge cases:** Equal values still give separate nodes, and falsy values such as `0` are stored normally.

**Additional test:** `makeSmallTree(0, 0, 0).right.value` is `0` (asserted above).

### Solution 02: Is It a Leaf

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isLeafNode(node) {
  return node.left === null && node.right === null;
}

assert.equal(isLeafNode(new TreeNode(5)), true);
assert.equal(isLeafNode(new TreeNode(1, null, new TreeNode(2))), false); // only a right child
assert.equal(isLeafNode(new TreeNode(1, new TreeNode(2), null)), false); // only a left child
assert.equal(isLeafNode(new TreeNode(1, new TreeNode(2), new TreeNode(3))), false);
assert.equal(isLeafNode(new TreeNode(0)), true); // additional test: the value does not matter
console.log('Solution 02: all tests passed');
```

**Approach:** A leaf has an empty `left` slot **and** an empty `right` slot. The `&&` makes the answer `true` only when both tests pass; one child on either side is enough to make it `false`. The expression already is a boolean, so we return it directly.

**Dry run:**

| Call | `node.left === null` | `node.right === null` | Returned |
|---|---|---|---|
| node 5, no children | true | true | `true` |
| node 1, right child 2 | true | false | `false` |
| node 1, left child 2 | false | (not checked) | `false` |

In the last row `&&` stops at the first `false`.

**Time complexity:** O(1). Two comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A node with a falsy value such as `0` is still a leaf if it has no children. The function does not accept `null`, as promised in the constraints.

**Additional test:** `isLeafNode(new TreeNode(0))` is `true` (asserted above).

### Solution 03: Count the Children

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function countChildren(node) {
  let count = 0;
  if (node.left !== null) {
    count += 1;
  }
  if (node.right !== null) {
    count += 1;
  }
  return count;
}

assert.equal(countChildren(new TreeNode(1)), 0);
assert.equal(countChildren(new TreeNode(1, null, new TreeNode(2))), 1);
assert.equal(countChildren(new TreeNode(1, new TreeNode(2), null)), 1); // a lone left child counts too
assert.equal(countChildren(new TreeNode(1, new TreeNode(2), new TreeNode(3))), 2);
const deep = new TreeNode(1, new TreeNode(2, new TreeNode(3)), null);
assert.equal(countChildren(deep), 1); // additional test: grandchildren are not counted
console.log('Solution 03: all tests passed');
```

**Approach:** Start a tally at `0` and add one for each slot that holds a node. The two `if` statements are separate (not `else if`), because both slots may be filled. Only this node's two slots are examined, so grandchildren never count.

**Dry run:** `countChildren` on a node with only a right child:

| Step | `node.left` | `node.right` | `count` |
|---|---|---|---|
| start | null | node | 0 |
| after left check (`null !== null` is false) | null | node | 0 |
| after right check (`node !== null` is true) | null | node | 1 |

**Time complexity:** O(1). Two comparisons.

**Space complexity:** O(1) auxiliary. One variable.

**Edge cases:** Leaf gives `0`; a lone child on either side gives `1`; two children give `2`.

**Additional test:** A node with one child that has its own child still gives `1` (asserted above).

### Solution 04: Follow the Left Edge

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function leftEdgeValues(root) {
  const values = [];
  let current = root;
  while (current !== null) {
    values.push(current.value);
    current = current.left;
  }
  return values;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(leftEdgeValues(buildTree([1, 2, 3, 4, 5])), [1, 2, 4]);
assert.deepEqual(leftEdgeValues(buildTree([1, null, 3])), [1]); // no left child at the root
assert.deepEqual(leftEdgeValues(null), []); // empty tree
assert.deepEqual(leftEdgeValues(buildTree([7])), [7]); // additional test: a single node
console.log('Solution 04: all tests passed');
```

**Approach:** This is the list-walking loop with a different arrow. `current` starts at the root, and each pass records the value and moves to `current.left`. When `current` becomes `null` there is no further left child, and the loop stops. Because the test is `current !== null`, the empty tree needs no special case.

**Dry run:** tree `[1, 2, 3, 4, 5]`:

| Step | `current` | `values` after |
|---|---|---|
| setup | node 1 | `[]` |
| pass 1 | node 1, then moves to node 2 | `[1]` |
| pass 2 | node 2, then moves to node 4 | `[1, 2]` |
| pass 3 | node 4, then moves to `null` | `[1, 2, 4]` |
| check | `null` | return |

**Time complexity:** O(h), where `h` is the height: at most one step per level (never more than `n`).

**Space complexity:** O(1) auxiliary besides the output array.

**Edge cases:** Empty tree gives `[]`; a root without a left child gives just the root; right children are never followed.

**Additional test:** `leftEdgeValues(buildTree([7]))` is `[7]` (asserted above).

### Solution 05: Count Every Node

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function countAllNodes(root) {
  if (root === null) {
    return 0;
  }
  return 1 + countAllNodes(root.left) + countAllNodes(root.right);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(countAllNodes(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), 7);
assert.equal(countAllNodes(null), 0);
assert.equal(countAllNodes(buildTree([9])), 1); // a single node
assert.equal(countAllNodes(buildTree([1, 2, null, 3, null, 4])), 4); // additional test: a chain
console.log('Solution 05: all tests passed');
```

**Approach:** The empty tree has no nodes, so `null` returns `0`. For any other tree, trust the function on the two subtrees and add the root itself. Every node is counted exactly once, by the call made on it.

**Dry run:** tree `[1, 2, 3]` (a root with two leaves):

| Call | Left answer | Right answer | Returns |
|---|---|---|---|
| `countAllNodes(node 2)` | 0 (from `null`) | 0 (from `null`) | `1 + 0 + 0 = 1` |
| `countAllNodes(node 3)` | 0 | 0 | 1 |
| `countAllNodes(node 1)` | 1 | 1 | `1 + 1 + 1 = 3` |

**Time complexity:** O(n), where `n` is the number of nodes: each node (and each `null` below it) gets exactly one call.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height; O(log n) for a balanced tree and O(n) for a chain.

**Edge cases:** Empty tree gives `0`; a single node gives `1`; a chain is counted correctly but needs `n` waiting calls.

**Additional test:** The chain `1 -> 2 -> 3 -> 4` gives `4` (asserted above).

### Solution 06: Add Up the Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function totalOfValues(root) {
  if (root === null) {
    return 0;
  }
  return root.value + totalOfValues(root.left) + totalOfValues(root.right);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(totalOfValues(buildTree([5, 2, -1, 4])), 10);
assert.equal(totalOfValues(null), 0);
assert.equal(totalOfValues(buildTree([-7])), -7); // a single negative node
assert.equal(totalOfValues(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), 28); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** The same recursion as counting nodes, with `root.value` instead of `1`. An empty tree contributes `0`, which leaves any sum unchanged, so the base case is the right starting amount. Each value is added exactly once, by the call made on its own node.

**Dry run:** tree `[5, 2, -1, 4]` (5 has children 2 and -1; 2 has left child 4):

| Call | Left answer | Right answer | Returns |
|---|---|---|---|
| `totalOfValues(node 4)` | 0 | 0 | `4 + 0 + 0 = 4` |
| `totalOfValues(node 2)` | 4 | 0 (`null`) | `2 + 4 + 0 = 6` |
| `totalOfValues(node -1)` | 0 | 0 | `-1` |
| `totalOfValues(node 5)` | 6 | -1 | `5 + 6 + (-1) = 10` |

**Time complexity:** O(n), where `n` is the number of nodes: one call per node and per `null` below it.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height.

**Edge cases:** Empty tree gives `0`; negative values are added normally.

**Additional test:** The seven-node sample tree sums to `28` (asserted above).

### Solution 07: Count the Leaves

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function numberOfLeaves(root) {
  if (root === null) {
    return 0;
  }
  if (root.left === null && root.right === null) {
    return 1;
  }
  return numberOfLeaves(root.left) + numberOfLeaves(root.right);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(numberOfLeaves(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), 3);
assert.equal(numberOfLeaves(buildTree([8])), 1);
assert.equal(numberOfLeaves(null), 0);
assert.equal(numberOfLeaves(buildTree([1, 2, null, 3])), 1); // additional test: a chain has exactly one leaf
console.log('Solution 07: all tests passed');
```

**Approach:** Two stopping rules. `null` has no leaves (`0`). A node with two `null` children is a leaf (`1`), and we return at once; without this rule the leaf would fall through to `0 + 0`. Any other node is not a leaf itself, so its answer is the leaves on the left plus the leaves on the right.

**Dry run:** tree `[1, 2, 3, 4]` (4 is the left child of 2):

| Call | Is it `null`? | Is it a leaf? | Returns |
|---|---|---|---|
| `numberOfLeaves(node 1)` | no | no (has children) | waits for the two calls below |
| `numberOfLeaves(node 2)` | no | no (has left child 4) | waits |
| `numberOfLeaves(node 4)` | no | yes | `1` |
| `numberOfLeaves(null)` (2's right) | yes | | `0` |
| node 2 finishes | | | `1 + 0 = 1` |
| `numberOfLeaves(node 3)` | no | yes | `1` |
| node 1 finishes | | | `1 + 1 = 2` |

**Time complexity:** O(n): every node is visited once.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty tree gives `0`; a single node gives `1`; a node with one child is **not** a leaf.

**Additional test:** The chain `1 -> 2 -> 3` has one leaf (asserted above).

### Solution 08: Height of a Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function heightInEdges(root) {
  if (root === null) {
    return -1;
  }
  return 1 + Math.max(heightInEdges(root.left), heightInEdges(root.right));
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(heightInEdges(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), 3);
assert.equal(heightInEdges(buildTree([8])), 0);
assert.equal(heightInEdges(null), -1);
assert.equal(heightInEdges(buildTree([1, null, 2, null, 3, null, 4])), 3); // additional test: a chain of 4 nodes
console.log('Solution 08: all tests passed');
```

**Approach:** The height of a node is one more than the height of its taller child, because the longest path goes down one edge and then follows the taller side. Returning `-1` for `null` makes the formula give `0` for a leaf: `1 + max(-1, -1) = 0`. If the base case were `0`, every height would be one too large.

**Dry run:** tree `[1, 2, 3, 4]`:

| Call | Left height | Right height | Returns |
|---|---|---|---|
| `heightInEdges(node 4)` | -1 | -1 | `1 + max(-1, -1) = 0` |
| `heightInEdges(node 2)` | 0 | -1 (`null`) | `1 + max(0, -1) = 1` |
| `heightInEdges(node 3)` | -1 | -1 | 0 |
| `heightInEdges(node 1)` | 1 | 0 | `1 + max(1, 0) = 2` |

**Time complexity:** O(n): each node is visited once.

**Space complexity:** O(h) auxiliary for the call stack, which is O(log n) for a balanced tree and O(n) for a chain.

**Edge cases:** Empty tree gives `-1`; a single node gives `0`; a chain of `k` nodes gives `k - 1`.

**Additional test:** The right-leaning chain of four nodes has height `3` (asserted above).

### Solution 09: Preorder Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function preorderList(root) {
  const values = [];
  function visit(node) {
    if (node === null) {
      return;
    }
    values.push(node.value); // the node first ...
    visit(node.left); // ... then everything on the left ...
    visit(node.right); // ... then everything on the right
  }
  visit(root);
  return values;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(preorderList(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), [1, 2, 4, 5, 7, 3, 6]);
assert.deepEqual(preorderList(null), []);
assert.deepEqual(preorderList(buildTree([9])), [9]); // a single node
assert.deepEqual(preorderList(buildTree(['b', 'a', 'c'])), ['b', 'a', 'c']); // additional test: strings
console.log('Solution 09: all tests passed');
```

**Approach:** `values` is created once, and the inner function `visit` adds to it, so all calls share one array. `visit` stops at `null`. Otherwise it records the node **before** calling itself on the left subtree and then on the right subtree, which is exactly "node, left, right".

**Dry run:** tree `[1, 2, 3]`:

| Step | Call | Action | `values` |
|---|---|---|---|
| 1 | `visit(node 1)` | push 1 | `[1]` |
| 2 | `visit(node 2)` | push 2 | `[1, 2]` |
| 3 | `visit(null)` twice (2's children) | return at once | `[1, 2]` |
| 4 | `visit(node 3)` | push 3 | `[1, 2, 3]` |
| 5 | `visit(null)` twice (3's children) | return at once | `[1, 2, 3]` |

**Time complexity:** O(n): one call per node plus one per `null` child.

**Space complexity:** O(h) auxiliary for the call stack, plus the O(n) output array.

**Edge cases:** Empty tree gives `[]`; a single node gives a one-item array.

**Additional test:** A tree of strings `['b', 'a', 'c']` gives `['b', 'a', 'c']` (asserted above).

### Solution 10: Postorder Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function postorderList(root) {
  const values = [];
  function visit(node) {
    if (node === null) {
      return;
    }
    visit(node.left); // everything on the left ...
    visit(node.right); // ... then everything on the right ...
    values.push(node.value); // ... and the node last
  }
  visit(root);
  return values;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(postorderList(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), [4, 7, 5, 2, 6, 3, 1]);
assert.deepEqual(postorderList(buildTree([4])), [4]);
assert.deepEqual(postorderList(null), []); // empty tree
assert.deepEqual(postorderList(buildTree([2, 1, 3])), [1, 3, 2]); // additional test: root last
console.log('Solution 10: all tests passed');
```

**Approach:** The same function as Problem 09 with one line moved. Because the `push` comes after both recursive calls, a node is recorded only when everything below it is already recorded. The root is therefore always the last value.

**Dry run:** tree `[2, 1, 3]` (root 2 with leaves 1 and 3):

| Step | Call | Action | `values` |
|---|---|---|---|
| 1 | `visit(node 2)` | goes to its left child first | `[]` |
| 2 | `visit(node 1)` | both children `null`, then push 1 | `[1]` |
| 3 | `visit(node 3)` | both children `null`, then push 3 | `[1, 3]` |
| 4 | back in `visit(node 2)` | both subtrees done, push 2 | `[1, 3, 2]` |

**Time complexity:** O(n): every node is visited once.

**Space complexity:** O(h) auxiliary for the call stack, plus the O(n) output array.

**Edge cases:** Empty tree gives `[]`; a single node gives that node; the root is always last.

**Additional test:** `[2, 1, 3]` gives `[1, 3, 2]` (asserted above).

### Solution 11: Inorder Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function inorderList(root) {
  const values = [];
  function visit(node) {
    if (node === null) {
      return;
    }
    visit(node.left); // everything on the left ...
    values.push(node.value); // ... then the node ...
    visit(node.right); // ... then everything on the right
  }
  visit(root);
  return values;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(inorderList(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), [4, 2, 7, 5, 1, 3, 6]);
assert.deepEqual(inorderList(buildTree([1, 2, 3])), [2, 1, 3]); // not sorted: a plain tree has no ordering rule
assert.deepEqual(inorderList(null), []); // empty tree
assert.deepEqual(inorderList(buildTree([5, null, 8])), [5, 8]); // additional test: only a right child
console.log('Solution 11: all tests passed');
```

**Approach:** The same function as Problems 09 and 10 with the `push` between the two calls. A node is recorded after its whole left subtree and before its right subtree, which reads the picture from left to right.

**Dry run:** tree `[1, 2, 3]`:

| Step | Call | Action | `values` |
|---|---|---|---|
| 1 | `visit(node 1)` | go left first | `[]` |
| 2 | `visit(node 2)` | both children `null`, push 2 | `[2]` |
| 3 | back in `visit(node 1)` | left done, push 1 | `[2, 1]` |
| 4 | `visit(node 3)` | both children `null`, push 3 | `[2, 1, 3]` |

**Time complexity:** O(n): one call per node plus one per `null` child.

**Space complexity:** O(h) auxiliary for the call stack, plus the O(n) output array.

**Edge cases:** Empty tree gives `[]`; a node with only a right child records the node first because its left is empty.

**Additional test:** `[5, null, 8]` gives `[5, 8]` (asserted above).

### Solution 12: Largest Value in a Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function largestValue(root) {
  if (root === null) {
    return null;
  }
  function highest(node) {
    if (node === null) {
      return -Infinity; // loses every comparison, so an empty side never wins
    }
    return Math.max(node.value, highest(node.left), highest(node.right));
  }
  return highest(root);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(largestValue(buildTree([3, 9, -2])), 9);
assert.equal(largestValue(buildTree([-5, -2, -9])), -2); // all negative: 0 would be wrong
assert.equal(largestValue(null), null);
assert.equal(largestValue(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), 7); // additional test: deepest
console.log('Solution 12: all tests passed');
```

**Approach:** The largest value in a tree is the largest of this node's value and the largest values of its two subtrees. An empty subtree must not influence the answer, so it returns `-Infinity`, which is smaller than every real number. The outer function handles the empty tree separately, because the caller asked for `null` there.

**Dry run:** tree `[-5, -2, -9]`:

| Call | Left | Right | Returns |
|---|---|---|---|
| `highest(node -2)` | `-Infinity` | `-Infinity` | `max(-2, -Inf, -Inf) = -2` |
| `highest(node -9)` | `-Infinity` | `-Infinity` | `-9` |
| `highest(node -5)` | -2 | -9 | `max(-5, -2, -9) = -2` |

**Time complexity:** O(n): every node is looked at once.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty tree gives `null`; all-negative values work because the empty answer is `-Infinity`, not `0`.

**Additional test:** The deepest node (7 in the sample tree) can be the answer (asserted above).

### Solution 13: Is This Value in the Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function containsValue(root, target) {
  if (root === null) {
    return false;
  }
  if (root.value === target) {
    return true;
  }
  return containsValue(root.left, target) || containsValue(root.right, target);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

const sample = buildTree([1, 2, 3, 4, 5]);
assert.equal(containsValue(sample, 5), true);
assert.equal(containsValue(sample, 9), false);
assert.equal(containsValue(null, 1), false);
assert.equal(containsValue(buildTree([0, 1]), 0), true); // additional test: 0 is a real value
console.log('Solution 13: all tests passed');
```

**Approach:** There are three cases. The empty tree contains nothing. A node holding `target` answers `true` immediately. Otherwise the value could be in either subtree, so we ask both and combine with `||`. Because `||` stops at the first `true`, the right subtree is not even searched when the left already found the value.

**Dry run:** `containsValue([1, 2, 3, 4, 5], 5)` (preorder order of discovery):

| Call | Is it `null`? | Equals 5? | Returns |
|---|---|---|---|
| node 1 | no | no | asks the left subtree |
| node 2 | no | no | asks the left subtree |
| node 4 | no | no | its two `null` children give `false`, so `false` |
| node 5 (2's right) | no | yes | `true` |
| node 2 finishes | | | `false || true` is `true` |
| node 1 finishes | | | `true` (node 3 is never visited) |

**Time complexity:** O(n) in the worst case (value missing), where `n` is the number of nodes; less when found early.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty tree gives `false`; the target can be the root; falsy values such as `0` are found because we compare with `===`, not truthiness.

**Additional test:** `containsValue(buildTree([0, 1]), 0)` is `true` (asserted above).

### Solution 14: Count Nodes with Two Children

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function countTwoChildNodes(root) {
  if (root === null) {
    return 0;
  }
  const here = root.left !== null && root.right !== null ? 1 : 0;
  return here + countTwoChildNodes(root.left) + countTwoChildNodes(root.right);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(countTwoChildNodes(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), 2);
assert.equal(countTwoChildNodes(buildTree([1, 2, null, 3])), 0); // a chain
assert.equal(countTwoChildNodes(null), 0);
assert.equal(countTwoChildNodes(buildTree([1, 2, 3, 4, 5, 6, 7])), 3); // additional test: a perfect tree
console.log('Solution 14: all tests passed');
```

**Approach:** Each node contributes `1` if both children exist and `0` otherwise; the total is that contribution plus the totals of the two subtrees. The `null` base case returns `0`, so a missing subtree adds nothing. In a perfect tree every internal node qualifies, so the seven-node perfect tree gives `3`.

**Dry run:** tree `[1, 2, 3, 4, 5]`:

| Call | Both children? | Left | Right | Returns |
|---|---|---|---|---|
| node 4 | no (leaf) | 0 | 0 | 0 |
| node 5 | no (leaf) | 0 | 0 | 0 |
| node 2 | yes (4 and 5) | 0 | 0 | `1 + 0 + 0 = 1` |
| node 3 | no (leaf) | 0 | 0 | 0 |
| node 1 | yes (2 and 3) | 1 | 0 | `1 + 1 + 0 = 2` |

**Time complexity:** O(n): every node is checked once.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty tree and single node give `0`; a node with one child never counts, even if that child has two of its own.

**Additional test:** The perfect tree `[1, 2, 3, 4, 5, 6, 7]` gives `3` (asserted above).

### Solution 15: Count Nodes at a Depth

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function countAtDepth(root, depth) {
  if (root === null) {
    return 0;
  }
  if (depth === 0) {
    return 1; // we have walked down exactly `depth` steps
  }
  return countAtDepth(root.left, depth - 1) + countAtDepth(root.right, depth - 1);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

const sample = buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7]);
assert.equal(countAtDepth(sample, 2), 3);
assert.equal(countAtDepth(sample, 4), 0);
assert.equal(countAtDepth(sample, 0), 1); // the root alone
assert.equal(countAtDepth(sample, 3), 1); // additional test: only node 7
assert.equal(countAtDepth(null, 0), 0); // empty tree
console.log('Solution 15: all tests passed');
```

**Approach:** The `depth` parameter is the number of steps still to go. Each step down passes `depth - 1` to both children. When it reaches `0` we are exactly at the requested level, so that node counts as `1` and we stop. A `null` on the way means the tree is not that deep on that side, which contributes `0`.

**Dry run:** `countAtDepth([1, 2, 3, 4, 5], 2)`:

| Call | `depth` | Result |
|---|---|---|
| node 1 | 2 | adds the answers of node 2 and node 3 (each with `depth` 1) |
| node 2 | 1 | adds node 4 and node 5 (each with `depth` 0) |
| node 4 | 0 | `1` |
| node 5 | 0 | `1` |
| node 3 | 1 | its children are `null`, so `0 + 0` |
| node 1 finishes | | `(1 + 1) + 0 = 2` |

**Time complexity:** O(n) in the worst case: nodes above the requested depth are visited, which can be most of the tree.

**Space complexity:** O(h) auxiliary for the call stack, but never deeper than `depth + 1` calls.

**Edge cases:** Depth `0` gives `1` for a non-empty tree; a depth beyond the height gives `0`; the empty tree gives `0`.

**Additional test:** Depth `3` of the sample tree is just node 7, so `1` (asserted above).

### Solution 16: Find the Depth of a Value

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function depthOfValue(root, target) {
  function search(node, depth) {
    if (node === null) {
      return -1; // not found on this side
    }
    if (node.value === target) {
      return depth;
    }
    const inLeft = search(node.left, depth + 1);
    if (inLeft !== -1) {
      return inLeft; // found on the left: no need to look right
    }
    return search(node.right, depth + 1);
  }
  return search(root, 0);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

const sample = buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7]);
assert.equal(depthOfValue(sample, 7), 3);
assert.equal(depthOfValue(sample, 99), -1);
assert.equal(depthOfValue(sample, 1), 0); // the root has depth 0
assert.equal(depthOfValue(sample, 6), 2); // additional test: found in the right subtree
assert.equal(depthOfValue(null, 1), -1); // empty tree
console.log('Solution 16: all tests passed');
```

**Approach:** The inner function `search` is told the depth of the node it stands on, and passes `depth + 1` to its children. The root starts at `0`. `-1` means "not here", so we search the left subtree first and only look right if the left said `-1`. Because depths are never negative, `-1` cannot be confused with a real answer.

**Dry run:** `depthOfValue([1, 2, 3, 4, 5], 5)`:

| Call | `depth` | Result |
|---|---|---|
| `search(node 1, 0)` | 0 | not 5, search left |
| `search(node 2, 1)` | 1 | not 5, search left |
| `search(node 4, 2)` | 2 | not 5; both children `null` give `-1`, so `-1` |
| `search(node 5, 2)` | 2 | equals 5, return `2` |
| node 2 returns | | the right call gave `2` |
| node 1 returns | | `2` (node 3 is never visited) |

**Time complexity:** O(n) in the worst case (value missing), where `n` is the number of nodes.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Missing value gives `-1`; the root gives `0`; the empty tree gives `-1`.

**Additional test:** Node 6 in the right subtree is at depth `2` (asserted above).

### Solution 17: Fix the Tree Crash

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

// The broken version from the problem, kept here to show the crash.
function brokenSumOfSquares(root) {
  return root.value * root.value + brokenSumOfSquares(root.left) + brokenSumOfSquares(root.right);
}

function sumOfSquares(root) {
  if (root === null) {
    return 0; // the missing line: an empty tree adds nothing
  }
  return root.value * root.value + sumOfSquares(root.left) + sumOfSquares(root.right);
}

const tree = new TreeNode(1, new TreeNode(2), new TreeNode(3));
assert.throws(() => brokenSumOfSquares(tree), TypeError); // the leaf 2 recurses on null
assert.equal(sumOfSquares(tree), 14);
assert.equal(sumOfSquares(null), 0);
assert.equal(sumOfSquares(new TreeNode(-2, new TreeNode(3), null)), 13); // additional test: negatives
console.log('Solution 17: all tests passed');
```

**Approach:** Every leaf has two `null` children, and the broken function calls itself on them. The call on `null` immediately evaluates `root.value`, which is `null.value`, and throws a `TypeError`. A recursive function must say what it returns for the empty tree **before** it touches the node. The fix is the base case `if (root === null) { return 0; }`: an empty tree adds `0` to a sum.

**Dry run:** `sumOfSquares([1, 2, 3])` after the fix:

| Call | Is `root` `null`? | Returns |
|---|---|---|
| node 2's left (`null`) | yes | `0` |
| node 2's right (`null`) | yes | `0` |
| node 2 | no | `4 + 0 + 0 = 4` |
| node 3 | no | `9` |
| node 1 | no | `1 + 4 + 9 = 14` |

**Time complexity:** O(n): one call per node plus one per `null` child.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** The empty tree gives `0`; squares of negative values are positive.

**Additional test:** `-2` and `3` give `4 + 9 = 13` (asserted above).

### Solution 18: Collect the Leaf Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function leafValuesLeftToRight(root) {
  const leaves = [];
  function visit(node) {
    if (node === null) {
      return;
    }
    if (node.left === null && node.right === null) {
      leaves.push(node.value); // a leaf: record it and stop
      return;
    }
    visit(node.left); // left before right gives left-to-right order
    visit(node.right);
  }
  visit(root);
  return leaves;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(leafValuesLeftToRight(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), [4, 7, 6]);
assert.deepEqual(leafValuesLeftToRight(buildTree([9])), [9]);
assert.deepEqual(leafValuesLeftToRight(null), []);
assert.deepEqual(leafValuesLeftToRight(buildTree([1, 2, null, 3])), [3]); // additional test: a chain
console.log('Solution 18: all tests passed');
```

**Approach:** One shared array collects the answer. The inner function ignores `null`, records a node that has no children, and for every other node continues into the left subtree and then the right subtree. Visiting left before right is what makes the result run from left to right.

**Dry run:** tree `[1, 2, 3, 4]`:

| Step | Call | Action | `leaves` |
|---|---|---|---|
| 1 | `visit(node 1)` | has children, go left | `[]` |
| 2 | `visit(node 2)` | has a child, go left | `[]` |
| 3 | `visit(node 4)` | leaf, record | `[4]` |
| 4 | `visit(null)` (2's right) | return | `[4]` |
| 5 | `visit(node 3)` | leaf, record | `[4, 3]` |

**Time complexity:** O(n): every node is visited once.

**Space complexity:** O(h) auxiliary for the call stack, plus the output array.

**Edge cases:** Empty tree gives `[]`; a single node returns itself; a chain has only one leaf.

**Additional test:** The chain `1 -> 2 -> 3` returns `[3]` (asserted above).

### Solution 19: Is It a Chain

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isStraightChain(root) {
  let current = root;
  while (current !== null) {
    if (current.left !== null && current.right !== null) {
      return false; // the path splits here
    }
    current = current.left !== null ? current.left : current.right;
  }
  return true;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(isStraightChain(buildTree([1, 2, null, 3])), true);
assert.equal(isStraightChain(buildTree([1, null, 2, 3])), true); // turns from right to left
assert.equal(isStraightChain(buildTree([1, 2, 3])), false);
assert.equal(isStraightChain(null), true);
let tall = null;
for (let value = 0; value < 100000; value += 1) {
  tall = new TreeNode(value, tall, null);
}
assert.equal(isStraightChain(tall), true); // additional test: a loop copes with 100,000 levels
console.log('Solution 19: all tests passed');
```

**Approach:** Walk down from the root. At each node, two children mean the tree splits, so the answer is `false`. Otherwise move to the child that exists: the left child if there is one, else the right child (which is `null` at the end of the chain). Reaching `null` without ever seeing two children means it is a chain. A loop is used rather than recursion, so a very tall chain is safe.

**Dry run:** tree `[1, null, 2, 3]` (1 goes right to 2, 2 goes left to 3):

| Step | `current` | Two children? | Next `current` |
|---|---|---|---|
| 1 | node 1 | no (only right) | node 2 |
| 2 | node 2 | no (only left) | node 3 |
| 3 | node 3 | no (leaf) | `null` (its right) |
| end | `null` | | return `true` |

**Time complexity:** O(n) in the worst case, one step per node.

**Space complexity:** O(1) auxiliary: a single `current` variable.

**Edge cases:** Empty tree and single node are chains; the chain may switch between left and right children.

**Additional test:** A 100,000-node chain is accepted without any stack problem (asserted above).

### Solution 20: Perfect Tree Counts

```js
const assert = require('node:assert/strict');

function perfectTreeCounts(height) {
  let nodes = 0;
  let levelSize = 1; // level 0 holds the root alone
  for (let level = 0; level <= height; level += 1) {
    nodes += levelSize;
    levelSize *= 2; // each level has twice as many nodes as the one above
  }
  const leaves = levelSize / 2; // the size of the last level, before the final doubling
  return { nodes: nodes, leaves: leaves, internal: nodes - leaves };
}

// Check the formula against real perfect trees.
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function buildPerfect(treeHeight) {
  if (treeHeight < 0) {
    return null;
  }
  return new TreeNode(0, buildPerfect(treeHeight - 1), buildPerfect(treeHeight - 1));
}

function countNodes(node) {
  return node === null ? 0 : 1 + countNodes(node.left) + countNodes(node.right);
}

assert.deepEqual(perfectTreeCounts(3), { nodes: 15, leaves: 8, internal: 7 });
assert.deepEqual(perfectTreeCounts(0), { nodes: 1, leaves: 1, internal: 0 });
for (let treeHeight = 0; treeHeight <= 6; treeHeight += 1) {
  assert.equal(perfectTreeCounts(treeHeight).nodes, countNodes(buildPerfect(treeHeight))); // additional test
}
console.log('Solution 20: all tests passed');
```

**Approach:** Level `d` of a perfect tree holds `2^d` nodes, because every node on the level above has two children. A loop adds the level sizes while doubling the size each time. After the loop, `levelSize` has been doubled once too often, so the size of the last level (the leaves) is `levelSize / 2`. Everything that is not a leaf is internal. The tests compare the answer with real perfect trees built by recursion.

**Dry run:** `perfectTreeCounts(2)`:

| `level` | `nodes` after adding | `levelSize` after doubling |
|---|---|---|
| start | 0 | 1 |
| 0 | 1 | 2 |
| 1 | 3 | 4 |
| 2 | 7 | 8 |

Then `leaves = 8 / 2 = 4` and `internal = 7 - 4 = 3`.

**Time complexity:** O(h), one loop pass per level, where `h` is the height.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Height `0` is a single node: one node, one leaf, no internal nodes. The closed forms `2 ** (height + 1) - 1` and `2 ** height` give the same numbers.

**Additional test:** For heights `0` to `6` the node count matches a real perfect tree (asserted above).

### Solution 21: Mirror a Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function mirrorTree(root) {
  if (root === null) {
    return null;
  }
  const savedLeft = root.left; // keep it, or the swap would lose a subtree
  root.left = root.right;
  root.right = savedLeft;
  mirrorTree(root.left);
  mirrorTree(root.right);
  return root;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

// Test helper: read a tree back into a level-order array (the reverse of buildTree).
function treeToLevelArray(root) {
  const result = [];
  if (root === null) {
    return result;
  }
  const queue = [root];
  let front = 0;
  while (front < queue.length) {
    const node = queue[front];
    front += 1;
    if (node === null) {
      result.push(null);
    } else {
      result.push(node.value);
      queue.push(node.left);
      queue.push(node.right);
    }
  }
  while (result[result.length - 1] === null) {
    result.pop();
  }
  return result;
}

const tree = buildTree([1, 2, 3, 4, 5]);
assert.equal(mirrorTree(tree), tree); // the same root node comes back
assert.deepEqual(treeToLevelArray(tree), [1, 3, 2, null, null, 5, 4]);
assert.equal(mirrorTree(null), null);
assert.deepEqual(treeToLevelArray(mirrorTree(buildTree([7]))), [7]); // a single node
const twice = buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7]);
mirrorTree(mirrorTree(twice));
assert.deepEqual(treeToLevelArray(twice), [1, 2, 3, 4, 5, null, 6, null, null, 7]); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** At each node, exchange the two child references using a temporary variable, then mirror the two subtrees (which are now in swapped positions, but both get mirrored anyway). No node is created; only references move. Mirroring twice restores the original tree, which makes a good test.

**Dry run:** tree `[1, 2, 3]`:

| Step | Node | `left` before | `right` before | After the swap |
|---|---|---|---|---|
| 1 | node 1 | node 2 | node 3 | `left` = node 3, `right` = node 2 |
| 2 | node 3 (now left) | null | null | nothing to swap |
| 3 | node 2 (now right) | null | null | nothing to swap |

Level order afterwards: `[1, 3, 2]`.

**Time complexity:** O(n), where `n` is the number of nodes: each node is swapped once.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height.

**Edge cases:** Empty tree returns `null`; a single node is its own mirror; mirroring twice gives back the original shape.

**Additional test:** Mirroring the seven-node sample twice restores it (asserted above).

### Solution 22: Same Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isIdenticalTree(treeA, treeB) {
  if (treeA === null && treeB === null) {
    return true; // two empty trees match
  }
  if (treeA === null || treeB === null) {
    return false; // one empty, one not
  }
  return (
    treeA.value === treeB.value &&
    isIdenticalTree(treeA.left, treeB.left) &&
    isIdenticalTree(treeA.right, treeB.right)
  );
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(isIdenticalTree(buildTree([1, 2, 3]), buildTree([1, 2, 3])), true);
assert.equal(isIdenticalTree(buildTree([1, 2]), buildTree([1, null, 2])), false); // same values, different shape
assert.equal(isIdenticalTree(null, null), true);
assert.equal(isIdenticalTree(buildTree([1, 2, 3]), buildTree([1, 2, 4])), false); // additional test: one value differs
assert.equal(isIdenticalTree(buildTree([1]), null), false);
console.log('Solution 22: all tests passed');
```

**Approach:** Walk both trees in step. Two empty trees are the same; exactly one empty means different. Otherwise the roots must hold equal values, and the left subtrees must be the same, and the right subtrees must be the same. The `&&` chain stops at the first difference, so mismatches are found early.

**Dry run:** `[1, 2]` against `[1, null, 2]`:

| Call | `treeA` | `treeB` | Result |
|---|---|---|---|
| top | node 1 | node 1 | values equal (1 and 1), so compare the left children |
| left children | node 2 | `null` | exactly one is `null`, return `false` |
| top continues | | | `true && false` is `false`, the right children are never compared |

**Time complexity:** O(min(a, b)) in the worst case, where `a` and `b` are the sizes of the two trees: both trees are walked together only as far as they match.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the smaller height.

**Edge cases:** Two empty trees are the same; an empty and a non-empty tree are different; equal values in different positions are different trees.

**Additional test:** `[1, 2, 3]` against `[1, 2, 4]` is `false` (asserted above).

### Solution 23: Symmetric Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isSymmetricTree(root) {
  function mirrors(a, b) {
    if (a === null && b === null) {
      return true;
    }
    if (a === null || b === null) {
      return false;
    }
    return a.value === b.value && mirrors(a.left, b.right) && mirrors(a.right, b.left);
  }
  if (root === null) {
    return true;
  }
  return mirrors(root.left, root.right);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(isSymmetricTree(buildTree([1, 2, 2, 3, 4, 4, 3])), true);
assert.equal(isSymmetricTree(buildTree([1, 2, 2, null, 3, null, 3])), false);
assert.equal(isSymmetricTree(null), true);
assert.equal(isSymmetricTree(buildTree([5])), true); // a single node
assert.equal(isSymmetricTree(buildTree([1, 2, 3])), false); // additional test: the values differ
console.log('Solution 23: all tests passed');
```

**Approach:** The root itself does not matter; the question is whether its left subtree is the mirror image of its right subtree. Two nodes mirror each other when their values are equal, the first node's left child mirrors the second node's right child (the outer pair), and the first node's right child mirrors the second node's left child (the inner pair). This is the same-tree recursion with the children crossed over.

**Dry run:** `[1, 2, 2, 3, 4, 4, 3]`:

| Call `mirrors(a, b)` | Values | Next comparisons |
|---|---|---|
| (left 2, right 2) | 2 and 2 equal | outer: (3, 3); inner: (4, 4) |
| (a.left = 3, b.right = 3) | equal, all children `null` | `true` |
| (a.right = 4, b.left = 4) | equal, all children `null` | `true` |
| result | | `true && true && true` is `true` |

**Time complexity:** O(n), where `n` is the number of nodes: each node takes part in one comparison.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty tree and single node are symmetric; a tree with only one child at the root is not.

**Additional test:** `[1, 2, 3]` is not symmetric because 2 and 3 differ (asserted above).

### Solution 24: Root-to-Leaf Paths

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function rootToLeafPaths(root) {
  const paths = [];
  function walk(node, before) {
    if (node === null) {
      return;
    }
    if (node.left === null && node.right === null) {
      paths.push(before + node.value); // a leaf finishes the path
      return;
    }
    const extended = before + node.value + '->';
    walk(node.left, extended);
    walk(node.right, extended);
  }
  walk(root, '');
  return paths;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(rootToLeafPaths(buildTree([1, 2, 3, null, 5])), ['1->2->5', '1->3']);
assert.deepEqual(rootToLeafPaths(buildTree([7])), ['7']);
assert.deepEqual(rootToLeafPaths(null), []);
assert.deepEqual(rootToLeafPaths(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), ['1->2->4', '1->2->5->7', '1->3->6']); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** `before` is the text of the path from the root down to (but not including) the current node. At a leaf we add `before + node.value` to the answer. At any other node we extend the text with this node's value and an arrow, and pass it to both children. Because strings cannot be changed, each child receives its own copy and nothing needs to be undone after the call returns. Going left first produces the left-to-right order.

**Dry run:** tree `[1, 2, 3, null, 5]`:

| Call | `before` | Action |
|---|---|---|
| `walk(node 1, '')` | `''` | has children, `extended` = `'1->'` |
| `walk(node 2, '1->')` | `'1->'` | has a right child, `extended` = `'1->2->'` |
| `walk(null, ...)` | | return (2's left) |
| `walk(node 5, '1->2->')` | `'1->2->'` | leaf: push `'1->2->5'` |
| `walk(node 3, '1->')` | `'1->'` | leaf: push `'1->3'` |

**Time complexity:** O(n · h) in the worst case, where `n` is the number of nodes and `h` the height: every node is visited once, but building each path string costs up to `h` characters.

**Space complexity:** O(h) auxiliary for the call stack, plus the output, which can hold `n` strings of length up to `h`.

**Edge cases:** Empty tree gives `[]`; a single node gives its own value; a node with one child continues down that child.

**Additional test:** The sample tree has three leaves, so three paths (asserted above).

### Solution 25: Path Sum to a Leaf

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function hasPathSum(root, target) {
  if (root === null) {
    return false; // no node, no path
  }
  const remaining = target - root.value;
  if (root.left === null && root.right === null) {
    return remaining === 0; // only a leaf can finish a path
  }
  return hasPathSum(root.left, remaining) || hasPathSum(root.right, remaining);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

const classic = buildTree([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1]);
assert.equal(hasPathSum(classic, 22), true); // 5 + 4 + 11 + 2
assert.equal(hasPathSum(buildTree([1, 2]), 1), false); // the root is not a leaf
assert.equal(hasPathSum(null, 0), false);
assert.equal(hasPathSum(classic, 26), true); // additional test: 5 + 8 + 13
assert.equal(hasPathSum(classic, 17), false); // 5 + 8 + 4 is 17, but that node has a child, so it is not a finished path
console.log('Solution 25: all tests passed');
```

**Approach:** Going down a node with value `v` leaves `target - v` still to find. At a leaf, the path is complete, so it counts only if nothing remains (`remaining === 0`). A node with children cannot answer yes by itself, and the tree is searched on both sides with `||`. The `null` case returns `false`, which matters for a node with one child: its missing side must not count as a finished path.

**Dry run:** `hasPathSum([1, 2], 1)`:

| Call | `target` | `remaining` | Is it a leaf? | Result |
|---|---|---|---|---|
| node 1 | 1 | 0 | no (has child 2) | asks left with `0`, right with `0` |
| node 2 (left) | 0 | `0 - 2 = -2` | yes | `-2 === 0` is `false` |
| `null` (right) | 0 | | | `false` |
| node 1 finishes | | | | `false || false` is `false` |

Without the leaf rule, node 1 would have returned `true` because `remaining` is `0` there.

**Time complexity:** O(n) in the worst case: every node may be visited, where `n` is the number of nodes.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty tree gives `false` even for target `0`; negative values are handled by plain subtraction; a one-child root must not be treated as a leaf.

**Additional test:** Target `26` is found along `5 + 8 + 13` (asserted above).

### Solution 26: Level-Order Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function levelOrderValues(root) {
  const values = [];
  if (root === null) {
    return values;
  }
  const queue = [root];
  let front = 0; // the next node to take; nothing is removed from the array
  while (front < queue.length) {
    const node = queue[front];
    front += 1;
    values.push(node.value);
    if (node.left !== null) {
      queue.push(node.left);
    }
    if (node.right !== null) {
      queue.push(node.right);
    }
  }
  return values;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(levelOrderValues(buildTree([3, 9, 20, null, null, 15, 7])), [3, 9, 20, 15, 7]);
assert.deepEqual(levelOrderValues(null), []);
assert.deepEqual(levelOrderValues(buildTree([1, 2, 3, 4])), [1, 2, 3, 4]); // preorder would give 1, 2, 4, 3
assert.deepEqual(levelOrderValues(buildTree([1, null, 2, null, 3])), [1, 2, 3]); // additional test: a chain
console.log('Solution 26: all tests passed');
```

**Approach:** A queue serves nodes in the order they arrived. The children of a level are added behind all the nodes of the level above, so they are served after them, which is exactly level order. `front` is an index into the array, so taking a node costs nothing (`shift()` would slide every other item). Each node is added and taken once.

**Dry run:** tree `[3, 9, 20, null, null, 15, 7]`:

| Step | Take | Add | Waiting after | `values` |
|---|---|---|---|---|
| 1 | 3 | 9, 20 | `[9, 20]` | `[3]` |
| 2 | 9 | nothing (leaf) | `[20]` | `[3, 9]` |
| 3 | 20 | 15, 7 | `[15, 7]` | `[3, 9, 20]` |
| 4 | 15 | nothing | `[7]` | `[3, 9, 20, 15]` |
| 5 | 7 | nothing | `[]` | `[3, 9, 20, 15, 7]` |

**Time complexity:** O(n), where `n` is the number of nodes: each node enters and leaves the queue once.

**Space complexity:** O(n) here, because the queue array keeps every node it has served. The nodes actually waiting at any moment are at most `w`, the widest level, so a queue that really discards served nodes needs only O(w).

**Edge cases:** Empty tree returns `[]` (without the guard the queue would start with `null` and `node.value` would fail); a single node gives one value.

**Additional test:** The chain `1 -> 2 -> 3` gives `[1, 2, 3]` (asserted above).

### Solution 27: Sum Each Level

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function levelSums(root) {
  const sums = [];
  if (root === null) {
    return sums;
  }
  const queue = [root];
  let front = 0;
  while (front < queue.length) {
    const levelSize = queue.length - front; // exactly one level is waiting right now
    let sum = 0;
    for (let count = 0; count < levelSize; count += 1) {
      const node = queue[front];
      front += 1;
      sum += node.value;
      if (node.left !== null) {
        queue.push(node.left);
      }
      if (node.right !== null) {
        queue.push(node.right);
      }
    }
    sums.push(sum);
  }
  return sums;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(levelSums(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), [1, 5, 15, 7]);
assert.deepEqual(levelSums(null), []);
assert.deepEqual(levelSums(buildTree([4])), [4]); // a single node
assert.deepEqual(levelSums(buildTree([5, -2, 3, -4])), [5, 1, -4]); // additional test: negatives
console.log('Solution 27: all tests passed');
```

**Approach:** At the start of each round the queue holds exactly the nodes of one level, and `queue.length - front` counts them. We take exactly that many nodes, adding their values into `sum`. Children pushed during the round sit behind them and wait for the next round, so levels never mix. After the `for` loop, `sum` is that level's total.

**Dry run:** tree `[1, 2, 3, 4, 5, null, 6, null, null, 7]`:

| Round | `levelSize` | Nodes taken | `sum` | Waiting after the round |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | `[2, 3]` |
| 2 | 2 | 2, 3 | 5 | `[4, 5, 6]` |
| 3 | 3 | 4, 5, 6 | 15 | `[7]` |
| 4 | 1 | 7 | 7 | `[]` |

**Time complexity:** O(n): each node is taken once.

**Space complexity:** O(w) auxiliary for the waiting nodes, where `w` is the widest level (the array also keeps taken nodes, so its memory is O(n)).

**Edge cases:** Empty tree gives `[]`; negative values reduce a level's sum; a single node gives one sum.

**Additional test:** `[5, -2, 3, -4]` gives `[5, 1, -4]` (asserted above).

### Solution 28: Preorder With a Stack

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function preorderUsingStack(root) {
  const values = [];
  if (root === null) {
    return values;
  }
  const stack = [root];
  while (stack.length > 0) {
    const node = stack.pop();
    values.push(node.value);
    if (node.right !== null) {
      stack.push(node.right); // pushed first, so popped after the left subtree
    }
    if (node.left !== null) {
      stack.push(node.left);
    }
  }
  return values;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(preorderUsingStack(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), [1, 2, 4, 5, 7, 3, 6]);
assert.deepEqual(preorderUsingStack(null), []);
assert.deepEqual(preorderUsingStack(buildTree([8])), [8]);
let tall = null;
for (let value = 0; value < 100000; value += 1) {
  tall = new TreeNode(value, tall, null);
}
const tallResult = preorderUsingStack(tall); // additional test: recursion would overflow here
assert.equal(tallResult.length, 100000);
assert.equal(tallResult[0], 99999);
assert.equal(tallResult[99999], 0);
console.log('Solution 28: all tests passed');
```

**Approach:** The stack holds the nodes whose turn has not come yet. We pop a node, record it, and push its right child and then its left child. The left child is on top, so the whole left subtree (and everything it adds) is processed before the right child is popped. The right children wait underneath until they are needed. This imitates what the call stack does for recursion, but the array can hold 100,000 entries without trouble.

**Dry run:** tree `[1, 2, 3, 4, 5]`:

| Step | Pop | Push (right, then left) | Stack after (top at the right) | `values` |
|---|---|---|---|---|
| 1 | 1 | 3, 2 | `[3, 2]` | `[1]` |
| 2 | 2 | 5, 4 | `[3, 5, 4]` | `[1, 2]` |
| 3 | 4 | nothing | `[3, 5]` | `[1, 2, 4]` |
| 4 | 5 | nothing | `[3]` | `[1, 2, 4, 5]` |
| 5 | 3 | nothing | `[]` | `[1, 2, 4, 5, 3]` |

**Time complexity:** O(n), where `n` is the number of nodes: each node is pushed and popped once.

**Space complexity:** O(h) auxiliary: the stack holds at most one waiting right child per level plus the newest left child. A chain keeps it at a single node.

**Edge cases:** Empty tree gives `[]`; a single node gives one value; a 100,000-node chain is safe.

**Additional test:** A 100,000-node left chain returns 100,000 values (asserted above).

### Solution 29: Inorder With a Stack

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function firstInorderValues(root, count) {
  const values = [];
  const stack = [];
  let current = root;
  while ((current !== null || stack.length > 0) && values.length < count) {
    while (current !== null) {
      stack.push(current); // remember the way back, then dive left
      current = current.left;
    }
    current = stack.pop();
    values.push(current.value);
    current = current.right;
  }
  return values;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

const sample = buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7]);
assert.deepEqual(firstInorderValues(sample, 3), [4, 2, 7]);
assert.deepEqual(firstInorderValues(buildTree([1, 2, 3]), 10), [2, 1, 3]);
assert.deepEqual(firstInorderValues(null, 5), []);
assert.deepEqual(firstInorderValues(sample, 0), []); // additional test: ask for nothing
assert.deepEqual(firstInorderValues(sample, 7), [4, 2, 7, 5, 1, 3, 6]);
console.log('Solution 29: all tests passed');
```

**Approach:** Each pass of the outer loop does three things: dive left from `current`, pushing every node passed; pop the deepest unfinished node and record it; move to its right child. The outer test keeps going while there is a current node **or** a waiting node, because `current` is `null` right after a leaf even though ancestors still wait on the stack. The extra test `values.length < count` ends the loop the moment we have enough, so the rest of the tree is never touched.

**Dry run:** `firstInorderValues([1, 2, 3, 4, 5], 3)`:

| Step | Action | `current` after | Stack after (top at the right) | `values` |
|---|---|---|---|---|
| 1 | dive left from 1, pushing 1, 2, 4 | null | `[1, 2, 4]` | `[]` |
| 2 | pop 4, record, go right | null | `[1, 2]` | `[4]` |
| 3 | pop 2, record, go right | 5 | `[1]` | `[4, 2]` |
| 4 | dive from 5, pushing 5 | null | `[1, 5]` | `[4, 2]` |
| 5 | pop 5, record, go right | null | `[1]` | `[4, 2, 5]` |
| end | `values.length` is 3, so the loop stops | | | `[4, 2, 5]` |

**Time complexity:** O(h + k), where `h` is the height and `k` is the number of values returned: the first dive costs up to `h`, and then each recorded value costs a constant amount on average.

**Space complexity:** O(h) auxiliary for the stack, plus the `k` values returned.

**Edge cases:** `count` of `0` returns `[]` at once; `count` larger than the tree returns every value; the empty tree returns `[]`.

**Additional test:** Asking for all seven values returns the full inorder list (asserted above).

### Solution 30: Total Size of a Folder Tree

```js
const assert = require('node:assert/strict');

function totalFolderSize(folder) {
  let total = folder.size;
  for (const child of folder.children) {
    total += totalFolderSize(child); // a child's total is ready when its call returns
  }
  return total;
}

const root = {
  name: 'root',
  size: 1,
  children: [
    { name: 'a', size: 2, children: [] },
    { name: 'b', size: 3, children: [{ name: 'c', size: 4, children: [] }] },
  ],
};

assert.equal(totalFolderSize(root), 10);
assert.equal(totalFolderSize({ name: 'empty', size: 7, children: [] }), 7);
assert.equal(totalFolderSize(root.children[1]), 7); // the subtree rooted at b
assert.equal(totalFolderSize({ name: 'zero', size: 0, children: [{ name: 'x', size: 0, children: [] }] }), 0); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** A general tree is still a tree of smaller trees: the base case is a folder with no children, which falls out of the loop naturally (the loop body never runs). Start `total` at the folder's own size, add each child's total, and return it. Because a child's total must be known before it can be added, this is a postorder-style calculation.

**Dry run:** `totalFolderSize(root)` for the folders in the problem:

| Call | Own size | Children totals added | Returns |
|---|---|---|---|
| `c` | 4 | none | 4 |
| `a` | 2 | none | 2 |
| `b` | 3 | `c` gives 4 | 7 |
| `root` | 1 | `a` gives 2, `b` gives 7 | 10 |

**Time complexity:** O(n), where `n` is the number of folders: each folder is visited once.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the depth of the nesting.

**Edge cases:** A folder with no sub-folders returns its own size; zero-size folders add nothing.

**Additional test:** A zero-size folder holding one zero-size folder totals `0` (asserted above).

### Solution 31: Build from an Index Array

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function buildFromIndexArray(values) {
  function build(index) {
    if (index >= values.length || values[index] === null) {
      return null; // past the end, or an empty position
    }
    return new TreeNode(values[index], build(2 * index + 1), build(2 * index + 2));
  }
  return build(0);
}

// Test helper: read a tree back into a level-order array (the reverse of buildTree).
function treeToLevelArray(root) {
  const result = [];
  if (root === null) {
    return result;
  }
  const queue = [root];
  let front = 0;
  while (front < queue.length) {
    const node = queue[front];
    front += 1;
    if (node === null) {
      result.push(null);
    } else {
      result.push(node.value);
      queue.push(node.left);
      queue.push(node.right);
    }
  }
  while (result[result.length - 1] === null) {
    result.pop();
  }
  return result;
}

assert.deepEqual(treeToLevelArray(buildFromIndexArray([1, 2, 3, 4, null, 6])), [1, 2, 3, 4, null, 6]);
assert.deepEqual(treeToLevelArray(buildFromIndexArray([1, null, 3, null, null, 6, 7])), [1, null, 3, 6, 7]);
assert.equal(buildFromIndexArray([]), null);
const perfect = buildFromIndexArray([1, 2, 3, 4, 5, 6, 7]); // additional test: a perfect tree
assert.equal(perfect.right.left.value, 6);
assert.equal(perfect.left.right.value, 5);
console.log('Solution 31: all tests passed');
```

**Approach:** The recursive function `build(index)` answers "which tree starts at this position?". If the position is outside the array or holds `null`, there is no node. Otherwise create a node and attach the trees that start at the child positions `2 * index + 1` and `2 * index + 2`. Entries below a `null` are never asked for, so they are ignored automatically.

**Dry run:** `buildFromIndexArray([1, null, 3, null, null, 6, 7])`:

| Call | `values[index]` | Result |
|---|---|---|
| `build(0)` | 1 | node 1; asks `build(1)` and `build(2)` |
| `build(1)` | `null` | `null` (so 1 has no left child; indexes 3 and 4 are never asked) |
| `build(2)` | 3 | node 3; asks `build(5)` and `build(6)` |
| `build(5)` | 6 | node 6; children at 11 and 12 are past the end, so `null` |
| `build(6)` | 7 | node 7; children are `null` |

**Time complexity:** O(n), where `n` is the length of the array: each index is asked about at most once.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height of the tree built (the new nodes are the output).

**Edge cases:** `[]` gives `null`; indexes past the end give `null` children; a `null` parent hides everything below it.

**Additional test:** `[1, 2, 3, 4, 5, 6, 7]` becomes a perfect tree (asserted above).

### Solution 32: Build from a Level-Order Array

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function buildFromLevelOrder(values) {
  if (values.length === 0 || values[0] === null) {
    return null;
  }
  const root = new TreeNode(values[0]);
  const waiting = [root]; // nodes that still need their children
  let front = 0;
  let index = 1; // the next array entry to hand out
  while (front < waiting.length && index < values.length) {
    const parent = waiting[front];
    front += 1;
    if (values[index] !== null) {
      parent.left = new TreeNode(values[index]);
      waiting.push(parent.left);
    }
    index += 1;
    if (index < values.length && values[index] !== null) {
      parent.right = new TreeNode(values[index]);
      waiting.push(parent.right);
    }
    index += 1;
  }
  return root;
}

// Test helper: read a tree back into a level-order array (the reverse of buildTree).
function treeToLevelArray(root) {
  const result = [];
  if (root === null) {
    return result;
  }
  const queue = [root];
  let front = 0;
  while (front < queue.length) {
    const node = queue[front];
    front += 1;
    if (node === null) {
      result.push(null);
    } else {
      result.push(node.value);
      queue.push(node.left);
      queue.push(node.right);
    }
  }
  while (result[result.length - 1] === null) {
    result.pop();
  }
  return result;
}

const first = buildFromLevelOrder([1, 2, 3, null, 4]);
assert.equal(first.left.left, null);
assert.equal(first.left.right.value, 4);
assert.equal(first.right.left, null);
const second = buildFromLevelOrder([1, null, 3, 6, 7]);
assert.equal(second.left, null);
assert.equal(second.right.right.value, 7);
assert.equal(buildFromLevelOrder([]), null);
const arrays = [[5], [1, 2], [1, null, 2], [1, 2, 3, 4, 5, null, 6, null, null, 7]]; // additional test: round trips
for (const values of arrays) {
  assert.deepEqual(treeToLevelArray(buildFromLevelOrder(values)), values);
}
console.log('Solution 32: all tests passed');
```

**Approach:** The queue `waiting` holds nodes whose children have not been read yet, in level order. Each round takes the next waiting node and reads two array entries: the first is its left child, the second its right child. A `null` entry creates nothing and, importantly, queues nothing, which is why the children of a missing node do not appear in the array. The loop ends when the entries run out, and nodes still waiting simply keep `null` children.

**Dry run:** `[1, null, 3, 6, 7]`:

| Round | Parent | Entries read | Created | `waiting` after (from the front) |
|---|---|---|---|---|
| start | | | root 1 | `[1]` |
| 1 | 1 | `null`, 3 | right child 3 | `[3]` |
| 2 | 3 | 6, 7 | left 6, right 7 | `[6, 7]` |
| end | | `index` is 5, past the end | | |

**Time complexity:** O(n), where `n` is the length of the array: each entry is read once.

**Space complexity:** O(n) for the `waiting` array (it keeps served nodes); the nodes actually waiting at any time are at most one level. The new nodes are the output.

**Edge cases:** `[]` gives `null`; a short array such as `[1, 2]` gives a right child that is never read; `null` entries leave the slot empty.

**Additional test:** Four arrays survive a round trip through `treeToLevelArray` (asserted above).

### Solution 33: Postorder With a Stack

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function postorderUsingStack(root) {
  const reversed = [];
  if (root === null) {
    return reversed;
  }
  const stack = [root];
  while (stack.length > 0) {
    const node = stack.pop();
    reversed.push(node.value); // node, then the right side, then the left side
    if (node.left !== null) {
      stack.push(node.left);
    }
    if (node.right !== null) {
      stack.push(node.right); // on top, so it is handled first
    }
  }
  reversed.reverse(); // node-right-left backwards is left-right-node
  return reversed;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(postorderUsingStack(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), [4, 7, 5, 2, 6, 3, 1]);
assert.deepEqual(postorderUsingStack(null), []);
assert.deepEqual(postorderUsingStack(buildTree([2, 1, 3])), [1, 3, 2]);
let tall = null;
for (let value = 0; value < 100000; value += 1) {
  tall = new TreeNode(value, tall, null);
}
const tallResult = postorderUsingStack(tall); // additional test: a very tall chain
assert.equal(tallResult.length, 100000);
assert.equal(tallResult[0], 0); // the deepest node is first
assert.equal(tallResult[99999], 99999); // the root is last
console.log('Solution 33: all tests passed');
```

**Approach:** Postorder is left, right, node. Read backwards that is node, right, left, which is a preorder walk with the two children swapped. So we run the iterative preorder of Problem 28, pushing the left child first so the right one is popped first, collect the values, and reverse the list at the end. Reversing a list of `n` items costs O(n), which is fine.

**Dry run:** tree `[1, 2, 3]`:

| Step | Pop | Push (left, then right) | Stack after (top at the right) | `reversed` |
|---|---|---|---|---|
| 1 | 1 | 2, 3 | `[2, 3]` | `[1]` |
| 2 | 3 | nothing | `[2]` | `[1, 3]` |
| 3 | 2 | nothing | `[]` | `[1, 3, 2]` |

After `reverse()` the result is `[2, 3, 1]`: both children before the root.

**Time complexity:** O(n), where `n` is the number of nodes: each node is pushed and popped once, and the final reverse is O(n).

**Space complexity:** O(h) auxiliary for the stack, plus the output array.

**Edge cases:** Empty tree gives `[]`; a single node gives one value; a very tall chain is safe.

**Additional test:** A 100,000-node chain gives the deepest node first and the root last (asserted above).

#### Improved approach: one stack, no reversing

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function postorderOneStack(root) {
  const values = [];
  const stack = [];
  let current = root;
  let lastFinished = null; // the node we most recently recorded
  while (current !== null || stack.length > 0) {
    while (current !== null) {
      stack.push(current);
      current = current.left;
    }
    const top = stack[stack.length - 1];
    if (top.right !== null && top.right !== lastFinished) {
      current = top.right; // the right side is not done yet: explore it first
    } else {
      values.push(top.value); // both sides are done
      lastFinished = stack.pop();
    }
  }
  return values;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(postorderOneStack(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), [4, 7, 5, 2, 6, 3, 1]);
assert.deepEqual(postorderOneStack(null), []);
assert.deepEqual(postorderOneStack(buildTree([1, null, 2])), [2, 1]);
console.log('Improved approach: all tests passed');
```

**Trade-offs:** This version records each value at the moment it becomes final, so it needs no second pass and could stop early. The price is trickier logic: `lastFinished` tells us whether we are returning from the right subtree (record the node) or from the left (go right first). The reversal trick is shorter and easier to get right; use the one-stack version when you must produce postorder values as a stream.

### Solution 34: Right Side View

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function rightSideView(root) {
  const view = [];
  if (root === null) {
    return view;
  }
  const queue = [root];
  let front = 0;
  while (front < queue.length) {
    const levelSize = queue.length - front;
    for (let count = 0; count < levelSize; count += 1) {
      const node = queue[front];
      front += 1;
      if (count === levelSize - 1) {
        view.push(node.value); // the last node of the level is the one you see
      }
      if (node.left !== null) {
        queue.push(node.left);
      }
      if (node.right !== null) {
        queue.push(node.right);
      }
    }
  }
  return view;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.deepEqual(rightSideView(buildTree([1, 2, 3, null, 5, null, 4])), [1, 3, 4]);
assert.deepEqual(rightSideView(buildTree([1, 2, null, 4])), [1, 2, 4]);
assert.deepEqual(rightSideView(null), []);
assert.deepEqual(rightSideView(buildTree([1, 2, 3, 4])), [1, 3, 4]); // additional test: 4 shows through on level 2
console.log('Solution 34: all tests passed');
```

**Approach:** This is the level-by-level loop from Problem 27. In each round exactly `levelSize` nodes are taken from the queue, from left to right. The one taken last (`count === levelSize - 1`) is the rightmost node of that level, so its value goes into the answer. Children of every node are still queued, because a deeper level may be visible only through the left side.

**Dry run:** tree `[1, 2, 3, null, 5, null, 4]`:

| Round | `levelSize` | Nodes taken, in order | Recorded | Waiting after |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | `[2, 3]` |
| 2 | 2 | 2, 3 | 3 | `[5, 4]` |
| 3 | 2 | 5, 4 | 4 | `[]` |

**Time complexity:** O(n), where `n` is the number of nodes: each is taken once.

**Space complexity:** O(n) for the queue array here (it keeps served nodes); at most O(w) nodes wait at once, where `w` is the widest level.

**Edge cases:** Empty tree gives `[]`; a node with only a left child still shows if it is the last on its level.

**Additional test:** `[1, 2, 3, 4]` gives `[1, 3, 4]`: level 2 holds only the node 4, so it is the one you see (asserted above).

### Solution 35: Is the Tree Full

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isFullTree(root) {
  if (root === null) {
    return true; // an empty subtree has no node with one child
  }
  const hasLeft = root.left !== null;
  const hasRight = root.right !== null;
  if (hasLeft !== hasRight) {
    return false; // exactly one child
  }
  return isFullTree(root.left) && isFullTree(root.right);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(isFullTree(buildTree([1, 2, 3, 4, 5])), true);
assert.equal(isFullTree(buildTree([1, 2, 3, 4])), false);
assert.equal(isFullTree(null), true);
assert.equal(isFullTree(buildTree([7])), true); // a single node
assert.equal(isFullTree(buildTree([1, 2, 3, null, null, 4, 5])), true); // additional test: full but not perfect
assert.equal(isFullTree(buildTree([1, null, 2])), false);
console.log('Solution 35: all tests passed');
```

**Approach:** A node violates the rule exactly when one child is present and the other is missing. The comparison `hasLeft !== hasRight` is `true` only in that case. If both are present, or both are missing (a leaf), the node is fine, and the tree is full when both subtrees are full. For a leaf, both recursive calls receive `null` and return `true`.

**Dry run:** tree `[1, 2, 3, 4]`:

| Call | `hasLeft` | `hasRight` | Result |
|---|---|---|---|
| node 1 | yes | yes | equal, so check both subtrees |
| node 2 | yes (4) | no | different: return `false` |
| node 1 finishes | | | `false && ...` is `false` (node 3 is never checked) |

**Time complexity:** O(n) in the worst case, where `n` is the number of nodes; less if a violation is found early.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty tree and single node are full; a chain longer than one node is never full.

**Additional test:** `[1, 2, 3, null, null, 4, 5]` is full although its leaves are on different levels (asserted above).

### Solution 36: Is the Tree Perfect

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function treeHeight(node) {
  if (node === null) {
    return -1;
  }
  return 1 + Math.max(treeHeight(node.left), treeHeight(node.right));
}

function treeSize(node) {
  if (node === null) {
    return 0;
  }
  return 1 + treeSize(node.left) + treeSize(node.right);
}

function isPerfectTree(root) {
  if (root === null) {
    return true;
  }
  const height = treeHeight(root);
  const mostNodesPossible = 2 ** (height + 1) - 1; // every level completely filled
  return treeSize(root) === mostNodesPossible;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(isPerfectTree(buildTree([1, 2, 3, 4, 5, 6, 7])), true);
assert.equal(isPerfectTree(buildTree([1, 2, 3, 4, 5, 6])), false);
assert.equal(isPerfectTree(buildTree([1, 2, 3, 4, 5, null, 7])), false);
assert.equal(isPerfectTree(null), true);
assert.equal(isPerfectTree(buildTree([9])), true); // a single node
assert.equal(isPerfectTree(buildTree([1, 2])), false); // additional test: 2 nodes, height 1, room for 3
console.log('Solution 36: all tests passed');
```

**Approach:** Level `d` has room for `2^d` nodes, so a tree of height `h` can hold at most `1 + 2 + ... + 2^h = 2^(h+1) - 1` nodes. If the real node count is smaller, at least one position is empty, so the tree is not perfect; if it equals the maximum, every position is filled. Therefore a perfect tree is exactly one whose size equals that formula. No structure needs to be checked directly.

**Dry run:** `[1, 2, 3, 4, 5, 6]`:

| Quantity | Value | How |
|---|---|---|
| height | 2 | the path 1, 2, 4 has two edges |
| most nodes possible | 7 | `2 ** (2 + 1) - 1` |
| actual size | 6 | nodes 1 to 6 |
| result | `false` | `6 === 7` is false |

**Time complexity:** O(n), where `n` is the number of nodes: one pass for the height and one for the size.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height.

**Edge cases:** Empty tree is perfect by this definition; a single node is perfect; a chain of 2 nodes has room for 3, so it is not perfect.

**Additional test:** `[1, 2]` is not perfect (asserted above).

### Solution 37: Minimum Depth to a Leaf

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function minDepthToLeaf(root) {
  if (root === null) {
    return -1;
  }
  if (root.left === null && root.right === null) {
    return 0; // a leaf
  }
  if (root.left === null) {
    return 1 + minDepthToLeaf(root.right); // the missing side is not a leaf
  }
  if (root.right === null) {
    return 1 + minDepthToLeaf(root.left);
  }
  return 1 + Math.min(minDepthToLeaf(root.left), minDepthToLeaf(root.right));
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(minDepthToLeaf(buildTree([3, 9, 20, null, null, 15, 7])), 1);
assert.equal(minDepthToLeaf(buildTree([2, null, 3, null, 4, null, 5, null, 6])), 4);
assert.equal(minDepthToLeaf(null), -1);
assert.equal(minDepthToLeaf(buildTree([5])), 0); // a single node is a leaf at depth 0
assert.equal(minDepthToLeaf(buildTree([1, 2, 3, 4, 5, null, 6, null, null, 7])), 2); // additional test: leaves 4 and 6
console.log('Solution 37: all tests passed');
```

**Approach:** A leaf is the end of a path (`0`). With two children, the nearest leaf is on the closer side, so take the smaller answer and add one edge. With exactly one child, the missing side has **no** leaf, so we must follow the existing child; using `Math.min` there would pick the missing side's `-1` and give a wrong, too-small answer. That is why the one-child cases are separate.

**Dry run:** `[2, null, 3, null, 4]` (2 goes right to 3, 3 goes right to 4):

| Call | Case | Returns |
|---|---|---|
| node 4 | leaf | `0` |
| node 3 | only a right child | `1 + 0 = 1` |
| node 2 | only a right child | `1 + 1 = 2` |

**Time complexity:** O(n) in the worst case, where `n` is the number of nodes: each node is visited once.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty tree gives `-1`; a single node gives `0`; a chain's only leaf is at the very end.

**Additional test:** In the sample tree the leaf 6 is at depth 2, the nearest one (asserted above).

### Solution 38: Are They Cousins

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function areCousins(root, valueA, valueB) {
  let depthA = -1;
  let parentA = null;
  let depthB = -1;
  let parentB = null;
  function visit(node, parent, depth) {
    if (node === null) {
      return;
    }
    if (node.value === valueA) {
      depthA = depth;
      parentA = parent;
    }
    if (node.value === valueB) {
      depthB = depth;
      parentB = parent;
    }
    visit(node.left, node, depth + 1);
    visit(node.right, node, depth + 1);
  }
  visit(root, null, 0); // the root has no parent and depth 0
  return depthA === depthB && parentA !== parentB;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(areCousins(buildTree([1, 2, 3, null, 4, null, 5]), 4, 5), true);
assert.equal(areCousins(buildTree([1, 2, 3, 4, 5]), 4, 5), false); // siblings share a parent
assert.equal(areCousins(buildTree([1, 2, 3, 4]), 4, 3), false); // different depths
assert.equal(areCousins(buildTree([1, 2, 3, 4, null, null, 5]), 5, 4), true); // additional test: order does not matter
assert.equal(areCousins(buildTree([1, 2, 3]), 1, 2), false); // the root and a child
console.log('Solution 38: all tests passed');
```

**Approach:** The recursion carries two extra facts down with it: the parent node and the depth. When it reaches a node holding one of the two values, it saves that node's depth and parent in variables outside the function. After the whole tree has been visited, the values are cousins when the depths are equal and the parents are **different nodes**. Parents are compared with `!==` on the node objects themselves, which asks "not the very same node?". Comparing parent *values* would also work here because values are distinct, but comparing the nodes is the more direct question.

**Dry run:** `[1, 2, 3, null, 4, null, 5]`, with `valueA = 4` and `valueB = 5`:

| Call | `parent` | `depth` | What happens |
|---|---|---|---|
| `visit(node 1, null, 0)` | none | 0 | no match; visit children |
| `visit(node 2, node 1, 1)` | node 1 | 1 | no match |
| `visit(node 4, node 2, 2)` | node 2 | 2 | matches `valueA`: `depthA = 2`, `parentA` = node 2 |
| `visit(node 3, node 1, 1)` | node 1 | 1 | no match |
| `visit(node 5, node 3, 2)` | node 3 | 2 | matches `valueB`: `depthB = 2`, `parentB` = node 3 |

The result is `2 === 2` and node 2 `!==` node 3, so `true`.

**Time complexity:** O(n), where `n` is the number of nodes: the whole tree is visited once.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height.

**Edge cases:** The root has depth `0` and no parent, so it is never a cousin of anything; siblings fail on the parent test and different depths fail on the depth test.

**Additional test:** Swapping `valueA` and `valueB` gives the same answer (asserted above).

### Solution 39: Count the Recursive Calls

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function countTraversalCalls(root) {
  let calls = 0;
  function walk(node) {
    calls += 1; // every call counts, including calls on null
    if (node === null) {
      return;
    }
    walk(node.left);
    walk(node.right);
  }
  walk(root);
  return calls;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

function countNodes(node) {
  return node === null ? 0 : 1 + countNodes(node.left) + countNodes(node.right);
}

assert.equal(countTraversalCalls(buildTree([1, 2, 3])), 7);
assert.equal(countTraversalCalls(null), 1);
assert.equal(countTraversalCalls(buildTree([1])), 3);
const trees = [[1, 2, null, 3, null, 4], [1, 2, 3, 4, 5, null, 6, null, null, 7], [1, 2, 3, 4, 5, 6, 7]];
for (const values of trees) {
  const tree = buildTree(values);
  assert.equal(countTraversalCalls(tree), 2 * countNodes(tree) + 1); // additional test: the pattern 2n + 1
}
console.log('Solution 39: all tests passed');
```

**Approach:** The counter `calls` lives outside the inner function `walk`, so every call adds to the same number. Every real node makes exactly two calls, one for its left slot and one for its right slot, and every `null` slot receives one call. In a tree with `n` nodes there are `n + 1` empty slots (the `n - 1` edges use up `n - 1` of the `2n` slots, leaving `n + 1`). Adding the first call: `1 + 2n` in total. The total work is a constant amount per call, so a traversal is O(n).

**Dry run:** tree `[1, 2, 3]`:

| Step | Call | `calls` after |
|---|---|---|
| 1 | `walk(node 1)` | 1 |
| 2 | `walk(node 2)` | 2 |
| 3 | `walk(null)`, `walk(null)` (2's children) | 4 |
| 4 | `walk(node 3)` | 5 |
| 5 | `walk(null)`, `walk(null)` (3's children) | 7 |

**Time complexity:** O(n), where `n` is the number of nodes: `2n + 1` calls with constant work each.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height.

**Edge cases:** Empty tree makes 1 call; a single node makes 3.

**Additional test:** Three different trees all give `2n + 1` calls (asserted above).

### Solution 40: Draw the Outline

```js
const assert = require('node:assert/strict');

function outlineLines(root) {
  const lines = [];
  function visit(node, depth) {
    lines.push('  '.repeat(depth) + node.name); // the parent line comes before its children
    for (const child of node.children) {
      visit(child, depth + 1);
    }
  }
  visit(root, 0);
  return lines;
}

const docs = {
  name: 'docs',
  children: [
    { name: 'notes', children: [] },
    { name: 'photos', children: [{ name: 'trip', children: [] }] },
  ],
};

assert.deepEqual(outlineLines(docs), ['docs', '  notes', '  photos', '    trip']);
assert.deepEqual(outlineLines({ name: 'solo', children: [] }), ['solo']);
const deep = { name: 'a', children: [{ name: 'b', children: [{ name: 'c', children: [{ name: 'd', children: [] }] }] }] };
assert.deepEqual(outlineLines(deep), ['a', '  b', '    c', '      d']); // additional test: four levels
console.log('Solution 40: all tests passed');
```

**Approach:** This is preorder on a general tree. `visit` is told its depth, writes a line with two spaces per level (`'  '.repeat(depth)`), and then visits every child with `depth + 1`. Because the node's own line is added before the loop over the children, a parent always appears before its children, and the `for...of` loop keeps the children in their given order.

**Dry run:** the `docs` tree:

| Call | `depth` | Line added | `lines` after |
|---|---|---|---|
| `visit(docs, 0)` | 0 | `'docs'` | 1 line |
| `visit(notes, 1)` | 1 | `'  notes'` | 2 lines |
| `visit(photos, 1)` | 1 | `'  photos'` | 3 lines |
| `visit(trip, 2)` | 2 | `'    trip'` | 4 lines |

**Time complexity:** O(n · d) in the worst case, where `n` is the number of nodes and `d` the depth: each line costs up to `2d` characters to build.

**Space complexity:** O(d) auxiliary for the call stack, plus the output lines.

**Edge cases:** A single node gives one unindented line; empty `children` arrays end the recursion.

**Additional test:** A four-level chain indents by 0, 2, 4 and 6 spaces (asserted above).

### Solution 41: Is the Tree Complete

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isCompleteTree(root) {
  if (root === null) {
    return true;
  }
  const queue = [root];
  let front = 0;
  let sawGap = false;
  while (front < queue.length) {
    const node = queue[front];
    front += 1;
    if (node === null) {
      sawGap = true; // an empty slot: no real node may follow
    } else {
      if (sawGap) {
        return false; // a real node after a gap
      }
      queue.push(node.left); // empty children are queued too
      queue.push(node.right);
    }
  }
  return true;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(isCompleteTree(buildTree([1, 2, 3, 4, 5, 6])), true);
assert.equal(isCompleteTree(buildTree([1, 2, 3, 4, null, 6])), false);
assert.equal(isCompleteTree(buildTree([1, 2, 3, null, 4])), false);
assert.equal(isCompleteTree(null), true);
assert.equal(isCompleteTree(buildTree([1, 2])), true); // a left child alone is still complete
assert.equal(isCompleteTree(buildTree([1, null, 2])), false);
assert.equal(isCompleteTree(buildTree([1, 2, 3, 4, 5, 6, 7, 8])), true); // additional test: last level started
console.log('Solution 41: all tests passed');
```

**Approach:** In level order, a complete tree looks like real nodes followed only by empty slots. So we walk in level order and queue the empty children as well. The first `null` taken from the queue sets `sawGap`; if any real node is taken after that, a slot was skipped and the tree is not complete. Reaching the end of the queue means no real node ever followed a gap.

**Dry run:** `[1, 2, 3, 4, null, 6]`:

| Step | Taken | `sawGap` before | What happens | Queue after |
|---|---|---|---|---|
| 1 | 1 | no | push 2, 3 | `[2, 3]` |
| 2 | 2 | no | push 4, `null` | `[3, 4, null]` |
| 3 | 3 | no | push 6, `null` | `[4, null, 6, null]` |
| 4 | 4 | no | push `null`, `null` | `[null, 6, null, null, null]` |
| 5 | `null` | no | set `sawGap` | `[6, null, null, null]` |
| 6 | 6 | yes | a real node after a gap: return `false` | |

**Time complexity:** O(n), where `n` is the number of nodes: each node and each empty slot is taken once.

**Space complexity:** O(n) for the queue array here, which also keeps the `null` entries.

**Edge cases:** Empty tree is complete; a node with only a left child is complete, but only a right child is not; a partly filled last level that starts at the left is complete.

**Additional test:** The eight-node tree `[1, 2, 3, 4, 5, 6, 7, 8]` is complete (asserted above).

### Solution 42: Count Nodes of a Complete Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

let edgeSteps = 0; // counts the downward steps taken, to show how little work is done

function countCompleteTreeNodes(root) {
  if (root === null) {
    return 0;
  }
  let leftEdge = 0;
  let walker = root;
  while (walker.left !== null) {
    leftEdge += 1;
    edgeSteps += 1;
    walker = walker.left;
  }
  let rightEdge = 0;
  walker = root;
  while (walker.right !== null) {
    rightEdge += 1;
    edgeSteps += 1;
    walker = walker.right;
  }
  if (leftEdge === rightEdge) {
    return 2 ** (leftEdge + 1) - 1; // a perfect subtree: no need to look inside
  }
  return 1 + countCompleteTreeNodes(root.left) + countCompleteTreeNodes(root.right);
}

// Test helper: a complete tree of n nodes, using the index rule 2i + 1 and 2i + 2.
function buildComplete(n) {
  function build(index) {
    if (index >= n) {
      return null;
    }
    return new TreeNode(index, build(2 * index + 1), build(2 * index + 2));
  }
  return build(0);
}

assert.equal(countCompleteTreeNodes(buildComplete(6)), 6);
assert.equal(countCompleteTreeNodes(buildComplete(1)), 1);
assert.equal(countCompleteTreeNodes(null), 0);
for (let n = 1; n <= 40; n += 1) {
  assert.equal(countCompleteTreeNodes(buildComplete(n)), n); // additional test: every size up to 40
}
const big = buildComplete(100000);
edgeSteps = 0;
assert.equal(countCompleteTreeNodes(big), 100000);
assert.ok(edgeSteps < 1000); // about 450 steps, far fewer than 100000 nodes
console.log('Solution 42: all tests passed');
```

**Approach:** In a complete tree all levels except the last are full. If walking only left from a node and walking only right from it give the same number of edges, the last level must be completely filled below that node, so the subtree is perfect and has `2^(h+1) - 1` nodes. Otherwise count the node plus both subtrees. In any complete tree one of the two subtrees is perfect (and answers at once), so only one branch keeps recursing, one level at a time.

**Dry run:** `countCompleteTreeNodes` on `[1, 2, 3, 4, 5, 6]`:

| Call | Left edge | Right edge | Result |
|---|---|---|---|
| node 1 | 2 (1, 2, 4) | 1 (1, 3) | differ: `1 + count(node 2) + count(node 3)` |
| node 2 | 1 | 1 | equal: `2 ** 2 - 1 = 3` |
| node 3 | 1 (to 6) | 0 | differ: `1 + count(node 6) + count(null)` |
| node 6 | 0 | 0 | equal: `2 ** 1 - 1 = 1` |
| node 3 returns | | | `1 + 1 + 0 = 2` |
| node 1 returns | | | `1 + 3 + 2 = 6` |

**Time complexity:** O(log² n), where `n` is the number of nodes: the recursion goes down at most one path (about `log n` levels), and each level walks two edges of length up to `log n`. The step counter shows about 450 steps for 100,000 nodes.

**Space complexity:** O(log n) auxiliary for the call stack, because the recursion is at most the height of the tree.

**Edge cases:** Empty tree gives `0`; a single node gives `1` (both edges are `0`, so `2 ** 1 - 1`); the shortcut is valid only for complete trees.

**Additional test:** Every size from 1 to 40 is counted correctly (asserted above).

### Solution 43: Diameter of a Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function treeDiameter(root) {
  let best = 0;
  function height(node) {
    if (node === null) {
      return -1;
    }
    const leftHeight = height(node.left);
    const rightHeight = height(node.right);
    const bendHere = leftHeight + rightHeight + 2; // edges: down the left branch and down the right branch
    if (bendHere > best) {
      best = bendHere;
    }
    return 1 + Math.max(leftHeight, rightHeight);
  }
  height(root);
  return best;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(treeDiameter(buildTree([1, 2, 3, 4, 5])), 3);
assert.equal(treeDiameter(buildTree([1, 2, null, 3, 4, 5, null, null, 6])), 4); // the best path avoids the root
assert.equal(treeDiameter(null), 0);
assert.equal(treeDiameter(buildTree([7])), 0); // a single node
assert.equal(treeDiameter(buildTree([1, null, 2, null, 3, null, 4])), 3); // additional test: a chain of 4 nodes
console.log('Solution 43: all tests passed');
```

**Approach:** Any path has a topmost node, the one where it bends (or where it starts, if it only goes down). The longest path bending at a node goes down its taller left branch and its taller right branch: `leftHeight + 1` edges on one side and `rightHeight + 1` on the other, which is `leftHeight + rightHeight + 2`. A missing child has height `-1`, so a missing side contributes `0` edges. The postorder recursion knows both heights at every node, so it checks that candidate everywhere, keeps the maximum in `best`, and returns the ordinary height to its parent.

**Dry run:** `[1, 2, null, 3, 4, 5, null, null, 6]`:

| Node finished | Left, right heights | Bend here | `best` after | Height returned |
|---|---|---|---|---|
| 5 (leaf) | -1, -1 | 0 | 0 | 0 |
| 3 | 0, -1 | 1 | 1 | 1 |
| 6 (leaf) | -1, -1 | 0 | 1 | 0 |
| 4 | -1, 0 | 1 | 1 | 1 |
| 2 | 1, 1 | 4 | 4 | 2 |
| 1 | 2, -1 | 3 | 4 | 3 |

**Time complexity:** O(n), where `n` is the number of nodes: one postorder pass.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height.

**Edge cases:** Empty tree and single node give `0`; a chain of `k` nodes has diameter `k - 1`; the longest path may avoid the root.

**Additional test:** A chain of four nodes has diameter `3` (asserted above).

### Solution 44: Is It a Subtree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isSubtreeOf(root, sub) {
  function same(a, b) {
    if (a === null && b === null) {
      return true;
    }
    if (a === null || b === null) {
      return false;
    }
    return a.value === b.value && same(a.left, b.left) && same(a.right, b.right);
  }
  function search(node) {
    if (node === null) {
      return false;
    }
    if (same(node, sub)) {
      return true;
    }
    return search(node.left) || search(node.right);
  }
  if (sub === null) {
    return true; // the empty tree is inside every tree
  }
  return search(root);
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(isSubtreeOf(buildTree([3, 4, 5, 1, 2]), buildTree([4, 1, 2])), true);
assert.equal(isSubtreeOf(buildTree([3, 4, 5, 1, 2, null, null, null, null, 0]), buildTree([4, 1, 2])), false);
assert.equal(isSubtreeOf(buildTree([1, 2]), null), true);
assert.equal(isSubtreeOf(null, buildTree([1])), false);
assert.equal(isSubtreeOf(buildTree([3, 4, 5]), buildTree([3, 4, 5])), true); // additional test: the whole tree
console.log('Solution 44: all tests passed');
```

**Approach:** Two ideas combined. `same` decides whether two trees are identical (Problem 22): it checks the whole tree below the matching node, which is why an extra node below `2` breaks the match. `search` then tries every node of `root` as a possible starting point and stops at the first `true`. The empty `sub` is handled up front, because it matches everywhere.

**Dry run:** `isSubtreeOf([3, 4, 5, 1, 2], [4, 1, 2])`:

| Call | Test | Result |
|---|---|---|
| `search(node 3)` | `same(node 3, sub)`: values 3 and 4 differ | `false`, so search the left child |
| `search(node 4)` | `same(node 4, sub)`: 4 equals 4, then 1 equals 1, then 2 equals 2, and every child is `null` on both sides | `true` |
| `search(node 3)` finishes | | `false \|\| true` is `true`; node 5 is never examined |

**Time complexity:** O(n · m) in the worst case, where `n` is the size of `root` and `m` the size of `sub`: each of the `n` nodes may start a comparison of up to `m` nodes.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the larger height.

**Edge cases:** Empty `sub` gives `true`; empty `root` with a non-empty `sub` gives `false`; `sub` may be the whole of `root`.

**Additional test:** A tree is a subtree of itself (asserted above).

### Solution 45: Lowest Common Ancestor of Two Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function lowestCommonAncestor(root, valueA, valueB) {
  if (root === null) {
    return null; // neither value is on this side
  }
  if (root.value === valueA || root.value === valueB) {
    return root; // found one: it is also the answer if the other lies below it
  }
  const fromLeft = lowestCommonAncestor(root.left, valueA, valueB);
  const fromRight = lowestCommonAncestor(root.right, valueA, valueB);
  if (fromLeft !== null && fromRight !== null) {
    return root; // one value on each side: this node is where the paths meet
  }
  return fromLeft !== null ? fromLeft : fromRight;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

const classic = buildTree([3, 5, 1, 6, 2, 0, 8, null, null, 7, 4]);
assert.equal(lowestCommonAncestor(classic, 5, 1).value, 3);
assert.equal(lowestCommonAncestor(classic, 5, 4).value, 5); // a node is its own ancestor
assert.equal(lowestCommonAncestor(classic, 6, 4).value, 5);
assert.equal(lowestCommonAncestor(classic, 7, 4).value, 2);
assert.equal(lowestCommonAncestor(classic, 4, 5).value, 5); // additional test: the order of the values does not matter
assert.equal(lowestCommonAncestor(classic, 6, 8).value, 3);
console.log('Solution 45: all tests passed');
```

**Approach:** Each call reports what its subtree contains: `null` means neither value, a node means "I found one of them (or their meeting point) here". A node holding one of the values returns itself without looking further, because if the other value is below it, this node is the answer anyway. If both subtrees report something, the two values are on different sides, so the current node is the lowest place that sees both. If only one side reports, pass that report upward unchanged. This is postorder reasoning: a node needs its children's answers first.

**Dry run:** `lowestCommonAncestor(classic, 6, 4)` (the tree `[3, 5, 1, 6, 2, 0, 8, null, null, 7, 4]`):

| Call | Value | Result |
|---|---|---|
| node 6 | 6 is `valueA` | returns node 6 |
| node 7 | no match, children `null` | `null` |
| node 4 | 4 is `valueB` | returns node 4 |
| node 2 | `fromLeft` is `null` (node 7), `fromRight` is node 4 | returns node 4 |
| node 5 | `fromLeft` is node 6, `fromRight` is node 4 | both found: returns node 5 |
| node 1 (3's right side) | its subtree holds neither value | `null` |
| node 3 | `fromLeft` is node 5, `fromRight` is `null` | returns node 5 |

**Time complexity:** O(n), where `n` is the number of nodes: each node is visited at most once.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height.

**Edge cases:** One value can be an ancestor of the other; the answer can be the root; both values are promised to exist (otherwise a lone value would be returned as if it were the answer).

**Additional test:** Swapping the two values gives the same ancestor (asserted above).

### Solution 46: Build from Preorder and Inorder

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function buildFromPreAndIn(preorder, inorder) {
  const inorderPosition = new Map(); // value -> its index in the inorder list
  for (let index = 0; index < inorder.length; index += 1) {
    inorderPosition.set(inorder[index], index);
  }
  let preIndex = 0; // the next preorder value to use as a root

  function build(inLeft, inRight) {
    if (inLeft > inRight) {
      return null; // an empty range holds no nodes
    }
    const rootValue = preorder[preIndex];
    preIndex += 1;
    const node = new TreeNode(rootValue);
    const split = inorderPosition.get(rootValue);
    node.left = build(inLeft, split - 1); // the left range must be built first,
    node.right = build(split + 1, inRight); // because preorder lists the left subtree first
    return node;
  }

  return build(0, inorder.length - 1);
}

// Test helper: read a tree back into a level-order array (the reverse of buildTree).
function treeToLevelArray(root) {
  const result = [];
  if (root === null) {
    return result;
  }
  const queue = [root];
  let front = 0;
  while (front < queue.length) {
    const node = queue[front];
    front += 1;
    if (node === null) {
      result.push(null);
    } else {
      result.push(node.value);
      queue.push(node.left);
      queue.push(node.right);
    }
  }
  while (result[result.length - 1] === null) {
    result.pop();
  }
  return result;
}

assert.deepEqual(treeToLevelArray(buildFromPreAndIn([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])), [3, 9, 20, null, null, 15, 7]);
assert.deepEqual(treeToLevelArray(buildFromPreAndIn([1, 2, 3], [3, 2, 1])), [1, 2, null, 3]);
assert.equal(buildFromPreAndIn([], []), null);
assert.deepEqual(treeToLevelArray(buildFromPreAndIn([1, 2, 3], [1, 2, 3])), [1, null, 2, null, 3]); // additional test
assert.deepEqual(treeToLevelArray(buildFromPreAndIn([7], [7])), [7]);
console.log('Solution 46: all tests passed');
```

**Approach:** Preorder lists a root before its subtrees, so the next unused preorder value is always the root of the next range to build. The inorder list tells where that root sits: values to its left form the left subtree and values to its right form the right subtree. `build(inLeft, inRight)` handles one range of the inorder list. We build the left range **before** the right one, because the preorder list continues with the left subtree's values. The `Map` makes finding the root's inorder position O(1) instead of searching the list every time.

**Dry run:** `buildFromPreAndIn([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])`:

| Call `build(l, r)` | Root taken (`preIndex`) | Root's inorder position | Left range, right range |
|---|---|---|---|
| `build(0, 4)` | 3 (0) | 1 | `(0, 0)` and `(2, 4)` |
| `build(0, 0)` | 9 (1) | 0 | `(0, -1)` and `(1, 0)`, both empty |
| `build(2, 4)` | 20 (2) | 3 | `(2, 2)` and `(4, 4)` |
| `build(2, 2)` | 15 (3) | 2 | both empty |
| `build(4, 4)` | 7 (4) | 4 | both empty |

**Time complexity:** O(n), where `n` is the number of values: each value is used as a root once, and each `Map` lookup is O(1).

**Space complexity:** O(n) auxiliary for the `Map`, plus O(h) for the call stack, where `h` is the height; the new nodes are the output.

**Edge cases:** Empty lists give `null`; a one-value list gives one node; a sorted inorder list with the same preorder gives a right chain.

**Additional test:** Equal preorder and inorder lists give a chain of right children (asserted above).

### Solution 47: Serialize and Deserialize

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function serializeTree(root) {
  const tokens = [];
  function visit(node) {
    if (node === null) {
      tokens.push('#'); // marks a missing child
      return;
    }
    tokens.push(String(node.value));
    visit(node.left);
    visit(node.right);
  }
  visit(root);
  return tokens.join(',');
}

function deserializeTree(text) {
  const tokens = text.split(',');
  let position = 0; // the next token to read
  function build() {
    const token = tokens[position];
    position += 1;
    if (token === '#') {
      return null;
    }
    const node = new TreeNode(Number(token));
    node.left = build(); // the left subtree was written first
    node.right = build();
    return node;
  }
  return build();
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

// Test helper: read a tree back into a level-order array (the reverse of buildTree).
function treeToLevelArray(root) {
  const result = [];
  if (root === null) {
    return result;
  }
  const queue = [root];
  let front = 0;
  while (front < queue.length) {
    const node = queue[front];
    front += 1;
    if (node === null) {
      result.push(null);
    } else {
      result.push(node.value);
      queue.push(node.left);
      queue.push(node.right);
    }
  }
  while (result[result.length - 1] === null) {
    result.pop();
  }
  return result;
}

assert.equal(serializeTree(buildTree([1, 2, 3])), '1,2,#,#,3,#,#');
assert.equal(serializeTree(null), '#');
assert.deepEqual(treeToLevelArray(deserializeTree('1,2,#,#,3,#,#')), [1, 2, 3]);
assert.equal(deserializeTree('#'), null);
const samples = [[1, 2, 3, null, null, 4, 5], [10, -5, null, 7], [0], [1, null, 2, null, 3]]; // additional test
for (const values of samples) {
  const text = serializeTree(buildTree(values));
  assert.deepEqual(treeToLevelArray(deserializeTree(text)), values); // a round trip gives the same tree
}
console.log('Solution 47: all tests passed');
```

**Approach:** Serializing is a preorder walk that writes `#` for every `null`. Because every real node is followed by exactly two subtrees (each possibly just `#`), the text has only one possible reading. Deserializing reads the tokens in the same order: a `#` means `null`; a number creates a node, and the next tokens describe its left subtree and then its right subtree, which the two recursive calls consume. The shared variable `position` makes each call continue where the previous one stopped.

**Dry run:** `deserializeTree('1,2,#,#,3,#,#')`:

| Call | Token read | Meaning |
|---|---|---|
| `build()` #1 | `1` | node 1; read its left subtree |
| `build()` #2 | `2` | node 2; read its left subtree |
| `build()` #3, #4 | `#`, `#` | node 2's children are `null` |
| `build()` #5 | `3` | node 3 (node 1's right subtree) |
| `build()` #6, #7 | `#`, `#` | node 3's children are `null` |

All seven tokens are used and the tree is `[1, 2, 3]`.

**Time complexity:** O(n) for both, where `n` is the number of nodes: each node and each `#` is handled once (the output has `2n + 1` tokens).

**Space complexity:** O(n) for the token array, plus O(h) for the call stack in both functions, where `h` is the height.

**Edge cases:** The empty tree is `'#'` and reads back as `null`; negative numbers keep their minus sign, because only commas separate tokens; values must not contain commas.

**Additional test:** Four different trees survive a round trip (asserted above).

### Solution 48: Flatten to a Right Chain

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function flattenToChain(root) {
  if (root === null) {
    return null;
  }
  const stack = [root];
  let previous = null;
  while (stack.length > 0) {
    const node = stack.pop();
    if (node.right !== null) {
      stack.push(node.right); // read the children now, before any link is changed
    }
    if (node.left !== null) {
      stack.push(node.left);
    }
    if (previous !== null) {
      previous.left = null;
      previous.right = node; // the next node in preorder
    }
    previous = node;
  }
  return root;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

// Test helper: read a tree back into a level-order array (the reverse of buildTree).
function treeToLevelArray(root) {
  const result = [];
  if (root === null) {
    return result;
  }
  const queue = [root];
  let front = 0;
  while (front < queue.length) {
    const node = queue[front];
    front += 1;
    if (node === null) {
      result.push(null);
    } else {
      result.push(node.value);
      queue.push(node.left);
      queue.push(node.right);
    }
  }
  while (result[result.length - 1] === null) {
    result.pop();
  }
  return result;
}

const tree = buildTree([1, 2, 5, 3, 4, null, 6]);
assert.equal(flattenToChain(tree), tree); // the same root node
assert.deepEqual(treeToLevelArray(tree), [1, null, 2, null, 3, null, 4, null, 5, null, 6]);
assert.equal(flattenToChain(null), null);
const single = flattenToChain(buildTree([9]));
assert.equal(single.left === null && single.right === null, true);
let tall = null;
for (let value = 0; value < 100000; value += 1) {
  tall = new TreeNode(value, tall, null); // additional test: a left chain of 100,000 nodes
}
let walker = flattenToChain(tall);
let length = 0;
while (walker !== null) {
  assert.equal(walker.left, null);
  length += 1;
  walker = walker.right;
}
assert.equal(length, 100000);
console.log('Solution 48: all tests passed');
```

**Approach:** The target order is preorder, so we run the iterative preorder with a stack and remember the node visited just before (`previous`). When a node is popped, its children are pushed first, so their references are saved before anything is overwritten. Only then do we point `previous.right` at the new node and clear `previous.left`. Every node ends up with a `null` left and its right link on the next node in preorder. No node is created; only links change, and the last node popped is a leaf, so its links are already `null`.

**Dry run:** `[1, 2, 5, 3, 4, null, 6]`:

| Step | Pop | Stack after pushing children (top at the right) | Links changed |
|---|---|---|---|
| 1 | 1 | `[5, 2]` | none (no `previous`) |
| 2 | 2 | `[5, 4, 3]` | `1.right = 2`, `1.left = null` |
| 3 | 3 | `[5, 4]` | `2.right = 3`, `2.left = null` |
| 4 | 4 | `[5]` | `3.right = 4` |
| 5 | 5 | `[6]` | `4.right = 5` |
| 6 | 6 | `[]` | `5.right = 6`, `5.left = null` |

**Time complexity:** O(n), where `n` is the number of nodes: each node is pushed and popped once.

**Space complexity:** O(h) auxiliary for the stack, where `h` is the height (no new nodes are created).

**Edge cases:** Empty tree returns `null`; a single node stays as it is; a very tall tree is safe because there is no recursion.

**Additional test:** A left chain of 100,000 nodes becomes a right chain of 100,000 nodes (asserted above).

### Solution 49: Maximum Path Sum

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function maxPathSum(root) {
  let best = -Infinity;
  function downwardGain(node) {
    if (node === null) {
      return 0;
    }
    const leftGain = Math.max(0, downwardGain(node.left)); // a negative branch is better left out
    const rightGain = Math.max(0, downwardGain(node.right));
    const bendHere = node.value + leftGain + rightGain; // the best path whose top is this node
    if (bendHere > best) {
      best = bendHere;
    }
    return node.value + Math.max(leftGain, rightGain); // a path going up can use only one side
  }
  downwardGain(root);
  return best;
}

// Test helper: build a tree from a level-order array (null marks a missing child).
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) {
    return null;
  }
  const root = new TreeNode(levelOrder[0]);
  const queue = [root];
  let front = 0;
  let index = 1;
  while (front < queue.length && index < levelOrder.length) {
    const parent = queue[front];
    front += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.left = new TreeNode(levelOrder[index]);
      queue.push(parent.left);
    }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) {
      parent.right = new TreeNode(levelOrder[index]);
      queue.push(parent.right);
    }
    index += 1;
  }
  return root;
}

assert.equal(maxPathSum(buildTree([-10, 9, 20, null, null, 15, 7])), 42);
assert.equal(maxPathSum(buildTree([-3])), -3);
assert.equal(maxPathSum(buildTree([1, 2, 3])), 6);
assert.equal(maxPathSum(buildTree([2, -1])), 2); // the negative child is left out
assert.equal(maxPathSum(buildTree([-2, -1])), -1); // additional test: all negative, best single node
assert.equal(maxPathSum(buildTree([5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1])), 48);
console.log('Solution 49: all tests passed');
```

**Approach:** Every path has one topmost node. The best path with node `v` on top is `v.value` plus the best downward gain on the left plus the best downward gain on the right, where a negative gain is replaced by `0` (skip that side). We try this candidate at every node and keep the maximum in `best`. What a node returns to its parent is different: a path that continues upward can extend into only **one** child, so it returns `value + max(leftGain, rightGain)`. Starting `best` at `-Infinity` makes all-negative trees work, because the single best node is still chosen.

**Dry run:** `[-10, 9, 20, null, null, 15, 7]`:

| Node finished | `leftGain`, `rightGain` | Bend here | `best` after | Gain returned |
|---|---|---|---|---|
| 9 | 0, 0 | 9 | 9 | 9 |
| 15 | 0, 0 | 15 | 15 | 15 |
| 7 | 0, 0 | 7 | 15 | 7 |
| 20 | 15, 7 | `20 + 15 + 7 = 42` | 42 | `20 + 15 = 35` |
| -10 | 9, 35 | `-10 + 9 + 35 = 34` | 42 | `-10 + 35 = 25` |

**Time complexity:** O(n), where `n` is the number of nodes: one postorder pass.

**Space complexity:** O(h) auxiliary for the call stack, where `h` is the height.

**Edge cases:** A single negative node returns that value; a negative child is skipped; the best path may avoid the root.

**Additional test:** The tree `[-2, -1]` gives `-1`, the larger of its two single-node paths (asserted above).

### Solution 50: Design a Binary Tree Class

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

class BinaryTree {
  constructor() {
    this.root = null;
    this.count = 0;
  }

  add(value) {
    const node = new TreeNode(value);
    this.count += 1;
    if (this.root === null) {
      this.root = node;
      return;
    }
    const queue = [this.root];
    let front = 0;
    while (front < queue.length) {
      const parent = queue[front];
      front += 1;
      if (parent.left === null) {
        parent.left = node;
        return;
      }
      if (parent.right === null) {
        parent.right = node;
        return;
      }
      queue.push(parent.left);
      queue.push(parent.right);
    }
  }

  size() {
    return this.count;
  }

  height() {
    function heightOf(node) {
      if (node === null) {
        return -1;
      }
      return 1 + Math.max(heightOf(node.left), heightOf(node.right));
    }
    return heightOf(this.root);
  }

  contains(value) {
    function search(node) {
      if (node === null) {
        return false;
      }
      return node.value === value || search(node.left) || search(node.right);
    }
    return search(this.root);
  }

  toLevelOrder() {
    const values = [];
    if (this.root === null) {
      return values;
    }
    const queue = [this.root];
    let front = 0;
    while (front < queue.length) {
      const node = queue[front];
      front += 1;
      values.push(node.value);
      if (node.left !== null) {
        queue.push(node.left);
      }
      if (node.right !== null) {
        queue.push(node.right);
      }
    }
    return values;
  }
}

const tree = new BinaryTree();
for (const value of [1, 2, 3, 4]) {
  tree.add(value);
}
assert.equal(tree.size(), 4);
assert.equal(tree.height(), 2);
assert.equal(tree.contains(3), true);
assert.equal(tree.contains(9), false);
assert.deepEqual(tree.toLevelOrder(), [1, 2, 3, 4]);
assert.equal(tree.root.left.left.value, 4); // 4 is the first free spot: left child of 2

const empty = new BinaryTree();
assert.equal(empty.size(), 0);
assert.equal(empty.height(), -1);
assert.equal(empty.contains(1), false);
assert.deepEqual(empty.toLevelOrder(), []);

const big = new BinaryTree(); // additional test: ten values, all levels filled in order
for (let value = 1; value <= 10; value += 1) {
  big.add(value);
}
assert.equal(big.height(), 3);
assert.deepEqual(big.toLevelOrder(), [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
console.log('Solution 50: all tests passed');
```

**Approach:** The class owns `root` and a `count`. `add` scans in level order for the first node with a free `left` or `right` slot (checking `left` before `right`) and attaches the new node there, so the tree fills level by level from the left and stays complete. `count` is updated in `add`, so `size()` is a single property read. `height`, `contains` and `toLevelOrder` reuse the recursions and the queue loop from earlier problems, each defined as a small inner function so the class has no extra methods.

**Dry run:** adding 1, 2, 3, 4 to an empty tree:

| Call | Queue scan | Where it attaches | `count` |
|---|---|---|---|
| `add(1)` | tree is empty | becomes `root` | 1 |
| `add(2)` | node 1: `left` is free | `1.left = 2` | 2 |
| `add(3)` | node 1: `left` taken, `right` free | `1.right = 3` | 3 |
| `add(4)` | node 1: both taken, queue `[2, 3]`; node 2: `left` free | `2.left = 4` | 4 |

**Time complexity:** `add` is O(n) in the worst case, where `n` is the number of nodes already stored: the scan passes over every node above the first free slot. `size` is O(1); `height`, `contains` and `toLevelOrder` are O(n).

**Space complexity:** `add` uses O(n) auxiliary space for the queue array; `height` and `contains` use O(h) call-stack space; `toLevelOrder` uses O(n) for the queue and the result.

**Edge cases:** On an empty tree `size()` is `0`, `height()` is `-1`, `contains` is `false` and `toLevelOrder()` is `[]`; duplicates are stored like any other value.

**Additional test:** Ten values added in order come back in the same order, with height `3` (asserted above).
