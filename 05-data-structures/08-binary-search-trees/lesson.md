# Binary Search Trees

> **Phase 5 · Topic 8 of 11 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Trees and Binary Trees](../07-trees-and-binary-trees/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Open a printed dictionary to find "mango". You do not start at "aardvark" and read every word. You open near the middle, see "knife", know that "mango" comes later, and ignore everything before that page. A few more halvings and you are there. This works only because the words are **kept in order**.

A sorted array gives you that halving, but adding a word means sliding every later word along. A linked list inserts cheaply but must be walked from the start. A **binary search tree** (BST) keeps its data in order, so that searching, inserting and deleting each need only one short walk from the top of the tree towards the bottom.

You will meet this idea in real programs:

- **Sorted collections in other languages.** Java's `TreeMap` and C++'s `std::set` and `std::map` are balanced search trees. JavaScript's `Map` and `Set` remember insertion order, not sorted order, so a sorted set is something you build yourself.
- **Questions about neighbours.** "What is the next booking after 3 pm?" and "What is the dearest item not above my budget?" A hash table cannot answer these, because it does not know what sits next to what. A BST can.
- **Interviews.** "Is this a valid BST?", "find the k-th smallest", "lowest common ancestor" and "delete a node" all test one rule: the ordering rule of this lesson.

## B. Prerequisites

- Tree words, `TreeNode`, level-order arrays such as `[8, 3, 10, null, 6]`, height in edges, and recursive traversals, especially **inorder**: [Trees and Binary Trees](../07-trees-and-binary-trees/lesson.md).
- Recursion, base cases and the call stack: [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).
- References, "save before you overwrite" and "use the returned head": [Linked Lists](../03-linked-lists/lesson.md), [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Classes: [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md). Big O and halving: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md), [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md). Edge cases: [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).

You do not need binary search on arrays; it is built from scratch below.

## C. Explanation from zero

### The guessing game

A friend thinks of a whole number from 1 to 100. You guess 50. "Higher." You guess 75. "Lower." After each answer half of the remaining numbers disappear, so about seven guesses always suffice. A binary search tree stores data so that **every comparison throws away about half of what is left**.

### The ordering rule

A **binary tree** gives every node at most two children, `left` and `right`. A **binary search tree** adds one rule, the **ordering invariant** (an invariant is a fact that stays true however the tree changes):

> For every node, **every** value in its left subtree is **smaller** than the node's value, and **every** value in its right subtree is **larger**.

```text
         8
       /   \
      3     10
     / \      \
    1   6      14
       / \     /
      4   7   13
```

Node 8: the left subtree holds 3, 1, 6, 4, 7, all smaller; the right subtree holds 10, 14, 13, all larger. Now apply the same rule to node 3, then 6, and so on. Notice the word **every**. It is not enough that each node's two children behave: the 4 sits below 3's right child, so it must be larger than 3 **and** smaller than 8. This lesson stores **distinct values**: inserting a value that is already stored changes nothing.

In the problems this tree is written as the level-order array `[8, 3, 10, 1, 6, null, 14, null, null, 4, 7, 13]`. In this lesson's examples we also print trees as text: `8(3(1,6),10)` means 8 with left child `3(1,6)` and right child `10`, and `.` means "nothing here".

### Search: the guessing game on a tree

Start at the root and compare:

- Equal: found.
- Smaller than the node: it can only be in the left subtree, so move left.
- Larger: it can only be in the right subtree, so move right.
- You fell off the tree (the next child is `null`): it is not stored.

Searching for 7 visits 8, 3, 6, 7. Searching for 5 visits 8, 3, 6, 4 and falls off. Each step discards a whole subtree unseen.

### Insert: search, then attach

To insert 5, search for 5. The search falls off at the empty spot right of 4, and **that is exactly where 5 belongs**. Create a node there. A new value always becomes a **leaf**, so nothing already stored moves.

### The shape depends on the order of insertion

Insert 4, 2, 6, 1, 3, 5, 7 in that order and you get a short, bushy tree. Insert 1, 2, 3, 4, 5, 6, 7 and each value is larger than everything before it, so each goes right: the tree is a single line, a **degenerate tree** (a "stick"), which behaves exactly like a linked list. Both trees hold the same values.

Every operation costs one step per level. Let **n** be the number of nodes and **h** the **height**, counted in edges as in the trees lesson (a leaf has height 0, the empty tree -1). A search visits at most h + 1 nodes.

| Shape | Height h | Search / insert / delete |
|---|---|---|
| Perfectly bushy | about log2(n) | O(log n) |
| Degenerate stick | n - 1 | O(n) |

`log2(n)` means "how many times can n be halved": about 20 for a million, against a million for the stick. The honest cost of every BST operation is **O(h)**. Real libraries do not leave the height to luck: **self-balancing** trees (**AVL trees** and **red-black trees**) re-arrange nodes with small rotations after inserts and deletes to keep h near log2(n). You will not implement them here; just know that a plain BST is fast on random-looking input, slow on sorted input, and that balance is the cure.

### Inorder gives sorted order

Inorder visits the left subtree, then the node, then the right subtree. Everything on the left is smaller and everything on the right is larger, so the visiting order runs from smallest to largest. For the tree above: 1, 3, 4, 6, 7, 8, 10, 13, 14. (The trees lesson warned that inorder is not sorted for **any** tree. It is sorted for a BST, because of the ordering rule.) Many "sorted order" tasks (k-th smallest, validate, nearest neighbour, minimum gap) can be solved by walking inorder.

### Smallest and largest

Go left until there is no left child: that node is the smallest. Go right until there is no right child: that is the largest.

### Delete: three cases

Deleting is the delicate operation, because the node's subtrees must stay attached and ordered. Search for the node, then:

1. **A leaf.** Remove it: its parent's arrow becomes `null`.
2. **One child.** Replace the node by that child. The child's subtree already sits on the correct side of everything above.
3. **Two children.** We cannot hand both subtrees to the parent. Instead take the node's **inorder successor**, the next larger value, which is the smallest value in the **right** subtree. Copy that value into the node, then delete the successor node from the right subtree. It was the leftmost node there, so it has no left child and its removal is case 1 or 2.

Analogy: in a ranked seating chart one student leaves. With nobody below that seat, close the gap. With one line of students below, move the line up. With two lines, ask the next student in the ranking to take the seat, then close the gap that student left.

### Successor and predecessor

The **successor** of a value is the smallest stored value greater than it; the **predecessor** is the largest stored value smaller than it. Walking from the root, with no parent arrows:

```text
candidate = null
current = root
while current is not null:
    if x < current.value:
        candidate = current        # current is bigger than x: a possible answer
        current = current.left     # look for a closer one
    else:
        current = current.right    # current is x or smaller: the answer is further right
return candidate
```

Each left turn passes a node larger than x, so we remember it; the last one remembered is the closest. The predecessor is the mirror image (remember the node when you turn **right**).

### More skills that use the ordering

- **Kth smallest.** Walk inorder with a counter and stop at the k-th node.
- **Range sum** (add every value from `low` to `high`). A node below `low` and its whole left subtree are too small, so move to its right child; a node above `high` sends you to its left child. Otherwise add it and visit both sides. Whole subtrees are skipped unseen.
- **Lowest common ancestor** (the lowest node with both p and q at or below it). If p and q are both smaller than the node, both lie on the left, so move left; if both are larger, move right. The first node where they **split** (or that equals one of them) is the answer.
- **Validate.** Every node must lie strictly between limits that tighten as you descend (Example 4).
- **Sorted array to balanced BST.** The middle value becomes the root; build the left half and the right half the same way (Example 5).

## D. Syntax and rules

The node is the one from the trees lesson:

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}
```

`new TreeNode(3)` is a leaf. `new TreeNode(8, leftNode, rightNode)` already has children, so nested calls read like the picture. A missing child is `null`.

**The recursive shape** most BST functions share:

```text
function work(node, target):
    if node is null:                      # fell off the tree: the base case
        return the "nothing here" answer
    if target < node.value: use work(node.left, target)
    if target > node.value: use work(node.right, target)
    otherwise: this node is the one
