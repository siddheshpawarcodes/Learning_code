# Trees and Binary Trees

> **Phase 5 · Topic 7 of 11 · Level 3 · Estimated time: 12 hours**
> **Prerequisites:** [Hashing, Hash Tables and Sets](../06-hash-tables-and-sets/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A list or an array is a **line**: one item after another. A great deal of real information has **branches** instead. Folders sit inside other folders. A web page is a box that contains boxes. A company has a boss, managers and staff. A family tree, a tournament bracket and a comment thread with replies share the same shape, and that shape is a **tree**.

You will meet trees in these places:

- **Everyday software.** The file system, the structure of an HTML page, a JSON document (objects inside objects), a menu with sub-menus, a game that explores "if I move here, then they move there".
- **Later topics.** Binary search trees (next topic) keep data sorted, heaps are trees stored in arrays, and a graph is the general form of which a tree is the loop-free case.
- **Interviews.** Tree questions are very common and test one skill: writing a function that follows the *shape* of the data. That skill is **recursion**, and trees are where it finally feels natural.

## B. Prerequisites

- Recursion, base cases and the call stack (the most important one): [Basic Recursion Intuition](../../02-logic-building/08-recursion-intuition/lesson.md) and [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).
- Nodes that hold references to other nodes, and `null`: [Linked Lists](../03-linked-lists/lesson.md).
- Last in, first out: [Stacks](../04-stacks/lesson.md). First in, first out: [Queues and Deques](../05-queues-and-deques/lesson.md).
- Classes (`class`, `constructor`, `this`): the primer in [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md).
- Counting work with Big O: [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md).

## C. Explanation from zero

### From a line to a branching shape

Think of the folders on a computer. One top folder contains `School` and `Photos`; `School` contains more folders, and so on. Every folder lives inside **exactly one** parent folder, except the top one, and nothing loops back.

A **tree** is that picture as a data structure: **nodes** (boxes holding a value) joined by **edges** (lines from a node to the nodes directly below it). Programmers draw it upside down, top node first. We will use this tree all through the lesson:

```text
            1               level 0   <- the root
          /   \
         2     3            level 1
        / \     \
       4   5     6          level 2
          /
         7                  level 3
```

### Words to know

The node at the very top, with nothing above it, is the **root**. A node directly below another is its **child**, and the node directly above is its **parent**. Children of one parent are **siblings**. A node with no children is a **leaf**; one with at least one child is an **internal node**. A node plus everything below it is a **subtree**, so every node is the root of its own little tree. The nodes above a node on its path to the root are its **ancestors**.

Distances are counted in **edges** (steps along lines). The **depth** of a node is its number of steps from the root. The **height** of a node is the number of steps on the longest path from it down to a leaf. All nodes with the same depth form a **level**.

| Word | In the picture |
|---|---|
| root, leaves | root 1; leaves 4, 7, 6 (internal nodes: 1, 2, 3, 5) |
| parent, children, siblings | 2 is the parent of 4 and 5, who are siblings |
| ancestors of 7 | 5, 2, 1 |
| subtree at 2 | 2, 4, 5, 7 |
| depth | root 0; node 7 is 3 |
| level 2 | 4, 5, 6 |
| height | a leaf 0; node 2 is 2; the whole tree (its root) is 3 |

Two conventions, because books differ. The root is at **level 0**, so a node's level equals its depth. And height counts **edges**, so a single node has height `0`. The **empty tree** gets height `-1`, for a reason you will see shortly. Some books count nodes instead and get answers one larger, so check which convention a problem uses. A tree with `n` nodes has exactly `n - 1` edges: every node except the root has one edge up to its parent.

### Binary trees and the TreeNode

In a **binary tree** every node has **at most two** children, named **left** and **right**. The positions differ: a node with only a right child is not the same tree as one with only a left child (node `3` above has just a right child, `6`). A **general tree** allows any number of children, so its node keeps an array of them; a few practice problems use those.

In JavaScript a node is an object with a `value` and two references, like a list node with an extra arrow. `null` in `left` means "no left child"; a leaf has `null` in both. Hold the root and you can reach every node, so **a tree is identified by its root**, and the empty tree is `null`.

### The one idea: a tree is made of smaller trees

> A binary tree is either **empty** (`null`), or a **node** whose left part and right part are themselves binary trees.

Node `2` and everything below it is a binary tree: its left part (just `4`) and its right part (`5` and `7`) are trees too. So a function on trees can be recursion that mirrors the shape.

To count the nodes, ask: "If somebody already told me the counts on the left and on the right, what is my answer?" It is `1` (me) plus the two counts, and an empty tree counts `0`. The trick is to **trust the recursive calls** without tracing them. Every tree function has this skeleton:

```text
solve(node):
    if node is null:  return the answer for an empty tree        <- base case
    leftAnswer  = solve(node.left)                               <- trust it
    rightAnswer = solve(node.right)                              <- trust it
    return combine(node.value, leftAnswer, rightAnswer)
```

Only the **base answer** and the **combine** step change:

| Question | Empty tree | Combine |
|---|---|---|
| How many nodes? | `0` | `1 + left + right` |
| What is the sum? | `0` | `value + left + right` |
| What is the height? | `-1` | `1 + max(left, right)` |
| How many leaves? | `0` | `1` for a leaf, else `left + right` |
| What is the largest value? | `-Infinity` (never wins) | `max(value, left, right)` |

Height explains the odd base case: a leaf has two empty children of height `-1`, so `1 + max(-1, -1)` gives the leaf the `0` we promised. The base answer must make the formula work for the smallest real case.

### Walking every node: the traversals

A **traversal** visits every node once in some order. The three depth-first orders differ in *when* the current node is handled compared with its two subtrees: **pre**order (before), **in**order (in between), **post**order (after).

```text
preorder:   node, left subtree, right subtree
inorder:    left subtree, node, right subtree
postorder:  left subtree, right subtree, node
```

| Order on our tree | Result | Useful for |
|---|---|---|
| preorder | 1 2 4 5 7 3 6 | copying or saving a tree, outlines (parent before children) |
| inorder | 4 2 7 5 1 3 6 | left to right across the picture (sorted order, in the next topic) |
| postorder | 4 7 5 2 6 3 1 | when a parent needs its children's answers: heights, sizes, deleting |
| level-order | 1 2 3 4 5 6 7 | by distance from the root, row by row |

**Level-order** reads the picture row by row. Recursion dives down one branch first, so it cannot do that; a **queue** (first in, first out) can. Put the root in the queue, then repeat: take the front node, record it, add its children to the back. Children join the line behind the level above, so levels come out in order.

### The call stack, and doing without it

Each recursive call waits on the **call stack** until its two children finish, so deep in a tree the stack holds one waiting call per level passed. The extra space is **O(h)**, where `h` is the height. A **balanced** tree of a million nodes has height near 20. But a **skewed** tree, where every node has one child, is a linked list in disguise with height `n - 1`; a chain of 100,000 nodes needs 100,000 waiting calls and JavaScript stops it with a `RangeError` (Example 4).

The cure is to keep the waiting list yourself, in an array used as a stack. **Preorder:** push the root; repeat: pop a node, record it, push its right child and then its left (left goes on last, so it is popped first). **Inorder:** dive left, pushing every node passed; pop one, record it, step to its right child, dive left again. Level-order keeps its queue as an array plus a moving `front` index (as in the queues lesson), because `shift()` slides every other item.

### Full, complete and perfect trees

```text
   full: every node has        perfect: every level        complete: every level full
   0 or 2 children             completely filled           except the last, which fills
                                                           from the left, with no gaps
       1                          1                            1
      / \                       /   \                        /   \
     2   3                     2     3                      2     3
        / \                   / \   / \                    / \   /
       4   5                 4   5 6   7                  4   5 6
```

- A **perfect** tree has every level completely filled. Level `d` holds `2^d` nodes, so height `h` gives `2^(h+1) - 1` nodes and `2^h` leaves (height 3: 15 nodes, 8 leaves).
- A **full** tree has no node with exactly one child. A **complete** tree can be stored in an array without gaps, the node at index `i` having its children at `2i + 1` and `2i + 2`; heaps (a later topic) use this.
- Every perfect tree is full and complete. A complete tree need not be full: in the right-hand drawing, node `3` has one child.

Since level `d` holds at most `2^d` nodes, a tree of `n` nodes is at least about `log2(n)` tall and at most `n - 1` tall: a million nodes can fit in height 19, which is why balanced trees are fast.

### Writing a tree as a level-order array

Tests list the values level by level, with `null` for a missing child. Our tree is `[1, 2, 3, 4, 5, null, 6, null, null, 7]`: the root; then `2`, `3`; the children of `2` (`4`, `5`); the children of `3` (`null`, `6`); the children of `4` (`null`, `null`); then `7`, the left child of `5`. Children of a missing node are **not** listed.

### The honest cost table

Let `n` be the number of nodes, `h` the height and `w` the width of the widest level. Visiting every node once is O(n), the best any "look at every node" task can do. Space follows the shape. (The array-plus-`front` queue never discards served nodes, so it occupies O(n) memory in total; only O(w) nodes are ever waiting.)

| Task | Time | Auxiliary space |
|---|---|---|
| recursive size, sum, height, leaves, max, traversals | O(n) | O(h) call stack |
| iterative traversal with a stack | O(n) | O(h) |
| level-order with a queue | O(n) | O(w) waiting nodes, at most about n / 2 |
| build from a level-order array | O(n) | O(w) waiting nodes, plus the n new nodes |

## D. Syntax and rules

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}
```

Piece by piece: `constructor(value, left = null, right = null)` receives the data and, optionally, the two children. A parameter written `left = null` has a **default**: if the caller omits it, it is `null`. The three `this.` lines store them on the new object, so `new TreeNode(4)` is a leaf and `new TreeNode(2, a, b)` already has two children. Nested `new TreeNode(...)` calls whose brackets mirror the picture build a whole tree.

Dots follow arrows: `root.left.right.value` goes left, then right, then reads the value. If an arrow on the way is `null`, the next dot throws `TypeError: Cannot read properties of null`.

Besides the recursive skeleton, two loops cover almost every task:

```js
// Depth-first with your own stack (preorder shown)
const stack = [root];
while (stack.length > 0) {
  const node = stack.pop();
  // use node.value
  if (node.right !== null) {
    stack.push(node.right);
  }
  if (node.left !== null) {
    stack.push(node.left);
  }
}

