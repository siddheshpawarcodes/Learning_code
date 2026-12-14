# Binary Search Trees: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Trees and Binary Trees](../07-trees-and-binary-trees/lesson.md) and everything before it. Read the [Binary Search Trees lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- State the BST ordering rule and use it to decide, at every node, whether to go left, go right or stop.
- Search, insert, find the smallest and largest value, and read the values back in sorted order.
- Delete a leaf, a node with one child and a node with two children, using the inorder successor.
- Find successors, predecessors, floors, closest values, the k-th smallest and range sums without visiting every node.
- Validate a BST with strict limits, and explain why checking only parents and children is not enough.
- Find a lowest common ancestor, and build a balanced BST from sorted data.
- Explain how insertion order creates sticks, measure their cost, and say what AVL and red-black trees are for.
- Design small classes on top of a BST: a counting tree, a booking calendar, a sorted set.

## The concept in brief

A binary search tree is a binary tree with one extra rule, the **ordering invariant**: for every node, every value in its left subtree is smaller and every value in its right subtree is larger. This course stores distinct values, so a repeated insert changes nothing.

```text
         8
       /   \
      3     10        level-order array:
     / \      \       [8, 3, 10, 1, 6, null, 14]
    1   6      14
```

At each node one comparison tells you which single side can hold the answer, so search, insert and delete follow one path from the root. Their cost is O(h), where **n** is the number of nodes and **h** the height in edges (as in the trees lesson: a leaf has height 0, the empty tree -1). A bushy tree has h of about log2(n); a "stick" built from sorted input has h = n - 1. Self-balancing trees (AVL, red-black) keep h small; you only need to know that they exist. An inorder walk of a BST visits the values in sorted order.

## Syntax and important rules

```text
node.value, node.left, node.right    the data and the two children (null when missing)
while (current !== null)             walk down; null means "fell off the tree"
if (target < node.value)             go left;  if (target > node.value) go right
node.left = insertSomething(node.left, v)   store back what a changing function returns
```

1. **Compare, then go one way.** Never visit both sides when the ordering already tells you which side can hold the answer.
2. **Check for `null` before reading `.value`.**
3. **Functions that change the tree return the subtree root**, and the caller stores it: `root.left = deleteValue(root.left, v)`.
4. **Equal values are ignored** by insert, and validation uses strict comparisons.
5. **Validate with limits**, not just with children.
6. **State n and h in every cost.** Recursion costs O(h) auxiliary space for the call stack.
7. **Test the empty tree, a one-node tree, the root and a missing value** every time.

## Worked examples

### Worked Example 1: The depth of a value

**Restate the task.** Return how many steps (edges) lead from the root down to the node holding `target`, or `-1` when the value is not stored. The root has depth 0.

**Inputs and outputs.** Input: `root` (a BST or `null`) and `target`. Output: a whole number, 0 or more, or `-1`.

**Solve it by hand first.** In the tree below, look for 7. At 8: 7 is smaller, go left (1 step). At 3: larger, go right (2 steps). At 6: larger, go right (3 steps). At 7: found, so the depth is 3. Looking for 5 goes 8, 3, 6, 4 and falls off the tree, so the answer is `-1`. An empty tree falls off at once: `-1`.

```text
        8
      /   \
     3     10
    / \      \
   1   6      14
      / \     /
     4   7   13
```

**Pseudocode.**

```text
depth = 0
current = root
while current is not null:
    if target equals current.value: return depth
    if target < current.value: current = current.left else current = current.right
    depth = depth + 1
return -1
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

function depthOfValue(root, target) {
  let depth = 0;
  let current = root;
  while (current !== null) {
    if (target === current.value) {
      return depth;
    }
    if (target < current.value) {
      current = current.left;
    } else {
      current = current.right;
    }
    depth += 1;
  }
  return -1;
}

const tree = buildTree([8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]);
console.log(depthOfValue(tree, 8));
console.log(depthOfValue(tree, 7));
console.log(depthOfValue(tree, 5));
console.log(depthOfValue(null, 5));
```

```output
0
3
-1
-1
```

**Test.** The root (depth 0), a deep node (3), a missing value and the empty tree. **Cost.** One path: O(h) time (n nodes, height h), O(1) auxiliary space.

### Worked Example 2: Count the values at most a limit

**Restate the task.** Count how many stored values are less than or equal to `limit`.

**Inputs and outputs.** Input: `node` (a BST or `null`) and `limit`. Output: a count, 0 or more.

**Solve it by hand first.** For the tree above and `limit = 6`: the values 1, 3, 4, 6 qualify, so the answer is 4. Now notice what the ordering offers. If a node's value is **greater than** the limit, the node and its entire right subtree are too big, so only the left subtree can contain qualifying values. If the node's value is at most the limit, it counts, and both sides may still contain more.

**Pseudocode.**

```text
count(node):
    if node is null: return 0
    if node.value > limit: return count(node.left)        # skip node and right subtree
    return 1 + count(node.left) + count(node.right)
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

function countAtMost(node, limit) {
  if (node === null) {
    return 0;
  }
  if (node.value > limit) {
    return countAtMost(node.left, limit);
  }
  return 1 + countAtMost(node.left, limit) + countAtMost(node.right, limit);
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
console.log(countAtMost(tree, 6));
console.log(countAtMost(tree, 100));
console.log(countAtMost(tree, 0));
console.log(countAtMost(null, 6));
```

```output
4
9
0
0
```

**Test.** A middle limit (4), a limit above everything (9), a limit below everything (0) and the empty tree (0). **Cost.** O(n) in the worst case, because every node at most the limit is counted; it skips the right subtree of every node above the limit. Auxiliary space O(h) for the call stack.

## How to use this file

1. **Set up once.** Create a practice file and paste this **helper kit** at the top. `buildTree` turns a level-order array (`null` marks a missing child, children of a missing node are not listed) into a tree, so tests are short; `inorderValues` reads a tree back into a sorted array when the tree is a BST; `shapeOf` writes a tree as text, so one `assert.equal` can check its exact structure.

   ```js
   const assert = require('node:assert/strict');

   class TreeNode {
     constructor(value, left = null, right = null) {
       this.value = value;
       this.left = left;
       this.right = right;
     }
   }

   // Test helpers: build a tree from a level-order array (null = missing child).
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

   // Test helper: the values in inorder (sorted, when the tree is a BST).
   function inorderValues(node, visited = []) {
     if (node !== null) {
       inorderValues(node.left, visited);
       visited.push(node.value);
       inorderValues(node.right, visited);
     }
     return visited;
   }

   // Test helper: 8(3(1,6),10) means 8 with left child 3(1,6) and right child 10; "." means no child.
   function shapeOf(node) {
     if (node === null) {
       return '.';
     }
     if (node.left === null && node.right === null) {
       return String(node.value);
     }
     return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
   }
   ```

2. **Reading the notation.** "Tree `[8, 3, 10, 1, 6]`" means `buildTree([8, 3, 10, 1, 6])`. Each problem also draws the picture. Where a problem gives a list of values to **insert**, the tree is built by inserting them one by one in that order.
3. **Try first, on paper.** Draw the tree, then walk your algorithm through it, then the empty tree and a one-node tree.
4. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
5. **Test the edge cases yourself:** empty tree, one node, the root, a missing value.
6. **Compare with the solution** only after you have a passing version. Every solution is a complete program with a dry run and its cost.
7. **Heights** are counted in edges (leaf 0, empty tree -1), the convention of the trees lesson. **Classes:** problems 12, 41, 42, 46, 48, 49 and 50 ask you to complete a class; the starter code already holds the constructor.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add variations and reasoning). 21-30 are Basic, 31-40 Intermediate and 41-50 Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Build a Three-Node BST | Beginner | nodes and the ordering rule |
| 2 | Go Left, Go Right, or Stop | Beginner | the single comparison step |
| 3 | Search with Recursion | Beginner | recursive search and its base cases |
| 4 | Search with a Loop | Beginner | iterative search returning the node |
| 5 | Smallest and Largest Values | Beginner | walking to the edges, the empty tree |
| 6 | Where Would It Land? | Beginner | predicting an insertion spot |
| 7 | Insert with Recursion | Beginner | returning and storing the subtree root |
| 8 | Insert with a Loop | Beginner | attaching a leaf with a finger |
| 9 | Sort with a Tree | Beginner | insert everything, read inorder |
| 10 | Print the Search Path | Beginner | recording the visited values |
| 11 | Floor of a Target | Beginner | remembering a candidate while descending |
| 12 | Insert Reports Duplicates | Beginner | a class with a size and a boolean result |
| 13 | Fix the Backwards Search | Beginner | repairing a wrong comparison direction |
| 14 | Fix the Overwriting Insert | Beginner | repairing a lost-subtree bug |
| 15 | Search a Word Tree | Beginner | the same walk with strings |
| 16 | Height for an Insertion Order | Beginner | insertion order decides height |
| 17 | Within the Span of the Tree | Beginner | the span versus membership |
| 18 | Remove the Smallest | Beginner | the one-child case in isolation |
| 19 | Delete a Leaf or One-Child Node | Beginner | delete cases 1 and 2 |
| 20 | Does the Value Fit Its Bounds | Beginner | the strict bounds test |
| 21 | Successor of a Value | Basic | a candidate remembered on left turns |
| 22 | Predecessor and Successor Together | Basic | predecessor and successor of an absent value |
| 23 | Kth Smallest in a BST | Basic | inorder with an early stop |
| 24 | Kth Largest in a BST | Basic | reverse inorder |
| 25 | Range Sum of a BST | Basic | skipping subtrees outside a range |
| 26 | Validate a BST | Basic | strict limits passed down |
| 27 | Fool the Local Check | Basic | building a counterexample to a wrong validator |
| 28 | Lowest Common Ancestor in a BST | Basic | following where two values split |
| 29 | Is One Value an Ancestor of Another | Basic | reasoning with the search path |
| 30 | Sorted Array to Balanced BST | Basic | the middle becomes the root |
| 31 | Delete a Value in All Three Cases | Intermediate | full delete with the successor |
| 32 | Closest Stored Value in a BST | Intermediate | candidate tracking with ties |
| 33 | First Out-of-Order Value | Intermediate | inorder with a previous value |
| 34 | Smallest Gap Between Values | Intermediate | neighbours in inorder |
| 35 | Two Sum in a BST | Intermediate | using search as a tool |
| 36 | Rebuild a Tree from Its Preorder | Intermediate | insertion order fixes the shape |
| 37 | Convert to a Greater Tree | Intermediate | reverse inorder with a running total |
| 38 | LCA When Values May Be Missing | Intermediate | search plus lowest common ancestor |
| 39 | Is the Tree Height-Balanced | Intermediate | the AVL idea, heights differ by at most one |
| 40 | The Cost of Sorted Input | Intermediate | counting comparisons for two insertion orders |
| 41 | Kth Smallest with Stored Sizes | Medium | augmenting nodes with subtree sizes |
| 42 | A BST Iterator | Medium | controlled inorder with a stack |
| 43 | Trim a BST to a Range | Medium | pruning and reattaching subtrees |
| 44 | Recover Two Swapped Values | Medium | finding two inversions in inorder |
| 45 | Merge Two BSTs into a Balanced BST | Medium | inorder, merge, rebuild |
| 46 | A Multiset with Counts | Medium | duplicates through a counter in the node |
| 47 | Verify a Preorder Sequence | Medium | bounds applied to a sequence |
| 48 | Calendar of Non-Overlapping Bookings | Medium | a BST of intervals |
| 49 | Latest Version at or Before a Time | Medium | a floor query in a key-value tree |
| 50 | Design a Sorted Set | Medium | insert, delete, floor, ceiling in one class |

## Problems

### Problem 01: Build a Three-Node BST

- **Difficulty:** Beginner
- **Concepts:** `new TreeNode`, `left` and `right`, the ordering rule
- **Problem description:** Given three values, build a three-node tree that obeys the BST ordering rule. Create the three nodes yourself and connect them with `.left` and `.right` (no loop, no array). Return the root.
- **Input:** `low`, `middle`, `high`: three numbers with `low < middle < high`.
- **Output:** The root of a tree whose root holds `middle`, whose left child holds `low` and whose right child holds `high`.
- **Constraints:** The three numbers are distinct and already in increasing order.
- **Example:**

  ```text
  Input:  buildThreeNodeBst(1, 2, 3)
  Output: root 2, left child 1, right child 3        (level-order [2, 1, 3])
  Input:  buildThreeNodeBst(-5, 0, 40)
  Output: root 0, left child -5, right child 40      (level-order [0, -5, 40])
  ```