```

A function that **changes** the tree returns the (possibly new) root of the subtree it was given, and the caller stores it back: `root.left = deleteValue(root.left, target);`. That one assignment is how a deeper node gets attached or removed, like "use the returned head" for linked lists.

Rules, each with its reason:

1. **Compare, then go one way.** A search or insert follows a single path, so its cost is the height, not n.
2. **`null` ends the road.** Read `node.value` only after checking `node !== null`.
3. **Decide the duplicate rule once.** Here a repeated value is ignored; mixing `<` with `<=` in different functions breaks it.
4. **Return and store the subtree root** in every function that inserts or deletes, including when the tree starts empty.
5. **Validate with limits, not only with children**, because the rule says "every".
6. **Think about the stick.** Recursion on a line of 100,000 nodes nests 100,000 calls and can overflow the call stack; use a loop when depth could be large.
7. **State what n and h are** in a cost; a recursion's call stack is O(h) auxiliary space.

## E. Code examples

### Example 1: A hand-built tree and the search walk

**Problem.** Build the tree from section C by linking nodes, then search it for 7, 5 and 99 and report every node visited.

**Plan.** Nest the `new TreeNode(...)` calls like the picture. Keep a finger `current` at the root; while it is not `null`, record its value, stop if equal, otherwise move left or right.

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

const root = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);

function describeSearch(root, target) {
  const visited = [];
  let current = root;
  while (current !== null) {
    visited.push(current.value);
    if (target === current.value) {
      return 'found ' + target + ' after ' + visited.join(' -> ');
    }
    if (target < current.value) {
      current = current.left;
    } else {
      current = current.right;
    }
  }
  return 'no ' + target + ' after ' + visited.join(' -> ');
}

console.log(describeSearch(root, 7));
console.log(describeSearch(root, 5));
console.log(describeSearch(root, 99));
```