// Level by level with a queue (an array plus a moving front index)
const queue = [root];
let front = 0;
while (front < queue.length) {
  const node = queue[front];
  front += 1;
  // use node.value
  if (node.left !== null) {
    queue.push(node.left);
  }
  if (node.right !== null) {
    queue.push(node.right);
  }
}
```

Both assume `root` is not `null`, so check for the empty tree first. Rules, each with its reason:

1. **Base case first.** Every downward path ends at `null`, so `if (node === null)` comes before any `node.`.
2. **Trust the recursive calls** on the two subtrees; do not trace the whole tree in your head.
3. **Return the combined answer on every path.** A forgotten `return` hands back `undefined`.
4. **Pre, in and post differ only in where the "use the value" line sits** relative to the two recursive calls.
5. **Recursion costs O(h) space.** For very tall trees use an explicit stack.
6. **Push right before left** to handle the left subtree first, because a stack pops the newest item.
7. **Snapshot the level size** (`queue.length - front`) before processing a level, so children added meanwhile are not mixed in.
8. **`===` on nodes asks "the very same node?"** "Same shape and values?" needs a recursive comparison.
9. **Keep one height convention** (here: edges, leaf `0`, empty `-1`) and state it.

## E. Code examples

### Example 1: Link nodes by hand and read the vocabulary

**Problem.** Build our seven-node tree by hand, read a few nodes, and check that a leaf has two `null` children.

**Plan.** A parent can only hold children that already exist, so create the leaves first and the root last.

**Code and verified output.**

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

const seven = new TreeNode(7);
const five = new TreeNode(5, seven);
const four = new TreeNode(4);
const two = new TreeNode(2, four, five);
const six = new TreeNode(6);
const three = new TreeNode(3, null, six);
const root = new TreeNode(1, two, three);

console.log(root.value);
console.log(root.left.value, root.right.value);
console.log(root.left.right.left.value);
console.log(root.right.left);
console.log(four.left === null && four.right === null);
```