- **Explanation:** The root must have smaller values on its left and larger on its right, so the middle value is the only one that can be the root of a three-node tree. The other two nodes have no children.
- **Hints:**
  - **Hint 1:** Which of the three values is neither the smallest nor the largest?
  - **Hint 2:** A new `TreeNode` starts with `left` and `right` equal to `null`. Which node's `left` and `right` must you change?
  - **Hint 3:** Create the root from `middle`, attach a new node for `low` as its left child and a new node for `high` as its right child, then return the root.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function buildThreeNodeBst(low, middle, high) {
    // TODO: build the three nodes, connect them, return the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Go Left, Go Right, or Stop

- **Difficulty:** Beginner
- **Concepts:** the single BST comparison, `if` / `else if`
- **Problem description:** Every BST search is a series of one decision: standing on a node, where does the target belong? Write that decision as a function of two numbers. Return `'found'` when they are equal, `'left'` when the target is smaller than the node's value, and `'right'` when it is larger.
- **Input:** `nodeValue`: the value in the node you stand on. `target`: the value you look for.
- **Output:** The string `'found'`, `'left'` or `'right'`.
- **Constraints:** Both are finite numbers.
- **Example:**

  ```text
  Input:  nextStep(8, 8)
  Output: 'found'
  Input:  nextStep(8, 3)
  Output: 'left'
  Input:  nextStep(8, 10)
  Output: 'right'
  ```

- **Explanation:** 3 is smaller than 8, and everything smaller than 8 lives in 8's left subtree. 10 is larger, so only the right subtree can hold it.
- **Hints:**
  - **Hint 1:** There are exactly three possibilities for how two numbers compare.
  - **Hint 2:** Test equality first, then "smaller", and let the last case be "larger".
  - **Hint 3:** If target equals nodeValue return `'found'`; else if target is smaller return `'left'`; otherwise return `'right'`.
- **Starter code:**

  ```js
  function nextStep(nodeValue, target) {
    // TODO: return 'found', 'left' or 'right'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Search with Recursion

- **Difficulty:** Beginner
- **Concepts:** recursion on a tree, base case, `null`
- **Problem description:** Return `true` when `target` is stored in the BST and `false` otherwise. Use recursion: ask the correct subtree the same question, and stop when you fall off the tree.
- **Input:** `root`: the root of a BST, or `null`. `target`: a number.
- **Output:** `true` or `false`.
- **Constraints:** Values are distinct; at most 10,000 nodes, height at most 1,000 (a taller chain needs a loop, see Problem 04).
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6]:        8
                               / \
                              3   10
                             / \
                            1   6
  Input:  containsRecursive(tree, 6)
  Output: true
  Input:  containsRecursive(tree, 7)
  Output: false
  Input:  containsRecursive(null, 7)
  Output: false
  ```

- **Explanation:** Searching for 6: at 8 go left, at 3 go right, and the node there holds 6. Searching for 7: at 8 go left, at 3 go right, at 6 go right; 6 has no right child, so the search falls off the tree.
- **Hints:**
  - **Hint 1:** What is the answer when the node is `null`?
  - **Hint 2:** If the target is smaller, the answer is whatever the left subtree says; if larger, whatever the right subtree says.
  - **Hint 3:** `null` gives `false`; equal gives `true`; smaller returns the recursive call on `left`; otherwise the recursive call on `right`. Remember to `return` the recursive call.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function containsRecursive(root, target) {
    // TODO: return true when target is stored in the tree
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Search with a Loop

- **Difficulty:** Beginner
- **Concepts:** iterative search, the `current` finger, returning a node
- **Problem description:** Instead of `true` or `false`, return the **node** that holds `target`, or `null` when it is not stored. Use a loop, not recursion: a loop needs no call stack, which matters for very tall trees.
- **Input:** `root`: the root of a BST, or `null`. `target`: a number.
- **Output:** The node (the very same object that is in the tree) or `null`.
- **Constraints:** Values are distinct. The tree may be a long chain of 100,000 nodes.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6]
  Input:  findNodeWithLoop(tree, 3)
  Output: the node holding 3 (its children hold 1 and 6)
  Input:  findNodeWithLoop(tree, 9)
  Output: null
  ```

- **Explanation:** Starting at 8, the target 3 is smaller, so the finger moves to the left child, which holds 3. For 9: right of 8 is 10, then 9 < 10 and 10 has no left child, so the finger becomes `null`.
- **Hints:**
  - **Hint 1:** Use a variable `current` that starts at the root.
  - **Hint 2:** Keep looping while `current` is not `null` and does not hold the target; move left or right inside the loop.
  - **Hint 3:** `current = root; while current is not null and current.value is not target: move to left or right`. When the loop ends, `current` is either the node or `null`: return it.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function findNodeWithLoop(root, target) {
    // TODO: return the node that holds target, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Smallest and Largest Values

- **Difficulty:** Beginner
- **Concepts:** walking to the edges, the empty tree
- **Problem description:** Return both the smallest and the largest value in a BST as an object `{ smallest, largest }`, without visiting every node. The smallest is at the end of the leftmost path and the largest at the end of the rightmost path. For an empty tree return `null`.
- **Input:** `root`: the root of a BST, or `null`.
- **Output:** `{ smallest, largest }`, or `null` for the empty tree.
- **Constraints:** Values are distinct numbers.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14]
  Input:  smallestAndLargest(tree)
  Output: { smallest: 1, largest: 14 }
  Input:  smallestAndLargest(buildTree([5]))
  Output: { smallest: 5, largest: 5 }
  Input:  smallestAndLargest(null)
  Output: null
  ```

- **Explanation:** From 8 keep going left: 3, then 1, which has no left child. From 8 keep going right: 10, then 14. A single node is both the smallest and the largest.
- **Hints:**
  - **Hint 1:** Which direction leads to smaller values?
  - **Hint 2:** Two loops, each stopping on the node that has no child in that direction.
  - **Hint 3:** If the tree is empty return `null`. Otherwise move a finger left until `left` is `null`, move another finger right until `right` is `null`, and return both values.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function smallestAndLargest(root) {
    // TODO: return { smallest, largest }, or null for an empty tree
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Where Would It Land?

- **Difficulty:** Beginner
- **Concepts:** insertion point, tracking a parent, predict-then-implement
- **Problem description:** Before writing insert, predict where a new value would go. When a value is inserted it becomes a leaf under exactly one existing node, its **parent**. Without changing the tree, return the value of that parent. If the tree is empty the new value would become the root and has no parent: return `null`. If the value is already stored nothing would be inserted: also return `null`.
- **Input:** `root`: the root of a BST, or `null`. `value`: a number.
- **Output:** The parent's value, or `null`.
- **Constraints:** Values in the tree are distinct.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6]
  Input:  parentOfNewValue(tree, 5)
  Output: 6          (8 -> 3 -> 6, then left of 6 is empty)
  Input:  parentOfNewValue(tree, 12)
  Output: 10
  Input:  parentOfNewValue(tree, 6)
  Output: null       (already stored)
  ```

- **Explanation:** For 5: it is smaller than 8 (left), larger than 3 (right), smaller than 6 (left), and 6's left slot is empty, so 6 would be the parent.
- **Hints:**
  - **Hint 1:** You need to remember the node you just came from, because the loop ends one step after the parent.
  - **Hint 2:** Keep `parent` and `current`. Before moving `current`, copy it into `parent`.
  - **Hint 3:** Loop while `current` is not `null`: if `value` equals `current.value` return `null`; set `parent = current`; move left or right. After the loop return the parent's value, or `null` if there is no parent.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function parentOfNewValue(root, value) {
    // TODO: return the value of the node that would become the parent, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Insert with Recursion

- **Difficulty:** Beginner
- **Concepts:** insert, returning and storing the subtree root, duplicates
- **Problem description:** Insert `value` into the BST using recursion and return the root of the resulting tree. A value that is already stored is ignored. The new value always becomes a leaf.
- **Input:** `root`: the root of a BST, or `null`. `value`: a number.
- **Output:** The root of the tree after the insert (the same node as before unless the tree was empty).
- **Constraints:** The tree has at most 10,000 nodes and its height is at most 1,000 (a taller chain needs a loop, see Problem 08).
- **Example:**

  ```text
  Tree 8(3,10)
  Input:  insertRecursive(tree, 6)
  Output: 8(3(.,6),10)        (6 becomes the right child of 3)
  Input:  insertRecursive(null, 5)
  Output: 5
  Input:  insertRecursive(tree, 3)
  Output: unchanged: 8(3,10)
  ```

- **Explanation:** 6 < 8 so go left; 6 > 3 so go right; 3's right slot is empty, so the new node is created there. (The text notation `8(3,10)` is explained in the helper kit.)
- **Hints:**
  - **Hint 1:** What should happen when `root` is `null`? That is the empty slot you were looking for.
  - **Hint 2:** For the left or right subtree, replace it with whatever the recursive call returns: `root.left = ...`.
  - **Hint 3:** `null` returns a new node; smaller assigns `root.left = insertRecursive(root.left, value)`; larger assigns `root.right = ...`; equal does nothing; finally return `root`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function insertRecursive(root, value) {
    // TODO: insert value, ignore duplicates, return the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Insert with a Loop

- **Difficulty:** Beginner
- **Concepts:** iterative insert, a finger, checking the child slot
- **Problem description:** Write insert again, this time with a loop and no recursion. Walk down as in a search, but stop on the node whose empty child slot is where the value belongs, and attach a new leaf there. Ignore duplicates. Return the root. The loop version also works on very tall trees, where recursion would overflow.
- **Input:** `root`: the root of a BST, or `null`. `value`: a number.
- **Output:** The root of the tree after the insert.
- **Constraints:** The tree may be a chain of 50,000 nodes.
- **Example:**

  ```text
  Tree 8(3,10)
  Input:  insertWithLoop(tree, 12)
  Output: 8(3,10(.,12))
  Input:  insertWithLoop(null, 4)
  Output: 4
  ```

- **Explanation:** 12 > 8 so go right to 10; 12 > 10 and 10's right slot is empty, so the new node is attached there.
- **Hints:**
  - **Hint 1:** Handle the empty tree first: the new node is the root.
  - **Hint 2:** At each node decide the direction; if that child is `null`, attach the new node, otherwise step into the child.
  - **Hint 3:** `if root is null return new node`; `current = root`; repeat: if value equals current.value stop; if smaller and `current.left` is null, set it and stop, else move left; mirror for larger. Return `root`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function insertWithLoop(root, value) {
    // TODO: insert value with a loop, ignore duplicates, return the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Sort with a Tree

- **Difficulty:** Beginner
- **Concepts:** insert many values, inorder gives sorted order
- **Problem description:** Sort an array of numbers using a BST and no call to `sort()`. Insert every number into an initially empty BST, then read the tree inorder into a new array. Repeated numbers are stored once, so the result lists each distinct value once.
- **Input:** `numbers`: an array of numbers (possibly empty, possibly with repeats).
- **Output:** A new array of the distinct numbers in increasing order.
- **Constraints:** `0 <= numbers.length <= 5000`. The input array is not changed.
- **Example:**

  ```text
  Input:  treeSort([5, 2, 8, 2, 9, 1])
  Output: [1, 2, 5, 8, 9]
  Input:  treeSort([])
  Output: []
  ```

- **Explanation:** The tree after the inserts has 5 at the root, 2 and 8 below it, 1 under 2 and 9 under 8. The second 2 is ignored. An inorder walk visits 1, 2, 5, 8, 9.
- **Hints:**
  - **Hint 1:** You need two helpers: one that inserts a value into a tree, and one that collects values inorder.
  - **Hint 2:** Inorder is left subtree, then the node, then right subtree; push the node's value between the two recursive calls.
  - **Hint 3:** `root = null`; for each number `root = insert(root, number)`; then `result = []; visit(root)` where `visit(node)` does nothing for `null`, otherwise visits `left`, pushes `value`, visits `right`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function treeSort(numbers) {
    // TODO: insert every number into a BST, then read it back inorder
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Print the Search Path

- **Difficulty:** Beginner
- **Concepts:** traversal along one path, recording visited values
- **Problem description:** Return the values of the nodes a search for `target` visits, in order, starting at the root. If the target is found, its value is the last one in the list. If it is not found, the list ends with the last real node before the search fell off the tree. For an empty tree the list is empty.
- **Input:** `root`: the root of a BST, or `null`. `target`: a number.
- **Output:** An array of the visited values.
- **Constraints:** Values are distinct.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  searchPath(tree, 7)
  Output: [8, 3, 6, 7]
  Input:  searchPath(tree, 5)
  Output: [8, 3, 6, 4]
  Input:  searchPath(null, 5)
  Output: []
  ```

- **Explanation:** For 5: 8 (go left), 3 (go right), 6 (go left), 4 (go right, but 4 has no right child). So 4 is the last node visited.
- **Hints:**
  - **Hint 1:** Start with an empty array and push every value you stand on.
  - **Hint 2:** Push first, then compare, then move; stop when the value matches or the finger is `null`.
  - **Hint 3:** `path = []`; `current = root`; while current is not null: push `current.value`; if equal stop; move left if smaller, else right. Return `path`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function searchPath(root, target) {
    // TODO: return the visited values in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Floor of a Target

- **Difficulty:** Beginner
- **Concepts:** floor, remembering a candidate while descending
- **Problem description:** The **floor** of a target is the largest stored value that is less than or equal to it. ("What is the most expensive item that does not exceed my budget?") Return it, or `null` when every stored value is larger than the target. Do not visit every node: use the ordering.
- **Input:** `root`: the root of a BST, or `null`. `target`: a number.
- **Output:** The floor value, or `null`.
- **Constraints:** Values are distinct numbers.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  floorValue(tree, 5)
  Output: 4
  Input:  floorValue(tree, 8)
  Output: 8
  Input:  floorValue(tree, 0)
  Output: null
  ```

- **Explanation:** For 5: 8 is too big (go left); 3 fits, so remember it and go right in search of something closer; 6 is too big (go left); 4 fits and is closer, remember it and go right, where nothing is left. The last remembered value, 4, is the floor.
- **Hints:**
  - **Hint 1:** A node that is at most the target is a possible answer; a node above it cannot be.
  - **Hint 2:** When a node fits, a better answer can only be larger, so look in its right subtree.
  - **Hint 3:** `best = null`; walk: if `current.value` equals the target return it; if it is smaller, set `best = current.value` and go right; otherwise go left. Return `best`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function floorValue(root, target) {
    // TODO: return the largest stored value <= target, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Insert Reports Duplicates

- **Difficulty:** Beginner
- **Concepts:** a class with `root` and `size`, a boolean result
- **Problem description:** Complete the class `TrackedBst`. `insert(value)` adds the value and returns `true`, or returns `false` (changing nothing) when the value is already stored. The property `size` must always equal the number of stored values. `contains(value)` returns whether the value is stored.
- **Input:** Numbers passed to `insert` and `contains`.
- **Output:** `insert` returns `true` or `false`; `contains` returns `true` or `false`.
- **Constraints:** At most 10,000 operations.
- **Example:**

  ```text
  const tree = new TrackedBst();
  tree.insert(5)     -> true
  tree.insert(2)     -> true
  tree.insert(5)     -> false
  tree.size          -> 2
  tree.contains(2)   -> true
  tree.contains(9)   -> false
  ```

- **Explanation:** The second insert of 5 finds 5 already in the tree, so it returns `false` and `size` stays 2.
- **Hints:**
  - **Hint 1:** `size` is a number you must change in exactly one situation. Which?
  - **Hint 2:** Walk down as in a search. Either you meet an equal value (duplicate) or you reach an empty child slot (attach and count).
  - **Hint 3:** If the tree is empty, create the root, add 1 to `size` and return `true`. Otherwise walk: equal returns `false`; smaller goes left, creating the node and returning `true` when the left slot is empty; larger mirrors this.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  class TrackedBst {
    constructor() {
      this.root = null;
      this.size = 0;
    }

    insert(value) {
      // TODO: add value; return true if added, false if it was already stored
    }

    contains(value) {
      // TODO: return true when value is stored
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Backwards Search

- **Difficulty:** Beginner
- **Concepts:** debugging, the direction of comparison
- **Problem description:** A teammate wrote a search that finds the root and nothing else: for most stored values it returns `false`. Find the bug and fix the function so that it returns `true` exactly when `target` is stored.
- **Input:** `root`: the root of a BST, or `null`. `target`: a number.
- **Output:** `true` or `false`.
- **Constraints:** Values are distinct. Keep the loop; fix the bug.
- **Example:**

  ```text
  Tree [8, 3, 10]
  Input:  containsBackwards(tree, 3)
  Output: true        (the buggy version returns false)
  Input:  containsBackwards(tree, 9)
  Output: false
  ```

- **Explanation:** The buggy code compares correctly but then moves the wrong way. Searching for 3 at the root 8, it moves right to 10, then falls off, never reaching 3.
- **Hints:**
  - **Hint 1:** Trace the search for 3 on the tree `[8, 3, 10]` by hand.
  - **Hint 2:** Which subtree holds values smaller than the current node, and which line decides where to go?
  - **Hint 3:** Smaller targets must move to `left`, larger to `right`. The two assignments are swapped.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function containsBackwards(root, target) {
    let current = root;
    while (current !== null) {
      if (current.value === target) {
        return true;
      }
      if (target < current.value) {
        current = current.right; // TODO: one of these two moves is wrong
      } else {
        current = current.left;
      }
    }
    return false;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fix the Overwriting Insert

- **Difficulty:** Beginner
- **Concepts:** debugging, losing a subtree, recursion
- **Problem description:** This insert works on small trees but destroys data: after inserting into a tree that already has deeper nodes, whole subtrees disappear. Find the bug and fix it, so that a new value is attached as a leaf in the correct place and nothing else is lost. Duplicates are ignored.
- **Input:** `root`: the root of a BST, or `null`. `value`: a number.
- **Output:** The root of the tree after the insert.
- **Constraints:** At most 10,000 nodes, height at most 1,000.
- **Example:**

  ```text
  Tree 8(3(1,6),10)
  Input:  insertKeepingSubtrees(tree, 5)
  Output: 8(3(1,6(5,.)),10)      (the buggy version gives 8(5,10), losing 3, 1 and 6)
  Input:  insertKeepingSubtrees(null, 4)
  Output: 4
  ```

- **Explanation:** 5 belongs below 6. The buggy code stops at the root and puts the new leaf directly where 3 already is, replacing the whole left subtree.
- **Hints:**
  - **Hint 1:** What happens to the old `root.left` when the buggy code assigns a new node to it?
  - **Hint 2:** The new node must only be placed in an **empty** slot. Otherwise you must keep descending.
  - **Hint 3:** Replace the direct assignments with `root.left = insertKeepingSubtrees(root.left, value)` (and the mirror for the right side), so the recursion walks down until it reaches `null`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function insertKeepingSubtrees(root, value) {
    if (root === null) {
      return new TreeNode(value);
    }
    if (value < root.value) {
      root.left = new TreeNode(value); // TODO: this throws away the existing left subtree
    } else if (value > root.value) {
      root.right = new TreeNode(value); // TODO: and so does this
    }
    return root;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Search a Word Tree

- **Difficulty:** Beginner
- **Concepts:** a BST of strings, comparing words with `<` and `>`
- **Problem description:** A BST can hold any values that can be put in order, not just numbers. JavaScript compares strings alphabetically with `<` and `>` (letter by letter, and a word that is a prefix of another comes first: `'pea' < 'peach'`). Uppercase letters sort before lowercase ones, so every word here is lowercase. Return `true` when `word` is stored in a BST of words.
- **Input:** `root`: the root of a BST of lowercase words, or `null`. `word`: a lowercase word.
- **Output:** `true` or `false`.
- **Constraints:** Distinct words; at most 10,000 nodes.
- **Example:**

  ```text
  Tree ['mango', 'apple', 'peach', null, 'banana']       mango
                                                         /    \
                                                    apple    peach
                                                        \
                                                      banana
  Input:  containsWord(tree, 'banana')
  Output: true
  Input:  containsWord(tree, 'cherry')
  Output: false
  Input:  containsWord(tree, 'pea')
  Output: false
  ```

- **Explanation:** For `'banana'`: it comes after `'apple'` but before `'mango'`, so the path is mango, apple, banana. For `'cherry'`: it is before `'mango'`, after `'apple'` and after `'banana'`, where the path ends. `'pea'` is alphabetically before `'peach'`, whose left slot is empty.
- **Hints:**
  - **Hint 1:** The search walk does not care whether the values are numbers or words, as long as `<` and `===` make sense for them.
  - **Hint 2:** Use the same loop as Problem 04 and compare `word` with `current.value`.
  - **Hint 3:** `current = root`; while current is not null: if `word` equals `current.value` return true; if `word < current.value` go left, otherwise go right; return false after the loop.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function containsWord(root, word) {
    // TODO: return true when word is stored in the tree of words
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Height for an Insertion Order

- **Difficulty:** Beginner
- **Concepts:** insertion order decides the shape, height in edges
- **Problem description:** The same values can build a short tree or a tall one, depending on the order they arrive. Insert the values one by one, in the given order, into an empty BST, and return the height of the resulting tree in edges (one node has height 0; the empty tree has height -1). Repeated values are ignored.
- **Input:** `values`: an array of numbers.
- **Output:** The height of the BST after inserting them in order.
- **Constraints:** `0 <= values.length <= 2000`. The input array is not changed.
- **Example:**

  ```text
  Input:  heightForOrder([4, 2, 6, 1, 3, 5, 7])
  Output: 2           a full tree with three levels
  Input:  heightForOrder([1, 2, 3, 4, 5, 6, 7])
  Output: 6           a stick of seven nodes
  Input:  heightForOrder([])
  Output: -1
  ```

- **Explanation:** In the first order each value fits into a fresh spot at depth 2 at most. In the second order every value is larger than all before it, so each goes right of the previous one, six edges deep.
- **Hints:**
  - **Hint 1:** You need an insert and a height. Write both as small helpers.
  - **Hint 2:** Height of a node: an empty subtree is -1; otherwise 1 plus the larger of its two children's heights.
  - **Hint 3:** `root = null`; for each value `root = insert(root, value)`; return `height(root)` where `height(null)` is -1 and `height(node)` is `1 + max(height(left), height(right))`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function heightForOrder(values) {
    // TODO: insert the values in order, then return the height in edges
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Within the Span of the Tree

- **Difficulty:** Beginner
- **Concepts:** smallest and largest, span versus membership
- **Problem description:** The **span** of a BST is the range from its smallest to its largest stored value. Return `true` when `value` lies inside the span (between the smallest and the largest, inclusive), even if the value itself is **not** stored. An empty tree has no span, so return `false`. This tells you "could this value ever belong here?", and it takes one walk down each edge, not a search.
- **Input:** `root`: the root of a BST, or `null`. `value`: a number.
- **Output:** `true` or `false`.
- **Constraints:** Values are distinct numbers.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14]
  Input:  isWithinSpan(tree, 5)
  Output: true           5 is not stored, but 1 <= 5 <= 14
  Input:  isWithinSpan(tree, 20)
  Output: false
  Input:  isWithinSpan(null, 5)
  Output: false
  ```

- **Explanation:** The smallest value is 1 and the largest is 14. 5 lies between them, 20 does not.
- **Hints:**
  - **Hint 1:** Which two values define the span, and how do you reach each?
  - **Hint 2:** Walk left to the smallest and right to the largest, then compare.
  - **Hint 3:** If the tree is empty return `false`. Otherwise find the smallest by following `left`, the largest by following `right`, and return `value >= smallest && value <= largest`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isWithinSpan(root, value) {
    // TODO: return true when smallest <= value <= largest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Remove the Smallest

- **Difficulty:** Beginner
- **Concepts:** the one-child case, a parent finger
- **Problem description:** Remove the node holding the smallest value and return the root of the resulting tree. The smallest node never has a left child, but it may have a right child: that child (with its whole subtree) takes its place. If the smallest node is the root, the new root is the root's right child. The empty tree stays empty.
- **Input:** `root`: the root of a BST, or `null`.
- **Output:** The root of the tree after removing the smallest value.
- **Constraints:** Values are distinct. Do not use recursion on tall trees: use a loop.
- **Example:**

  ```text
  Input:  removeSmallest(tree 8(3(1,6),10))
  Output: 8(3(.,6),10)
  Input:  removeSmallest(tree 8(3(.,6),10))
  Output: 8(6,10)           3 had a right child, 6, which moves up
  Input:  removeSmallest(tree 8(.,10))
  Output: 10                the root was the smallest
  ```

- **Explanation:** In the first tree the smallest is the leaf 1, so 3's left arrow becomes `null`. In the second, 3 is the smallest and its right child 6 takes its place under 8.
- **Hints:**
  - **Hint 1:** The root can be the smallest node. Handle that case first.
  - **Hint 2:** Otherwise walk left while the **grandchild** `parent.left.left` exists, so that `parent` stops on the node just above the smallest.
  - **Hint 3:** If `root` is `null` return `null`; if `root.left` is `null` return `root.right`; else `parent = root`; while `parent.left.left` is not null move `parent` left; then set `parent.left = parent.left.right` and return `root`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function removeSmallest(root) {
    // TODO: remove the node with the smallest value and return the new root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Delete a Leaf or One-Child Node

- **Difficulty:** Beginner
- **Concepts:** delete cases 1 and 2, storing back the returned subtree
- **Problem description:** Delete the node holding `target`, but only when it has **at most one child**. A leaf is removed; a node with one child is replaced by that child. If the node has two children, or the value is not stored, leave the tree unchanged (the two-child case is Problem 31). Return the root.
- **Input:** `root`: the root of a BST, or `null`. `target`: a number.
- **Output:** The root of the tree after the delete.
- **Constraints:** Values are distinct; at most 10,000 nodes, height at most 1,000.
- **Example:**

  ```text
  Tree 8(3(1,6),10(.,14))
  Input:  deleteSimpleNode(tree, 1)
  Output: 8(3(.,6),10(.,14))       a leaf is removed
  Input:  deleteSimpleNode(tree, 10)
  Output: 8(3(1,6),14)             10 had one child, 14, which takes its place
  Input:  deleteSimpleNode(tree, 3)
  Output: 8(3(1,6),10(.,14))       two children: unchanged
  ```

- **Explanation:** After finding the target by the usual search, a missing left child means the right child (possibly `null`) takes over; a missing right child means the left child takes over.
- **Hints:**
  - **Hint 1:** Use the recursive shape: go left or right until the value matches, storing back the returned subtree.
  - **Hint 2:** At the match, check "no left child" and "no right child". One `return` of the other child covers both leaf and one-child cases.
  - **Hint 3:** `null` returns `null`; smaller: `root.left = recurse(root.left)`; larger: mirror; match: if `left` is null return `right`; if `right` is null return `left`; else return `root`. Do not forget `return root` after the smaller and larger cases.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function deleteSimpleNode(root, target) {
    // TODO: delete target if it has at most one child; otherwise leave the tree alone
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Does the Value Fit Its Bounds

- **Difficulty:** Beginner
- **Concepts:** strict comparison with limits, `null` as "no limit"
- **Problem description:** Validating a BST means checking that every node lies strictly between a lower and an upper limit that tighten as you descend. Write the single check used at each node: does `value` lie **strictly** between `low` and `high`? A limit of `null` means "no limit on that side". Equal to a limit is **not** allowed, because the tree stores distinct values.
- **Input:** `value`: a number. `low`, `high`: a number or `null`.
- **Output:** `true` or `false`.
- **Constraints:** If both limits are numbers, `low < high`.
- **Example:**

  ```text
  Input:  fitsBounds(5, 3, 8)
  Output: true
  Input:  fitsBounds(8, 3, 8)
  Output: false         equal to the upper limit
  Input:  fitsBounds(-100, null, 0)
  Output: true          no lower limit
  Input:  fitsBounds(2, 3, null)
  Output: false         below the lower limit
  ```

- **Explanation:** 5 is above 3 and below 8. 8 equals the upper limit, which is not strictly below it.
- **Hints:**
  - **Hint 1:** Each limit can be absent. Check the limit exists before comparing with it.
  - **Hint 2:** Reject when `value <= low` (if there is a low) or `value >= high` (if there is a high).
  - **Hint 3:** If `low` is not `null` and `value <= low` return `false`; if `high` is not `null` and `value >= high` return `false`; otherwise return `true`.
- **Starter code:**

  ```js
  function fitsBounds(value, low, high) {
    // TODO: true when low < value < high, where null means "no limit"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Successor of a Value

- **Difficulty:** Basic
- **Concepts:** inorder successor, a candidate remembered on left turns
- **Problem description:** The **successor** of a stored value is the next larger stored value. Find it by walking down from the root (there are no parent arrows) and remembering the best candidate; return `null` for the largest value. By hand: with a right subtree the successor is that subtree's smallest value; otherwise it is the nearest ancestor you passed by turning **left**.
- **Input:** `root`: the root of a BST. `value`: a value that **is** stored in the tree.
- **Output:** The successor's value, or `null`.
- **Constraints:** Values are distinct; `value` is stored.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  successorOf(tree, 3)
  Output: 4            3 has a right subtree; its smallest value is 4
  Input:  successorOf(tree, 7)
  Output: 8            7 is a leaf; the nearest larger ancestor is 8
  Input:  successorOf(tree, 14)
  Output: null         14 is the largest
  ```

- **Explanation:** For 7 the path is 8, 3, 6, 7: the only left turn is at 8, so 8 is the answer. For 3: the left turn at 8 makes 8 the candidate; at 3 itself the walk goes right to 6, where a left turn makes 6 the candidate, and a left turn at 4 makes 4 the candidate. The walk then falls off the tree, so the answer is 4.
- **Hints:**
  - **Hint 1:** At a node larger than `value`, that node is a possible successor, but a closer one may be on its left.
  - **Hint 2:** At a node that is smaller than or equal to `value`, the successor cannot be here, or on the left, so go right.
  - **Hint 3:** `candidate = null`; walk from the root: if `value < current.value` set `candidate = current.value` and go left; otherwise go right. Return `candidate` when you fall off.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function successorOf(root, value) {
    // TODO: return the next larger stored value, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Predecessor and Successor Together

- **Difficulty:** Basic
- **Concepts:** predecessor and successor together, a value that may be absent
- **Problem description:** Return the two stored values that surround `value`: `before` is the largest stored value **smaller** than `value`, and `after` is the smallest stored value **larger** than it. The value may or may not be stored. Use `null` for a missing neighbour. This is the kind of query a hash table cannot answer ("which bookings are on either side of 3 pm?").
- **Input:** `root`: the root of a BST, or `null`. `value`: a number.
- **Output:** An object `{ before, after }`.
- **Constraints:** Values are distinct numbers.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  neighboursOf(tree, 5)
  Output: { before: 4, after: 6 }          5 is not stored
  Input:  neighboursOf(tree, 8)
  Output: { before: 7, after: 10 }         8 is stored: its own neighbours
  Input:  neighboursOf(tree, 0)
  Output: { before: null, after: 1 }
  ```

- **Explanation:** For 5 the walk passes 8 (a larger node: candidate for `after`), 3 (smaller: candidate for `before`), 6 (larger: better `after`), 4 (smaller: better `before`). For a stored value such as 8, the neighbours are deeper: the largest value in its left subtree and the smallest in its right subtree.
- **Hints:**
  - **Hint 1:** Keep two candidates, `before` and `after`, both starting as `null`.
  - **Hint 2:** A node larger than `value` updates `after` and sends you left; a smaller node updates `before` and sends you right.
  - **Hint 3:** When you meet a node equal to `value`, its neighbours may be deeper: the rightmost node of its left subtree (if any) beats `before`, and the leftmost node of its right subtree (if any) beats `after`. Then stop.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function neighboursOf(root, value) {
    // TODO: return { before, after } for the value, using null when there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Kth Smallest in a BST

- **Difficulty:** Basic
- **Concepts:** inorder order, counting, stopping early
- **Problem description:** Return the k-th smallest value in a BST, counting from 1 (`k = 1` is the smallest). Because an inorder walk visits values from smallest to largest, count the nodes as you visit them and stop at the k-th. Return `null` when `k` is smaller than 1 or larger than the number of nodes.
- **Input:** `root`: the root of a BST, or `null`. `k`: a whole number.
- **Output:** The k-th smallest value, or `null`.
- **Constraints:** Values are distinct; at most 10,000 nodes, height at most 1,000.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]   (inorder: 1 3 4 6 7 8 10 13 14)
  Input:  kthSmallest(tree, 4)
  Output: 6
  Input:  kthSmallest(tree, 1)
  Output: 1
  Input:  kthSmallest(tree, 10)
  Output: null
  ```

- **Explanation:** The fourth value visited in sorted order is 6. There are only nine values, so a tenth does not exist.
- **Hints:**
  - **Hint 1:** What does an inorder walk give you for a BST?
  - **Hint 2:** Keep a counter outside the recursive function. After finishing the left subtree, add one for the current node.
  - **Hint 3:** `visit(node)`: do nothing for `null` or when the answer is already found; `visit(left)`; if not found, count this node and if the count equals k record its value; then `visit(right)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function kthSmallest(root, k) {
    // TODO: return the k-th smallest value (1-based), or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Kth Largest in a BST

- **Difficulty:** Basic
- **Concepts:** reverse inorder, an explicit stack
- **Problem description:** Return the k-th **largest** value (`k = 1` is the largest). Walk the tree in **reverse** inorder (right subtree, node, left subtree), which visits values from largest to smallest, and use your own stack instead of recursion. Return `null` when `k` is smaller than 1 or larger than the number of nodes.
- **Input:** `root`: the root of a BST, or `null`. `k`: a whole number.
- **Output:** The k-th largest value, or `null`.
- **Constraints:** Values are distinct. The tree may be a chain of 50,000 nodes.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  kthLargest(tree, 1)
  Output: 14
  Input:  kthLargest(tree, 3)
  Output: 10
  Input:  kthLargest(tree, 0)
  Output: null
  ```

- **Explanation:** Largest first: 14, 13, 10, 8, 7, 6, 4, 3, 1. The third is 10.
- **Hints:**
  - **Hint 1:** The stack remembers the nodes whose own value and left subtree are still waiting.
  - **Hint 2:** Push nodes while moving right as far as possible; pop one, count it, then move to its left child.
  - **Hint 3:** `current = root`; repeat while `current` is not null or the stack is not empty: push and move right while possible; pop into `current`; count it, and return its value if the count equals k; set `current = current.left`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function kthLargest(root, k) {
    // TODO: return the k-th largest value (1-based), or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Range Sum of a BST

- **Difficulty:** Basic
- **Concepts:** pruning with the ordering rule, inclusive range
- **Problem description:** Return the sum of all stored values `v` with `low <= v <= high`. Do not look at every node: if a node is smaller than `low`, it and its whole left subtree are too small; if it is larger than `high`, it and its whole right subtree are too large. Skip those subtrees.
- **Input:** `root`: the root of a BST, or `null`. `low`, `high`: numbers with `low <= high`.
- **Output:** The sum (0 when nothing is in the range).
- **Constraints:** Values are distinct; at most 10,000 nodes, height at most 1,000.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  rangeSum(tree, 4, 10)
  Output: 35        4 + 6 + 7 + 8 + 10
  Input:  rangeSum(tree, 11, 20)
  Output: 27        13 + 14
  Input:  rangeSum(tree, 100, 200)
  Output: 0
  ```

- **Explanation:** For `4..10`: node 8 is inside. Its left subtree is searched, where 3 is too small (skip it and its left subtree, look right) and 6, 4, 7 are inside; on the right, 10 is inside and 14 is too large (skip it, look left, which holds 13: too large, nothing left).
- **Hints:**
  - **Hint 1:** Three cases for a node: below the range, above the range, inside it.
  - **Hint 2:** Below `low`: only the right subtree can help. Above `high`: only the left subtree can help.
  - **Hint 3:** `null` gives 0; `value < low` returns the answer for `right`; `value > high` returns the answer for `left`; otherwise return `value` plus the answers for both sides.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function rangeSum(root, low, high) {
    // TODO: return the sum of the values from low to high (inclusive)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Validate a BST

- **Difficulty:** Basic
- **Concepts:** the ordering invariant, limits passed down, strict comparison
- **Problem description:** Return `true` when the binary tree obeys the BST ordering rule: for **every** node, all values in its left subtree are smaller and all values in its right subtree are larger. Equal values are not allowed. Checking each node against its own children is not enough (see Problem 27): carry a `low` and a `high` limit down the tree and make every node lie strictly between them.
- **Input:** `root`: the root of a binary tree of numbers, or `null`.
- **Output:** `true` or `false`.
- **Constraints:** At most 10,000 nodes, height at most 1,000; values may be negative or decimal.
- **Example:**

  ```text
  Input:  isValidBst(tree [8, 3, 10, 1, 6])
  Output: true
  Input:  isValidBst(tree [5, 1, 6, null, null, 4, 7])
  Output: false         4 is in the right subtree of 5 but is smaller than 5
  Input:  isValidBst(tree [2, 2])
  Output: false         an equal value on the left
  Input:  isValidBst(null)
  Output: true
  ```

- **Explanation:** In the second tree the limits at node 4 are `(5, 6)`, because it is to the right of 5 and to the left of 6. The value 4 is not above 5, so the tree is rejected even though 4 is smaller than its parent 6, which looks fine on its own.
- **Hints:**
  - **Hint 1:** Each node has an allowed interval. What is the interval for the root?
  - **Hint 2:** Going left, the node's value becomes the new upper limit; going right, it becomes the new lower limit.
  - **Hint 3:** `check(node, low, high)`: `null` is valid; if `node.value <= low` or `node.value >= high` return `false`; return `check(left, low, node.value)` and `check(right, node.value, high)`. Start with `-Infinity` and `Infinity`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isValidBst(root) {
    // TODO: return true when the tree obeys the BST ordering rule
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Fool the Local Check

- **Difficulty:** Basic
- **Concepts:** why parent-and-child checks fail, building a counterexample
- **Problem description:** The function `isValidLocalOnly` in the starter code checks only each node against its two children. It is **wrong**: it accepts some trees that are not BSTs. Build a counterexample: return a binary tree of **at most 4 nodes** with distinct values for which `isValidLocalOnly` says `true` although the tree breaks the ordering rule. Seeing why it passes is the lesson.
- **Input:** None.
- **Output:** The root of such a tree.
- **Constraints:** At most 4 nodes; all values distinct numbers.
- **Example:**

  ```text
  isValidLocalOnly(tree [5, 3, 8])                      -> true    and it really is a BST
  isValidLocalOnly(tree [5, 1, 6, null, null, 4, 7])    -> true    but it is NOT a BST (4 is right of 5)
  Your job: a tree with at most 4 nodes that the check accepts and that is not a BST.
  ```

- **Explanation:** The second tree is the five-node example from the lesson. Every parent-child pair looks fine, but the 4 hangs in the right subtree of 5. Can you do it with fewer nodes?
- **Hints:**
  - **Hint 1:** The broken pair of values must be a node and a **grandchild**, not a node and its child.
  - **Hint 2:** Give the root a child on one side, and give that child a child that is on the correct side of its parent but on the wrong side of the root.
  - **Hint 3:** Take a root, add a right child that is larger, then give that child a left child that is smaller than the child but also smaller than the root. Three nodes are enough.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  // Checks only parent versus child. It is NOT a correct BST validator.
  function isValidLocalOnly(node) {
    if (node === null) {
      return true;
    }
    if (node.left !== null && node.left.value >= node.value) {
      return false;
    }
    if (node.right !== null && node.right.value <= node.value) {
      return false;
    }
    return isValidLocalOnly(node.left) && isValidLocalOnly(node.right);
  }

  function buildLocalTrap() {
    // TODO: return a tree of at most 4 nodes that passes isValidLocalOnly but is not a BST
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Lowest Common Ancestor in a BST

- **Difficulty:** Basic
- **Concepts:** following where two values split, a node as its own ancestor
- **Problem description:** The **lowest common ancestor** (LCA) of two stored values is the lowest node that has both of them in its subtree; a node counts as part of its own subtree. In a BST you can find it without searching for either value: start at the root, and as long as both values are smaller than the current node go left, and as long as both are larger go right. The first node where they split (or that equals one of them) is the answer. Return its value.
- **Input:** `root`: the root of a BST. `p`, `q`: two values that are both stored in the tree (they may be equal).
- **Output:** The value of the lowest common ancestor.
- **Constraints:** Values are distinct; `p` and `q` are stored.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  lowestCommonAncestor(tree, 4, 7)
  Output: 6
  Input:  lowestCommonAncestor(tree, 1, 14)
  Output: 8
  Input:  lowestCommonAncestor(tree, 3, 7)
  Output: 3        3 is an ancestor of 7, and a node is its own ancestor
  ```

- **Explanation:** For 4 and 7: at 8 both are smaller (go left); at 3 both are larger (go right); at 6 one is smaller and one is larger, so the paths to 4 and 7 separate here.
- **Hints:**
  - **Hint 1:** If both values are on the same side of the current node, the answer is on that side.
  - **Hint 2:** If they are on different sides, or one of them equals the current node, you found the split.
  - **Hint 3:** `current = root`; repeat: if `p` and `q` are both smaller than `current.value` go left; else if both are larger go right; otherwise return `current.value`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function lowestCommonAncestor(root, p, q) {
    // TODO: return the value of the lowest common ancestor of p and q
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Is One Value an Ancestor of Another

- **Difficulty:** Basic
- **Concepts:** the search path, ancestors, reasoning about order of visits
- **Problem description:** A node is a (proper) **ancestor** of another when it lies on the path from the root down to that other node, strictly above it. Return `true` when the node holding `ancestorValue` is an ancestor of the node holding `descendantValue`. Return `false` if either value is missing, or if both values are the same node.
- **Input:** `root`: the root of a BST, or `null`. `ancestorValue`, `descendantValue`: numbers.
- **Output:** `true` or `false`.
- **Constraints:** Values are distinct.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  isAncestorOf(tree, 3, 7)
  Output: true          the path to 7 is 8, 3, 6, 7
  Input:  isAncestorOf(tree, 10, 7)
  Output: false         10 is not on the path to 7
  Input:  isAncestorOf(tree, 7, 7)
  Output: false         a node is not its own proper ancestor
  ```

- **Explanation:** Searching for the descendant visits exactly the nodes above it, then it. If `ancestorValue` appears among the nodes visited before the descendant is reached, it is an ancestor.
- **Hints:**
  - **Hint 1:** Search for `descendantValue` and look at which values you pass on the way.
  - **Hint 2:** Use a flag `seen` that becomes true when you pass `ancestorValue`.
  - **Hint 3:** Walk toward `descendantValue`: if the current node equals it, return `seen`; if the current node equals `ancestorValue`, set `seen = true`; move left or right. If you fall off the tree, return `false`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isAncestorOf(root, ancestorValue, descendantValue) {
    // TODO: return true when ancestorValue is on the path above descendantValue
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Sorted Array to Balanced BST

- **Difficulty:** Basic
- **Concepts:** divide and conquer, the middle becomes the root, balance
- **Problem description:** Build a BST of minimal height from an array sorted in increasing order. The middle element is the root; the left subtree is built from the elements before it and the right subtree from the elements after it, in the same way. For an even number of elements use the **left** of the two middle ones (index `Math.floor((from + to) / 2)`). Pass index limits instead of copying the array.
- **Input:** `sorted`: an array of distinct numbers in increasing order (possibly empty).
- **Output:** The root of the tree (`null` for an empty array).
- **Constraints:** `0 <= sorted.length <= 5000`. The recursion depth stays about log2(n).
- **Example:**

  ```text
  Input:  sortedArrayToBst([1, 2, 3, 4, 5, 6, 7])
  Output: 4(2(1,3),6(5,7))
  Input:  sortedArrayToBst([1, 2, 3, 4])
  Output: 2(1,3(.,4))
  Input:  sortedArrayToBst([])
  Output: null
  ```

- **Explanation:** For seven values the middle is 4; the left half `1 2 3` has middle 2 and the right half `5 6 7` has middle 6. For four values the middle index is 1 (value 2); the right part `3 4` has indices 2 to 3, middle index 2 (value 3), leaving 4 as its right child.
- **Hints:**
  - **Hint 1:** Think recursively: a tree is a root plus a left tree and a right tree built the same way from smaller parts.
  - **Hint 2:** A helper that takes `from` and `to` indices avoids copying; `from > to` means an empty part.
  - **Hint 3:** `build(from, to)`: if `from > to` return `null`; `middle = Math.floor((from + to) / 2)`; return a node holding `sorted[middle]` with `left = build(from, middle - 1)` and `right = build(middle + 1, to)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function sortedArrayToBst(sorted) {
    // TODO: build a balanced BST from the sorted array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Delete a Value in All Three Cases

- **Difficulty:** Intermediate
- **Concepts:** delete, three cases, the inorder predecessor, storing back subtrees
- **Problem description:** Delete the node holding `target` from the BST and return the root of the resulting tree. A leaf is removed; a node with one child is replaced by that child. For a node with **two children** the lesson copies up the successor; here use the mirror image so that your tree has a predictable shape: copy up the **predecessor** (the largest value in the left subtree), then delete that value from the left subtree. If the value is not stored, change nothing.
- **Input:** `root`: the root of a BST, or `null`. `target`: a number.
- **Output:** The root of the tree after the delete.
- **Constraints:** Values are distinct; at most 10,000 nodes, height at most 1,000.
- **Example:**

  ```text
  Tree 8(3(1,6(4,7)),10(.,14(13,.)))
  Input:  deleteValue(tree, 4)
  Output: 8(3(1,6(.,7)),10(.,14(13,.)))          a leaf
  Input:  deleteValue(tree, 3)
  Output: 8(1(.,6(4,7)),10(.,14(13,.)))          two children: 1 (the largest on the left) moves up
  Input:  deleteValue(tree, 8)
  Output: 7(3(1,6(4,.)),10(.,14(13,.)))          the root: 7 is the largest value on its left
  ```

- **Explanation:** Node 3 has two children. Its left subtree is just the leaf 1, so the predecessor is 1: copy it into node 3's place and remove the old leaf. For the root 8, the largest value of the left subtree is found by going left once (to 3) and then right as far as possible (6, then 7).
- **Hints:**
  - **Hint 1:** First find the node with the usual recursive search, storing back what each call returns.
  - **Hint 2:** A missing left child means the right child takes over, and a missing right child means the left child takes over. That already covers leaves.
  - **Hint 3:** With two children: find the predecessor, which is the rightmost node of `root.left`; copy its value into `root.value`; then `root.left = deleteValue(root.left, thatValue)`; return `root`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function deleteValue(root, target) {
    // TODO: delete target (use the predecessor for two children) and return the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Closest Stored Value in a BST

- **Difficulty:** Intermediate
- **Concepts:** nearest stored value, candidates on the search path, ties
- **Problem description:** Return the stored value that is closest to `target` (smallest absolute difference). If two values are equally close, return the **smaller** one. Return `null` for an empty tree. You do not need to visit the whole tree: the closest value is the floor or the ceiling of the target, and both lie on the search path.
- **Input:** `root`: the root of a BST, or `null`. `target`: a number.
- **Output:** The closest stored value, or `null`.
- **Constraints:** Values are distinct integers; `target` is an integer.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  closestValue(tree, 12)
  Output: 13
  Input:  closestValue(tree, 5)
  Output: 4         4 and 6 are equally close; the smaller wins
  Input:  closestValue(tree, 100)
  Output: 14
  ```

- **Explanation:** For 12 the search path is 8, 10, 14, 13: the differences are 4, 2, 2, 1, so 13 is the closest. For 5, both 4 and 6 are 1 away.
- **Hints:**
  - **Hint 1:** Walk as in a search, and compare every node you pass with the best one so far.
  - **Hint 2:** A node is better when its distance is smaller, or equal with a smaller value.
  - **Hint 3:** `best = root.value`; at each node compute `Math.abs(current.value - target)`; replace `best` when the distance is smaller or (equal and the value is smaller); then go left if the target is smaller, right otherwise.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function closestValue(root, target) {
    // TODO: return the stored value nearest to target (smaller on ties), or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: First Out-of-Order Value

- **Difficulty:** Intermediate
- **Concepts:** inorder with a previous value, an alternative validator
- **Problem description:** For a BST an inorder walk is strictly increasing, so a binary tree is a BST exactly when its inorder sequence is strictly increasing. Walk the tree inorder (use your own stack, so tall trees are safe) and return the **first value that is not larger than the value before it**. Return `null` when the whole sequence is strictly increasing (the tree is a valid BST).
- **Input:** `root`: the root of a binary tree of numbers, or `null`.
- **Output:** The first out-of-order value in inorder, or `null`.
- **Constraints:** At most 50,000 nodes.
- **Example:**

  ```text
  Input:  firstOutOfOrder(tree [8, 3, 10, 1, 6])
  Output: null              inorder 1 3 6 8 10
  Input:  firstOutOfOrder(tree [5, 1, 6, null, null, 4, 7])
  Output: 4                 inorder 1 5 4 6 7: 4 comes after 5
  Input:  firstOutOfOrder(tree [2, 2])
  Output: 2                 inorder 2 2: the second 2 is not larger
  ```

- **Explanation:** In the second tree the inorder values are 1, 5, 4, 6, 7. The 4 is the first one that fails to exceed its predecessor 5.
- **Hints:**
  - **Hint 1:** What does a stack-based inorder traversal look like? Push left spine, pop, visit, move right.
  - **Hint 2:** Keep `previous`, the value visited just before. It starts as `null` (nothing before the first value).
  - **Hint 3:** At each visit: if `previous` is not `null` and the current value is `<= previous`, return the current value; otherwise set `previous` to it. After the whole walk return `null`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function firstOutOfOrder(root) {
    // TODO: return the first inorder value that is not larger than the one before it, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Smallest Gap Between Values

- **Difficulty:** Intermediate
- **Concepts:** neighbours in sorted order, inorder with a previous value
- **Problem description:** Return the smallest difference between any two stored values of a BST. Comparing every pair would work but is slow. The two values closest to each other are always **neighbours in sorted order**, and an inorder walk visits values in sorted order, so it is enough to compare each value with the one visited just before it. Return `null` when the tree has fewer than two values.
- **Input:** `root`: the root of a BST, or `null`.
- **Output:** The smallest difference (a positive number), or `null`.
- **Constraints:** Values are distinct numbers.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]   (inorder 1 3 4 6 7 8 10 13 14)
  Input:  smallestGap(tree)
  Output: 1
  Input:  smallestGap(tree [10, 5, 20])
  Output: 5
  Input:  smallestGap(tree [7])
  Output: null
  ```

- **Explanation:** In sorted order the gaps are 2, 1, 2, 1, 1, 2, 3, 1; the smallest is 1. In `[10, 5, 20]` the sorted values 5, 10, 20 have gaps 5 and 10.
- **Hints:**
  - **Hint 1:** If values are sorted, can the closest pair ever be two values with another value between them?
  - **Hint 2:** Walk inorder and remember the previous value.
  - **Hint 3:** `previous = null`, `best = null`; at each visited value, if `previous` exists compute `value - previous` and keep the smaller; then `previous = value`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function smallestGap(root) {
    // TODO: return the smallest difference between two stored values, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Two Sum in a BST

- **Difficulty:** Intermediate
- **Concepts:** using BST search as a tool, two different nodes
- **Problem description:** Return `true` when two **different** nodes of the BST hold values that add up to `target`. For every node, the partner it needs is `target - value`: look for that partner with a BST search instead of scanning the whole tree. A node cannot be paired with itself, so a value that needs itself as its partner (such as 4 for a target of 8) does not count. The improved solution uses a `Set` to see a faster way.
- **Input:** `root`: the root of a BST, or `null`. `target`: a number.
- **Output:** `true` or `false`.
- **Constraints:** Values are distinct integers; at most 5,000 nodes, height at most 1,000.
- **Example:**

  ```text
  Tree [4, 2, 6]
  Input:  hasTwoSum(tree, 8)
  Output: true            2 + 6
  Input:  hasTwoSum(tree, 4)
  Output: false           only 2 + 2 would work, and that needs the same node twice
  Input:  hasTwoSum(null, 5)
  Output: false
  ```

- **Explanation:** For a target of 8: the node 2 needs 6, and 6 is stored in a different node. For a target of 4: the node 2 needs 2, which is itself, so it does not count; 4 needs 0 and 6 needs -2, which are not stored.
- **Hints:**
  - **Hint 1:** Break the task in two: visiting every node, and asking "is this number stored?".
  - **Hint 2:** The second question is a BST search. Write it as a small helper.
  - **Hint 3:** For each node compute `need = target - node.value`; if `need !== node.value` and a search finds `need`, return `true`. Visit the left and right subtrees too, and return `false` at the end.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function hasTwoSum(root, target) {
    // TODO: return true when two different nodes add up to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Rebuild a Tree from Its Preorder

- **Difficulty:** Intermediate
- **Concepts:** insertion order fixes the shape, preorder lists parents before children
- **Problem description:** A preorder walk of a tree lists each node **before** its left subtree and its right subtree. Given the preorder list of a BST, rebuild the exact original tree. The key fact: if you insert the values into an empty BST in preorder order, every node is inserted after its parent, so each lands in its original place. Return the root. The improved solution rebuilds the tree in one pass using upper limits.
- **Input:** `preorder`: an array of distinct numbers that is the preorder of some BST (possibly empty).
- **Output:** The root of the rebuilt tree, or `null` for an empty array.
- **Constraints:** `0 <= preorder.length <= 2000`; the input is always a valid preorder of a BST.
- **Example:**

  ```text
  Input:  rebuildFromPreorder([8, 3, 1, 6, 4, 7, 10, 14, 13])
  Output: 8(3(1,6(4,7)),10(.,14(13,.)))
  Input:  rebuildFromPreorder([2, 1, 3])
  Output: 2(1,3)
  Input:  rebuildFromPreorder([])
  Output: null
  ```

- **Explanation:** 8 comes first, so it is the root. 3, 1, 6, 4, 7 are all smaller than 8: they form the left subtree, and 10, 14, 13 form the right subtree. Inserting in the given order puts each value under the node that precedes it in the tree.
- **Hints:**
  - **Hint 1:** Which element of the list is always the root?
  - **Hint 2:** Inserting every value, in order, into an empty BST reproduces the tree. You already know how to insert.
  - **Hint 3:** `root = null`; for each value in the array, insert it (walk down, attach a leaf where the walk falls off); return `root`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function rebuildFromPreorder(preorder) {
    // TODO: rebuild the BST whose preorder is the given array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Convert to a Greater Tree

- **Difficulty:** Intermediate
- **Concepts:** reverse inorder, a running total, changing values in place
- **Problem description:** Change every node's value to **its original value plus the sum of all original values that are larger**. Do it **in place** (no new nodes) in one pass: visit the nodes from the largest to the smallest (right subtree, node, left subtree), keep a running total of the values already visited, and add it to each node. Return the root.
- **Input:** `root`: the root of a BST of numbers, or `null`.
- **Output:** The same root, now holding the new values.
- **Constraints:** At most 10,000 nodes, height at most 1,000; distinct values.
- **Example:**

  ```text
  Input:  convertToGreaterTree(5(2,13))
  Output: 18(20,13)
  Input:  convertToGreaterTree(7)
  Output: 7
  ```

- **Explanation:** The values from largest to smallest are 13, 5, 2. 13 has nothing larger, so it stays 13. 5 becomes 5 + 13 = 18. 2 becomes 2 + 13 + 5 = 20.
- **Hints:**
  - **Hint 1:** In which order must the nodes be visited so that "everything larger" has been seen already?
  - **Hint 2:** Keep one running total shared by all recursive calls.
  - **Hint 3:** `visit(node)`: if `null` return; `visit(node.right)`; `total = total + node.value`; `node.value = total`; `visit(node.left)`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function convertToGreaterTree(root) {
    // TODO: replace each value by itself plus all larger values; return the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: LCA When Values May Be Missing

- **Difficulty:** Intermediate
- **Concepts:** guarding an algorithm's assumptions, combining search and LCA
- **Problem description:** The walk from Problem 28 assumes both values are stored. If one is missing it still returns some node, which is a wrong answer. Write a safer version: return the value of the lowest common ancestor of `p` and `q` only when **both** are stored in the tree, and `null` otherwise.
- **Input:** `root`: the root of a BST, or `null`. `p`, `q`: numbers that may or may not be stored.
- **Output:** The LCA's value, or `null`.
- **Constraints:** Values are distinct.
- **Example:**

  ```text
  Tree [8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]
  Input:  lcaIfBothPresent(tree, 4, 7)
  Output: 6
  Input:  lcaIfBothPresent(tree, 4, 99)
  Output: null         99 is not stored
  Input:  lcaIfBothPresent(tree, 4, 4)
  Output: 4
  ```

- **Explanation:** For 4 and 99 the unguarded walk would return 8, because 4 is smaller and 99 is larger, but 99 is not in the tree, so no common ancestor exists.
- **Hints:**
  - **Hint 1:** Which question must be answered first, before the splitting walk is meaningful?
  - **Hint 2:** Searching for a value is a short loop. Write it as a helper and call it twice.
  - **Hint 3:** If either search fails return `null`. Otherwise walk from the root: both smaller go left, both larger go right, anything else returns the current value.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function lcaIfBothPresent(root, p, q) {
    // TODO: return the lowest common ancestor's value, or null if p or q is not stored
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Is the Tree Height-Balanced

- **Difficulty:** Intermediate
- **Concepts:** balance, the AVL rule, a sentinel result
- **Problem description:** Self-balancing trees such as AVL trees keep the following invariant: for **every** node, the heights of its left and right subtrees differ by **at most 1**. A tree that obeys it has height about log2(n). Return `true` when the binary tree is height-balanced. Checking the root alone is not enough, and computing the height again at every node is wasteful: let one recursive function return the height, or a special value that means "unbalanced below".
- **Input:** `root`: the root of a binary tree, or `null`.
- **Output:** `true` or `false`.
- **Constraints:** At most 10,000 nodes, height at most 1,000. Heights are in edges (empty subtree -1).
- **Example:**

  ```text
  Input:  isHeightBalanced(3(9,20(15,7)))
  Output: true
  Input:  isHeightBalanced(1(.,2(.,3)))
  Output: false        a stick of three nodes
  Input:  isHeightBalanced(1(2(3(4,.),.),5(6,7)))
  Output: false        the root is fine, but node 2 is not
  ```

- **Explanation:** In the third tree the root's subtrees have heights 2 and 1, which is allowed, but node 2 has a left subtree of height 1 and no right subtree (height -1): they differ by 2.
- **Hints:**
  - **Hint 1:** A balanced tree needs balanced subtrees **and** a small height difference at the root.
  - **Hint 2:** Let a helper return the height, or `-2` (an impossible height) to say "unbalanced somewhere below".
  - **Hint 3:** `helper(null)` returns -1; get both child results; if either is -2 or they differ by more than 1 return -2; otherwise return `1 + max(left, right)`. The tree is balanced when the helper's answer is not -2.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function isHeightBalanced(root) {
    // TODO: return true when every node's subtree heights differ by at most 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: The Cost of Sorted Input

- **Difficulty:** Intermediate
- **Concepts:** counting operations, insertion order, O(n squared) versus O(n log n)
- **Problem description:** Count the work an insertion order causes. Insert the distinct values into an empty BST in the given order. Each time you compare the new value with a node you pass, count one comparison; the first value, inserted into the empty tree, costs 0. Return the total. Then use your function to see the difference between inserting `1..n` in sorted order and inserting them "middle first".
- **Input:** `values`: an array of distinct numbers.
- **Output:** The total number of comparisons.
- **Constraints:** `0 <= values.length <= 2000`.
- **Example:**

  ```text
  Input:  countInsertComparisons([1, 2, 3, 4, 5])
  Output: 10             0 + 1 + 2 + 3 + 4
  Input:  countInsertComparisons([3, 2, 4, 1, 5])
  Output: 6              0 + 1 + 1 + 2 + 2
  Input:  countInsertComparisons([])
  Output: 0
  ```

- **Explanation:** Sorted input builds a stick: the k-th value is compared with all k - 1 values before it. With 3 first, the tree stays short and later values pass only two nodes at most.
- **Hints:**
  - **Hint 1:** The cost of one insert is the number of nodes the new value passes.
  - **Hint 2:** Walk down as in an insert, adding 1 for every node you compare with.
  - **Hint 3:** `total = 0`; for each value after the first, walk from the root: `total = total + 1` at each node; go left or right; attach the leaf where the walk falls off. Return `total`.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function countInsertComparisons(values) {
    // TODO: insert the values in order and return the total number of comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Kth Smallest with Stored Sizes

- **Difficulty:** Medium
- **Concepts:** augmenting nodes with subtree sizes, updating sizes on insert, O(h) rank queries
- **Problem description:** Problem 23 visits up to k nodes. Make it O(h) by storing in every node the **size** of its subtree (itself plus everything below it). Complete `SizedBst`: `insert(value)` adds a new value and returns `true` (a duplicate returns `false` and changes nothing), increasing `size` on every node of the path to the new leaf; `kthSmallest(k)` returns the k-th smallest value (1-based) or `null` when `k` is out of range, using the sizes to skip subtrees; `countLessThan(value)` returns how many stored values are smaller.
- **Input:** Numbers passed to the methods; `k` is a whole number.
- **Output:** `insert`: boolean. `kthSmallest`: a value or `null`. `countLessThan`: a whole number.
- **Constraints:** At most 10,000 values; a tree may be a chain, so use loops, not recursion.
- **Example:**

  ```text
  const tree = new SizedBst();
  insert 5, 2, 8, 1, 3, 9 (all return true), then insert 5 again (returns false)
  tree.kthSmallest(1)       -> 1
  tree.kthSmallest(4)       -> 5
  tree.kthSmallest(7)       -> null
  tree.countLessThan(5)     -> 3
  tree.countLessThan(100)   -> 6
  ```

- **Explanation:** Sorted, the values are 1, 2, 3, 5, 8, 9. At the root 5 the left subtree has size 3, so the 4th smallest is the root itself. The 7th would be beyond the size 6 of the whole tree.
- **Hints:**
  - **Hint 1:** If the left subtree of a node has `leftSize` values, what is the rank (position in sorted order) of the node itself?
  - **Hint 2:** For `insert`, decide first whether the value is new (a search), so that sizes are only changed for a real insert.
  - **Hint 3:** `kthSmallest`: at a node, if `k <= leftSize` go left; if `k === leftSize + 1` return this value; otherwise subtract `leftSize + 1` from `k` and go right. `countLessThan`: at a node, if `value <= node.value` go left, else add `1 + leftSize` and go right.
- **Starter code:**

  ```js
  class SizedNode {
    constructor(value) {
      this.value = value;
      this.left = null;
      this.right = null;
      this.size = 1; // the number of nodes in the subtree rooted here, including this node
    }
  }

  class SizedBst {
    constructor() {
      this.root = null;
    }

    insert(value) {
      // TODO: add value, increasing size on every node of the path; return true, or false for a duplicate
    }

    kthSmallest(k) {
      // TODO: use the sizes to find the k-th smallest value, or null
    }

    countLessThan(value) {
      // TODO: how many stored values are smaller than value
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: A BST Iterator

- **Difficulty:** Medium
- **Concepts:** controlled inorder traversal, an explicit stack, lazy iteration
- **Problem description:** Complete the class `BstIterator`, which hands out the values of a BST one at a time in increasing order. `hasNext()` tells whether any value remains. `next()` returns the next value, or `null` when none remains. Do **not** copy all the values into an array: keep only a stack of nodes (the nodes whose own value and right subtree are still waiting), so the extra memory is O(h), not O(n). Each `next()` should do little work on average.
- **Input:** `root`: the root of a BST (possibly `null`), given to the constructor.
- **Output:** `hasNext()` returns a boolean; `next()` returns a value or `null`.
- **Constraints:** At most 50,000 nodes; the tree may be a chain.
- **Example:**

  ```text
  Tree [8, 3, 10]
  const it = new BstIterator(tree);
  it.next() -> 3     it.hasNext() -> true
  it.next() -> 8     it.next() -> 10
  it.hasNext() -> false
  it.next() -> null
  ```

- **Explanation:** The stack always holds the path to the next value. After popping a node, its right subtree comes next, so we push the left spine of that right subtree.
- **Hints:**
  - **Hint 1:** Where is the smallest value, and which nodes lie on the way to it?
  - **Hint 2:** Write a helper that pushes a node and all the nodes down its left spine.
  - **Hint 3:** The constructor pushes the left spine of `root`. `next()` pops a node, pushes the left spine of its right child, and returns the popped value. `hasNext()` asks whether the stack is empty.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  class BstIterator {
    constructor(root) {
      this.stack = [];
      // TODO: prepare the stack so that the smallest value is on top
    }

    hasNext() {
      // TODO: true when a value remains
    }

    next() {
      // TODO: return the next value in increasing order, or null when none remains
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Trim a BST to a Range

- **Difficulty:** Medium
- **Concepts:** pruning, reattaching subtrees, returning a new subtree root
- **Problem description:** Remove every node whose value is outside `[low, high]` (inclusive) and return the root of the remaining tree. The nodes that stay keep their relative structure, and the result is still a valid BST. Use the ordering rule: if a node is **below** `low`, it and its whole left subtree are discarded, and the answer is the trimmed **right** subtree; if it is **above** `high`, the answer is the trimmed **left** subtree.
- **Input:** `root`: the root of a BST, or `null`. `low`, `high`: numbers with `low <= high`.
- **Output:** The root of the trimmed tree, or `null` if nothing remains.
- **Constraints:** At most 10,000 nodes, height at most 1,000; distinct values.
- **Example:**

  ```text
  Tree 8(3(1,6(4,7)),10(.,14(13,.)))
  Input:  trimToRange(tree, 4, 10)
  Output: 8(6(4,7),10)
  Input:  trimToRange(tree, 100, 200)
  Output: null
  Input:  trimToRange(tree, 8, 8)
  Output: 8
  ```

- **Explanation:** For `4..10`: node 3 is below 4, so it and 1 vanish and its right subtree `6(4,7)` takes its place under 8. Node 14 is above 10, so it is replaced by its trimmed left subtree; that is 13, which is also above 10, so it is replaced by its own trimmed left subtree, which is empty. Node 10 is left without children.
- **Hints:**
  - **Hint 1:** Three cases for a node: below the range, above the range, inside.
  - **Hint 2:** A node outside the range is replaced by whatever the trimming of one of its subtrees returns.
  - **Hint 3:** `null` returns `null`; `value < low` returns `trim(right)`; `value > high` returns `trim(left)`; otherwise set `left = trim(left)`, `right = trim(right)` and return the node.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function trimToRange(root, low, high) {
    // TODO: remove the nodes outside [low, high]; return the new root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Recover Two Swapped Values

- **Difficulty:** Medium
- **Concepts:** inorder inversions, tracking a previous node, repairing in place
- **Problem description:** In a BST of distinct values, exactly **two** nodes had their values swapped by mistake. Swap the two values back (change no arrows) and return the root. An inorder walk of a valid BST increases, so the swap leaves one or two places where a value is **smaller than the one before it**; those places reveal the two wrong nodes.
- **Input:** `root`: the root of a tree that would be a valid BST after swapping two values.
- **Output:** The same root, with the tree repaired.
- **Constraints:** At most 10,000 nodes, height at most 1,000; distinct values; if the tree is already valid, leave it unchanged.
- **Example:**

  ```text
  Input:  recoverSwappedValues(4(6(1,3),2(5,7)))
  Output: 4(2(1,3),6(5,7))        the values 2 and 6 were swapped
  Input:  recoverSwappedValues(3(2(1,4),5))
  Output: 4(2(1,3),5)             the values 3 and 4 were swapped
  ```

- **Explanation:** Take the first tree. Its inorder is 1, 6, 3, 4, 5, 2, 7, which dips at (6, 3) and at (5, 2). The wrong nodes are the **bigger** value of the first dip (6) and the **smaller** value of the last dip (2); swapping them sorts the sequence. In the second tree the inorder 1, 2, 4, 3, 5 has one dip, (4, 3), and exchanging those two repairs it.
- **Hints:**
  - **Hint 1:** Look at the inorder sequence of the broken tree. Where does it go down instead of up?
  - **Hint 2:** Keep `previous`, the node visited just before, and two variables `first` and `second` that start as `null`.
  - **Hint 3:** At each visited node, if `previous.value > node.value`: when `first` is `null` set `first = previous`; always set `second = node`. After the walk, swap the values of `first` and `second` (if they exist).
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function recoverSwappedValues(root) {
    // TODO: swap the two wrong values back and return the root
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Merge Two BSTs into a Balanced BST

- **Difficulty:** Medium
- **Concepts:** inorder of both trees, merging sorted sequences, building a balanced tree
- **Problem description:** Combine two BSTs into one balanced BST holding the values of both (a value in both trees is stored once). Three steps: read each tree inorder into a sorted array; merge the two sorted arrays without duplicates (one index per array, take the smaller front value; no `sort()`); build a balanced BST from the merged array with the middle value as root (the left middle for an even count, as in Problem 30).
- **Input:** `rootA`, `rootB`: roots of two BSTs (either may be `null`).
- **Output:** The root of the balanced merged tree, or `null` if both are empty.
- **Constraints:** At most 5,000 nodes in total; the input trees may be chains, so read them with a stack, not recursion.
- **Example:**

  ```text
  Input:  mergeIntoBalancedBst(2(1,3), 6(5,7))
  Output: 3(1(.,2),6(5,7))
  Input:  mergeIntoBalancedBst(5(3,8), 8(3,10))
  Output: 5(3,8(.,10))
  Input:  mergeIntoBalancedBst(null, null)
  Output: null
  ```

- **Explanation:** In the first example the merged values are 1, 2, 3, 5, 6, 7. The left middle is 3; the left half 1, 2 becomes `1(.,2)` and the right half 5, 6, 7 becomes `6(5,7)`. In the second, 3 and 8 occur twice and are kept once: 3, 5, 8, 10.
- **Hints:**
  - **Hint 1:** Break the task into three helper functions, one per step, and test each on its own.
  - **Hint 2:** Merging: while both arrays have values left, compare the two front values, take the smaller, and when they are equal take it once and advance both. Then append what remains.
  - **Hint 3:** `merged = []; i = 0; j = 0`; while `i < a.length && j < b.length`: push the smaller front value (equal: push once, `i++`, `j++`); afterwards push the rest of `a` and the rest of `b`. Build the tree with the middle-first recursion from Problem 30.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  function mergeIntoBalancedBst(rootA, rootB) {
    // TODO: inorder both trees, merge the sorted arrays, build a balanced BST
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: A Multiset with Counts

- **Difficulty:** Medium
- **Concepts:** duplicates through a counter in the node, deleting a node when its count reaches zero
- **Problem description:** A BST stores distinct values, but sometimes you need to remember how many copies of a value there are (a **multiset**). Complete the class `CountingTree`. Each node stores a `count`. `add(value)` stores one more copy (a new node with count 1, or `count + 1` for an existing value). `countOf(value)` returns how many copies are stored (0 if none). `removeOne(value)` removes one copy and returns `true`, or returns `false` if there is none; when the last copy goes, the **node** must be removed from the tree (all three delete cases, copying both the successor's value and its count). `total` is the number of copies stored. `toSortedArray()` lists all copies in increasing order.
- **Input:** Numbers passed to the methods.
- **Output:** As described above.
- **Constraints:** At most 5,000 operations.
- **Example:**

  ```text
  const bag = new CountingTree();
  add 5, 3, 5, 8, 5
  bag.countOf(5)       -> 3
  bag.total            -> 5
  bag.toSortedArray()  -> [3, 5, 5, 5, 8]
  bag.removeOne(5)     -> true      then countOf(5) is 2
  bag.removeOne(3)     -> true      the node 3 disappears: countOf(3) is 0
  bag.removeOne(99)    -> false
  bag.toSortedArray()  -> [5, 5, 8]
  ```

- **Explanation:** Three `add(5)` calls make one node with `count` 3. The first `removeOne(5)` only lowers the count. The single copy of 3 is removed together with its node.
- **Hints:**
  - **Hint 1:** `add` is a search: either you find the value (count up) or you attach a leaf with count 1.
  - **Hint 2:** For `removeOne`, first find the node. If its count is more than 1, subtract one. Otherwise delete the node with the three-case delete.
  - **Hint 3:** In the two-child delete, copy the successor's `value` **and** `count` into the node, then delete the successor's node from the right subtree. `toSortedArray` is an inorder walk that pushes `value` `count` times.
- **Starter code:**

  ```js
  class CountNode {
    constructor(value) {
      this.value = value;
      this.count = 1;
      this.left = null;
      this.right = null;
    }
  }

  class CountingTree {
    constructor() {
      this.root = null;
      this.total = 0; // the number of copies stored, repeats included
    }

    add(value) {
      // TODO: store one more copy of value
    }

    countOf(value) {
      // TODO: how many copies of value are stored
    }

    removeOne(value) {
      // TODO: remove one copy; return true if there was one, false otherwise
    }

    toSortedArray() {
      // TODO: all copies in increasing order
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Verify a Preorder Sequence

- **Difficulty:** Medium
- **Concepts:** bounds applied to a sequence, preorder structure, no tree construction
- **Problem description:** Return `true` when the array could be the **preorder** traversal of some BST of distinct values (root, then left subtree, then right subtree). Do not build the tree. Think of the array as being read from left to right: the first value is the root; the values that follow and lie below it form the left subtree, and the values after those, above the root, form the right subtree. Each subtree again lies between a lower and an upper limit, like in Problem 26.
- **Input:** `values`: an array of distinct numbers (possibly empty).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= values.length <= 5000`.
- **Example:**

  ```text
  Input:  isValidPreorder([8, 3, 1, 6, 4, 7, 10, 14, 13])
  Output: true
  Input:  isValidPreorder([5, 2, 6, 1, 3])
  Output: false         1 comes after 6, so it would be in the right subtree of 5, but 1 < 5
  Input:  isValidPreorder([])
  Output: true
  ```

- **Explanation:** In the second array, 5 is the root; 2 is the left child; 6 is above 5 so it starts the right subtree. After that every value must stay above 5, but 1 does not.
- **Hints:**
  - **Hint 1:** Keep an index into the array that only moves forward.
  - **Hint 2:** A helper `consume(low, high)` reads values while they lie strictly between `low` and `high`. The first one it reads is a root; the left subtree then lies between `low` and that value, the right subtree between that value and `high`.
  - **Hint 3:** `consume(low, high)`: if the index is past the end or the current value is outside `(low, high)` do nothing; otherwise take `root = values[index]`, move on, `consume(low, root)`, `consume(root, high)`. Start with `(-Infinity, Infinity)`. The answer is whether every element was consumed.
- **Starter code:**

  ```js
  function isValidPreorder(values) {
    // TODO: return true when values could be the preorder of a BST
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Calendar of Non-Overlapping Bookings

- **Difficulty:** Medium
- **Concepts:** a BST of intervals, ordering by start time, an overlap test
- **Problem description:** Complete the class `BookingCalendar`. `book(start, end)` reserves the half-open time interval `[start, end)` (it includes `start` but not `end`, so a booking that ends at 20 and one that starts at 20 do **not** overlap). If the new interval overlaps no existing booking, store it and return `true`; otherwise store nothing and return `false`. Keep the bookings in a BST ordered by start time: because stored bookings never overlap, at each node the new interval is either entirely before it (go left), entirely after it (go right), or overlaps it (reject).
- **Input:** `start`, `end`: whole numbers with `start < end`.
- **Output:** `true` if the booking was stored, `false` otherwise.
- **Constraints:** At most 10,000 bookings.
- **Example:**

  ```text
  const calendar = new BookingCalendar();
  calendar.book(10, 20)   -> true
  calendar.book(15, 25)   -> false     overlaps [10, 20)
  calendar.book(20, 30)   -> true      touches at 20 but does not overlap
  calendar.book(5, 10)    -> true
  calendar.book(0, 100)   -> false     covers everything
  ```

- **Explanation:** The interval `[a, b)` overlaps `[start, end)` exactly when `start < b` and `a < end`. For `[15, 25)` against `[10, 20)`: 15 < 20 and 10 < 25, so they overlap.
- **Hints:**
  - **Hint 1:** Two intervals do not overlap when one ends at or before the other starts.
  - **Hint 2:** Walk down the tree comparing the new interval with the node's interval; the direction is decided without checking any other node.
  - **Hint 3:** At a node: if `end <= node.start` go left; else if `start >= node.end` go right; else return `false`. If you fall off the tree, attach a new node there and return `true`.
- **Starter code:**

  ```js
  class BookingNode {
    constructor(start, end) {
      this.start = start;
      this.end = end;
      this.left = null;
      this.right = null;
    }
  }

  class BookingCalendar {
    constructor() {
      this.root = null;
      this.size = 0; // the number of stored bookings
    }

    book(start, end) {
      // TODO: store [start, end) if it overlaps nothing and return true; otherwise return false
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Latest Version at or Before a Time

- **Difficulty:** Medium
- **Concepts:** a key-value BST, floor query, overwriting a key
- **Problem description:** Complete the class `VersionTimeline`, which stores values at times (for example, "the price was 90 from time 10, 120 from time 30"). `set(time, value)` stores `value` at `time`; setting a time that already exists replaces its value. `getAtOrBefore(time)` returns the value stored at the **latest time that is less than or equal to** `time` (the value in force at that moment), or `null` if every stored time is later. A BST ordered by time answers this with the floor idea of Problem 11.
- **Input:** `time`: a number. `value`: any value.
- **Output:** `set` returns nothing; `getAtOrBefore` returns a stored value or `null`.
- **Constraints:** At most 10,000 operations; times are numbers.
- **Example:**

  ```text
  const timeline = new VersionTimeline();
  timeline.set(10, 'a'); timeline.set(30, 'c'); timeline.set(20, 'b');
  timeline.getAtOrBefore(25)   -> 'b'
  timeline.getAtOrBefore(30)   -> 'c'
  timeline.getAtOrBefore(5)    -> null
  timeline.set(20, 'B');
  timeline.getAtOrBefore(25)   -> 'B'
  ```

- **Explanation:** At time 25 the latest stored time not above 25 is 20, whose value is `'b'`. After `set(20, 'B')` the same query gives `'B'`. Time 5 is before everything stored.
- **Hints:**
  - **Hint 1:** Each node stores a time and a value; the tree is ordered by time.
  - **Hint 2:** `set` is an insert that overwrites the value when it finds the time.
  - **Hint 3:** `getAtOrBefore`: `best = null`; walk: equal time returns that node's value; a node with a smaller time becomes the candidate (remember its **node**, not only its time) and you go right; a node with a larger time sends you left. Return the candidate's value, or `null`.
- **Starter code:**

  ```js
  class TimeNode {
    constructor(time, value) {
      this.time = time;
      this.value = value;
      this.left = null;
      this.right = null;
    }
  }

  class VersionTimeline {
    constructor() {
      this.root = null;
    }

    set(time, value) {
      // TODO: store value at time, replacing an existing value for that time
    }

    getAtOrBefore(time) {
      // TODO: the value stored at the latest time <= time, or null
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a Sorted Set

- **Difficulty:** Medium
- **Concepts:** combining insert, search, delete, floor, ceiling and sorted output in one class
- **Problem description:** JavaScript has no built-in sorted set. Complete the class `SortedSet`, built on a BST of distinct numbers. `add(value)` returns `true` if added and `false` for a duplicate. `has(value)` tells whether it is stored. `remove(value)` returns `true` if it was stored and removed (all three delete cases), `false` otherwise. `min()` and `max()` return the smallest and largest value, or `null` when empty. `floor(value)` is the largest stored value at most `value`, and `ceiling(value)` the smallest stored value at least `value`, both `null` when none exists. `toArray()` returns the values in increasing order. `size` always equals the number of stored values.
- **Input:** Numbers passed to the methods.
- **Output:** As described above.
- **Constraints:** At most 10,000 operations; the set may become a chain, so prefer loops where you can.
- **Example:**

  ```text
  const set = new SortedSet();
  add 20, 10, 30, 25, 5 (all return true); add 10 again returns false
  set.toArray()     -> [5, 10, 20, 25, 30]
  set.floor(24)     -> 20          set.ceiling(24)  -> 25
  set.floor(4)      -> null        set.ceiling(31)  -> null
  set.remove(20)    -> true        set.toArray()    -> [5, 10, 25, 30]
  set.min()         -> 5           set.max()        -> 30       set.size -> 4
  ```

- **Explanation:** Removing 20 (the root, which has two children) copies up its successor 25 and deletes the old 25 node. `floor` and `ceiling` are the same walk as Problem 11, mirrored.
- **Hints:**
  - **Hint 1:** Each method is a pattern you have practised: insert, search, smallest, largest, floor, delete, inorder.
  - **Hint 2:** Keep `size` correct in exactly two places: a successful `add` and a successful `remove`.
  - **Hint 3:** For `remove`, check `has(value)` first, then use the recursive delete (find; no left child returns the right child; no right child returns the left child; otherwise copy the successor's value up and delete it from the right subtree) and store the returned root. For `toArray`, use a stack-based inorder walk.
- **Starter code:**

  ```js
  class SetNode {
    constructor(value) {
      this.value = value;
      this.left = null;
      this.right = null;
    }
  }

  class SortedSet {
    constructor() {
      this.root = null;
      this.size = 0;
    }

    add(value) {
      // TODO: insert value; return true if added, false if it was already stored
    }

    has(value) {
      // TODO: is value stored?
    }

    remove(value) {
      // TODO: delete value; return true if it was stored
    }

    min() {
      // TODO: the smallest value, or null when empty
    }

    max() {
      // TODO: the largest value, or null when empty
    }

    floor(value) {
      // TODO: the largest stored value <= value, or null
    }

    ceiling(value) {
      // TODO: the smallest stored value >= value, or null
    }

    toArray() {
      // TODO: all values in increasing order
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can state the ordering rule and decide at a node whether to go left, go right or stop. (Problems 1-4)
- [ ] I can find the smallest and largest value, the floor and the closest value of a target. (Problems 5, 11, 32)
- [ ] I can insert a value with recursion and with a loop, and say why it becomes a leaf. (Problems 6-8, 14)
- [ ] I can read a BST in sorted order and use it to sort, to find the k-th smallest or largest and the smallest gap. (Problems 9, 23, 24, 34)
- [ ] I can delete a leaf, a node with one child and a node with two children. (Problems 18, 19, 31)
- [ ] I can find the successor and predecessor of a value, even for a value that is not stored. (Problems 21, 22)
- [ ] I can validate a BST with strict limits and explain why the local check fails. (Problems 20, 26, 27, 33, 47)
- [ ] I can answer range questions by skipping subtrees. (Problems 25, 43)
- [ ] I can find a lowest common ancestor and reason about ancestors with the search path. (Problems 28, 29, 38)
- [ ] I can build a balanced BST from sorted data and measure how insertion order changes the height. (Problems 16, 30, 39, 40, 45)
- [ ] I can augment nodes, use a stack iterator, repair a tree with two swapped values. (Problems 41, 42, 44)
- [ ] I can design a small class on a BST: a multiset, a calendar, a versioned store, a sorted set. (Problems 12, 46, 48, 49, 50)

## Solutions and Explanations

### Solution 01: Build a Three-Node BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function buildThreeNodeBst(low, middle, high) {
  const root = new TreeNode(middle);
  root.left = new TreeNode(low);
  root.right = new TreeNode(high);
  return root;
}

const tree = buildThreeNodeBst(1, 2, 3);
assert.equal(tree.value, 2);
assert.equal(tree.left.value, 1);
assert.equal(tree.right.value, 3);
assert.equal(tree.left.left, null); // the two children are leaves

const negative = buildThreeNodeBst(-5, 0, 40);
assert.equal(negative.left.value, -5);
assert.equal(negative.right.value, 40);

const decimals = buildThreeNodeBst(0.5, 0.75, 1.5); // additional test
assert.equal(decimals.value, 0.75);
console.log('Solution 01: all tests passed');
```

**Approach:** With three values in increasing order, the middle one must be the root: the smaller value goes on its left and the larger on its right, which is exactly the ordering rule. Each `new TreeNode(...)` starts with `null` children, so only the root needs its two arrows set.

**Dry run:** `buildThreeNodeBst(1, 2, 3)`:

| After | `root.value` | `root.left` | `root.right` |
|---|---|---|---|
| `new TreeNode(middle)` | 2 | null | null |
| `root.left = new TreeNode(low)` | 2 | node 1 | null |
| `root.right = new TreeNode(high)` | 2 | node 1 | node 3 |

**Time complexity:** O(1). Three nodes are created whatever the values are.

**Space complexity:** O(1) auxiliary. The three nodes are the output.

**Edge cases:** Negative numbers and decimals work because only `<` ordering matters. Equal values are excluded by the constraints.

**Additional test:** `buildThreeNodeBst(0.5, 0.75, 1.5)` has root `0.75` (asserted above).

### Solution 02: Go Left, Go Right, or Stop

```js
const assert = require('node:assert/strict');

function nextStep(nodeValue, target) {
  if (target === nodeValue) {
    return 'found';
  }
  if (target < nodeValue) {
    return 'left';
  }
  return 'right';
}

assert.equal(nextStep(8, 8), 'found');
assert.equal(nextStep(8, 3), 'left');
assert.equal(nextStep(8, 10), 'right');
assert.equal(nextStep(-2, -7), 'left'); // additional test: negative numbers
assert.equal(nextStep(0, 0.5), 'right');
console.log('Solution 02: all tests passed');
```

**Approach:** Two numbers compare in exactly three ways. We test equality first so that the "smaller" test can treat everything else as strictly different, and the last case returns `'right'` without another test. Every BST search, insert and delete in this topic repeats this one decision at each node.

**Dry run:**

| Call | `target === nodeValue` | `target < nodeValue` | Returned |
|---|---|---|---|
| `nextStep(8, 8)` | true | not tested | `'found'` |
| `nextStep(8, 3)` | false | true | `'left'` |
| `nextStep(8, 10)` | false | false | `'right'` |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Equal values stop the search (`'found'`); negative numbers and decimals compare normally.

**Additional test:** `nextStep(-2, -7)` returns `'left'` (asserted above).

### Solution 03: Search with Recursion

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function containsRecursive(root, target) {
  if (root === null) {
    return false; // fell off the tree: the value is not stored
  }
  if (target === root.value) {
    return true;
  }
  if (target < root.value) {
    return containsRecursive(root.left, target);
  }
  return containsRecursive(root.right, target);
}

// Test helper: build a tree from a level-order array (null = missing child).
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

const tree = buildTree([8, 3, 10, 1, 6]);
assert.equal(containsRecursive(tree, 6), true);
assert.equal(containsRecursive(tree, 7), false);
assert.equal(containsRecursive(null, 7), false);
assert.equal(containsRecursive(tree, 8), true); // additional test: the root itself
assert.equal(containsRecursive(buildTree([5]), 5), true); // one node
console.log('Solution 03: all tests passed');
```

**Approach:** Each call answers the question for one subtree. `null` means the search fell off the tree, so the value is absent. Otherwise one comparison picks the only subtree that could contain the target, and that subtree's answer is our answer. We return the recursive call directly, so no result is lost.

**Dry run:** `containsRecursive(tree, 6)`:

| Call | `root.value` | Comparison | Result |
|---|---|---|---|
| `containsRecursive(node 8, 6)` | 8 | 6 < 8 | return call on `left` |
| `containsRecursive(node 3, 6)` | 3 | 6 > 3 | return call on `right` |
| `containsRecursive(node 6, 6)` | 6 | equal | `true` |

**Time complexity:** O(h), where h is the height. One call per level at most.

**Space complexity:** O(h) auxiliary for the call stack (one waiting call per level); O(n) in the worst case of a stick.

**Edge cases:** The empty tree returns `false` through the base case; searching for the root's value returns `true` on the first call.

**Additional test:** `containsRecursive(tree, 8)` is `true` (asserted above).

### Solution 04: Search with a Loop

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function findNodeWithLoop(root, target) {
  let current = root;
  while (current !== null && current.value !== target) {
    if (target < current.value) {
      current = current.left;
    } else {
      current = current.right;
    }
  }
  return current; // the node, or null when we fell off the tree
}

const tree = new TreeNode(8, new TreeNode(3, new TreeNode(1), new TreeNode(6)), new TreeNode(10));
assert.equal(findNodeWithLoop(tree, 3), tree.left); // the very same node object
assert.equal(findNodeWithLoop(tree, 9), null);
assert.equal(findNodeWithLoop(null, 9), null);
assert.equal(findNodeWithLoop(tree, 6), tree.left.right); // additional test

let chain = null; // a tall chain would overflow a recursive search
for (let value = 50000; value >= 1; value -= 1) {
  chain = new TreeNode(value, null, chain);
}
assert.equal(findNodeWithLoop(chain, 50000).value, 50000);
console.log('Solution 04: all tests passed');
```

**Approach:** The finger `current` starts at the root. The loop keeps going while we are on a node that is not the target. When it stops, either `current` holds the target or it is `null`, and in both cases returning `current` is the right answer. A loop uses no call stack, so even a 50,000-node chain is fine.

**Dry run:** `findNodeWithLoop(tree, 3)`:

| Step | `current` | `current.value !== 3` | Action |
|---|---|---|---|
| start | node 8 | true | 3 < 8, go left |
| 1 | node 3 | false | loop ends |
| end | node 3 | | return node 3 |

**Time complexity:** O(h), where h is the height (O(n) for a chain).

**Space complexity:** O(1) auxiliary: one finger, no recursion.

**Edge cases:** An empty tree skips the loop and returns `null`; a missing value ends with `current === null`.

**Additional test:** `findNodeWithLoop(tree, 6)` returns the node `tree.left.right` (asserted above), and the 50,000-node chain finds its last value.

### Solution 05: Smallest and Largest Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function smallestAndLargest(root) {
  if (root === null) {
    return null;
  }
  let low = root;
  while (low.left !== null) {
    low = low.left;
  }
  let high = root;
  while (high.right !== null) {
    high = high.right;
  }
  return { smallest: low.value, largest: high.value };
}

const tree = new TreeNode(8, new TreeNode(3, new TreeNode(1), new TreeNode(6)), new TreeNode(10, null, new TreeNode(14)));
assert.deepEqual(smallestAndLargest(tree), { smallest: 1, largest: 14 });
assert.deepEqual(smallestAndLargest(new TreeNode(5)), { smallest: 5, largest: 5 });
assert.equal(smallestAndLargest(null), null);
const leftOnly = new TreeNode(9, new TreeNode(4, new TreeNode(2))); // additional test: no right side at all
assert.deepEqual(smallestAndLargest(leftOnly), { smallest: 2, largest: 9 });
console.log('Solution 05: all tests passed');
```

**Approach:** Everything smaller than a node lies to its left, so following `left` as far as possible ends on the smallest value. The mirror loop on `right` ends on the largest. The empty tree has neither, so we check it first, before `root.left` would throw.

**Dry run:** the tree `[8, 3, 10, 1, 6, null, 14]`:

| Loop | `finger` moves | Stops on |
|---|---|---|
| `low` | 8 -> 3 -> 1 (1 has no left child) | 1 |
| `high` | 8 -> 10 -> 14 (14 has no right child) | 14 |

**Time complexity:** O(h) for height h: each loop follows one path.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty tree gives `null`; a one-node tree gives the same value twice; a tree with only left children still has its largest value at the root.

**Additional test:** `leftOnly` gives `{ smallest: 2, largest: 9 }` (asserted above).

### Solution 06: Where Would It Land?

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function parentOfNewValue(root, value) {
  let parent = null;
  let current = root;
  while (current !== null) {
    if (value === current.value) {
      return null; // already stored: nothing would be inserted
    }
    parent = current;
    if (value < current.value) {
      current = current.left;
    } else {
      current = current.right;
    }
  }
  if (parent === null) {
    return null; // empty tree: the value would become the root
  }
  return parent.value;
}

const tree = new TreeNode(8, new TreeNode(3, new TreeNode(1), new TreeNode(6)), new TreeNode(10));
assert.equal(parentOfNewValue(tree, 5), 6);
assert.equal(parentOfNewValue(tree, 12), 10);
assert.equal(parentOfNewValue(tree, 6), null);
assert.equal(parentOfNewValue(null, 6), null);
assert.equal(parentOfNewValue(tree, 0), 1); // additional test: below the smallest value
console.log('Solution 06: all tests passed');
```

**Approach:** An insert walks exactly like a search, so the parent is the last node we stood on before falling off the tree. The loop ends one step too late (when `current` is already `null`), so we copy `current` into `parent` before every move. Finding the value on the way means no insert happens.

**Dry run:** `parentOfNewValue(tree, 5)`:

| Step | `current` | `parent` after the step | Decision |
|---|---|---|---|
| 1 | node 8 | node 8 | 5 < 8, go left |
| 2 | node 3 | node 3 | 5 > 3, go right |
| 3 | node 6 | node 6 | 5 < 6, go left |
| end | null | node 6 | loop ends, return 6 |

**Time complexity:** O(h), where h is the height: one path.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty tree and an already stored value both return `null`; a value smaller than everything has the smallest node as parent.

**Additional test:** `parentOfNewValue(tree, 0)` is `1` (asserted above).

### Solution 07: Insert with Recursion

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function insertRecursive(root, value) {
  if (root === null) {
    return new TreeNode(value); // the empty slot we were looking for
  }
  if (value < root.value) {
    root.left = insertRecursive(root.left, value); // store back what comes back
  } else if (value > root.value) {
    root.right = insertRecursive(root.right, value);
  }
  return root; // equal values fall through: nothing to insert
}

// Test helper: 8(3,10) means 8 with left child 3 and right child 10; "." means no child.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

const tree = new TreeNode(8, new TreeNode(3), new TreeNode(10));
assert.equal(shapeOf(insertRecursive(tree, 6)), '8(3(.,6),10)');
assert.equal(shapeOf(insertRecursive(null, 5)), '5');
assert.equal(insertRecursive(tree, 3), tree); // duplicate: same root object returned
assert.equal(shapeOf(tree), '8(3(.,6),10)'); // and the tree is unchanged by the duplicate
let built = null; // additional test: build a tree by repeated inserts
for (const value of [4, 2, 6, 1, 3, 5, 7]) {
  built = insertRecursive(built, value);
}
assert.equal(shapeOf(built), '4(2(1,3),6(5,7))');
console.log('Solution 07: all tests passed');
```

**Approach:** Each call handles one subtree and returns that subtree's new root. An empty subtree returns a fresh leaf, which is how a node gets attached: the parent stores the returned node in `left` or `right`. For subtrees that are not empty the call returns the same node it received, so storing it back changes nothing. Equal values match neither comparison, which ignores the duplicate.

**Dry run:** `insertRecursive(tree, 6)` on `8(3,10)`:

| Call | Decision | Returns |
|---|---|---|
| `insertRecursive(node 8, 6)` | 6 < 8: `root.left = insertRecursive(node 3, 6)` | node 8 (after the inner call finishes) |
| `insertRecursive(node 3, 6)` | 6 > 3: `root.right = insertRecursive(null, 6)` | node 3 |
| `insertRecursive(null, 6)` | empty slot | new node 6 |

The new node 6 is stored in `node3.right` as the calls return.

**Time complexity:** O(h), where h is the height.

**Space complexity:** O(h) auxiliary for the call stack (up to O(n) for a chain), plus one new node.

**Edge cases:** Inserting into the empty tree returns the new root; a duplicate leaves the tree untouched; inserting a smallest or largest value attaches at the ends.

**Additional test:** inserting `4, 2, 6, 1, 3, 5, 7` in order gives `4(2(1,3),6(5,7))` (asserted above).

### Solution 08: Insert with a Loop

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function insertWithLoop(root, value) {
  const newNode = new TreeNode(value);
  if (root === null) {
    return newNode;
  }
  let current = root;
  let finished = false;
  while (!finished) {
    if (value === current.value) {
      finished = true; // duplicate: nothing to insert
    } else if (value < current.value) {
      if (current.left === null) {
        current.left = newNode;
        finished = true;
      } else {
        current = current.left;
      }
    } else if (current.right === null) {
      current.right = newNode;
      finished = true;
    } else {
      current = current.right;
    }
  }
  return root;
}

// Test helper: 8(3,10) means 8 with left child 3 and right child 10; "." means no child.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

const tree = new TreeNode(8, new TreeNode(3), new TreeNode(10));
assert.equal(shapeOf(insertWithLoop(tree, 12)), '8(3,10(.,12))');
assert.equal(shapeOf(insertWithLoop(null, 4)), '4');
assert.equal(shapeOf(insertWithLoop(tree, 3)), '8(3,10(.,12))'); // duplicate: unchanged
assert.equal(shapeOf(insertWithLoop(tree, 1)), '8(3(1,.),10(.,12))'); // additional test: left side

let chain = null; // 50,000 nodes in a line: recursion would overflow the call stack here
for (let value = 50000; value >= 1; value -= 1) {
  chain = new TreeNode(value, null, chain);
}
insertWithLoop(chain, 50001);
let last = chain;
while (last.right !== null) {
  last = last.right;
}
assert.equal(last.value, 50001);
console.log('Solution 08: all tests passed');
```

**Approach:** The empty tree is a special case, because there is no node to attach to. Otherwise the finger `current` walks down. Whenever the direction leads to an empty child slot, that slot is where the value belongs: attach the new node and stop. The flag `finished` ends the loop on either outcome (attached or duplicate). Unlike recursion, nothing waits on the call stack.

**Dry run:** `insertWithLoop(tree, 12)` on `8(3,10)`:

| Step | `current` | Decision | `finished` |
|---|---|---|---|
| 1 | node 8 | 12 > 8; `right` is node 10, so move there | false |
| 2 | node 10 | 12 > 10; `right` is `null`, so attach the new node | true |

The function returns `root` (node 8), now `8(3,10(.,12))`.

**Time complexity:** O(h), where h is the height.

**Space complexity:** O(1) auxiliary, apart from the one new node.

**Edge cases:** Empty tree returns the new node; duplicates leave the tree as it was; a 50,000-node chain is handled without a `RangeError`.

**Additional test:** inserting `1` goes to the left of 3 (`8(3(1,.),10(.,12))`), and the chain test appends 50,001 at the bottom (both asserted above).

### Solution 09: Sort with a Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function insertValue(root, value) {
  if (root === null) {
    return new TreeNode(value);
  }
  if (value < root.value) {
    root.left = insertValue(root.left, value);
  } else if (value > root.value) {
    root.right = insertValue(root.right, value);
  }
  return root;
}

function treeSort(numbers) {
  let root = null;
  for (const number of numbers) {
    root = insertValue(root, number);
  }
  const sorted = [];
  function visit(node) {
    if (node === null) {
      return;
    }
    visit(node.left); // everything smaller first
    sorted.push(node.value);
    visit(node.right); // then everything larger
  }
  visit(root);
  return sorted;
}

assert.deepEqual(treeSort([5, 2, 8, 2, 9, 1]), [1, 2, 5, 8, 9]);
assert.deepEqual(treeSort([]), []);
assert.deepEqual(treeSort([3]), [3]);
const original = [3, 1, 2];
assert.deepEqual(treeSort(original), [1, 2, 3]); // additional test
assert.deepEqual(original, [3, 1, 2]); // the input array is unchanged
assert.deepEqual(treeSort([-4, 0, -9, 7]), [-9, -4, 0, 7]);
console.log('Solution 09: all tests passed');
```

**Approach:** The ordering rule makes every inorder walk run from smallest to largest, so inserting all the numbers and then reading the tree inorder sorts them. Inserting a value that already exists does nothing, so repeats collapse into one. The input array is only read, never changed.

**Dry run:** `treeSort([5, 2, 8, 2, 9, 1])`:

| Number | Where it goes | Tree afterwards |
|---|---|---|
| 5 | root | `5` |
| 2 | left of 5 | `5(2,.)` |
| 8 | right of 5 | `5(2,8)` |
| 2 | already stored | unchanged |
| 9 | right of 8 | `5(2,8(.,9))` |
| 1 | left of 2 | `5(2(1,.),8(.,9))` |

Inorder visit: 1, 2, 5, 8, 9.

**Time complexity:** O(n * h) for n numbers and tree height h. For random-looking input h is about log n, so about O(n log n); for already sorted input h is n and it is O(n squared).

**Space complexity:** O(n) auxiliary for the tree and the result, plus O(h) call stack.

**Edge cases:** An empty array gives `[]`; one number gives itself; negative numbers sort correctly; sorted input still works, only more slowly (see Problem 40).

**Additional test:** `treeSort([3, 1, 2])` returns `[1, 2, 3]` and leaves the input as `[3, 1, 2]` (asserted above).

### Solution 10: Print the Search Path

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function searchPath(root, target) {
  const path = [];
  let current = root;
  while (current !== null) {
    path.push(current.value); // record every node we stand on
    if (target === current.value) {
      return path;
    }
    if (target < current.value) {
      current = current.left;
    } else {
      current = current.right;
    }
  }
  return path;
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.deepEqual(searchPath(tree, 7), [8, 3, 6, 7]);
assert.deepEqual(searchPath(tree, 5), [8, 3, 6, 4]);
assert.deepEqual(searchPath(null, 5), []);
assert.deepEqual(searchPath(tree, 8), [8]); // additional test: the root is the target
assert.deepEqual(searchPath(tree, 99), [8, 10, 14]);
console.log('Solution 10: all tests passed');
```

**Approach:** This is the plain search loop with one addition: every node we stand on is recorded before we decide where to go. A found target ends the walk with its own value as the last entry. A missing target ends the walk when `current` becomes `null`, after the last real node was recorded.

**Dry run:** `searchPath(tree, 5)`:

| Step | `current` | `path` after pushing | Decision |
|---|---|---|---|
| 1 | 8 | `[8]` | 5 < 8, left |
| 2 | 3 | `[8, 3]` | 5 > 3, right |
| 3 | 6 | `[8, 3, 6]` | 5 < 6, left |
| 4 | 4 | `[8, 3, 6, 4]` | 5 > 4, right (null) |
| end | null | | return `[8, 3, 6, 4]` |

**Time complexity:** O(h), where h is the height.

**Space complexity:** O(h) for the returned path (O(1) apart from the output).

**Edge cases:** The empty tree returns `[]`; the root as target returns one value; a target larger than everything walks the right edge.

**Additional test:** `searchPath(tree, 99)` is `[8, 10, 14]` (asserted above).

### Solution 11: Floor of a Target

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function floorValue(root, target) {
  let best = null;
  let current = root;
  while (current !== null) {
    if (current.value === target) {
      return current.value; // an exact match cannot be beaten
    }
    if (current.value < target) {
      best = current.value; // fits, so it is a candidate...
      current = current.right; // ...but a larger one may fit too
    } else {
      current = current.left; // too big: only smaller values can fit
    }
  }
  return best;
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(floorValue(tree, 5), 4);
assert.equal(floorValue(tree, 8), 8);
assert.equal(floorValue(tree, 0), null);
assert.equal(floorValue(tree, 100), 14); // additional test: above everything
assert.equal(floorValue(tree, 12), 10);
assert.equal(floorValue(null, 5), null);
console.log('Solution 11: all tests passed');
```

**Approach:** A node whose value is at most the target is a candidate, and since larger fitting values can only be in its right subtree, we remember it and go right. A node above the target and everything in its right subtree are too big, so we go left. An exact match is the best possible answer. When we fall off the tree, the last remembered candidate is the largest value that fits.

**Dry run:** `floorValue(tree, 5)`:

| Step | `current` | Comparison | `best` | Move |
|---|---|---|---|---|
| 1 | 8 | 8 > 5 | null | left |
| 2 | 3 | 3 < 5 | 3 | right |
| 3 | 6 | 6 > 5 | 3 | left |
| 4 | 4 | 4 < 5 | 4 | right (null) |
| end | null | | 4 | return 4 |

**Time complexity:** O(h) for height h.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target below the smallest value never updates `best`, so `null` comes back; the empty tree returns `null`; a target above everything returns the largest value.

**Additional test:** `floorValue(tree, 100)` is `14` (asserted above).

### Solution 12: Insert Reports Duplicates

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

class TrackedBst {
  constructor() {
    this.root = null;
    this.size = 0;
  }

  insert(value) {
    if (this.root === null) {
      this.root = new TreeNode(value);
      this.size += 1;
      return true;
    }
    let current = this.root;
    while (current.value !== value) {
      if (value < current.value) {
        if (current.left === null) {
          current.left = new TreeNode(value);
          this.size += 1;
          return true;
        }
        current = current.left;
      } else {
        if (current.right === null) {
          current.right = new TreeNode(value);
          this.size += 1;
          return true;
        }
        current = current.right;
      }
    }
    return false; // the loop stopped on an equal value
  }

  contains(value) {
    let current = this.root;
    while (current !== null && current.value !== value) {
      if (value < current.value) {
        current = current.left;
      } else {
        current = current.right;
      }
    }
    return current !== null;
  }
}

const tree = new TrackedBst();
assert.equal(tree.insert(5), true);
assert.equal(tree.insert(2), true);
assert.equal(tree.insert(5), false);
assert.equal(tree.size, 2);
assert.equal(tree.contains(2), true);
assert.equal(tree.contains(9), false);
assert.equal(new TrackedBst().contains(1), false); // additional test: empty tree
assert.equal(tree.insert(9), true);
assert.equal(tree.size, 3);
console.log('Solution 12: all tests passed');
```

**Approach:** `size` changes in exactly one place: when a new leaf is attached. The empty tree is handled first, because there is no node to compare with. The `while` loop walks until it meets an equal value (the duplicate case, which falls out of the loop and returns `false`) or reaches a node whose child slot is empty (attach, count, return `true`). `contains` is the same walk without attaching.

**Dry run:** the three inserts `5`, `2`, `5`:

| Call | Walk | Result | `size` |
|---|---|---|---|
| `insert(5)` | empty tree: new root | true | 1 |
| `insert(2)` | at 5: 2 < 5, left is empty: attach | true | 2 |
| `insert(5)` | at 5: equal, loop does not run | false | 2 |

**Time complexity:** O(h) per operation, for height h.

**Space complexity:** O(1) auxiliary per operation; the tree uses O(n) for n stored values.

**Edge cases:** Insert into the empty tree; duplicates of the root and of deeper nodes; `contains` on an empty tree.

**Additional test:** `new TrackedBst().contains(1)` is `false` (asserted above).

### Solution 13: Fix the Backwards Search

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function containsBackwards(root, target) {
  let current = root;
  while (current !== null) {
    if (current.value === target) {
      return true;
    }
    if (target < current.value) {
      current = current.left; // smaller values live on the left
    } else {
      current = current.right;
    }
  }
  return false;
}

// The original buggy version, kept to show the failure.
function containsBuggy(root, target) {
  let current = root;
  while (current !== null) {
    if (current.value === target) {
      return true;
    }
    if (target < current.value) {
      current = current.right;
    } else {
      current = current.left;
    }
  }
  return false;
}

const tree = new TreeNode(8, new TreeNode(3), new TreeNode(10));
assert.equal(containsBackwards(tree, 3), true);
assert.equal(containsBackwards(tree, 9), false);
assert.equal(containsBuggy(tree, 3), false); // the bug: a stored value is missed
assert.equal(containsBackwards(tree, 8), true); // additional test: the root worked even before
assert.equal(containsBackwards(null, 8), false);
console.log('Solution 13: all tests passed');
```

**Approach:** The comparison `target < current.value` was correct, but the two moves were swapped. A smaller target can only be in the **left** subtree, so that is where the finger must go. The bug survives casual testing because the root is found without moving at all, and a search for a missing value returns `false` either way, so only searches for stored non-root values expose it.

**Dry run:** searching for 3 in `8(3,10)`:

| Version | Step | `current` | Decision |
|---|---|---|---|
| buggy | 1 | 8 | 3 < 8, move **right** to 10 |
| buggy | 2 | 10 | 3 < 10, move right to `null`, return `false` |
| fixed | 1 | 8 | 3 < 8, move **left** to 3 |
| fixed | 2 | 3 | equal, return `true` |

**Time complexity:** O(h) for height h.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty tree and the root value work in both versions; only stored non-root values and (on a deeper tree) some missing values differ.

**Additional test:** `containsBackwards(tree, 8)` is `true` and the buggy version returns `false` for `3` (asserted above).

### Solution 14: Fix the Overwriting Insert

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function insertKeepingSubtrees(root, value) {
  if (root === null) {
    return new TreeNode(value);
  }
  if (value < root.value) {
    root.left = insertKeepingSubtrees(root.left, value); // keep descending until a null slot
  } else if (value > root.value) {
    root.right = insertKeepingSubtrees(root.right, value);
  }
  return root;
}

// The original buggy version, kept to show the damage.
function insertBuggy(root, value) {
  if (root === null) {
    return new TreeNode(value);
  }
  if (value < root.value) {
    root.left = new TreeNode(value);
  } else if (value > root.value) {
    root.right = new TreeNode(value);
  }
  return root;
}

// Test helper: 8(3,10) means 8 with left child 3 and right child 10; "." means no child.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

function makeTree() {
  return new TreeNode(8, new TreeNode(3, new TreeNode(1), new TreeNode(6)), new TreeNode(10));
}

assert.equal(shapeOf(insertKeepingSubtrees(makeTree(), 5)), '8(3(1,6(5,.)),10)');
assert.equal(shapeOf(insertKeepingSubtrees(null, 4)), '4');
assert.equal(shapeOf(insertBuggy(makeTree(), 5)), '8(5,10)'); // the bug: 3, 1 and 6 are lost
assert.equal(shapeOf(insertKeepingSubtrees(makeTree(), 6)), '8(3(1,6),10)'); // additional test: duplicate
assert.equal(shapeOf(insertKeepingSubtrees(makeTree(), 12)), '8(3(1,6),10(.,12))');
console.log('Solution 14: all tests passed');
```

**Approach:** The buggy code assumed that the child slot on the correct side is empty and wrote a new leaf into it. When the slot is already occupied, that assignment discards the existing subtree. The fix is to recurse into the child and store whatever comes back: the recursion reaches a `null` slot, creates the leaf there, and every node on the way returns itself unchanged.

**Dry run:** `insertKeepingSubtrees(tree, 5)` on `8(3(1,6),10)`:

| Call | Decision | Effect |
|---|---|---|
| `(node 8, 5)` | 5 < 8 | `root.left = call on node 3` |
| `(node 3, 5)` | 5 > 3 | `root.right = call on node 6` |
| `(node 6, 5)` | 5 < 6 | `root.left = call on null` |
| `(null, 5)` | empty slot | returns new node 5, stored as 6's left child |

Each call returns its own node, so every earlier assignment re-stores the same subtree.

**Time complexity:** O(h) for height h.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty tree returns a new root; a duplicate walks down to the stored node and changes nothing; deeper trees keep every existing node.

**Additional test:** inserting the duplicate `6` leaves `8(3(1,6),10)`, and the buggy version turns the tree into `8(5,10)` (both asserted above).

### Solution 15: Search a Word Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function containsWord(root, word) {
  let current = root;
  while (current !== null) {
    if (word === current.value) {
      return true;
    }
    if (word < current.value) {
      current = current.left; // alphabetically earlier words live on the left
    } else {
      current = current.right;
    }
  }
  return false;
}

const tree = new TreeNode('mango', new TreeNode('apple', null, new TreeNode('banana')), new TreeNode('peach'));
assert.equal(containsWord(tree, 'banana'), true);
assert.equal(containsWord(tree, 'cherry'), false);
assert.equal(containsWord(tree, 'pea'), false); // a prefix comes before the longer word, and the slot is empty
assert.equal(containsWord(tree, 'peach'), true); // additional test
assert.equal(containsWord(tree, 'zebra'), false);
assert.equal(containsWord(null, 'apple'), false);
console.log('Solution 15: all tests passed');
```

**Approach:** This is the numeric search walk with words. `<` on strings compares letter by letter, so it gives the alphabetical order that the tree was built with, and `===` finds an exact match. The ordering rule holds for any values that can be compared consistently; the only care needed is to use one letter case everywhere.

**Dry run:** `containsWord(tree, 'cherry')`:

| Step | `current.value` | Comparison | Move |
|---|---|---|---|
| 1 | mango | `'cherry' < 'mango'` | left |
| 2 | apple | `'cherry' < 'apple'`? no | right |
| 3 | banana | `'cherry' < 'banana'`? no | right (null) |
| end | null | | return `false` |

**Time complexity:** O(h * L), where h is the height and L the length of the longest word compared (each comparison can read several letters). For short words this is O(h).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty tree returns `false`; a word that is a prefix of a stored word (`'pea'`) is a different word; mixed letter case would break the ordering, so it is excluded.

**Additional test:** `containsWord(tree, 'peach')` is `true` (asserted above).

### Solution 16: Height for an Insertion Order

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function insertValue(root, value) {
  if (root === null) {
    return new TreeNode(value);
  }
  if (value < root.value) {
    root.left = insertValue(root.left, value);
  } else if (value > root.value) {
    root.right = insertValue(root.right, value);
  }
  return root;
}

function heightOf(node) {
  if (node === null) {
    return -1; // so that a single node gets 1 + max(-1, -1) = 0
  }
  return 1 + Math.max(heightOf(node.left), heightOf(node.right));
}

function heightForOrder(values) {
  let root = null;
  for (const value of values) {
    root = insertValue(root, value);
  }
  return heightOf(root);
}

assert.equal(heightForOrder([4, 2, 6, 1, 3, 5, 7]), 2);
assert.equal(heightForOrder([1, 2, 3, 4, 5, 6, 7]), 6);
assert.equal(heightForOrder([]), -1);
assert.equal(heightForOrder([5]), 0); // additional test: one node
assert.equal(heightForOrder([5, 5, 5]), 0); // duplicates are ignored
const descending = [];
for (let value = 1500; value >= 1; value -= 1) {
  descending.push(value);
}
assert.equal(heightForOrder(descending), 1499); // a stick leaning left
console.log('Solution 16: all tests passed');
```

**Approach:** Build the tree exactly as the problem says, then measure it. The height of an empty subtree is -1, so a leaf has height `1 + max(-1, -1) = 0`, matching the edge-counting convention. The interesting part is the result, not the code: the same seven values give height 2 or height 6, depending only on the order.

**Dry run:** the order `[4, 2, 6, 1, 3, 5, 7]`:

| Insert | Parent | Depth of the new node |
|---|---|---|
| 4 | none (root) | 0 |
| 2 | 4 (left) | 1 |
| 6 | 4 (right) | 1 |
| 1, 3 | 2 | 2 |
| 5, 7 | 6 | 2 |

The deepest node has depth 2, so `heightOf(root)` is 2. In the order `1, 2, 3, ...` the node `k` is at depth `k - 1`, giving height 6.

**Time complexity:** O(n * h) for n values and final height h: each insert walks a path, and `heightOf` visits every node once (O(n)). That is O(n squared) for a stick.

**Space complexity:** O(n) for the tree, plus O(h) call stack.

**Edge cases:** No values gives -1; duplicates do not change the shape; a sorted or reverse-sorted list gives the maximum height, `n - 1`.

**Additional test:** one value gives `0`, and 1500 values in descending order give `1499` (both asserted above).

### Solution 17: Within the Span of the Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isWithinSpan(root, value) {
  if (root === null) {
    return false; // no values, so no span
  }
  let smallest = root;
  while (smallest.left !== null) {
    smallest = smallest.left;
  }
  let largest = root;
  while (largest.right !== null) {
    largest = largest.right;
  }
  return value >= smallest.value && value <= largest.value;
}

const tree = new TreeNode(8, new TreeNode(3, new TreeNode(1), new TreeNode(6)), new TreeNode(10, null, new TreeNode(14)));
assert.equal(isWithinSpan(tree, 5), true); // inside the span, although 5 is not stored
assert.equal(isWithinSpan(tree, 20), false);
assert.equal(isWithinSpan(null, 5), false);
assert.equal(isWithinSpan(tree, 1), true); // additional test: the ends are included
assert.equal(isWithinSpan(tree, 14), true);
assert.equal(isWithinSpan(tree, 0), false);
console.log('Solution 17: all tests passed');
```

**Approach:** The smallest value is at the end of the leftmost path and the largest at the end of the rightmost path, so two short walks give the span. A value outside the span cannot be in the tree, which is a quick rejection before a full search. Being inside the span proves nothing about membership (5 is inside but absent).

**Dry run:** `isWithinSpan(tree, 5)`:

| Step | Action | Result |
|---|---|---|
| 1 | follow `left` from 8: 3, then 1 | smallest = 1 |
| 2 | follow `right` from 8: 10, then 14 | largest = 14 |
| 3 | `5 >= 1 && 5 <= 14` | `true` |

**Time complexity:** O(h) for height h: two paths.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty tree returns `false`; a one-node tree has a span of a single value; both end values count as inside.

**Additional test:** `isWithinSpan(tree, 14)` is `true` and `isWithinSpan(tree, 0)` is `false` (asserted above).

### Solution 18: Remove the Smallest

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function removeSmallest(root) {
  if (root === null) {
    return null;
  }
  if (root.left === null) {
    return root.right; // the root is the smallest: its right subtree becomes the tree
  }
  let parent = root;
  while (parent.left.left !== null) {
    parent = parent.left; // stop on the node just above the smallest
  }
  parent.left = parent.left.right; // the smallest has no left child; its right child moves up
  return root;
}

// Test helper: 8(3,10) means 8 with left child 3 and right child 10; "." means no child.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

assert.equal(shapeOf(removeSmallest(new TreeNode(8, new TreeNode(3, new TreeNode(1), new TreeNode(6)), new TreeNode(10)))), '8(3(.,6),10)');
assert.equal(shapeOf(removeSmallest(new TreeNode(8, new TreeNode(3, null, new TreeNode(6)), new TreeNode(10)))), '8(6,10)');
assert.equal(shapeOf(removeSmallest(new TreeNode(8, null, new TreeNode(10)))), '10');
assert.equal(removeSmallest(null), null);
assert.equal(removeSmallest(new TreeNode(4)), null); // additional test: the only node
console.log('Solution 18: all tests passed');
```

**Approach:** The smallest node is the end of the leftmost path, so it has no left child. Removing it means its parent's `left` arrow must now point at the smallest node's right child (which may be `null`). We need the **parent**, so the loop looks two steps ahead (`parent.left.left`) and stops one node early. The root is the only node without a parent, so "the root is the smallest" is handled first.

**Dry run:** `removeSmallest` on `8(3(1,6),10)`:

| Step | `parent` | `parent.left.left` | Action |
|---|---|---|---|
| 1 | node 8 | node 1 (8's left child is 3, and 3's left child is 1) | not `null`: move `parent` to node 3 |
| 2 | node 3 | `null` (3's left child is 1, and 1's left child is `null`) | stop |
| 3 | node 3 | | `parent.left = parent.left.right`, node 1's right child, which is `null` |

The tree is now `8(3(.,6),10)` and `root` is returned.

**Time complexity:** O(h) for height h.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty tree, a one-node tree (becomes empty), a root with no left child (the right child becomes the new root), and a smallest node that has a right child.

**Additional test:** removing the only node returns `null` (asserted above).

### Solution 19: Delete a Leaf or One-Child Node

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function deleteSimpleNode(root, target) {
  if (root === null) {
    return null; // not found: nothing to do
  }
  if (target < root.value) {
    root.left = deleteSimpleNode(root.left, target);
    return root;
  }
  if (target > root.value) {
    root.right = deleteSimpleNode(root.right, target);
    return root;
  }
  if (root.left === null) {
    return root.right; // a leaf (returns null) or a node with only a right child
  }
  if (root.right === null) {
    return root.left; // a node with only a left child
  }
  return root; // two children: not handled here (see Problem 31)
}

// Test helper: 8(3,10) means 8 with left child 3 and right child 10; "." means no child.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

function makeTree() {
  return new TreeNode(8, new TreeNode(3, new TreeNode(1), new TreeNode(6)), new TreeNode(10, null, new TreeNode(14)));
}

assert.equal(shapeOf(deleteSimpleNode(makeTree(), 1)), '8(3(.,6),10(.,14))');
assert.equal(shapeOf(deleteSimpleNode(makeTree(), 10)), '8(3(1,6),14)');
assert.equal(shapeOf(deleteSimpleNode(makeTree(), 3)), '8(3(1,6),10(.,14))');
assert.equal(shapeOf(deleteSimpleNode(makeTree(), 99)), '8(3(1,6),10(.,14))');
assert.equal(shapeOf(deleteSimpleNode(new TreeNode(5, null, new TreeNode(7)), 5)), '7'); // additional test: the root has one child
assert.equal(deleteSimpleNode(null, 5), null);
console.log('Solution 19: all tests passed');
```

**Approach:** Search with the recursive shape and store back the returned subtree, so that a deleted node's place is filled by whatever the deeper call returns. At the matching node, a missing left child means "the right child takes over" (this also covers leaves, where the right child is `null`), and a missing right child means "the left child takes over". The child's subtree is already on the correct side of everything above, so the ordering rule still holds.

**Dry run:** `deleteSimpleNode(tree, 10)` on `8(3(1,6),10(.,14))`:

| Call | Decision | Returns |
|---|---|---|
| `(node 8, 10)` | 10 > 8: `root.right = call on node 10` | node 8 |
| `(node 10, 10)` | equal; `left` is `null`, so return `root.right` | node 14 |

Node 8's right arrow now points at 14: `8(3(1,6),14)`.

**Time complexity:** O(h) for height h.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Missing value and empty tree leave things unchanged; the root can be deleted; a node with two children is deliberately left alone.

**Additional test:** deleting the root `5` of `5(.,7)` gives the single node `7` (asserted above).

### Solution 20: Does the Value Fit Its Bounds

```js
const assert = require('node:assert/strict');

function fitsBounds(value, low, high) {
  if (low !== null && value <= low) {
    return false; // not strictly above the lower limit
  }
  if (high !== null && value >= high) {
    return false; // not strictly below the upper limit
  }
  return true;
}

assert.equal(fitsBounds(5, 3, 8), true);
assert.equal(fitsBounds(8, 3, 8), false);
assert.equal(fitsBounds(-100, null, 0), true);
assert.equal(fitsBounds(2, 3, null), false);
assert.equal(fitsBounds(3, 3, 8), false); // additional test: equal to the lower limit
assert.equal(fitsBounds(0, null, null), true); // no limits at all
console.log('Solution 20: all tests passed');
```

**Approach:** The value passes when neither limit rejects it. Each limit rejects only if it exists (`!== null`) and the value is on the wrong side or equal. Strict comparison (`<=` and `>=` in the rejection tests) is what keeps duplicates out of a BST. The same test, repeated at every node with tightening limits, is the validator in Problem 26.

**Dry run:**

| Call | `low` test | `high` test | Result |
|---|---|---|---|
| `fitsBounds(5, 3, 8)` | 5 <= 3? no | 5 >= 8? no | `true` |
| `fitsBounds(8, 3, 8)` | 8 <= 3? no | 8 >= 8? yes | `false` |
| `fitsBounds(2, 3, null)` | 2 <= 3? yes | not tested | `false` |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A `null` limit never rejects; values equal to a limit are rejected; both limits `null` accepts everything.

**Additional test:** `fitsBounds(3, 3, 8)` is `false` (asserted above).

### Solution 21: Successor of a Value

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function successorOf(root, value) {
  let candidate = null;
  let current = root;
  while (current !== null) {
    if (value < current.value) {
      candidate = current.value; // larger than value: a possible successor
      current = current.left; // a closer one could be on the left
    } else {
      current = current.right; // current is value or smaller: look to the right
    }
  }
  return candidate;
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(successorOf(tree, 3), 4); // has a right subtree: smallest value in it
assert.equal(successorOf(tree, 7), 8); // a leaf: nearest larger ancestor
assert.equal(successorOf(tree, 14), null);
assert.equal(successorOf(tree, 8), 10); // additional test: the root
assert.equal(successorOf(tree, 13), 14);
assert.equal(successorOf(tree, 1), 3);
console.log('Solution 21: all tests passed');
```

**Approach:** Every node larger than `value` that we pass on a left turn is a possible successor, and later ones are closer (smaller), so the last one remembered wins. When we reach `value` itself, or any smaller node, the answer must be to the right, so we go right. This one walk covers both cases from the problem: a right subtree's smallest value is found by the left turns made inside it, and otherwise the last left turn made on the way down is the nearest larger ancestor.

**Dry run:** `successorOf(tree, 3)`:

| Step | `current` | Test | `candidate` | Move |
|---|---|---|---|---|
| 1 | 8 | 3 < 8 | 8 | left |
| 2 | 3 | 3 < 3? no | 8 | right |
| 3 | 6 | 3 < 6 | 6 | left |
| 4 | 4 | 3 < 4 | 4 | left |
| end | null | | 4 | return 4 |

**Time complexity:** O(h) for height h.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The largest value never turns left past a larger node, so the candidate stays `null`; the root's successor is the smallest value of its right subtree.

**Additional test:** `successorOf(tree, 8)` is `10` (asserted above).

### Solution 22: Predecessor and Successor Together

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function neighboursOf(root, value) {
  let before = null;
  let after = null;
  let current = root;
  while (current !== null) {
    if (value < current.value) {
      after = current.value;
      current = current.left;
    } else if (value > current.value) {
      before = current.value;
      current = current.right;
    } else {
      if (current.left !== null) {
        let rightmost = current.left; // largest value in the left subtree
        while (rightmost.right !== null) {
          rightmost = rightmost.right;
        }
        before = rightmost.value;
      }
      if (current.right !== null) {
        let leftmost = current.right; // smallest value in the right subtree
        while (leftmost.left !== null) {
          leftmost = leftmost.left;
        }
        after = leftmost.value;
      }
      return { before, after };
    }
  }
  return { before, after };
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.deepEqual(neighboursOf(tree, 5), { before: 4, after: 6 });
assert.deepEqual(neighboursOf(tree, 8), { before: 7, after: 10 });
assert.deepEqual(neighboursOf(tree, 0), { before: null, after: 1 });
assert.deepEqual(neighboursOf(tree, 20), { before: 14, after: null }); // additional test
assert.deepEqual(neighboursOf(tree, 3), { before: 1, after: 4 });
assert.deepEqual(neighboursOf(tree, 14), { before: 13, after: null });
assert.deepEqual(neighboursOf(null, 5), { before: null, after: null });
console.log('Solution 22: all tests passed');
```

**Approach:** The walk is a search for `value`. Each node larger than `value` is a candidate for `after` (we then go left for a closer one), and each smaller node is a candidate for `before` (we go right). If the walk falls off the tree, the two candidates are the neighbours. If it meets a node equal to `value`, the true neighbours may be deeper: the largest value of the left subtree is closer than any ancestor, and so is the smallest of the right subtree. If a subtree is missing, the candidate from the ancestors stays.

**Dry run:** `neighboursOf(tree, 5)`:

| Step | `current` | Test | `before` | `after` | Move |
|---|---|---|---|---|---|
| 1 | 8 | 5 < 8 | null | 8 | left |
| 2 | 3 | 5 > 3 | 3 | 8 | right |
| 3 | 6 | 5 < 6 | 3 | 6 | left |
| 4 | 4 | 5 > 4 | 4 | 6 | right (null) |
| end | null | | 4 | 6 | return |

**Time complexity:** O(h) for height h. The extra walks for an equal value stay within one root-to-leaf path in total.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty tree gives two `null`s; a value below the smallest has no `before`; a value above the largest has no `after`; a stored leaf takes both neighbours from its ancestors.

**Additional test:** `neighboursOf(tree, 20)` is `{ before: 14, after: null }` (asserted above).

### Solution 23: Kth Smallest in a BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function kthSmallest(root, k) {
  let counted = 0;
  let found = false;
  let answer = null;

  function visit(node) {
    if (node === null || found) {
      return;
    }
    visit(node.left); // everything smaller comes first
    if (found) {
      return;
    }
    counted += 1;
    if (counted === k) {
      answer = node.value;
      found = true;
      return;
    }
    visit(node.right);
  }

  visit(root);
  return answer;
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(kthSmallest(tree, 4), 6);
assert.equal(kthSmallest(tree, 1), 1);
assert.equal(kthSmallest(tree, 10), null);
assert.equal(kthSmallest(tree, 9), 14); // additional test: the largest
assert.equal(kthSmallest(tree, 0), null);
assert.equal(kthSmallest(null, 1), null);
console.log('Solution 23: all tests passed');
```

**Approach:** An inorder walk visits values from smallest to largest, so the k-th node visited is the k-th smallest. The counter lives outside the recursive function so that all calls share it. The `found` flag lets the calls unwind quickly once the answer is known, which means we stop early instead of visiting the rest of the tree. `k` values below 1 never match the counter, and values above the node count are never reached, so both give `null`.

**Dry run:** `kthSmallest(tree, 4)` (inorder order 1, 3, 4, 6, 7, ...):

| Node finished with its left subtree | `counted` | Action |
|---|---|---|
| 1 | 1 | not k, visit right (null) |
| 3 | 2 | not k, visit right: 6 (first its left subtree) |
| 4 | 3 | not k |
| 6 | 4 | equals k: `answer = 6`, `found = true` |

All remaining calls return at once.

**Time complexity:** O(h + k): the walk descends to the smallest value and then visits k nodes. Worst case O(n).

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** `k` of 0 or larger than the node count gives `null`; the empty tree gives `null`; `k = 1` is the leftmost node.

**Additional test:** `kthSmallest(tree, 9)` is `14` (asserted above).

### Solution 24: Kth Largest in a BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function kthLargest(root, k) {
  const stack = [];
  let current = root;
  let counted = 0;
  while (current !== null || stack.length > 0) {
    while (current !== null) {
      stack.push(current); // remember the node, then go to the larger side
      current = current.right;
    }
    current = stack.pop();
    counted += 1;
    if (counted === k) {
      return current.value;
    }
    current = current.left; // the smaller values come after this node
  }
  return null;
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(kthLargest(tree, 1), 14);
assert.equal(kthLargest(tree, 3), 10);
assert.equal(kthLargest(tree, 0), null);
assert.equal(kthLargest(tree, 9), 1); // additional test: the smallest
assert.equal(kthLargest(tree, 10), null);
assert.equal(kthLargest(null, 1), null);

let chain = null; // 50,000 values in a line leaning right: recursion would overflow
for (let value = 50000; value >= 1; value -= 1) {
  chain = new TreeNode(value, null, chain);
}
assert.equal(kthLargest(chain, 1), 50000);
assert.equal(kthLargest(chain, 50000), 1);
console.log('Solution 24: all tests passed');
```

**Approach:** Reverse inorder (right subtree, node, left subtree) visits values from largest to smallest. Your own stack replaces the call stack: we push each node while heading to the largest value, pop to visit a node, count it, and then continue with its left subtree. Returning when the counter equals `k` stops the walk early. If the loop ends, the tree has fewer than `k` nodes (or `k` is below 1), so `null` is returned.

**Dry run:** `kthLargest(tree, 3)` (tree `[8, 3, 10, 1, 6, null, 14, ...]`):

| Step | Action | `stack` (bottom to top) | `counted` |
|---|---|---|---|
| 1 | push 8, 10, 14 while moving right | 8, 10, 14 | 0 |
| 2 | pop 14, count it; its left child is 13 | 8, 10 | 1 |
| 3 | push 13 (its right is null); pop 13, count it | 8, 10 | 2 |
| 4 | pop 10, count it: 3 equals k, return 10 | 8 | 3 |

**Time complexity:** O(h + k) for height h: the first descent is h nodes and each further step visits one node. Worst case O(n).

**Space complexity:** O(h) auxiliary for the stack (O(n) for a chain).

**Edge cases:** `k` of 0, larger than the node count, or an empty tree gives `null`; `k = 1` is the rightmost node; a long chain does not overflow because there is no recursion.

**Additional test:** `kthLargest(tree, 9)` is `1`, and the chain test returns 50,000 for `k = 1` (asserted above).

### Solution 25: Range Sum of a BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function rangeSum(root, low, high) {
  if (root === null) {
    return 0;
  }
  if (root.value < low) {
    return rangeSum(root.right, low, high); // this node and its left subtree are too small
  }
  if (root.value > high) {
    return rangeSum(root.left, low, high); // this node and its right subtree are too large
  }
  return root.value + rangeSum(root.left, low, high) + rangeSum(root.right, low, high);
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(rangeSum(tree, 4, 10), 35);
assert.equal(rangeSum(tree, 11, 20), 27);
assert.equal(rangeSum(tree, 100, 200), 0);
assert.equal(rangeSum(tree, 1, 14), 66); // additional test: the whole tree
assert.equal(rangeSum(tree, 8, 8), 8); // a one-value range
assert.equal(rangeSum(null, 0, 10), 0);
console.log('Solution 25: all tests passed');
```

**Approach:** Three cases per node. Below `low`: the node and everything on its left are smaller still, so only the right subtree can contribute. Above `high`: mirror image, only the left subtree can contribute. Inside the range: add the node's value and ask both subtrees. Whole subtrees are skipped without being visited, which is the saving over summing everything and filtering.

**Dry run:** `rangeSum(tree, 4, 10)`:

| Call | Case | Contributes |
|---|---|---|
| node 8 | inside | 8 + left answer + right answer |
| node 3 | below 4: skip it and its left, ask the right | node 6 |
| node 6 | inside | 6 + node 4 (inside, 4) + node 7 (inside, 7) |
| node 10 | inside | 10 + left (null, 0) + right answer |
| node 14 | above 10: ask only the left | node 13 |
| node 13 | above 10: ask only the left | null, 0 |

Total: 8 + (6 + 4 + 7) + 10 = 35.

**Time complexity:** O(h + m) for height h and m values inside the range, plus the skipped boundary nodes; worst case O(n).

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** A range that contains nothing returns 0 after following one path; the empty tree returns 0; `low` equal to `high` sums at most one value.

**Additional test:** `rangeSum(tree, 1, 14)` is `66`, the sum of every value (asserted above).

### Solution 26: Validate a BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isValidBst(root) {
  function check(node, low, high) {
    if (node === null) {
      return true; // an empty tree cannot break the rule
    }
    if (node.value <= low || node.value >= high) {
      return false; // outside the interval its ancestors allow
    }
    return check(node.left, low, node.value) && check(node.right, node.value, high);
  }
  return check(root, -Infinity, Infinity);
}

assert.equal(isValidBst(new TreeNode(8, new TreeNode(3, new TreeNode(1), new TreeNode(6)), new TreeNode(10))), true);
assert.equal(isValidBst(new TreeNode(5, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7)))), false);
assert.equal(isValidBst(new TreeNode(2, new TreeNode(2))), false);
assert.equal(isValidBst(null), true);
const farViolation = new TreeNode(10, new TreeNode(5), new TreeNode(15, new TreeNode(6), new TreeNode(20)));
assert.equal(isValidBst(farViolation), false); // additional test: 6 is in the right subtree of 10
assert.equal(isValidBst(new TreeNode(0, new TreeNode(-1.5), new TreeNode(0.5))), true); // negatives and decimals
console.log('Solution 26: all tests passed');
```

**Approach:** Every node must lie strictly inside an open interval `(low, high)` set by its ancestors. The root may be anything, so it starts with `(-Infinity, Infinity)`. Going left, the current node's value becomes the new upper limit; going right, it becomes the new lower limit. The comparisons `<=` and `>=` reject equal values. The `&&` stops at the first violation.

**Dry run:** `isValidBst` on `5(1,6(4,7))`:

| Node | `low` | `high` | Inside the interval? | Result |
|---|---|---|---|---|
| 5 | -Infinity | Infinity | yes | check both sides |
| 1 | -Infinity | 5 | yes | both children `null`: true |
| 6 | 5 | Infinity | yes | check both sides |
| 4 | 5 | 6 | no (4 <= 5) | `false` |

The `false` propagates up; 7 is never checked.

**Time complexity:** O(n) for n nodes: each node is checked at most once.

**Space complexity:** O(h) auxiliary for the call stack, where h is the height.

**Edge cases:** The empty tree is valid; equal values are invalid; a violation that involves a far ancestor (6 under 15 under 10) is caught because the limits are inherited.

**Additional test:** `10(5,15(6,20))` is rejected, because 6 must exceed 10 (asserted above).

### Solution 27: Fool the Local Check

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

// Checks only parent versus child. It is NOT a correct BST validator.
function isValidLocalOnly(node) {
  if (node === null) {
    return true;
  }
  if (node.left !== null && node.left.value >= node.value) {
    return false;
  }
  if (node.right !== null && node.right.value <= node.value) {
    return false;
  }
  return isValidLocalOnly(node.left) && isValidLocalOnly(node.right);
}

function buildLocalTrap() {
  // 3 is smaller than its parent 8, which is correct for a left child,
  // but 3 sits in the RIGHT subtree of 5, where every value must be larger than 5.
  return new TreeNode(5, null, new TreeNode(8, new TreeNode(3)));
}

// The correct validator, used here to judge the answer.
function isValidBst(node, low = -Infinity, high = Infinity) {
  if (node === null) {
    return true;
  }
  if (node.value <= low || node.value >= high) {
    return false;
  }
  return isValidBst(node.left, low, node.value) && isValidBst(node.right, node.value, high);
}

function collectValues(node, values = []) {
  if (node !== null) {
    collectValues(node.left, values);
    values.push(node.value);
    collectValues(node.right, values);
  }
  return values;
}

const trap = buildLocalTrap();
const values = collectValues(trap);
assert.equal(isValidLocalOnly(trap), true); // fooled
assert.equal(isValidBst(trap), false); // but it is not a BST
assert.equal(values.length <= 4, true);
assert.equal(new Set(values).size, values.length); // all values are distinct
const mirrored = new TreeNode(5, new TreeNode(2, null, new TreeNode(7))); // additional test: the mirror trap
assert.equal(isValidLocalOnly(mirrored), true);
assert.equal(isValidBst(mirrored), false);
console.log('Solution 27: all tests passed');
```

**Approach:** The local check compares a node only with its **children**, so a violation between a node and a **grandchild** is invisible to it. Make the grandchild fine relative to its parent but wrong relative to the grandparent: 5 has the right child 8 (larger, fine), and 8 has the left child 3 (smaller than 8, fine). But 3 is inside the right subtree of 5, where everything must exceed 5. Three nodes suffice, and no tree with fewer than three nodes can fool the check, since a violation needs a node, a child and a grandchild.

**Dry run:** the two checkers on `5(.,8(3,.))`:

| Node | Local check (child vs parent) | Limit check `(low, high)` |
|---|---|---|
| 5 | right child 8 > 5, fine | `(-Infinity, Infinity)`, fine |
| 8 | left child 3 < 8, fine | `(5, Infinity)`, 8 is fine |
| 3 | no children | `(5, 8)`: 3 <= 5, **rejected** |

**Time complexity:** O(1) to build the three-node tree.

**Space complexity:** O(1) auxiliary; the three nodes are the output.

**Edge cases:** The tree must have distinct values and at most 4 nodes; the mirror image (a left child that has a larger right child) is another valid counterexample.

**Additional test:** `5(2(.,7),.)` is also accepted by the local check and rejected by the limit check (asserted above).

### Solution 28: Lowest Common Ancestor in a BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function lowestCommonAncestor(root, p, q) {
  let current = root;
  while (current !== null) {
    if (p < current.value && q < current.value) {
      current = current.left; // both are on the smaller side
    } else if (p > current.value && q > current.value) {
      current = current.right; // both are on the larger side
    } else {
      return current.value; // they split here, or this node is one of them
    }
  }
  return null; // only reachable for an empty tree
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(lowestCommonAncestor(tree, 4, 7), 6);
assert.equal(lowestCommonAncestor(tree, 1, 14), 8);
assert.equal(lowestCommonAncestor(tree, 3, 7), 3);
assert.equal(lowestCommonAncestor(tree, 7, 4), 6); // additional test: the order of p and q does not matter
assert.equal(lowestCommonAncestor(tree, 13, 14), 14);
assert.equal(lowestCommonAncestor(tree, 4, 4), 4); // the same value twice
assert.equal(lowestCommonAncestor(null, 1, 2), null);
console.log('Solution 28: all tests passed');
```

**Approach:** If both values are smaller than the current node, both lie in its left subtree, so the lowest common ancestor is there too; the mirror holds for larger values. At the first node where neither of these is true, the values are on different sides (or one equals the node), so no lower node can contain both: that node is the answer. We never search for `p` or `q` separately.

**Dry run:** `lowestCommonAncestor(tree, 4, 7)`:

| Step | `current` | `p < c` and `q < c`? | `p > c` and `q > c`? | Action |
|---|---|---|---|---|
| 1 | 8 | 4 < 8 and 7 < 8: yes | | go left |
| 2 | 3 | no | 4 > 3 and 7 > 3: yes | go right |
| 3 | 6 | no (7 > 6) | no (4 < 6) | return 6 |

**Time complexity:** O(h) for height h.

**Space complexity:** O(1) auxiliary.

**Edge cases:** When one value is an ancestor of the other, the walk stops on it; the same value twice returns that value; the arguments may come in either order.

**Additional test:** `lowestCommonAncestor(tree, 7, 4)` is also `6` (asserted above).

### Solution 29: Is One Value an Ancestor of Another

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isAncestorOf(root, ancestorValue, descendantValue) {
  let seen = false; // have we already passed the ancestor on the way down?
  let current = root;
  while (current !== null) {
    if (current.value === descendantValue) {
      return seen; // reached the descendant: only nodes passed earlier are above it
    }
    if (current.value === ancestorValue) {
      seen = true;
    }
    if (descendantValue < current.value) {
      current = current.left;
    } else {
      current = current.right;
    }
  }
  return false; // the descendant is not stored
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(isAncestorOf(tree, 3, 7), true);
assert.equal(isAncestorOf(tree, 10, 7), false);
assert.equal(isAncestorOf(tree, 7, 7), false);
assert.equal(isAncestorOf(tree, 8, 13), true); // additional test: the root is above everything
assert.equal(isAncestorOf(tree, 7, 6), false); // below, not above
assert.equal(isAncestorOf(tree, 8, 99), false); // the descendant is missing
assert.equal(isAncestorOf(tree, 99, 4), false); // the ancestor is missing
assert.equal(isAncestorOf(null, 8, 4), false);
console.log('Solution 29: all tests passed');
```

**Approach:** The nodes above a stored value are exactly the nodes a search for it visits before reaching it. So we search for the descendant and set a flag when we pass the candidate ancestor. When the search reaches the descendant, the flag says whether the candidate was above it. If the ancestor is missing, the flag never turns on; if the descendant is missing, the search falls off the tree and the answer is `false`.

**Dry run:** `isAncestorOf(tree, 3, 7)`:

| Step | `current` | `seen` | Decision |
|---|---|---|---|
| 1 | 8 | false | not the descendant, not the ancestor; 7 < 8 go left |
| 2 | 3 | true | it is the ancestor: flag on; 7 > 3 go right |
| 3 | 6 | true | 7 > 6 go right |
| 4 | 7 | true | equals the descendant: return `true` |

**Time complexity:** O(h) for height h.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The same value for both gives `false` (the check happens before the flag is set); either value missing gives `false`; the empty tree gives `false`.

**Additional test:** `isAncestorOf(tree, 8, 13)` is `true` (asserted above).

### Solution 30: Sorted Array to Balanced BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function sortedArrayToBst(sorted) {
  function build(from, to) {
    if (from > to) {
      return null; // an empty part of the array
    }
    const middle = Math.floor((from + to) / 2);
    const left = build(from, middle - 1);
    const right = build(middle + 1, to);
    return new TreeNode(sorted[middle], left, right);
  }
  return build(0, sorted.length - 1);
}

// Test helpers.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

function heightOf(node) {
  if (node === null) {
    return -1;
  }
  return 1 + Math.max(heightOf(node.left), heightOf(node.right));
}

function inorderValues(node, visited = []) {
  if (node !== null) {
    inorderValues(node.left, visited);
    visited.push(node.value);
    inorderValues(node.right, visited);
  }
  return visited;
}

assert.equal(shapeOf(sortedArrayToBst([1, 2, 3, 4, 5, 6, 7])), '4(2(1,3),6(5,7))');
assert.equal(shapeOf(sortedArrayToBst([1, 2, 3, 4])), '2(1,3(.,4))');
assert.equal(sortedArrayToBst([]), null);
assert.equal(shapeOf(sortedArrayToBst([9])), '9');
const thousand = [];
for (let value = 1; value <= 1000; value += 1) {
  thousand.push(value);
}
const tree = sortedArrayToBst(thousand); // additional test: a bigger array
assert.deepEqual(inorderValues(tree), thousand); // same values, still in order
assert.equal(heightOf(tree), 9); // the smallest possible height for 1000 nodes
console.log('Solution 30: all tests passed');
```

**Approach:** The middle element is the root, so about half of the elements are smaller (left) and about half larger (right), which satisfies the ordering rule because the array is sorted. Building the two halves the same way keeps every subtree balanced, so the heights of the two sides never differ by more than one. Using index limits `from` and `to` avoids copying parts of the array.

**Dry run:** `sortedArrayToBst([1, 2, 3, 4])`:

| Call | `middle` | Node created | Left call | Right call |
|---|---|---|---|---|
| `build(0, 3)` | 1 | value 2 | `build(0, 0)` | `build(2, 3)` |
| `build(0, 0)` | 0 | value 1 | `build(0, -1)`: null | `build(1, 0)`: null |
| `build(2, 3)` | 2 | value 3 | `build(2, 1)`: null | `build(3, 3)` |
| `build(3, 3)` | 3 | value 4 | null | null |

Result: `2(1,3(.,4))`.

**Time complexity:** O(n) for n elements: each element becomes exactly one node.

**Space complexity:** O(n) for the tree; the call stack is O(log n) because the halving keeps the recursion shallow.

**Edge cases:** The empty array gives `null`; one element gives one node; an even count uses the left middle, as the problem states.

**Additional test:** 1000 values give height 9 and the same inorder sequence (asserted above).

### Solution 31: Delete a Value in All Three Cases

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function largestNode(node) {
  while (node.right !== null) {
    node = node.right;
  }
  return node;
}

function deleteValue(root, target) {
  if (root === null) {
    return null; // not stored: nothing to delete
  }
  if (target < root.value) {
    root.left = deleteValue(root.left, target);
    return root;
  }
  if (target > root.value) {
    root.right = deleteValue(root.right, target);
    return root;
  }
  if (root.left === null) {
    return root.right; // a leaf, or only a right child
  }
  if (root.right === null) {
    return root.left; // only a left child
  }
  const predecessor = largestNode(root.left); // two children: the next smaller value
  root.value = predecessor.value;
  root.left = deleteValue(root.left, predecessor.value); // remove the old copy below
  return root;
}

// Test helper: 8(3,10) means 8 with left child 3 and right child 10; "." means no child.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

function makeTree() {
  return new TreeNode(
    8,
    new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
    new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
  );
}

assert.equal(shapeOf(deleteValue(makeTree(), 4)), '8(3(1,6(.,7)),10(.,14(13,.)))');
assert.equal(shapeOf(deleteValue(makeTree(), 3)), '8(1(.,6(4,7)),10(.,14(13,.)))');
assert.equal(shapeOf(deleteValue(makeTree(), 8)), '7(3(1,6(4,.)),10(.,14(13,.)))');
assert.equal(shapeOf(deleteValue(makeTree(), 99)), shapeOf(makeTree())); // additional test: missing value
assert.equal(shapeOf(deleteValue(makeTree(), 14)), '8(3(1,6(4,7)),10(.,13))'); // one child
assert.equal(deleteValue(new TreeNode(5), 5), null); // the only node
assert.equal(deleteValue(null, 5), null);
console.log('Solution 31: all tests passed');
```

**Approach:** Descend with the recursive shape, storing back each returned subtree. At the target, a missing child makes the other child (or `null`) take its place, which handles leaves and one-child nodes. With two children we cannot give both subtrees to the parent, so we overwrite the node's value with its **predecessor**, the largest value of the left subtree, which is correctly placed between the two subtrees, and then delete that value from the left subtree. The predecessor is the rightmost node there, so it has no right child and its deletion is one of the simple cases. The lesson's version with the successor is the mirror image.

**Dry run:** `deleteValue(tree, 3)` on `8(3(1,6(4,7)),10(.,14(13,.)))`:

| Step | Call | What happens | Tree around node 3 |
|---|---|---|---|
| 1 | `(node 8, 3)` | 3 < 8: `root.left = call on node 3` | |
| 2 | `(node 3, 3)` | equal; both children exist | `3(1,6(4,7))` |
| 3 | `largestNode(node 1)` | node 1 has no right child, so it is the predecessor | |
| 4 | copy up | node 3's value becomes 1 | `1(1,6(4,7))` |
| 5 | `(node 1, 1)` | equal; `left` is `null`, return `root.right` = `null` | |
| 6 | back in step 2 | `root.left = null` | `1(.,6(4,7))` |

**Time complexity:** O(h) for height h: one path down, plus one path for the predecessor, plus one for deleting it, all within the same height.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Missing value (unchanged), deleting the root, deleting the only node (empty tree), and two-child nodes whose predecessor is the direct left child.

**Additional test:** deleting a missing value leaves the tree identical, and deleting 14 (one child) gives `8(3(1,6(4,7)),10(.,13))` (asserted above).

### Solution 32: Closest Stored Value in a BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function closestValue(root, target) {
  if (root === null) {
    return null;
  }
  let best = root.value;
  let current = root;
  while (current !== null) {
    const distance = Math.abs(current.value - target);
    const bestDistance = Math.abs(best - target);
    if (distance < bestDistance || (distance === bestDistance && current.value < best)) {
      best = current.value; // closer, or equally close but smaller
    }
    if (target === current.value) {
      return current.value;
    }
    if (target < current.value) {
      current = current.left;
    } else {
      current = current.right;
    }
  }
  return best;
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(closestValue(tree, 12), 13);
assert.equal(closestValue(tree, 5), 4); // 4 and 6 tie: the smaller wins
assert.equal(closestValue(tree, 100), 14);
assert.equal(closestValue(tree, 9), 8); // additional test: 8 and 10 tie
assert.equal(closestValue(tree, -5), 1);
assert.equal(closestValue(tree, 6), 6);
assert.equal(closestValue(null, 6), null);
console.log('Solution 32: all tests passed');
```

**Approach:** The closest stored value is either the largest value not above the target (the floor) or the smallest value not below it (the ceiling), and both are on the path a search for the target would take. So we walk that path and compare every node with the best one so far, preferring the smaller value on equal distance. An exact match ends the walk at once.

**Dry run:** `closestValue(tree, 12)`:

| Step | `current` | Distance to 12 | `best` afterwards | Move |
|---|---|---|---|---|
| start | | | 8 (distance 4) | |
| 1 | 8 | 4 | 8 | 12 > 8, right |
| 2 | 10 | 2 | 10 | right |
| 3 | 14 | 2 | 10 (tie, 10 < 14) | 12 < 14, left |
| 4 | 13 | 1 | 13 | 12 < 13, left (null) |
| end | null | | 13 | return 13 |

**Time complexity:** O(h) for height h.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty tree returns `null`; ties go to the smaller value; a target beyond either end returns that end's value.

**Additional test:** `closestValue(tree, 9)` is `8`, the smaller of the tie between 8 and 10 (asserted above).

### Solution 33: First Out-of-Order Value

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function firstOutOfOrder(root) {
  const stack = [];
  let current = root;
  let previous = null; // the value visited just before; null means "none yet"
  while (current !== null || stack.length > 0) {
    while (current !== null) {
      stack.push(current);
      current = current.left;
    }
    current = stack.pop();
    if (previous !== null && current.value <= previous) {
      return current.value;
    }
    previous = current.value;
    current = current.right;
  }
  return null;
}

assert.equal(firstOutOfOrder(new TreeNode(8, new TreeNode(3, new TreeNode(1), new TreeNode(6)), new TreeNode(10))), null);
assert.equal(firstOutOfOrder(new TreeNode(5, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7)))), 4);
assert.equal(firstOutOfOrder(new TreeNode(2, new TreeNode(2))), 2);
assert.equal(firstOutOfOrder(null), null);
assert.equal(firstOutOfOrder(new TreeNode(0, new TreeNode(-3), new TreeNode(4))), null); // additional test: zero and negatives

let chain = null; // a long chain with one bad value in the middle
const chainValues = [];
for (let value = 1; value <= 50000; value += 1) {
  chainValues.push(value);
}
chainValues[24999] = 5;
for (let index = chainValues.length - 1; index >= 0; index -= 1) {
  chain = new TreeNode(chainValues[index], null, chain);
}
assert.equal(firstOutOfOrder(chain), 5);
console.log('Solution 33: all tests passed');
```

**Approach:** Because the inorder sequence of a BST is strictly increasing, the first value that fails to exceed the previous one marks the first violation. An explicit stack gives the inorder walk without recursion: push the whole left spine, pop a node to visit it, then move to its right child. `previous` starts as `null` so that the first value has nothing to compare with. Comparing with `<=` also rejects equal neighbours.

**Dry run:** the tree `5(1,6(4,7))`, whose inorder is 1, 5, 4, 6, 7:

| Visit | `previous` before | Test `value <= previous` | Action |
|---|---|---|---|
| 1 | null | skipped | `previous = 1` |
| 5 | 1 | 5 <= 1? no | `previous = 5` |
| 4 | 5 | 4 <= 5? yes | return 4 |

**Time complexity:** O(n) for n nodes in the worst case (valid tree); it stops early on the first violation.

**Space complexity:** O(h) auxiliary for the stack (O(n) for a chain).

**Edge cases:** The empty tree and a valid tree return `null`; zero and negative values work because `null`, not `0`, means "no previous"; duplicates are reported.

**Additional test:** a chain of 50,000 nodes with one bad value returns that value without recursion (asserted above).

### Solution 34: Smallest Gap Between Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function smallestGap(root) {
  let previous = null;
  let best = null;

  function visit(node) {
    if (node === null) {
      return;
    }
    visit(node.left);
    if (previous !== null) {
      const gap = node.value - previous; // sorted order: always positive
      if (best === null || gap < best) {
        best = gap;
      }
    }
    previous = node.value;
    visit(node.right);
  }

  visit(root);
  return best;
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(smallestGap(tree), 1);
assert.equal(smallestGap(new TreeNode(10, new TreeNode(5), new TreeNode(20))), 5);
assert.equal(smallestGap(new TreeNode(7)), null);
assert.equal(smallestGap(null), null);
assert.equal(smallestGap(new TreeNode(0.5, new TreeNode(0.25), new TreeNode(2))), 0.25); // additional test: decimals
console.log('Solution 34: all tests passed');
```

**Approach:** In a sorted list, the two values closest to each other are always neighbours: if another value lay between them, it would be closer to both. An inorder walk visits values in sorted order, so each visited value only needs to be compared with the one visited before it. `previous` and `best` live outside the recursive function so every call shares them; `best` stays `null` until a pair exists, which also answers the "fewer than two values" case.

**Dry run:** the tree `10(5,20)`, inorder 5, 10, 20:

| Visit | `previous` | `gap` | `best` afterwards |
|---|---|---|---|
| 5 | null | none | null |
| 10 | 5 | 5 | 5 |
| 20 | 10 | 10 | 5 (10 is not smaller) |

**Time complexity:** O(n) for n nodes: every node is visited once.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** Empty and one-node trees give `null`; the gap is always positive because values are distinct and visited in increasing order; decimals work.

**Additional test:** `0.5(0.25,2)` has sorted values 0.25, 0.5, 2 and the smallest gap `0.25` (asserted above).

### Solution 35: Two Sum in a BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function hasTwoSum(root, target) {
  function isStored(value) {
    let current = root;
    while (current !== null && current.value !== value) {
      if (value < current.value) {
        current = current.left;
      } else {
        current = current.right;
      }
    }
    return current !== null;
  }

  function visit(node) {
    if (node === null) {
      return false;
    }
    const need = target - node.value;
    if (need !== node.value && isStored(need)) {
      return true; // a different node holds the partner value
    }
    return visit(node.left) || visit(node.right);
  }

  return visit(root);
}

const tree = new TreeNode(4, new TreeNode(2), new TreeNode(6));
assert.equal(hasTwoSum(tree, 8), true);
assert.equal(hasTwoSum(tree, 4), false); // 2 + 2 would need the same node twice
assert.equal(hasTwoSum(null, 5), false);
assert.equal(hasTwoSum(tree, 12), false); // additional test: 6 + 6 is the same node twice
assert.equal(hasTwoSum(tree, 10), true); // 4 + 6
assert.equal(hasTwoSum(new TreeNode(5), 10), false); // one node
console.log('Solution 35: all tests passed');
```

**Approach:** Split the task in two. Visiting every node covers "which value is the first of the pair", and a BST search answers "is the partner `target - value` stored?" in O(h) instead of O(n). Because values are distinct, the partner is the same node exactly when it equals the node's own value, so that case is skipped.

**Dry run:** `hasTwoSum(tree, 8)` on `4(2,6)`:

| Visit | `need` | `need !== node.value`? | `isStored(need)` | Result |
|---|---|---|---|---|
| node 4 | 4 | no (same node) | not asked | go on to the children |
| node 2 | 6 | yes | search 4 -> right -> 6: found | return `true` |

**Time complexity:** O(n * h) for n nodes and height h: one O(h) search per node.

**Space complexity:** O(h) auxiliary for the recursive visit (the search loop uses O(1)).

**Edge cases:** Empty tree is `false`; a node needing itself does not count; a single node never has a partner.

**Additional test:** `hasTwoSum(tree, 12)` is `false` because only 6 + 6 reaches 12 (asserted above).

#### Improved approach: a Set of values seen so far

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function hasTwoSumWithSet(root, target) {
  const seen = new Set();
  const stack = [];
  let current = root;
  while (current !== null || stack.length > 0) {
    while (current !== null) {
      stack.push(current);
      current = current.left;
    }
    current = stack.pop();
    if (seen.has(target - current.value)) {
      return true; // an earlier node holds the partner
    }
    seen.add(current.value);
    current = current.right;
  }
  return false;
}

const tree = new TreeNode(4, new TreeNode(2), new TreeNode(6));
assert.equal(hasTwoSumWithSet(tree, 8), true);
assert.equal(hasTwoSumWithSet(tree, 4), false);
assert.equal(hasTwoSumWithSet(tree, 12), false);
assert.equal(hasTwoSumWithSet(null, 5), false);
console.log('Solution 35 (improved): all tests passed');
```

**Trade-offs:** Each node does one `Set` lookup, so the time is O(n) instead of O(n * h), and checking `seen` before adding the current value means a node is never paired with itself. The price is O(n) extra memory for the set; the search version needs only the call stack. This version ignores the ordering rule entirely, so it works on any binary tree. Another O(n)-time, O(h)-space idea (walking from both ends of the sorted order) belongs to the two-pointer pattern, in a later topic.

### Solution 36: Rebuild a Tree from Its Preorder

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function rebuildFromPreorder(preorder) {
  let root = null;
  for (const value of preorder) {
    const node = new TreeNode(value);
    if (root === null) {
      root = node; // the first value of a preorder is the root
      continue;
    }
    let current = root;
    let placed = false;
    while (!placed) {
      if (value < current.value) {
        if (current.left === null) {
          current.left = node;
          placed = true;
        } else {
          current = current.left;
        }
      } else if (current.right === null) {
        current.right = node;
        placed = true;
      } else {
        current = current.right;
      }
    }
  }
  return root;
}

// Test helpers.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

function preorderValues(node, visited = []) {
  if (node !== null) {
    visited.push(node.value);
    preorderValues(node.left, visited);
    preorderValues(node.right, visited);
  }
  return visited;
}

const original = [8, 3, 1, 6, 4, 7, 10, 14, 13];
assert.equal(shapeOf(rebuildFromPreorder(original)), '8(3(1,6(4,7)),10(.,14(13,.)))');
assert.equal(shapeOf(rebuildFromPreorder([2, 1, 3])), '2(1,3)');
assert.equal(rebuildFromPreorder([]), null);
assert.deepEqual(preorderValues(rebuildFromPreorder(original)), original); // additional test: round trip
assert.equal(shapeOf(rebuildFromPreorder([1, 2, 3])), '1(.,2(.,3))'); // a sorted preorder is a stick
console.log('Solution 36: all tests passed');
```

**Approach:** In a preorder list every node appears **before** everything below it, so when a value is inserted, its parent is already in the tree, and the usual insertion walk leads the value to exactly the place it had in the original tree. The ordering rule does the rest: the first value is the root, later values smaller than it go to the left side, larger ones to the right side.

**Dry run:** `rebuildFromPreorder([2, 1, 3])`:

| Value | Walk | Tree afterwards |
|---|---|---|
| 2 | empty tree: becomes the root | `2` |
| 1 | 1 < 2, left is empty: attach | `2(1,.)` |
| 3 | 3 > 2, right is empty: attach | `2(1,3)` |

**Time complexity:** O(n * h) for n values and final height h: each value walks one path. A sorted preorder gives O(n squared).

**Space complexity:** O(n) for the tree; O(1) auxiliary.

**Edge cases:** The empty array gives `null`; one value gives a single node; a sorted preorder is a stick.

**Additional test:** the preorder of the rebuilt tree equals the input list (asserted above).

#### Improved approach: one pass with upper limits

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function rebuildWithLimits(preorder) {
  let index = 0;

  // Builds the subtree whose values must all be below `upper`, consuming values from the list.
  function build(upper) {
    if (index >= preorder.length || preorder[index] >= upper) {
      return null;
    }
    const node = new TreeNode(preorder[index]);
    index += 1;
    node.left = build(node.value); // values below this node
    node.right = build(upper); // the rest, still below the same upper limit
    return node;
  }

  return build(Infinity);
}

function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

assert.equal(shapeOf(rebuildWithLimits([8, 3, 1, 6, 4, 7, 10, 14, 13])), '8(3(1,6(4,7)),10(.,14(13,.)))');
assert.equal(shapeOf(rebuildWithLimits([2, 1, 3])), '2(1,3)');
assert.equal(rebuildWithLimits([]), null);
assert.equal(shapeOf(rebuildWithLimits([1, 2, 3])), '1(.,2(.,3))');
console.log('Solution 36 (improved): all tests passed');
```

**Trade-offs:** Each value is consumed once, so the time is O(n) instead of O(n * h), and no walk from the root is needed. The price is a recursive function that needs a clear idea of what an upper limit means: the left call stops at the node's own value, the right call inherits the limit of the parent. The recursion depth is the tree height, so a sorted preorder of 50,000 values would overflow it, where the loop version would still run (slowly).

### Solution 37: Convert to a Greater Tree

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function convertToGreaterTree(root) {
  let total = 0; // the sum of all original values visited so far (all larger ones)

  function visit(node) {
    if (node === null) {
      return;
    }
    visit(node.right); // larger values first
    total += node.value;
    node.value = total; // itself plus everything larger
    visit(node.left);
  }

  visit(root);
  return root;
}

// Test helper: 8(3,10) means 8 with left child 3 and right child 10; "." means no child.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

const small = new TreeNode(5, new TreeNode(2), new TreeNode(13));
assert.equal(convertToGreaterTree(small), small); // the same root object: changed in place
assert.equal(shapeOf(small), '18(20,13)');
assert.equal(shapeOf(convertToGreaterTree(new TreeNode(7))), '7');
assert.equal(convertToGreaterTree(null), null);
const bigger = new TreeNode(4, new TreeNode(1, new TreeNode(0), new TreeNode(2, null, new TreeNode(3))), new TreeNode(6, new TreeNode(5), new TreeNode(7, null, new TreeNode(8))));
assert.equal(shapeOf(convertToGreaterTree(bigger)), '30(36(36,35(.,33)),21(26,15(.,8)))'); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** The new value of a node is its own value plus all larger values, so the nodes must be processed from the largest to the smallest. A reverse inorder walk (right, node, left) does exactly that in a BST. A running `total` shared by all calls holds the sum of everything visited so far; adding the node's value to it and storing the result back gives the new value.

**Dry run:** `5(2,13)`, reverse inorder visits 13, 5, 2:

| Visit | `total` before | `total` after adding | Node's new value |
|---|---|---|---|
| 13 | 0 | 13 | 13 |
| 5 | 13 | 18 | 18 |
| 2 | 18 | 20 | 20 |

**Time complexity:** O(n) for n nodes: each is visited once.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** The empty tree returns `null`; a single node keeps its value; the largest value never changes.

**Additional test:** the nine-node tree gives `30(36(36,35(.,33)),21(26,15(.,8)))` (asserted above).

### Solution 38: LCA When Values May Be Missing

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function lcaIfBothPresent(root, p, q) {
  function isStored(value) {
    let current = root;
    while (current !== null && current.value !== value) {
      if (value < current.value) {
        current = current.left;
      } else {
        current = current.right;
      }
    }
    return current !== null;
  }

  if (!isStored(p) || !isStored(q)) {
    return null; // the splitting walk is only meaningful for stored values
  }
  let current = root;
  while (current !== null) {
    if (p < current.value && q < current.value) {
      current = current.left;
    } else if (p > current.value && q > current.value) {
      current = current.right;
    } else {
      return current.value;
    }
  }
  return null;
}

const tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
assert.equal(lcaIfBothPresent(tree, 4, 7), 6);
assert.equal(lcaIfBothPresent(tree, 4, 99), null);
assert.equal(lcaIfBothPresent(tree, 4, 4), 4);
assert.equal(lcaIfBothPresent(tree, 99, 100), null); // additional test: both missing
assert.equal(lcaIfBothPresent(tree, 3, 7), 3);
assert.equal(lcaIfBothPresent(tree, 5, 7), null); // 5 lies inside the tree's range but is not stored
assert.equal(lcaIfBothPresent(null, 1, 2), null);
console.log('Solution 38: all tests passed');
```

**Approach:** The splitting walk compares `p` and `q` only with the nodes it passes, so for a missing value it still produces an answer, just not a meaningful one. We first confirm with two ordinary searches that both values are stored, and only then run the splitting walk. The cost of the check is two more paths, still O(h).

**Dry run:** `lcaIfBothPresent(tree, 4, 99)`:

| Step | Action | Result |
|---|---|---|
| 1 | `isStored(4)`: path 8, 3, 6, 4 | true |
| 2 | `isStored(99)`: path 8, 10, 14, then falls off | false |
| 3 | `!isStored(99)` is true | return `null` |

For `(4, 7)` both checks pass and the walk (8 left, 3 right, 6 splits) returns 6.

**Time complexity:** O(h) for height h: three paths.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Either or both missing gives `null`; a value inside the range but not stored (5) is still missing; the same stored value twice gives itself; the empty tree gives `null`.

**Additional test:** `lcaIfBothPresent(tree, 5, 7)` is `null` (asserted above).

### Solution 39: Is the Tree Height-Balanced

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function isHeightBalanced(root) {
  // Returns the height in edges, or -2 when some node below is unbalanced.
  function heightOrFlag(node) {
    if (node === null) {
      return -1;
    }
    const left = heightOrFlag(node.left);
    if (left === -2) {
      return -2;
    }
    const right = heightOrFlag(node.right);
    if (right === -2) {
      return -2;
    }
    if (Math.abs(left - right) > 1) {
      return -2; // this node is unbalanced
    }
    return 1 + Math.max(left, right);
  }
  return heightOrFlag(root) !== -2;
}

const balanced = new TreeNode(3, new TreeNode(9), new TreeNode(20, new TreeNode(15), new TreeNode(7)));
assert.equal(isHeightBalanced(balanced), true);
assert.equal(isHeightBalanced(new TreeNode(1, null, new TreeNode(2, null, new TreeNode(3)))), false);
const hidden = new TreeNode(1, new TreeNode(2, new TreeNode(3, new TreeNode(4))), new TreeNode(5, new TreeNode(6), new TreeNode(7)));
assert.equal(isHeightBalanced(hidden), false); // the root alone looks fine
assert.equal(isHeightBalanced(null), true);
assert.equal(isHeightBalanced(new TreeNode(1, new TreeNode(2))), true); // additional test: heights -1 and 0 differ by 1
assert.equal(isHeightBalanced(new TreeNode(1, new TreeNode(2, new TreeNode(3)))), false);
console.log('Solution 39: all tests passed');
```

**Approach:** A tree is balanced when both subtrees are balanced and their heights differ by at most one. Calling a separate height function at every node would repeat work, so one function returns the height when everything below is balanced and the impossible height `-2` when not. A `-2` coming back from either side is passed straight up; otherwise the two heights are compared and the node's own height is returned.

**Dry run:** `1(2(3(4,.),.),5(6,7))`:

| Call | Left result | Right result | Returned |
|---|---|---|---|
| node 4 | -1 | -1 | 0 |
| node 3 | 0 | -1 (null) | 1 (difference 1 is allowed) |
| node 2 | 1 | -1 (null) | -2 (difference 2) |
| node 1 | -2 | not computed | -2 |

`-2` means unbalanced, so the answer is `false`.

**Time complexity:** O(n) for n nodes: each node is visited once.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** The empty tree is balanced (heights are equal); a node with a single leaf child is balanced; a root that looks fine but has an unbalanced descendant is rejected.

**Additional test:** `1(2(3,.),.)` is `false`, while `1(2,.)` is `true` (both asserted above).

### Solution 40: The Cost of Sorted Input

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function countInsertComparisons(values) {
  let root = null;
  let comparisons = 0;
  for (const value of values) {
    if (root === null) {
      root = new TreeNode(value); // inserting into an empty tree compares nothing
      continue;
    }
    let current = root;
    let placed = false;
    while (!placed) {
      comparisons += 1; // one comparison with the node we stand on
      if (value < current.value) {
        if (current.left === null) {
          current.left = new TreeNode(value);
          placed = true;
        } else {
          current = current.left;
        }
      } else if (current.right === null) {
        current.right = new TreeNode(value);
        placed = true;
      } else {
        current = current.right;
      }
    }
  }
  return comparisons;
}

// Lists a sorted array "middle first": the middle, then the middle of each half, and so on.
function middleFirstOrder(sorted) {
  const order = [];
  function add(from, to) {
    if (from > to) {
      return;
    }
    const middle = Math.floor((from + to) / 2);
    order.push(sorted[middle]);
    add(from, middle - 1);
    add(middle + 1, to);
  }
  add(0, sorted.length - 1);
  return order;
}

assert.equal(countInsertComparisons([1, 2, 3, 4, 5]), 10);
assert.equal(countInsertComparisons([3, 2, 4, 1, 5]), 6);
assert.equal(countInsertComparisons([]), 0);
const sorted = [];
for (let value = 1; value <= 1000; value += 1) {
  sorted.push(value);
}
assert.equal(countInsertComparisons(sorted), 499500); // additional test: 0 + 1 + ... + 999
assert.equal(countInsertComparisons(middleFirstOrder(sorted)), 7987); // the same values, about 60 times cheaper
console.log('Solution 40: all tests passed');
```

**Approach:** The cost of one insert is the number of nodes the new value passes, so we run the ordinary insertion walk and add one for every node compared. The first value costs nothing. For sorted input each new value is larger than everything stored and walks the whole stick: 0 + 1 + 2 + ... + (n - 1) = n * (n - 1) / 2 comparisons, which is O(n squared). Inserting the middle value first, then the middles of the halves, keeps the tree bushy: about n * log2(n) comparisons.

**Dry run:** `countInsertComparisons([3, 2, 4, 1, 5])`:

| Insert | Nodes compared | `comparisons` after |
|---|---|---|
| 3 | none (empty tree) | 0 |
| 2 | 3 | 1 |
| 4 | 3 | 2 |
| 1 | 3, 2 | 4 |
| 5 | 3, 4 | 6 |

**Time complexity:** O(n * h) for n values and final height h; O(n squared) when the input is sorted.

**Space complexity:** O(n) for the tree; O(1) auxiliary.

**Edge cases:** An empty array and a single value cost 0; reverse-sorted input costs the same as sorted input; the numbers are exact only for distinct values.

**Additional test:** 1000 sorted values cost 499,500 comparisons and the same values in middle-first order cost 7,987 (asserted above). Real libraries use self-balancing trees so that no input order can cause the quadratic case.

### Solution 41: Kth Smallest with Stored Sizes

```js
const assert = require('node:assert/strict');

class SizedNode {
  constructor(value) {
    this.value = value;
    this.left = null;
    this.right = null;
    this.size = 1; // the number of nodes in the subtree rooted here, including this node
  }
}

function sizeOf(node) {
  if (node === null) {
    return 0;
  }
  return node.size;
}

function isStored(root, value) {
  let current = root;
  while (current !== null && current.value !== value) {
    if (value < current.value) {
      current = current.left;
    } else {
      current = current.right;
    }
  }
  return current !== null;
}

class SizedBst {
  constructor() {
    this.root = null;
  }

  insert(value) {
    if (isStored(this.root, value)) {
      return false; // decide first: sizes change only for a real insert
    }
    const node = new SizedNode(value);
    if (this.root === null) {
      this.root = node;
      return true;
    }
    let current = this.root;
    let placed = false;
    while (!placed) {
      current.size += 1; // the new node will live somewhere below this one
      if (value < current.value) {
        if (current.left === null) {
          current.left = node;
          placed = true;
        } else {
          current = current.left;
        }
      } else if (current.right === null) {
        current.right = node;
        placed = true;
      } else {
        current = current.right;
      }
    }
    return true;
  }

  kthSmallest(k) {
    let current = this.root;
    let wanted = k;
    while (current !== null) {
      const leftSize = sizeOf(current.left);
      if (wanted <= leftSize) {
        current = current.left; // the answer is among the smaller values
      } else if (wanted === leftSize + 1) {
        return current.value; // exactly leftSize values are smaller: this is the one
      } else {
        wanted -= leftSize + 1; // skip the left subtree and this node
        current = current.right;
      }
    }
    return null;
  }

  countLessThan(value) {
    let count = 0;
    let current = this.root;
    while (current !== null) {
      if (value <= current.value) {
        current = current.left;
      } else {
        count += 1 + sizeOf(current.left); // this node and its whole left subtree are smaller
        current = current.right;
      }
    }
    return count;
  }
}

const tree = new SizedBst();
for (const value of [5, 2, 8, 1, 3, 9]) {
  assert.equal(tree.insert(value), true);
}
assert.equal(tree.insert(5), false);
assert.equal(tree.root.size, 6); // the duplicate did not change any size
assert.equal(tree.kthSmallest(1), 1);
assert.equal(tree.kthSmallest(4), 5);
assert.equal(tree.kthSmallest(6), 9);
assert.equal(tree.kthSmallest(7), null);
assert.equal(tree.kthSmallest(0), null);
assert.equal(tree.countLessThan(5), 3);
assert.equal(tree.countLessThan(100), 6);
assert.equal(tree.countLessThan(0), 0);
assert.equal(tree.countLessThan(4), 3); // additional test: 4 is not stored

const line = new SizedBst(); // a chain of 3000 values: loops cope, and sizes stay correct
for (let value = 1; value <= 3000; value += 1) {
  line.insert(value);
}
assert.equal(line.root.size, 3000);
assert.equal(line.kthSmallest(1500), 1500);
assert.equal(line.countLessThan(1500), 1499);
console.log('Solution 41: all tests passed');
```

**Approach:** Storing `size` in each node tells us, without visiting anything, how many values are smaller than a node: exactly the size of its left subtree. So at a node with `leftSize` smaller values below it, the k-th smallest is in the left subtree when `k <= leftSize`, is the node itself when `k === leftSize + 1`, and otherwise is the `(k - leftSize - 1)`-th smallest of the right subtree. `countLessThan` follows one path and adds `1 + leftSize` each time it goes right. `insert` must keep sizes correct, so it first checks for a duplicate and then adds one to every node on the path to the new leaf.

**Dry run:** `kthSmallest(4)` on the tree after inserting 5, 2, 8, 1, 3, 9 (root 5 has size 6, left subtree `2(1,3)` has size 3):

| Step | `current` | `leftSize` | `wanted` | Decision |
|---|---|---|---|---|
| 1 | 5 | 3 | 4 | 4 <= 3? no; 4 === 3 + 1? yes: return 5 |

For `kthSmallest(5)`: at 5, `leftSize` is 3, so `wanted = 5 - 4 = 1` and we move right to 8; there `leftSize` is 0 and `wanted === 1`, so the answer is 8.

**Time complexity:** O(h) for every operation, where h is the height (two passes in `insert`). A chain makes h equal to n - 1.

**Space complexity:** O(1) auxiliary per operation; each node stores one extra number.

**Edge cases:** `k` of 0 or beyond the size gives `null`; a duplicate insert changes nothing; an empty tree gives `null` and 0.

**Additional test:** `countLessThan(4)` is `3` although 4 is not stored, and a 3000-node chain still answers correctly (asserted above).

### Solution 42: A BST Iterator

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

class BstIterator {
  constructor(root) {
    this.stack = [];
    this.pushLeftSpine(root);
  }

  // Pushes the node and every node down its chain of left children; the smallest ends up on top.
  pushLeftSpine(node) {
    let current = node;
    while (current !== null) {
      this.stack.push(current);
      current = current.left;
    }
  }

  hasNext() {
    return this.stack.length > 0;
  }

  next() {
    if (this.stack.length === 0) {
      return null;
    }
    const node = this.stack.pop(); // the smallest value not yet returned
    this.pushLeftSpine(node.right); // the values of its right subtree come next
    return node.value;
  }
}

const tree = new TreeNode(8, new TreeNode(3), new TreeNode(10));
const iterator = new BstIterator(tree);
assert.equal(iterator.next(), 3);
assert.equal(iterator.hasNext(), true);
assert.equal(iterator.next(), 8);
assert.equal(iterator.next(), 10);
assert.equal(iterator.hasNext(), false);
assert.equal(iterator.next(), null);
assert.equal(new BstIterator(null).hasNext(), false);

const big = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
const bigIterator = new BstIterator(big);
assert.equal(bigIterator.stack.length, 3); // additional test: only the path 8, 3, 1 is stored
const seen = [];
while (bigIterator.hasNext()) {
  seen.push(bigIterator.next());
}
assert.deepEqual(seen, [1, 3, 4, 6, 7, 8, 10, 13, 14]);

let chain = null; // 50,000 values leaning right
for (let value = 50000; value >= 1; value -= 1) {
  chain = new TreeNode(value, null, chain);
}
const chainIterator = new BstIterator(chain);
let total = 0;
while (chainIterator.hasNext()) {
  total += chainIterator.next();
}
assert.equal(total, 1250025000);
console.log('Solution 42: all tests passed');
```

**Approach:** The stack always holds the path from the root to the next value that has not been returned yet: the nodes that were passed on the way to the leftmost node. Popping gives the next smallest value. Then the right subtree of that node comes next in sorted order, and its smallest value is at the end of its left spine, so we push that spine. Each node is pushed and popped once in total, so `next()` costs O(1) on average, and the stack never holds more than h nodes.

**Dry run:** the iterator over `8(3,10)`:

| Call | `stack` (bottom to top) | Returns |
|---|---|---|
| constructor | 8, 3 (left spine of 8) | |
| `next()` | pop 3; its right child is `null`: nothing pushed; stack 8 | 3 |
| `next()` | pop 8; push the left spine of 10: stack 10 | 8 |
| `next()` | pop 10; nothing to push; stack empty | 10 |
| `next()` | stack empty | `null` |

**Time complexity:** O(1) amortised per `next()` (a single call can cost up to O(h)); O(h) for the constructor; n calls cost O(n) in total.

**Space complexity:** O(h) for the stack, where h is the height; no copy of the values.

**Edge cases:** The empty tree has no values; calling `next()` after the end returns `null`; a chain of 50,000 nodes works because nothing is recursive.

**Additional test:** after construction over the nine-node tree the stack holds only the 3 nodes 8, 3, 1, and a full run returns the values in sorted order (asserted above).

### Solution 43: Trim a BST to a Range

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function trimToRange(root, low, high) {
  if (root === null) {
    return null;
  }
  if (root.value < low) {
    return trimToRange(root.right, low, high); // this node and its left subtree are too small
  }
  if (root.value > high) {
    return trimToRange(root.left, low, high); // this node and its right subtree are too large
  }
  root.left = trimToRange(root.left, low, high);
  root.right = trimToRange(root.right, low, high);
  return root;
}

// Test helper: 8(3,10) means 8 with left child 3 and right child 10; "." means no child.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

function makeTree() {
  return new TreeNode(
    8,
    new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
    new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
  );
}

assert.equal(shapeOf(trimToRange(makeTree(), 4, 10)), '8(6(4,7),10)');
assert.equal(trimToRange(makeTree(), 100, 200), null);
assert.equal(shapeOf(trimToRange(makeTree(), 8, 8)), '8');
assert.equal(shapeOf(trimToRange(makeTree(), 1, 14)), '8(3(1,6(4,7)),10(.,14(13,.)))'); // additional test: nothing removed
assert.equal(shapeOf(trimToRange(makeTree(), 11, 20)), '14(13,.)'); // the root itself is removed
assert.equal(trimToRange(null, 1, 5), null);
console.log('Solution 43: all tests passed');
```

**Approach:** The ordering rule says what to discard. A node below `low` is out, and so is its entire left subtree (smaller still), so the trimmed right subtree takes the node's place. A node above `high` is replaced by its trimmed left subtree. A node inside the range stays, and its two subtrees are trimmed and stored back. The result is returned to the caller, who stores it in the right place, so even the root can change.

**Dry run:** `trimToRange(tree, 4, 10)`:

| Call | Case | Returns |
|---|---|---|
| node 8 | inside: trim both sides | node 8 |
| node 3 | below 4: replace by trimmed right subtree | what node 6 returns |
| node 6 | inside: trim 4 and 7 (both inside) | node 6 |
| node 10 | inside: left `null`; trim node 14 | node 10 |
| node 14 | above 10: replace by trimmed left subtree | what node 13 returns |
| node 13 | above 10: replace by its trimmed left (`null`) | `null` |

Result: node 8 with left child 6 (children 4 and 7) and right child 10 with no children, `8(6(4,7),10)`.

**Time complexity:** O(n) in the worst case for n nodes; subtrees that are discarded wholesale are never entered, so it is often much less.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** A range that excludes everything gives `null`; a range that includes everything changes nothing; the root can be removed, as in `11..20`.

**Additional test:** trimming to `11..20` returns the subtree `14(13,.)`: the new root is a former descendant (asserted above).

### Solution 44: Recover Two Swapped Values

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function recoverSwappedValues(root) {
  let previous = null;
  let first = null;
  let second = null;

  function visit(node) {
    if (node === null) {
      return;
    }
    visit(node.left);
    if (previous !== null && previous.value > node.value) {
      if (first === null) {
        first = previous; // the bigger value of the first dip
      }
      second = node; // the smaller value of the latest dip
    }
    previous = node;
    visit(node.right);
  }

  visit(root);
  if (first !== null) {
    const kept = first.value;
    first.value = second.value;
    second.value = kept;
  }
  return root;
}

// Test helper: 8(3,10) means 8 with left child 3 and right child 10; "." means no child.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

const apart = new TreeNode(4, new TreeNode(6, new TreeNode(1), new TreeNode(3)), new TreeNode(2, new TreeNode(5), new TreeNode(7)));
assert.equal(shapeOf(recoverSwappedValues(apart)), '4(2(1,3),6(5,7))');
const neighbours = new TreeNode(3, new TreeNode(2, new TreeNode(1), new TreeNode(4)), new TreeNode(5));
assert.equal(shapeOf(recoverSwappedValues(neighbours)), '4(2(1,3),5)');
const valid = new TreeNode(2, new TreeNode(1), new TreeNode(3));
assert.equal(shapeOf(recoverSwappedValues(valid)), '2(1,3)'); // already valid: unchanged
const rootSwapped = new TreeNode(1, new TreeNode(2), new TreeNode(3)); // additional test: 1 and 2 swapped
assert.equal(shapeOf(recoverSwappedValues(rootSwapped)), '2(1,3)');
assert.equal(recoverSwappedValues(null), null);
console.log('Solution 44: all tests passed');
```

**Approach:** Swapping two values in a sorted sequence creates either one dip (if the two values were neighbours) or two dips (otherwise), where a value is smaller than the one before it. The bigger value of the **first** dip is the earlier wrong value, because it is too big for its place. The smaller value of the **last** dip is the later wrong value, because it is too small. If there is only one dip, the same rule works: `second` is set once and `first` is the other half of that dip. Exchanging the two stored values repairs the tree without touching any arrow.

**Dry run:** `4(6(1,3),2(5,7))`, inorder 1, 6, 3, 4, 5, 2, 7:

| Visit | `previous` | Dip? | `first` | `second` |
|---|---|---|---|---|
| 1 | none | no | null | null |
| 6 | 1 | no | null | null |
| 3 | 6 | yes (6 > 3) | 6 | 3 |
| 4 | 3 | no | 6 | 3 |
| 5 | 4 | no | 6 | 3 |
| 2 | 5 | yes (5 > 2) | 6 | 2 |
| 7 | 2 | no | 6 | 2 |

Swapping the values 6 and 2 gives `4(2(1,3),6(5,7))`.

**Time complexity:** O(n) for n nodes: one inorder walk.

**Space complexity:** O(h) auxiliary for the call stack.

**Edge cases:** A tree that is already valid has no dip, so `first` stays `null` and nothing changes; a swap involving the root works the same way; the empty tree returns `null`.

**Additional test:** `1(2,3)` becomes `2(1,3)` (asserted above).

### Solution 45: Merge Two BSTs into a Balanced BST

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

// Step 1: the values of a BST in increasing order, using a stack (safe for chains).
function inorderWithStack(root) {
  const values = [];
  const stack = [];
  let current = root;
  while (current !== null || stack.length > 0) {
    while (current !== null) {
      stack.push(current);
      current = current.left;
    }
    current = stack.pop();
    values.push(current.value);
    current = current.right;
  }
  return values;
}

// Step 2: merge two sorted arrays, keeping equal values once.
function mergeSorted(a, b) {
  const merged = [];
  let i = 0;
  let j = 0;
  while (i < a.length && j < b.length) {
    if (a[i] < b[j]) {
      merged.push(a[i]);
      i += 1;
    } else if (a[i] > b[j]) {
      merged.push(b[j]);
      j += 1;
    } else {
      merged.push(a[i]); // equal: store once, advance both
      i += 1;
      j += 1;
    }
  }
  while (i < a.length) {
    merged.push(a[i]);
    i += 1;
  }
  while (j < b.length) {
    merged.push(b[j]);
    j += 1;
  }
  return merged;
}

// Step 3: the middle value becomes the root of each part.
function buildBalanced(sorted, from, to) {
  if (from > to) {
    return null;
  }
  const middle = Math.floor((from + to) / 2);
  const left = buildBalanced(sorted, from, middle - 1);
  const right = buildBalanced(sorted, middle + 1, to);
  return new TreeNode(sorted[middle], left, right);
}

function mergeIntoBalancedBst(rootA, rootB) {
  const merged = mergeSorted(inorderWithStack(rootA), inorderWithStack(rootB));
  return buildBalanced(merged, 0, merged.length - 1);
}

// Test helpers.
function shapeOf(node) {
  if (node === null) {
    return '.';
  }
  if (node.left === null && node.right === null) {
    return String(node.value);
  }
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}

function heightOf(node) {
  if (node === null) {
    return -1;
  }
  return 1 + Math.max(heightOf(node.left), heightOf(node.right));
}

const a = new TreeNode(2, new TreeNode(1), new TreeNode(3));
const b = new TreeNode(6, new TreeNode(5), new TreeNode(7));
assert.equal(shapeOf(mergeIntoBalancedBst(a, b)), '3(1(.,2),6(5,7))');
assert.equal(shapeOf(mergeIntoBalancedBst(new TreeNode(5, new TreeNode(3), new TreeNode(8)), new TreeNode(8, new TreeNode(3), new TreeNode(10)))), '5(3,8(.,10))');
assert.equal(mergeIntoBalancedBst(null, null), null);
assert.equal(shapeOf(mergeIntoBalancedBst(null, b)), '6(5,7)'); // additional test: one side empty

let chainLow = null; // 1..500 as a chain, and 501..1000 as another chain
for (let value = 500; value >= 1; value -= 1) {
  chainLow = new TreeNode(value, null, chainLow);
}
let chainHigh = null;
for (let value = 1000; value >= 501; value -= 1) {
  chainHigh = new TreeNode(value, null, chainHigh);
}
const merged = mergeIntoBalancedBst(chainLow, chainHigh);
assert.equal(heightOf(merged), 9); // two sticks became one balanced tree
assert.equal(inorderWithStack(merged).length, 1000);
console.log('Solution 45: all tests passed');
```

**Approach:** An inorder walk turns each BST into a sorted array. Two sorted arrays can be merged with one pass using an index in each: at every step take the smaller front value, and when the two front values are equal take it once and advance both. A sorted array can be turned into a balanced BST by making the middle element the root (Problem 30). Each step is simple and testable alone, and together they work however unbalanced the inputs are.

**Dry run:** `mergeIntoBalancedBst(5(3,8), 8(3,10))`:

| Step | Result |
|---|---|
| inorder of A | `[3, 5, 8]` |
| inorder of B | `[3, 8, 10]` |
| merge: 3 = 3 (once), 5 < 8, 8 = 8 (once), then 10 left over | `[3, 5, 8, 10]` |
| build: middle index 1 gives 5; left part `[3]`; right part `[8, 10]` has middle index 2 giving 8 with right child 10 | `5(3,8(.,10))` |

**Time complexity:** O(n + m) for trees of n and m nodes: two inorder walks, one merge pass and one build, each visiting every value once.

**Space complexity:** O(n + m) for the arrays and the new tree (the input trees are not changed).

**Edge cases:** Both empty gives `null`; one empty gives the other's values rebalanced; values in both trees are kept once; chains are read without recursion.

**Additional test:** two 500-node chains merge into a tree of height 9 holding 1000 values (asserted above).

### Solution 46: A Multiset with Counts

```js
const assert = require('node:assert/strict');

class CountNode {
  constructor(value) {
    this.value = value;
    this.count = 1;
    this.left = null;
    this.right = null;
  }
}

function smallestCountNode(node) {
  while (node.left !== null) {
    node = node.left;
  }
  return node;
}

// The three-case delete of the whole node holding `value`.
function deleteNode(root, value) {
  if (root === null) {
    return null;
  }
  if (value < root.value) {
    root.left = deleteNode(root.left, value);
    return root;
  }
  if (value > root.value) {
    root.right = deleteNode(root.right, value);
    return root;
  }
  if (root.left === null) {
    return root.right;
  }
  if (root.right === null) {
    return root.left;
  }
  const successor = smallestCountNode(root.right);
  root.value = successor.value;
  root.count = successor.count; // the copies travel with the value
  root.right = deleteNode(root.right, successor.value);
  return root;
}

class CountingTree {
  constructor() {
    this.root = null;
    this.total = 0;
  }

  findNode(value) {
    let current = this.root;
    while (current !== null && current.value !== value) {
      if (value < current.value) {
        current = current.left;
      } else {
        current = current.right;
      }
    }
    return current;
  }

  add(value) {
    this.total += 1;
    if (this.root === null) {
      this.root = new CountNode(value);
      return;
    }
    let current = this.root;
    let finished = false;
    while (!finished) {
      if (value === current.value) {
        current.count += 1;
        finished = true;
      } else if (value < current.value) {
        if (current.left === null) {
          current.left = new CountNode(value);
          finished = true;
        } else {
          current = current.left;
        }
      } else if (current.right === null) {
        current.right = new CountNode(value);
        finished = true;
      } else {
        current = current.right;
      }
    }
  }

  countOf(value) {
    const node = this.findNode(value);
    if (node === null) {
      return 0;
    }
    return node.count;
  }

  removeOne(value) {
    const node = this.findNode(value);
    if (node === null) {
      return false;
    }
    this.total -= 1;
    if (node.count > 1) {
      node.count -= 1; // other copies remain: the node stays
    } else {
      this.root = deleteNode(this.root, value); // the last copy: remove the node
    }
    return true;
  }

  toSortedArray() {
    const values = [];
    const stack = [];
    let current = this.root;
    while (current !== null || stack.length > 0) {
      while (current !== null) {
        stack.push(current);
        current = current.left;
      }
      current = stack.pop();
      for (let copy = 0; copy < current.count; copy += 1) {
        values.push(current.value);
      }
      current = current.right;
    }
    return values;
  }
}

const bag = new CountingTree();
for (const value of [5, 3, 5, 8, 5]) {
  bag.add(value);
}
assert.equal(bag.countOf(5), 3);
assert.equal(bag.total, 5);
assert.deepEqual(bag.toSortedArray(), [3, 5, 5, 5, 8]);
assert.equal(bag.removeOne(5), true);
assert.equal(bag.countOf(5), 2);
assert.equal(bag.removeOne(3), true);
assert.equal(bag.countOf(3), 0);
assert.equal(bag.removeOne(99), false);
assert.deepEqual(bag.toSortedArray(), [5, 5, 8]);
assert.equal(bag.total, 3);

const rootGoes = new CountingTree(); // additional test: the root has two children and a successor with copies
for (const value of [5, 3, 8, 6, 6]) {
  rootGoes.add(value);
}
assert.equal(rootGoes.removeOne(5), true);
assert.deepEqual(rootGoes.toSortedArray(), [3, 6, 6, 8]); // 6 kept both of its copies
assert.equal(rootGoes.countOf(6), 2);
assert.equal(rootGoes.total, 4);
console.log('Solution 46: all tests passed');
```

**Approach:** Each node represents one distinct value and carries a `count`. `add` is an insert that increases the count when it meets the value. `removeOne` lowers the count and only deletes the node when the count was 1, using the ordinary three-case delete, with one extra detail: in the two-child case the successor's **count** must be copied up together with its value, otherwise its copies would be lost. `total` is updated in exactly the two places that change the number of copies.

**Dry run:** the second test, after adding 5, 3, 8, 6, 6, then `removeOne(5)`:

| Step | State |
|---|---|
| after the adds | root 5 (count 1) with left 3 and right 8; 8 has left child 6 (count 2); `total` 5 |
| `findNode(5)` | the root, count 1: not more than one copy, so delete the node |
| `deleteNode(root, 5)` | two children; successor = smallest in the right subtree = 6 (count 2) |
| copy up | root now holds value 6 and count 2 |
| `deleteNode(right subtree, 6)` | node 6 is a leaf: removed; 8 has no left child any more |
| `toSortedArray()` | 3, then 6 twice, then 8: `[3, 6, 6, 8]`; `total` is 4 |

**Time complexity:** O(h) per operation for height h; `toSortedArray` is O(n + total).

**Space complexity:** O(1) auxiliary for `add`, `countOf` and `removeOne` apart from the recursion of `deleteNode` (O(h)); `toSortedArray` uses O(h) for the stack plus the output.

**Edge cases:** Removing a value that is not stored returns `false` and leaves `total` alone; removing the only value empties the tree; `countOf` of a missing value is 0.

**Additional test:** removing the root whose successor has two copies keeps both copies (asserted above).

### Solution 47: Verify a Preorder Sequence

```js
const assert = require('node:assert/strict');

function isValidPreorder(values) {
  let index = 0;

  // Reads the part of the sequence that forms a subtree whose values all lie strictly between low and high.
  function consume(low, high) {
    if (index >= values.length || values[index] <= low || values[index] >= high) {
      return; // the next value belongs somewhere else
    }
    const rootValue = values[index];
    index += 1;
    consume(low, rootValue); // the left subtree: smaller values
    consume(rootValue, high); // the right subtree: larger values, still below high
  }

  consume(-Infinity, Infinity);
  return index === values.length; // valid only if every value found its place
}

assert.equal(isValidPreorder([8, 3, 1, 6, 4, 7, 10, 14, 13]), true);
assert.equal(isValidPreorder([5, 2, 6, 1, 3]), false);
assert.equal(isValidPreorder([]), true);
assert.equal(isValidPreorder([10, 5, 1, 7, 40, 50]), true); // additional test
assert.equal(isValidPreorder([3, 4, 1]), false); // 1 comes after the right child 4
assert.equal(isValidPreorder([7]), true);
const ascending = [];
for (let value = 1; value <= 4000; value += 1) {
  ascending.push(value);
}
assert.equal(isValidPreorder(ascending), true); // a stick: valid, and recursion 4000 deep still fits
console.log('Solution 47: all tests passed');
```

**Approach:** A preorder lists the root first, then the whole left subtree, then the whole right subtree. So the next unread value is the root of whatever subtree we are reading, as long as it lies inside the limits that subtree must respect. After taking it, the left subtree is read with the node's value as its new upper limit, and the right subtree with the node's value as its new lower limit and the old upper limit. The limits are exactly those of Problem 26. If any value cannot be placed under these limits, the reading stops early and `index` ends short of the array's length.

**Dry run:** `isValidPreorder([5, 2, 6, 1, 3])`:

| Call | Next value | Inside the limits? | Effect |
|---|---|---|---|
| `consume(-Inf, Inf)` | 5 | yes | root 5, `index` 1 |
| `consume(-Inf, 5)` | 2 | yes | root 2, `index` 2 |
| `consume(-Inf, 2)` | 6 | no (6 >= 2) | nothing consumed |
| `consume(2, 5)` | 6 | no (6 >= 5) | nothing consumed |
| `consume(5, Inf)` | 6 | yes | root 6, `index` 3 |
| `consume(5, 6)` | 1 | no (1 <= 5) | nothing |
| `consume(6, Inf)` | 1 | no (1 <= 6) | nothing |

`index` is 3 but the array has 5 values, so the answer is `false`.

**Time complexity:** O(n) for n values: each value is consumed at most once, and every failed check ends a call.

**Space complexity:** O(h) auxiliary for the call stack, where h is the height of the tree the sequence would form (up to n for a sorted sequence).

**Edge cases:** The empty array and a single value are valid; strictly increasing or decreasing sequences are valid (sticks); the sequence must use distinct values.

**Additional test:** `[10, 5, 1, 7, 40, 50]` is valid and `[3, 4, 1]` is not (asserted above).

#### Improved approach: a stack and a lower limit

```js
const assert = require('node:assert/strict');

function isValidPreorderWithStack(values) {
  const stack = []; // the ancestors whose right subtree has not started yet
  let lowerLimit = -Infinity; // every later value must be above this
  for (const value of values) {
    if (value < lowerLimit) {
      return false; // too small: it would have to be in a left subtree we already left
    }
    while (stack.length > 0 && stack[stack.length - 1] < value) {
      lowerLimit = stack.pop(); // value is in that ancestor's right subtree: the ancestor becomes the limit
    }
    stack.push(value);
  }
  return true;
}

assert.equal(isValidPreorderWithStack([8, 3, 1, 6, 4, 7, 10, 14, 13]), true);
assert.equal(isValidPreorderWithStack([5, 2, 6, 1, 3]), false);
assert.equal(isValidPreorderWithStack([]), true);
assert.equal(isValidPreorderWithStack([3, 4, 1]), false);
const ascending = [];
for (let value = 1; value <= 100000; value += 1) {
  ascending.push(value);
}
assert.equal(isValidPreorderWithStack(ascending), true); // no recursion, so any length is fine
console.log('Solution 47 (improved): all tests passed');
```

**Trade-offs:** One loop, O(n) time, and no recursion, so a sorted sequence of 100,000 values is fine. The stack holds the ancestors that are still waiting for their right subtree, and `lowerLimit` is the largest ancestor we have already moved right of. The idea is harder to see than the recursive limits, which mirror the validator of Problem 26 directly; this version is the one to prefer when sequences may be very long.

### Solution 48: Calendar of Non-Overlapping Bookings

```js
const assert = require('node:assert/strict');

class BookingNode {
  constructor(start, end) {
    this.start = start;
    this.end = end;
    this.left = null;
    this.right = null;
  }
}

class BookingCalendar {
  constructor() {
    this.root = null;
    this.size = 0;
  }

  book(start, end) {
    let parent = null;
    let goLeft = false;
    let current = this.root;
    while (current !== null) {
      parent = current;
      if (end <= current.start) {
        goLeft = true; // the new booking ends before this one starts
        current = current.left;
      } else if (start >= current.end) {
        goLeft = false; // the new booking starts after this one ends
        current = current.right;
      } else {
        return false; // neither: the two intervals overlap
      }
    }
    const node = new BookingNode(start, end);
    if (parent === null) {
      this.root = node;
    } else if (goLeft) {
      parent.left = node;
    } else {
      parent.right = node;
    }
    this.size += 1;
    return true;
  }
}

const calendar = new BookingCalendar();
assert.equal(calendar.book(10, 20), true);
assert.equal(calendar.book(15, 25), false);
assert.equal(calendar.book(20, 30), true);
assert.equal(calendar.book(5, 10), true);
assert.equal(calendar.book(0, 100), false);
assert.equal(calendar.size, 3);
assert.equal(calendar.book(30, 40), true); // additional tests
assert.equal(calendar.book(25, 26), false); // inside [20, 30)
assert.equal(calendar.book(19, 20), false); // inside [10, 20)
assert.equal(calendar.size, 4);

const busy = new BookingCalendar(); // 2000 back-to-back bookings make a chain; loops cope
for (let hour = 0; hour < 2000; hour += 1) {
  assert.equal(busy.book(hour, hour + 1), true);
}
assert.equal(busy.book(1000, 1001), false);
assert.equal(busy.size, 2000);
console.log('Solution 48: all tests passed');
```

**Approach:** Bookings never overlap, so they have a natural order, and the BST is ordered by start time. At a stored booking `[a, b)`, a new `[start, end)` is entirely before it when `end <= a`, entirely after it when `start >= b`, and overlaps it otherwise. Only the first two cases let the search continue, and they pick a single direction, so we never compare with the other bookings. When the walk falls off the tree, the new interval fits between its neighbours: we remember the last node (`parent`) and which side we left it, then attach there. Touching intervals (`end` equal to a start) are allowed because the intervals are half-open.

**Dry run:** the calls `book(10, 20)`, `book(15, 25)`, `book(20, 30)`:

| Call | Walk | Result |
|---|---|---|
| `book(10, 20)` | empty tree: becomes the root | `true`, `size` 1 |
| `book(15, 25)` | at `[10, 20)`: 25 <= 10? no; 15 >= 20? no: overlap | `false` |
| `book(20, 30)` | at `[10, 20)`: 30 <= 10? no; 20 >= 20? yes: go right; right is empty: attach | `true`, `size` 2 |

**Time complexity:** O(h) per booking for height h (O(n) if bookings arrive in time order, as in the 2000-booking test).

**Space complexity:** O(1) auxiliary per call; O(n) for the stored bookings.

**Edge cases:** Touching intervals are accepted; an interval that contains or is contained by a booking is rejected; the first booking always succeeds.

**Additional test:** `book(25, 26)` and `book(19, 20)` are rejected, and 2000 consecutive hours are accepted (asserted above).

### Solution 49: Latest Version at or Before a Time

```js
const assert = require('node:assert/strict');

class TimeNode {
  constructor(time, value) {
    this.time = time;
    this.value = value;
    this.left = null;
    this.right = null;
  }
}

class VersionTimeline {
  constructor() {
    this.root = null;
  }

  set(time, value) {
    if (this.root === null) {
      this.root = new TimeNode(time, value);
      return;
    }
    let current = this.root;
    let finished = false;
    while (!finished) {
      if (time === current.time) {
        current.value = value; // the time exists: replace its value
        finished = true;
      } else if (time < current.time) {
        if (current.left === null) {
          current.left = new TimeNode(time, value);
          finished = true;
        } else {
          current = current.left;
        }
      } else if (current.right === null) {
        current.right = new TimeNode(time, value);
        finished = true;
      } else {
        current = current.right;
      }
    }
  }

  getAtOrBefore(time) {
    let candidate = null; // the node, not just its value: a stored value may be 0 or ''
    let current = this.root;
    while (current !== null) {
      if (current.time === time) {
        return current.value;
      }
      if (current.time < time) {
        candidate = current; // in force at `time`, but a later version may be too
        current = current.right;
      } else {
        current = current.left;
      }
    }
    if (candidate === null) {
      return null;
    }
    return candidate.value;
  }
}

const timeline = new VersionTimeline();
timeline.set(10, 'a');
timeline.set(30, 'c');
timeline.set(20, 'b');
assert.equal(timeline.getAtOrBefore(25), 'b');
assert.equal(timeline.getAtOrBefore(30), 'c');
assert.equal(timeline.getAtOrBefore(5), null);
timeline.set(20, 'B');
assert.equal(timeline.getAtOrBefore(25), 'B');
assert.equal(timeline.getAtOrBefore(100), 'c'); // additional tests
assert.equal(new VersionTimeline().getAtOrBefore(1), null);
const prices = new VersionTimeline();
prices.set(10, 0); // a stored value of 0 is a real value, not "missing"
assert.equal(prices.getAtOrBefore(12), 0);
console.log('Solution 49: all tests passed');
```

**Approach:** This is the floor walk of Problem 11 on a tree ordered by time, remembering the **node** that is the best candidate so far. A node with a time at most the query is in force at that moment, and a later version may also be, so we remember it and go right; a node with a later time cannot be the answer, so we go left. An exact match ends the search. `set` is an insert that overwrites the value if the time already exists.

**Dry run:** `getAtOrBefore(25)` on the tree with times 10, 30 and 20 (root 10, right child 30, whose left child is 20):

| Step | `current` | Test | `candidate` | Move |
|---|---|---|---|---|
| 1 | time 10 | 10 < 25 | time 10 | right |
| 2 | time 30 | 30 > 25 | time 10 | left |
| 3 | time 20 | 20 < 25 | time 20 | right (null) |
| end | null | | time 20 | return its value `'b'` |

**Time complexity:** O(h) per operation for height h.

**Space complexity:** O(1) auxiliary; O(n) for the stored versions.

**Edge cases:** A query before every stored time returns `null`; an empty timeline returns `null`; a falsy stored value (`0`) is returned correctly because we track the node, not the value.

**Additional test:** `getAtOrBefore(100)` returns the last version `'c'`, and a stored `0` comes back as `0` (asserted above).

### Solution 50: Design a Sorted Set

```js
const assert = require('node:assert/strict');

class SetNode {
  constructor(value) {
    this.value = value;
    this.left = null;
    this.right = null;
  }
}

function smallestSetNode(node) {
  while (node.left !== null) {
    node = node.left;
  }
  return node;
}

function removeFrom(root, value) {
  if (root === null) {
    return null;
  }
  if (value < root.value) {
    root.left = removeFrom(root.left, value);
    return root;
  }
  if (value > root.value) {
    root.right = removeFrom(root.right, value);
    return root;
  }
  if (root.left === null) {
    return root.right;
  }
  if (root.right === null) {
    return root.left;
  }
  const successor = smallestSetNode(root.right);
  root.value = successor.value;
  root.right = removeFrom(root.right, successor.value);
  return root;
}

class SortedSet {
  constructor() {
    this.root = null;
    this.size = 0;
  }

  has(value) {
    let current = this.root;
    while (current !== null && current.value !== value) {
      if (value < current.value) {
        current = current.left;
      } else {
        current = current.right;
      }
    }
    return current !== null;
  }

  add(value) {
    if (this.has(value)) {
      return false;
    }
    const node = new SetNode(value);
    if (this.root === null) {
      this.root = node;
    } else {
      let current = this.root;
      let placed = false;
      while (!placed) {
        if (value < current.value) {
          if (current.left === null) {
            current.left = node;
            placed = true;
          } else {
            current = current.left;
          }
        } else if (current.right === null) {
          current.right = node;
          placed = true;
        } else {
          current = current.right;
        }
      }
    }
    this.size += 1;
    return true;
  }

  remove(value) {
    if (!this.has(value)) {
      return false;
    }
    this.root = removeFrom(this.root, value);
    this.size -= 1;
    return true;
  }

  min() {
    if (this.root === null) {
      return null;
    }
    return smallestSetNode(this.root).value;
  }

  max() {
    if (this.root === null) {
      return null;
    }
    let current = this.root;
    while (current.right !== null) {
      current = current.right;
    }
    return current.value;
  }

  floor(value) {
    let best = null;
    let current = this.root;
    while (current !== null) {
      if (current.value === value) {
        return value;
      }
      if (current.value < value) {
        best = current.value;
        current = current.right;
      } else {
        current = current.left;
      }
    }
    return best;
  }

  ceiling(value) {
    let best = null;
    let current = this.root;
    while (current !== null) {
      if (current.value === value) {
        return value;
      }
      if (current.value > value) {
        best = current.value;
        current = current.left;
      } else {
        current = current.right;
      }
    }
    return best;
  }

  toArray() {
    const values = [];
    const stack = [];
    let current = this.root;
    while (current !== null || stack.length > 0) {
      while (current !== null) {
        stack.push(current);
        current = current.left;
      }
      current = stack.pop();
      values.push(current.value);
      current = current.right;
    }
    return values;
  }
}

const set = new SortedSet();
for (const value of [20, 10, 30, 25, 5]) {
  assert.equal(set.add(value), true);
}
assert.equal(set.add(10), false);
assert.deepEqual(set.toArray(), [5, 10, 20, 25, 30]);
assert.equal(set.floor(24), 20);
assert.equal(set.ceiling(24), 25);
assert.equal(set.floor(4), null);
assert.equal(set.ceiling(31), null);
assert.equal(set.remove(20), true);
assert.deepEqual(set.toArray(), [5, 10, 25, 30]);
assert.equal(set.min(), 5);
assert.equal(set.max(), 30);
assert.equal(set.size, 4);
assert.equal(set.remove(99), false);
assert.equal(set.has(25) && !set.has(20), true);

const empty = new SortedSet(); // additional tests: empty set, then a long chain
assert.equal(empty.min(), null);
assert.equal(empty.max(), null);
assert.equal(empty.floor(1), null);
assert.deepEqual(empty.toArray(), []);
const line = new SortedSet();
for (let value = 1; value <= 3000; value += 1) {
  line.add(value);
}
assert.equal(line.size, 3000);
assert.equal(line.floor(2999.5), 2999);
assert.equal(line.ceiling(0), 1);
assert.equal(line.toArray().length, 3000);
console.log('Solution 50: all tests passed');
```

**Approach:** Every method reuses a pattern from earlier problems. `has` is the search loop. `add` checks `has` first so that `size` changes only for a real insert, then attaches a leaf. `remove` checks `has` first, then runs the three-case delete (copying up the inorder successor) and stores the returned root. `min` and `max` follow `left` or `right` to the end. `floor` and `ceiling` are the candidate walks (go right after a fitting value for floor, left for ceiling). `toArray` is an iterative inorder walk, safe for a chain. `size` changes in exactly two places.

**Dry run:** `set.remove(20)` on the set holding 5, 10, 20, 25, 30 (root 20; left child 10 with left child 5; right child 30 with left child 25):

| Step | State |
|---|---|
| `has(20)` | true: the root |
| `removeFrom(root, 20)` | both children exist |
| successor | smallest of the right subtree `30(25,.)`: go left from 30 to 25 |
| copy up | the root now holds 25 |
| `removeFrom(right subtree, 25)` | the node 25 is a leaf: removed, so 30 has no children |
| `size` | 5 - 1 = 4; `toArray()` is `[5, 10, 25, 30]` |

**Time complexity:** O(h) for `add`, `has`, `remove`, `min`, `max`, `floor` and `ceiling`, for height h (O(n) in the worst case of a chain); `toArray` is O(n).

**Space complexity:** O(1) auxiliary for the loop-based methods; `remove` uses O(h) for the recursion of the delete; `toArray` uses O(h) for the stack plus the output. The set itself uses O(n).

**Edge cases:** Duplicates are rejected without changing `size`; an empty set gives `null` for `min`, `max`, `floor`, `ceiling` and `[]` for `toArray`; a `floor` or `ceiling` at a stored value returns that value; removing a missing value returns `false`.

**Additional test:** an empty set and a 3000-value chain behave correctly, including `floor(2999.5)` equal to `2999` (asserted above).