```output
found 7 after 8 -> 3 -> 6 -> 7
no 5 after 8 -> 3 -> 6 -> 4
no 99 after 8 -> 10 -> 14
```

**Line-by-line explanation.**

1. `new TreeNode(8, left, right)` builds the root already holding its subtrees; leaves such as `new TreeNode(1)` get `null` children from the defaults.
2. `visited` records the values we look at, for display only.
3. `while (current !== null)` means "not fallen off yet", and it makes an empty tree safe: the loop never runs.
4. `target === current.value` is the "found" case. Otherwise `target < current.value` picks the **only** side where the target could be.
5. The search for 99 goes right at 8, 10 and 14, then `current` is `null`: three of the nine nodes were looked at.

### Example 2: A `BinarySearchTree` class, and how insertion order sets the shape

**Problem.** Wrap the root in a class with `insert`, `contains`, `smallest`, `largest` and `toSortedArray`. Insert the same seven values in two different orders and compare the heights.

**Plan.** `insert` walks like a search and attaches a leaf where the search would fall off, returning `false` when the value exists. `smallest` and `largest` follow `left` or `right` as far as possible. `toSortedArray` is an inorder traversal.

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

class BinarySearchTree {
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
    return false;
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

  smallest() {
    let current = this.root;
    while (current.left !== null) {
      current = current.left;
    }
    return current.value;
  }

  largest() {
    let current = this.root;
    while (current.right !== null) {
      current = current.right;
    }
    return current.value;
  }

  toSortedArray() {
    const values = [];
    function visit(node) {
      if (node === null) {
        return;
      }
      visit(node.left);
      values.push(node.value);
      visit(node.right);
    }
    visit(this.root);
    return values;
  }
}

function height(node) {
  if (node === null) {
    return -1;
  }
  return 1 + Math.max(height(node.left), height(node.right));
}

const bushy = new BinarySearchTree();
for (const value of [4, 2, 6, 1, 3, 5, 7]) {
  bushy.insert(value);
}
const stick = new BinarySearchTree();
for (const value of [1, 2, 3, 4, 5, 6, 7]) {
  stick.insert(value);
}