```output
1
2 3
7
null
true
```

**Line-by-line explanation.**

1. `new TreeNode(7)` gives no children, so both slots keep the default `null`: a leaf. `new TreeNode(5, seven)` passes only a left child; `new TreeNode(3, null, six)` passes `null` on purpose to skip the left slot.
2. `root.left.right.left.value` reads: root, left (2), right (5), left (7), value. It prints `7`. `root.right.left` is `null` because node `3` has no left child.

### Example 2: Measure a tree with the recursive skeleton

**Problem.** Compute the number of nodes, the sum, the height, the number of leaves and the largest value, and see each answer for the empty tree.

**Plan.** Use the skeleton five times, changing only the base answer and the combine step.

**Code and verified output.**

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

const root = new TreeNode(
  1,
  new TreeNode(2, new TreeNode(4), new TreeNode(5, new TreeNode(7))),
  new TreeNode(3, null, new TreeNode(6))
);

function countNodes(node) {
  if (node === null) {
    return 0;
  }
  return 1 + countNodes(node.left) + countNodes(node.right);
}

function sumValues(node) {
  if (node === null) {
    return 0;
  }
  return node.value + sumValues(node.left) + sumValues(node.right);
}

function height(node) {
  if (node === null) {
    return -1;
  }
  return 1 + Math.max(height(node.left), height(node.right));
}