console.log(bushy.toSortedArray().join(' '), '| height', height(bushy.root));
console.log(stick.toSortedArray().join(' '), '| height', height(stick.root));
console.log(bushy.insert(5), bushy.size, bushy.contains(3), bushy.contains(8));
console.log(bushy.smallest(), bushy.largest());
```

```output
1 2 3 4 5 6 7 | height 2
1 2 3 4 5 6 7 | height 6
false 7 true false
1 7
```

**Line-by-line explanation.**

1. The constructor describes the empty tree: `root` is `null`, `size` is `0`.
2. `insert` handles the empty tree first, because there is no node to compare with. Then `while (current.value !== value)` walks until it attaches a leaf (and returns `true`) or meets an equal value.
3. Each branch checks whether the child slot is empty. If so, the new node goes there (the "fell off the tree" spot); if not, the finger moves into the child. If the loop ends on equal values, `return false` leaves `size` unchanged.
4. `smallest` and `largest` assume a non-empty tree (`null.left` would throw); Problem 05 asks for a safe version.
5. `toSortedArray` uses a small inner function `visit` that calls itself: left subtree, the node, right subtree.
6. The two outputs are the point of the lesson: the **same sorted values**, but height 2 against height 6. `bushy.insert(5)` returns `false` because 5 is already there.

### Example 3: Delete, all three cases

**Problem.** Write `deleteValue(root, target)` and apply it to the Example 1 tree: a leaf (4), a node with one child (14), a node with two children (3), and the root (8). Show the tree after each step in text form.

**Plan.** Walk down with the recursive shape, storing back the returned subtree (`root.left = ...`). At the target: no left child means "return the right child" (this also covers leaves); no right child means "return the left child"; otherwise copy up the smallest value of the right subtree and delete that value from the right subtree.

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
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

function smallestNode(node) {
  while (node.left !== null) {
    node = node.left;
  }
  return node;
}

function deleteValue(root, target) {
  if (root === null) {
    return null;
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
    return root.right;
  }
  if (root.right === null) {
    return root.left;
  }
  const successor = smallestNode(root.right);
  root.value = successor.value;
  root.right = deleteValue(root.right, successor.value);
  return root;
}

let tree = new TreeNode(
  8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13)))
);
console.log('start:           ' + shapeOf(tree));
tree = deleteValue(tree, 4);
console.log('delete 4 (leaf): ' + shapeOf(tree));
tree = deleteValue(tree, 14);
console.log('delete 14 (one): ' + shapeOf(tree));
tree = deleteValue(tree, 3);
console.log('delete 3 (two):  ' + shapeOf(tree));
tree = deleteValue(tree, 8);
console.log('delete 8 (root): ' + shapeOf(tree));
```

```output
start:           8(3(1,6(4,7)),10(.,14(13,.)))
delete 4 (leaf): 8(3(1,6(.,7)),10(.,14(13,.)))
delete 14 (one): 8(3(1,6(.,7)),10(.,13))
delete 3 (two):  8(6(1,7),10(.,13))
delete 8 (root): 10(6(1,7),13)
```

**Line-by-line explanation.**

1. `shapeOf` is a display helper (`8(3,10)` is 8 with children 3 and 10; `.` is "nothing here").
2. `smallestNode` goes left until the left child is `null`; for a two-child delete we call it on the **right** subtree to find the successor.
3. `root.left = deleteValue(root.left, target);` descends and **stores back whatever the call returns**, because the deleted node's place is taken by a child or by `null`. `return root;` then hands the unchanged node to its own parent.
4. `if (root.left === null) return root.right;` removes a leaf (its right child is `null` too) and a node with only a right child; the next `if` is the mirror.
5. In the two-child case only the node's **value** is overwritten, so no arrows around it change. `deleteValue(root.right, successor.value)` then removes the now-duplicate value below; that node has no left child, so it ends in point 4.
6. Deleting 3 copies up 6 and leaves 7 in the old 6's place. Deleting the root 8 copies up 10, and 13 takes 10's place.

### Example 4: Validate a BST, and the trap

**Problem.** Decide whether a tree obeys the ordering rule. Compare a check that only looks at each node's children with one that carries limits down.

**Plan.** Pass `low` and `high` down. Going left, the node's value becomes the new upper limit; going right, it becomes the new lower limit. Every node must lie **strictly** between its limits.

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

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

function isValidBst(node, low = -Infinity, high = Infinity) {
  if (node === null) {
    return true;
  }
  if (node.value <= low || node.value >= high) {
    return false;
  }
  return isValidBst(node.left, low, node.value) && isValidBst(node.right, node.value, high);
}

const trap = new TreeNode(5, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7)));
console.log('local only:', isValidLocalOnly(trap));
console.log('with limits:', isValidBst(trap));
console.log('good tree:', isValidBst(new TreeNode(5, new TreeNode(1), new TreeNode(6, new TreeNode(5.5), new TreeNode(7)))));
console.log('empty tree:', isValidBst(null));
```

```output
local only: true
with limits: false
good tree: true
empty tree: true
```

**Line-by-line explanation.**

1. In `trap` every parent-child pair looks fine, so the local check says `true`, which is **wrong**: 4 lives in the right subtree of 5, so it must be larger than 5.
2. `low = -Infinity` and `high = Infinity` are **default parameters** meaning "no limit yet". `Infinity` is a built-in number larger than any other, so the root always passes.
3. `node.value <= low || node.value >= high` uses `<=` and `>=` on purpose: equal values are rejected.
4. Going left passes `(low, node.value)`: everything there must stay below this node. Going right passes `(node.value, high)`.
5. At the 4 in `trap` the limits are `(5, 6)`, because it hangs left of 6 and right of 5. `4 <= 5`, so it fails. An empty tree is valid: no node can break a rule.

### Example 5: Sorted array to balanced BST, and why it matters

**Problem.** Build a balanced tree from `1..15`, build the stick that sorted insertion creates, and compare how many nodes a search for 15 must visit.

**Plan.** `sortedArrayToBst(sorted, from, to)`: an empty range gives `null`; otherwise the middle element is the root and the two halves become its subtrees.

```js
class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