function countLeaves(node) {
  if (node === null) {
    return 0;
  }
  if (node.left === null && node.right === null) {
    return 1;
  }
  return countLeaves(node.left) + countLeaves(node.right);
}

function largest(node) {
  if (node === null) {
    return -Infinity;
  }
  return Math.max(node.value, largest(node.left), largest(node.right));
}

console.log('nodes', countNodes(root));
console.log('sum', sumValues(root));
console.log('height', height(root));
console.log('leaves', countLeaves(root));
console.log('largest', largest(root));
console.log('empty:', countNodes(null), sumValues(null), height(null), largest(null));
```

```output
nodes 7
sum 28
height 3
leaves 3
largest 7
empty: 0 0 -1 -Infinity
```

**Line-by-line explanation.**

1. In `countNodes`, the first `if` is the base case and the last line adds the node itself (`1`) to the two subtree answers. No loop: the calls do the walking. `sumValues` adds `node.value` instead of `1`.
2. `height` returns `-1` for `null`, so a leaf gives `1 + max(-1, -1)`, which is `0`.
3. `countLeaves` checks for a leaf *before* recursing: two `null` children mean `1`. Without that check a leaf would add `0 + 0`.
4. `largest` uses `-Infinity` for the empty tree, because every real value beats it.

### Example 3: Preorder, inorder and postorder

**Problem.** Collect the values in all three depth-first orders and see that only one line moves.

**Plan.** Each function fills an array `visited`. The "record the value" line goes before, between or after the two recursive calls.

**Code and verified output.**

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

const root = new TreeNode(
  1,
  new TreeNode(2, new TreeNode(4), new TreeNode(5, new TreeNode(7))),
  new TreeNode(3, null, new TreeNode(6))
);

function preorder(node, visited) {
  if (node === null) {
    return;
  }
  visited.push(node.value);
  preorder(node.left, visited);
  preorder(node.right, visited);
}

function inorder(node, visited) {
  if (node === null) {
    return;
  }
  inorder(node.left, visited);
  visited.push(node.value);
  inorder(node.right, visited);
}

function postorder(node, visited) {
  if (node === null) {
    return;
  }
  postorder(node.left, visited);
  postorder(node.right, visited);
  visited.push(node.value);
}

const pre = [];
preorder(root, pre);
const inn = [];
inorder(root, inn);
const post = [];
postorder(root, post);
console.log('preorder ', pre.join(' '));
console.log('inorder  ', inn.join(' '));
console.log('postorder', post.join(' '));
```

```output
preorder  1 2 4 5 7 3 6
inorder   4 2 7 5 1 3 6
postorder 4 7 5 2 6 3 1
```

**Line-by-line explanation.**

1. In `preorder` the push comes **first**, so a parent is recorded before everything below it. In `inorder` it sits **between** the calls, which reads like the picture left to right. In `postorder` it comes **last**, so the root `1` is last.
2. `visited` is a reference, so every call adds to the same array and the caller sees the items afterwards.

### Example 4: Your own stack and queue, and a tall chain

**Problem.** Do preorder and inorder without recursion, group the values by level, and show that a chain of 100,000 nodes breaks the recursive `height` but not a loop.

**Plan.** Preorder: pop, record, push right then left. Inorder: dive left pushing, pop, record, step right. Levels: snapshot the queue size, process that many nodes, start a new group.

**Code and verified output.**

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

const root = new TreeNode(
  1,
  new TreeNode(2, new TreeNode(4), new TreeNode(5, new TreeNode(7))),
  new TreeNode(3, null, new TreeNode(6))
);

function preorderWithStack(start) {
  const result = [];
  if (start === null) {
    return result;
  }
  const stack = [start];
  while (stack.length > 0) {
    const node = stack.pop();
    result.push(node.value);
    if (node.right !== null) {
      stack.push(node.right);
    }
    if (node.left !== null) {
      stack.push(node.left);
    }
  }
  return result;
}

function inorderWithStack(start) {
  const result = [];
  const stack = [];
  let current = start;
  while (current !== null || stack.length > 0) {
    while (current !== null) {
      stack.push(current);
      current = current.left;
    }
    current = stack.pop();
    result.push(current.value);
    current = current.right;
  }
  return result;
}

function levelOrderGroups(start) {
  const levels = [];
  if (start === null) {
    return levels;
  }
  const queue = [start];
  let front = 0;
  while (front < queue.length) {
    const levelSize = queue.length - front;
    const level = [];
    for (let count = 0; count < levelSize; count += 1) {
      const node = queue[front];
      front += 1;
      level.push(node.value);
      if (node.left !== null) {
        queue.push(node.left);
      }
      if (node.right !== null) {
        queue.push(node.right);
      }
    }
    levels.push(level);
  }
  return levels;
}

function recursiveHeight(node) {
  if (node === null) {
    return -1;
  }
  return 1 + Math.max(recursiveHeight(node.left), recursiveHeight(node.right));
}

console.log(preorderWithStack(root).join(' '));
console.log(inorderWithStack(root).join(' '));
console.log(JSON.stringify(levelOrderGroups(root)));

let chain = null;
for (let value = 0; value < 100000; value += 1) {
  chain = new TreeNode(value, chain, null);
}
console.log('levels in the chain:', levelOrderGroups(chain).length);
try {
  recursiveHeight(chain);
} catch (error) {
  console.log('recursive height failed with', error.name);
}
```

```output
1 2 4 5 7 3 6
4 2 7 5 1 3 6
[[1],[2,3],[4,5,6],[7]]
levels in the chain: 100000
recursive height failed with RangeError
```

**Line-by-line explanation.**

1. The first two lines match Example 3 without recursion. The right child is pushed **before** the left, so the left is popped first.
2. In `inorderWithStack` the inner `while` dives left, pushing as it goes; `stack.pop()` takes the deepest unfinished node, we record it, and `current.right` is next. The outer test has `|| stack.length > 0` because `current` is `null` after a leaf while nodes still wait on the stack.
3. In `levelOrderGroups`, `queue.length - front` is the number of nodes waiting right now: exactly one level. Children added inside the `for` loop wait for the next round.
4. The last `for` loop builds a chain whose every node holds the old chain as its left child. The level loop copes with 100,000 levels, but `recursiveHeight` fails. The exact limit depends on the engine; roughly ten thousand frames is typical.

### Example 5: Build from an array, compare and mirror

**Problem.** Build the tree from the level-order array, convert a tree back to that notation, test whether two trees are the same, and mirror one in place.

**Plan.** `buildTree`: a queue of nodes waiting for children; for each, read the next two array slots and make a node for every slot that is not `null`. `isSameTree`: both empty is true, one empty is false, otherwise compare values and both pairs of subtrees. `mirror`: mirror both subtrees, then swap them.

**Code and verified output.**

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

function isSameTree(a, b) {
  if (a === null && b === null) {
    return true;
  }
  if (a === null || b === null) {
    return false;
  }
  return a.value === b.value && isSameTree(a.left, b.left) && isSameTree(a.right, b.right);
}

function mirror(node) {
  if (node === null) {
    return null;
  }
  const mirroredLeft = mirror(node.left);
  const mirroredRight = mirror(node.right);
  node.left = mirroredRight;
  node.right = mirroredLeft;
  return node;
}

const picture = [1, 2, 3, 4, 5, null, 6, null, null, 7];
const tree = buildTree(picture);
console.log(JSON.stringify(treeToLevelArray(tree)));
console.log(tree.right.left, tree.right.right.value, tree.left.right.left.value);
console.log(isSameTree(tree, buildTree(picture)));

mirror(tree);
console.log(JSON.stringify(treeToLevelArray(tree)));
console.log(isSameTree(tree, buildTree(picture)));
```