function sortedArrayToBst(sorted, from = 0, to = sorted.length - 1) {
  if (from > to) {
    return null;
  }
  const middle = Math.floor((from + to) / 2);
  const left = sortedArrayToBst(sorted, from, middle - 1);
  const right = sortedArrayToBst(sorted, middle + 1, to);
  return new TreeNode(sorted[middle], left, right);
}

function buildStick(count) {
  let root = null;
  let last = null;
  for (let value = 1; value <= count; value += 1) {
    const node = new TreeNode(value);
    if (root === null) {
      root = node;
    } else {
      last.right = node;
    }
    last = node;
  }
  return root;
}

function stepsToFind(root, target) {
  let steps = 0;
  let current = root;
  while (current !== null) {
    steps += 1;
    if (target === current.value) {
      return steps;
    }
    if (target < current.value) {
      current = current.left;
    } else {
      current = current.right;
    }
  }
  return steps;
}

const numbers = [];
for (let value = 1; value <= 15; value += 1) {
  numbers.push(value);
}
const balanced = sortedArrayToBst(numbers);
console.log('root of the balanced tree:', balanced.value);
console.log('steps to find 15 in the balanced tree:', stepsToFind(balanced, 15));
console.log('steps to find 15 in the stick:', stepsToFind(buildStick(15), 15));
```

```output
root of the balanced tree: 8
steps to find 15 in the balanced tree: 4
steps to find 15 in the stick: 15
```

**Line-by-line explanation.**

1. `from` and `to` mark the part of the array we are responsible for, so it is never copied. `from > to` is an empty part: `null`.
2. `Math.floor((from + to) / 2)` is the middle index, rounded down for an even count. For `1..15` it is index 7, value 8.
3. We build the left and right subtrees first, then create the node holding both. The halves differ in size by at most one, so the tree is as short as possible: height 3 for 15 values.
4. `buildStick` attaches the same values one after another to the right, exactly what inserting 1, 2, 3, ... in order would produce.
5. `stepsToFind` counts nodes visited: 4 for the balanced tree (8, 12, 14, 15) and 15 for the stick. A million sorted values would mean about 20 steps against a million.

## F. Manual dry runs

### Dry run 1: Searching for 7 in the Example 1 tree

Using the loop from Example 1 with `target = 7`:

| Step | `current` | `target === current.value` | `target < current.value` | Move to |
|---|---|---|---|---|
| 1 | 8 | false | true (7 < 8) | left, node 3 |
| 2 | 3 | false | false (7 > 3) | right, node 6 |
| 3 | 6 | false | false (7 > 6) | right, node 7 |
| 4 | 7 | **true** | | return "found" |

Four nodes were looked at; the subtrees under 10 and under 1 and 4 were never touched.

### Dry run 2: Deleting 3 (two children) from `8(3(1,6(.,7)),10(.,13))`

| Step | Call | What happens | Tree afterwards |
|---|---|---|---|
| 1 | `deleteValue(node 8, 3)` | 3 < 8, so `root.left = deleteValue(node 3, 3)` | not changed yet |
| 2 | `deleteValue(node 3, 3)` | equal; both children exist | |
| 3 | `smallestNode(node 6)` | node 6 has no left child: the successor is 6 | |
| 4 | copy up | node 3's value becomes 6 | `8(6(1,6(.,7)),10(.,13))` |
| 5 | `deleteValue(node 6, 6)` | equal; left is `null`, so return its right child, node 7 | |
| 6 | back in step 2's call | `root.right = node 7`, return the node | `8(6(1,7),10(.,13))` |

Row 4 briefly holds 6 twice; row 5 removes the lower copy and restores the rule.

### Dry run 3: Validating `trap` = `5(1,6(4,7))`

| Node | `low` | `high` | Is `low < value < high`? | Next calls |
|---|---|---|---|---|
| 5 | -Infinity | Infinity | yes | left `(-Inf, 5)`, right `(5, Inf)` |
| 1 | -Infinity | 5 | yes | both children `null`: true |
| 6 | 5 | Infinity | yes | left `(5, 6)`, right `(6, Inf)` |
| 4 | 5 | 6 | **no**, 4 <= 5 | return `false` |

The `false` travels up through the `&&` operators, so the answer is `false`. The 7 is never examined, because `&&` stops at the first `false`.

## G. Common mistakes

### Mistake 1: Checking only parent and child

**What you will see.** A validator accepts a tree that is not a BST (Example 4's `trap`).

**Why.** The rule is about **every** value in a subtree; a local comparison cannot see a grandchild on the wrong side of an ancestor.

**Fix.** Pass `low` and `high` down, or check that an inorder walk is strictly increasing (Problem 33).

### Mistake 2: Forgetting to store the returned subtree

**What you will see.** An insert or delete "does nothing", or a branch vanishes.

```js
// WRONG: the new node is created but never attached
function insertWrong(node, value) {
  if (node === null) {
    return new TreeNode(value);
  }
  if (value < node.value) {
    insertWrong(node.left, value); // the returned node is thrown away
  }
  return node;
}
```

**Why.** When `node.left` is `null` the call returns a brand-new node, but nobody stored it in `node.left`.

**Fix.** Write `node.left = insertWrong(node.left, value);`. Always assign what a changing function returns.

### Mistake 3: Deleting a two-child node by removing it

**What you will see.** A whole branch disappears, or a value appears twice.

**Why.** Pointing the parent at one child throws the other subtree away; copying the successor's value up without deleting its node leaves the value in two places.

**Fix.** Copy up the successor's value, then delete that value from the right subtree (Example 3).

### Mistake 4: Reading `.value` of `null`

**What you will see.**

```text
TypeError: Cannot read properties of null (reading 'value')
```

**Why.** A search kept moving after it fell off the tree, `smallest` ran on an empty tree, or `node.left.value` was read without checking `node.left`.

**Fix.** Test for `null` before every property read, and decide what an empty tree returns.

### Mistake 5: Believing a BST is always fast

**What you will see.** Inserting 100,000 sorted values takes seconds, or a recursive function stops with `RangeError: Maximum call stack size exceeded`.

**Why.** Sorted input makes a stick: every insert walks the whole stick (about n squared steps in total) and recursion nests n deep.

**Fix.** Shuffle the input, rebuild from a sorted array (Example 5), or use a self-balancing tree. Use loops when depth may be large.

## H. Guided exercises

### Guided exercise 1: Predict the shape

Insert 5, 2, 8, 1, 3, 9, 7 into an empty BST in that order. Give the text shape, the inorder values and the height. Then give the shape for the order 1, 2, 3, 5, 7, 8, 9.

<details><summary>Check your answer</summary>

5 is the root. 2 goes left, 8 goes right. 1 goes left of 2, 3 goes right of 2. 9 goes right of 8, 7 goes left of 8. The shape is `5(2(1,3),8(7,9))`, inorder `1 2 3 5 7 8 9`, height 2.

In the order 1, 2, 3, 5, 7, 8, 9 every value is larger than everything before it, so each goes right: `1(.,2(.,3(.,5(.,7(.,8(.,9))))))`, height 6. Same values, same inorder, very different cost.

</details>

### Guided exercise 2: Delete by hand

In `5(2(1,3),8(7,9))`, delete 2 and then delete 5. Write the tree after each delete and name the case.

<details><summary>Check your answer</summary>

Deleting 2: two children (1 and 3). Its successor is the smallest value of its right subtree, 3. Copy 3 up, then delete the old 3 (a leaf): `5(3(1,.),8(7,9))`. Case 3.

Deleting 5: two children. Its right subtree is `8(7,9)`, whose smallest value is 7. Copy 7 up, then delete the old 7 (a leaf): `7(3(1,.),8(.,9))`. Case 3 again. Inorder is still sorted: `1 3 7 8 9`.

</details>

### Guided exercise 3: Find the common ancestor by hand

In the tree from section C, which node is the lowest common ancestor of 4 and 7? Of 1 and 14? Of 3 and 7?

<details><summary>Check your answer</summary>

For 4 and 7: at 8 both are smaller, go left; at 3 both are larger, go right; at 6 they **split** (4 is smaller, 7 larger): the answer is 6. For 1 and 14: they split at 8 at once. For 3 and 7: at 3 the node equals one of the values, so the answer is 3 itself (a node counts as its own ancestor).

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They begin with linking nodes by hand and walking left or right, then cover insert, delete, successor, validation, kth smallest, range queries, lowest common ancestor, balanced trees, and finally small designs such as a sorted set.

Suggested pacing: **problems 1-10** after sections C and E (draw each tree on paper); **11-20**, then re-read section G; **21-30** after redoing dry runs 2 and 3 by hand; **31-40** slowly, testing the empty tree, one node and the root every time; then one of **41-50** per sitting.

## J. Mastery checklist

- [ ] I can state the BST ordering invariant and explain why "every value in the subtree" matters.
- [ ] I can search a BST by hand and say which subtrees were never visited.
- [ ] I can insert a value and explain why it always becomes a leaf.
- [ ] I can find the smallest and largest values without visiting every node.
- [ ] I can delete a leaf, a node with one child and a node with two children, and name each case.
- [ ] I can find the inorder successor and predecessor of a value, even when the value has no right subtree.
- [ ] I can explain why inorder on a BST is sorted, and use that to find the k-th smallest.
- [ ] I can validate a BST with limits and show a tree that fools the parent-and-child check.
- [ ] I can find the lowest common ancestor of two values by following where they split.
- [ ] I can build a balanced BST from a sorted array and say why the result is short.
- [ ] I can explain why a BST costs O(h), draw a degenerate tree, and say what AVL and red-black trees are for.

## K. Revision

### Recap

A binary search tree keeps, for every node, all smaller values on its left and all larger values on its right. Search, insert and delete each follow one path, so they cost O(h): about log2(n) for a bushy tree and n - 1 for a stick built from sorted input. New values become leaves, deletion has three cases (the two-child case borrows the inorder successor), and inorder visits values in sorted order. Validation needs limits that tighten as you descend. Self-balancing trees (AVL, red-black) keep h small, and a balanced tree can be rebuilt from a sorted array.

### Rules to remember

- The ordering rule covers **whole subtrees**, not just children.
- Compare, then go left or right; `null` means "not here" (search) or "put it here" (insert).
- Functions that change the tree return the subtree root, and the caller stores it back.
- Delete: leaf, one child, or two children (copy the successor's value up, then delete it from the right subtree).
- Inorder of a BST is sorted; use it for kth smallest, validation and minimum gap.
- Use limits (`low`, `high`) to validate and to skip subtrees in range queries.
- Costs are O(h): O(log n) when bushy, O(n) when degenerate. Recursion needs O(h) stack space.

### Self-test

1. What must be true for every node of a BST?

<details><summary>Answer</summary>

Every value in its left subtree is smaller than the node's value, and every value in its right subtree is larger (with distinct values). It concerns whole subtrees, not just the two children.

</details>

2. Where does a newly inserted value end up, and why do no other nodes move?

<details><summary>Answer</summary>

It becomes a leaf, at the empty spot where an unsuccessful search for it would fall off the tree. Everything already stored keeps its place, because the new spot is where the ordering rule still holds.

</details>

3. How do you delete a node with two children?

<details><summary>Answer</summary>

Find its inorder successor (the smallest value in its right subtree), copy that value into the node, and delete the successor node from the right subtree. That node has no left child, so its removal is the leaf or one-child case. (The predecessor, the largest value in the left subtree, works as a mirror.)

</details>

4. Why is searching a BST O(h) and not always O(log n)?

<details><summary>Answer</summary>

A search follows one root-to-leaf path, so it takes at most h + 1 steps. The height is about log2(n) only if the tree is balanced. Sorted insertions create a stick where h is n - 1 and a search is O(n).

</details>

5. Why does checking only each node's children fail to validate a BST?

<details><summary>Answer</summary>

A deeper node must also respect its ancestors. In `5(1,6(4,7))` the 4 is smaller than its parent 6 but sits in the right subtree of 5, so it breaks the rule. Passing `low` and `high` limits down, or checking that inorder values strictly increase, catches this.

</details>

**Previous:** [Trees and Binary Trees](../07-trees-and-binary-trees/lesson.md) · **Next:** [Heaps and Priority Queues](../09-heaps-and-priority-queues/lesson.md)