```output
[1,2,3,4,5,null,6,null,null,7]
null 6 7
true
[1,3,2,6,null,5,4,null,null,null,7]
false
```

**Line-by-line explanation.**

1. `buildTree` takes the node at the `front` of the queue and reads **two** slots: `index` for its left child, `index + 1` for its right. A `null` slot creates nothing; a real value creates a node and queues it so its own children can be attached later. That is why children of missing nodes are not listed. The `index < levelOrder.length` checks let short arrays work.
2. `treeToLevelArray` is the reverse: it queues `null` children too, so gaps appear, then trims trailing `null`s.
3. `isSameTree` is the skeleton for two trees: the two `if`s are the base cases, and `&&` stops at the first difference.
4. `mirror` swaps the subtrees **in place**, so afterwards the tree no longer matches a fresh copy and the last line prints `false`.

## F. Manual dry runs

### Dry run 1: `height` on the subtree at node 2

Call `height(node2)` (Example 2): node `2` has the leaf `4` on the left and node `5` (with the leaf `7` below it) on the right. Each row is one call finishing.

| Call | Computes | Returns |
|---|---|---|
| `height(node4)` | `1 + max(-1, -1)`, both children `null` | `0` |
| `height(node7)` | `1 + max(-1, -1)`, both children `null` | `0` |
| `height(node5)` | `1 + max(0, -1)`: left is node 7, right is `null` | `1` |
| `height(node2)` | `1 + max(0, 1)` | `2` |

At the deepest moment the calls for `2`, `5`, `7` and a `null` were all waiting: four frames. At most `h + 2` wait, the O(h) space cost.

### Dry run 2: `inorderWithStack` on the whole tree

The stack is written bottom first, so its last number is the top.

| Step | Action | `current` at the end | stack after | `result` |
|---|---|---|---|---|
| 1 | dive left from 1, pushing 1, 2, 4 | null | `[1, 2, 4]` | |
| 2 | pop 4, record it, go right | null | `[1, 2]` | `4` |
| 3 | pop 2, record it, go right | 5 | `[1]` | `4 2` |
| 4 | dive left from 5, pushing 5, 7 | null | `[1, 5, 7]` | `4 2` |
| 5 | pop 7, record it, go right | null | `[1, 5]` | `4 2 7` |
| 6 | pop 5, record it, go right | null | `[1]` | `4 2 7 5` |
| 7 | pop 1, record it, go right | 3 | `[]` | `4 2 7 5 1` |
| 8 | dive left from 3, pushing 3 | null | `[3]` | `4 2 7 5 1` |
| 9 | pop 3, record it, go right | 6 | `[]` | `4 2 7 5 1 3` |
| 10 | push 6, pop it, record it, go right | null | `[]` | `4 2 7 5 1 3 6` |

Now `current` is `null` and the stack is empty, so the loop ends. The stack never held more than one node per level: O(h).

### Dry run 3: level-order with a queue

The queue shows the waiting nodes, front first.

| Step | Take from front | Add to back | Waiting after | `result` |
|---|---|---|---|---|
| start | | | `[1]` | |
| 1 | 1 | 2, 3 | `[2, 3]` | `1` |
| 2 | 2 | 4, 5 | `[3, 4, 5]` | `1 2` |
| 3 | 3 | 6 (no left child) | `[4, 5, 6]` | `1 2 3` |
| 4 | 4 | nothing | `[5, 6]` | `1 2 3 4` |
| 5 | 5 | 7 | `[6, 7]` | `1 2 3 4 5` |
| 6 | 6 | nothing | `[7]` | `1 2 3 4 5 6` |
| 7 | 7 | nothing | `[]` | `1 2 3 4 5 6 7` |

Each node entered and left the queue once: O(n). Just before step 4 the waiting nodes `4, 5, 6` are exactly level 2, which is what the level-size snapshot measures.

## G. Common mistakes

### Mistake 1: No base case for the empty tree

**What you will see.** `TypeError: Cannot read properties of null (reading 'left')`.

**Why.** Every leaf has two `null` children, so the recursion eventually calls itself on `null`, and the next line reads `null.left`.

**Fix.** Make `if (node === null)` the first line of every recursive tree function, and decide the empty-tree answer.

### Mistake 2: Forgetting to return, or ignoring one side

**What you will see.** `undefined`, `NaN` in a sum, or a count that is too small.

```js
// WRONG: the sum is computed but never returned
function countNodesWrong(node) {
  if (node === null) {
    return 0;
  }
  1 + countNodesWrong(node.left) + countNodesWrong(node.right);
}
```

**Why.** Each call must hand its answer to the call above it. Skipping `return`, or recursing only on `node.left`, loses information.

**Fix.** `return 1 + countNodes(node.left) + countNodes(node.right);`, and check that both children are used.

### Mistake 3: Mixing up depth and height, or edges and nodes

**What you will see.** Answers one too big or too small, such as a height of `4` for our seven-node tree instead of `3`.

**Why.** Depth counts down from the root; height counts down from a node to its deepest leaf. Either can count edges (a leaf is `0`) or nodes (a leaf is `1`).

**Fix.** State the convention before coding. Here: edges, leaf `0`, empty `-1`. A "maximum depth" that counts nodes gives `0` for the empty tree: this height plus one.

### Mistake 4: Pushing the children in the wrong order

**What you will see.** Iterative preorder gives `1 3 6 2 5 7 4`: the right subtree comes first.

**Why.** A stack pops the item pushed last. Pushing left first and right second pops the right child first.

**Fix.** Push the **right** child first, then the left.

### Mistake 5: Mixing levels in level-order

**What you will see.** Values from different levels land in one group.

**Why.** An inner loop that runs `while (front < queue.length)` keeps growing as children are added, so it never ends the level.

**Fix.** Compute `levelSize = queue.length - front` **before** the inner loop and process exactly that many nodes.

### Mistake 6: Comparing two trees with `===`

**What you will see.** `buildTree([1, 2]) === buildTree([1, 2])` is `false` for identical trees.

**Why.** `===` on objects asks "the very same object?", and two separately built trees are different objects. The same trap hides in `const copy = tree`: a second name for one tree, so mirroring "the copy" mirrors the original.

**Fix.** Compare with a recursive function such as `isSameTree`, and copy a tree by creating new nodes.

## H. Guided exercises

### Guided exercise 1: Read the tree and predict its orders

Use this tree. (1) Name the root and the leaves. (2) Find the depth of `G` and the heights of `C` and of the whole tree. (3) Write the preorder, inorder, postorder and level-order lists.

```text
        A
       / \
      B   C
     /   / \
    D   E   F
         \
          G
```

<details><summary>Check your answer</summary>

1. The root is `A`; the leaves are `D`, `G` and `F`.
2. The path to `G` is `A -> C -> E -> G`: depth `3`. The longest path down from `C` is `C -> E -> G`: height `2`. The tree's height is `3`.
3. Preorder `A B D C E G F`. Inorder `D B A E G C F` (`C`'s part reads `E G C F`, since `E` has the right child `G`). Postorder `D B G E F C A`. Level-order `A B C D E F G`. Preorder starts with the root and postorder ends with it.

</details>

### Guided exercise 2: Count the nodes above a limit

Write `countAbove(node, limit)`, which returns how many nodes hold a value greater than `limit`. What are the base answer and the combine step?

<details><summary>Check your answer</summary>

```js
function countAbove(node, limit) {
  if (node === null) {
    return 0;
  }
  const here = node.value > limit ? 1 : 0;
  return here + countAbove(node.left, limit) + countAbove(node.right, limit);
}
```

The empty tree has no nodes above anything, so the base answer is `0`. The combine step adds `1` for this node (only if it is above the limit) to the two subtree answers. On our tree with `limit = 4`, the nodes `5`, `7` and `6` count: `3`.

</details>

### Guided exercise 3: Choose the order

Which order (preorder, postorder or level-order) fits each task? (a) Copy a tree. (b) Compute a folder's total size from its sub-folders' sizes. (c) Print an organisation chart one management level at a time.

<details><summary>Check your answer</summary>

(a) **Preorder**: create the new node first, then copy the subtrees and attach them. (b) **Postorder**: the children must finish first. (c) **Level-order**: it reads row by row with a queue.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They move from building nodes and recursive measurements through traversals, mirror, paths and level-order to shape checks, building trees from arrays and a few designs.

Suggested pacing: **problems 1-10** after sections C to E (draw every tree on paper first); **11-20**, then re-read section G; **21-30** after redoing the dry runs by hand; **31-40** slowly, testing the empty tree and a single node every time; then one of **41-50** per sitting.

## J. Mastery checklist

- [ ] I can draw a tree and name its root, leaves, depth, height and levels, and write `TreeNode` from memory.
- [ ] I can write the recursive skeleton with its base answer and combine step for size, sum, height and leaf count.
- [ ] I can list the four traversal orders of a tree drawn on paper.
- [ ] I can explain why the empty tree has height `-1` here.
- [ ] I can write iterative preorder and inorder with a stack, and level-order with a queue and a level-size snapshot.
- [ ] I can build a tree from a level-order array with `null` gaps and write one back out.
- [ ] I can write `isSameTree` and `mirror`, each with two recursive calls.
- [ ] I can tell full, perfect and complete trees apart and give the node count of a perfect tree.
- [ ] I can state the time and auxiliary space of a traversal and when the call stack becomes a problem.

## K. Revision

### Recap

A tree is nodes with one root, where every other node has one parent. A binary tree allows at most two children, and the empty tree is `null`. Because every subtree is a tree, one recursive skeleton (a base answer plus a combine step) solves size, sum, height, leaves, largest value, same-tree and mirror. Preorder, inorder and postorder differ in where the node is handled; level-order needs a queue; an explicit stack replaces the call stack for tall trees. Traversals cost O(n) time and O(h) or O(w) space.

### Rules to remember

- A tree is its root; the empty tree is `null`. Check for `null` before any dot.
- Base case first, trust the two recursive calls, return the combined answer.
- Preorder is node-left-right, inorder left-node-right, postorder left-right-node. Inorder gives sorted order only in a binary search tree, not in a plain tree.
- Recursion costs O(h) space: near `log2(n)` when balanced, `n - 1` for a chain.
- Level-order uses a queue and a level-size snapshot. Iterative preorder pushes right before left.
- `===` on nodes means the same node. Same shape and values needs a recursive comparison.
- Height here: leaf `0`, empty tree `-1`. A perfect tree of height `h` has `2^(h+1) - 1` nodes.

### Self-test

1. What can `node.left` hold, and what does each possibility mean?

<details><summary>Answer</summary>

Either another `TreeNode` (the root of the left subtree) or `null`, meaning there is no left child.

</details>

2. Why does `height` return `-1` for `null` here?

<details><summary>Answer</summary>

So that `1 + max(left, right)` gives a leaf `1 + max(-1, -1) = 0`. Counting nodes instead of edges makes the empty tree `0` and a leaf `1`.

</details>

3. Which depth-first order handles a node after both its subtrees, and which task needs it?

<details><summary>Answer</summary>

Postorder. It suits tasks where a parent needs its children's results first, such as heights, sizes or deleting a tree.

</details>

4. What is the extra space of a recursive traversal, and when is it a problem?

<details><summary>Answer</summary>

O(h), one waiting call per level: about `log n` for a balanced tree but `n` for a chain, which can overflow the stack with a `RangeError`.

</details>

5. A perfect binary tree has height 4. How many nodes and leaves does it have?

<details><summary>Answer</summary>

Nodes: `2^(4+1) - 1 = 31`. Leaves: `2^4 = 16`. (The levels hold 1, 2, 4, 8 and 16 nodes.)

</details>

**Previous:** [Hashing, Hash Tables and Sets](../06-hash-tables-and-sets/lesson.md) · **Next:** [Binary Search Trees](../08-binary-search-trees/lesson.md)
