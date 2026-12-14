'use strict';

// Trees and Binary Trees: runnable examples for lesson.md. Run with:  node examples.js
// Every claim is checked with an assertion; a false claim stops the program with an AssertionError.

const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left; // the left child, or null when there is none
    this.right = right; // the right child, or null when there is none
  }
}

// The lesson's tree (1 over 2 and 3; 2 over 4 and 5; 3 has a right child 6; 5 has a left child 7).
const root = new TreeNode(1, new TreeNode(2, new TreeNode(4), new TreeNode(5, new TreeNode(7))), new TreeNode(3, null, new TreeNode(6)));

// 1. Vocabulary: following arrows.
console.log('1. Reading nodes');
assert.equal(root.left.right.left.value, 7); // root, left, right, left
assert.equal(root.right.left, null); // node 3 has no left child
assert.equal(root.left.left.left === null && root.left.left.right === null, true); // node 4 is a leaf

// 2. The recursive skeleton: base answer plus combine step.
function countNodes(node) { return node === null ? 0 : 1 + countNodes(node.left) + countNodes(node.right); }
function sumValues(node) { return node === null ? 0 : node.value + sumValues(node.left) + sumValues(node.right); }
function height(node) { return node === null ? -1 : 1 + Math.max(height(node.left), height(node.right)); }
function largest(node) { return node === null ? -Infinity : Math.max(node.value, largest(node.left), largest(node.right)); }
function countLeaves(node) {
  if (node === null) return 0;
  return node.left === null && node.right === null ? 1 : countLeaves(node.left) + countLeaves(node.right);
}

console.log('2. Measuring: nodes', countNodes(root), 'sum', sumValues(root), 'height', height(root), 'leaves', countLeaves(root));
assert.equal(countNodes(root), 7);
assert.equal(sumValues(root), 28);
assert.equal(height(root), 3);
assert.equal(countLeaves(root), 3);
assert.equal(largest(root), 7);
assert.equal(height(new TreeNode(9)), 0); // a single node has height 0
assert.equal(height(null), -1); // the empty tree

// 3. The three recursive traversals: only the position of the "visit" line changes.
function preorder(node, out) { if (node !== null) { out.push(node.value); preorder(node.left, out); preorder(node.right, out); } return out; }
function inorder(node, out) { if (node !== null) { inorder(node.left, out); out.push(node.value); inorder(node.right, out); } return out; }
function postorder(node, out) { if (node !== null) { postorder(node.left, out); postorder(node.right, out); out.push(node.value); } return out; }

console.log('3. preorder ', preorder(root, []).join(' '));
console.log('   inorder  ', inorder(root, []).join(' '));
console.log('   postorder', postorder(root, []).join(' '));
assert.deepEqual(preorder(root, []), [1, 2, 4, 5, 7, 3, 6]);
assert.deepEqual(inorder(root, []), [4, 2, 7, 5, 1, 3, 6]); // not sorted: a plain tree has no ordering rule
assert.deepEqual(postorder(root, []), [4, 7, 5, 2, 6, 3, 1]);

// 4. Iterative versions: an explicit stack replaces the call stack, a queue gives level order.
function preorderWithStack(start) {
  const result = [];
  const stack = start === null ? [] : [start];
  while (stack.length > 0) {
    const node = stack.pop();
    result.push(node.value);
    if (node.right !== null) stack.push(node.right); // right first, so left is popped first
    if (node.left !== null) stack.push(node.left);
  }
  return result;
}

function inorderWithStack(start) {
  const result = [];
  const stack = [];
  let current = start;
  while (current !== null || stack.length > 0) {
    while (current !== null) { stack.push(current); current = current.left; }
    current = stack.pop();
    result.push(current.value);
    current = current.right;
  }
  return result;
}

function levelOrderGroups(start) {
  const levels = [];
  const queue = start === null ? [] : [start];
  let front = 0; // moving front index: nothing is removed from the array
  while (front < queue.length) {
    const levelSize = queue.length - front; // snapshot: exactly one level is waiting
    const level = [];
    for (let count = 0; count < levelSize; count += 1) {
      const node = queue[front];
      front += 1;
      level.push(node.value);
      if (node.left !== null) queue.push(node.left);
      if (node.right !== null) queue.push(node.right);
    }
    levels.push(level);
  }
  return levels;
}

console.log('4. levels', JSON.stringify(levelOrderGroups(root)));
assert.deepEqual(preorderWithStack(root), preorder(root, []));
assert.deepEqual(inorderWithStack(root), inorder(root, []));
assert.deepEqual(levelOrderGroups(root), [[1], [2, 3], [4, 5, 6], [7]]);
assert.deepEqual(levelOrderGroups(null), []);

// 5. Building from a level-order array, comparing, mirroring.
function buildTree(levelOrder) {
  if (levelOrder.length === 0 || levelOrder[0] === null) return null;
  const top = new TreeNode(levelOrder[0]);
  const queue = [top]; // nodes still waiting for their children
  let index = 1;
  for (let front = 0; front < queue.length && index < levelOrder.length; front += 1) {
    const parent = queue[front];
    if (levelOrder[index] !== null) { parent.left = new TreeNode(levelOrder[index]); queue.push(parent.left); }
    index += 1;
    if (index < levelOrder.length && levelOrder[index] !== null) { parent.right = new TreeNode(levelOrder[index]); queue.push(parent.right); }
    index += 1;
  }
  return top;
}

function isSameTree(a, b) {
  if (a === null && b === null) return true;
  if (a === null || b === null) return false;
  return a.value === b.value && isSameTree(a.left, b.left) && isSameTree(a.right, b.right);
}

function mirror(node) {
  if (node === null) return null;
  const mirroredLeft = mirror(node.left);
  node.left = mirror(node.right);
  node.right = mirroredLeft;
  return node;
}

const picture = [1, 2, 3, 4, 5, null, 6, null, null, 7];
console.log('5. same as the hand-built tree:', isSameTree(buildTree(picture), root));
assert.equal(isSameTree(buildTree(picture), root), true);
assert.equal(buildTree(picture) === buildTree(picture), false); // === asks "the very same node?"
const flipped = mirror(buildTree(picture));
assert.deepEqual(preorder(flipped, []), [1, 3, 6, 2, 5, 7, 4]);
assert.equal(isSameTree(flipped, buildTree(picture)), false);

// 6. Perfect trees: level d holds 2^d nodes, so height h gives 2^(h+1) - 1 nodes.
function buildPerfect(treeHeight) {
  return treeHeight < 0 ? null : new TreeNode(0, buildPerfect(treeHeight - 1), buildPerfect(treeHeight - 1));
}
for (let treeHeight = 0; treeHeight <= 6; treeHeight += 1) {
  assert.equal(countNodes(buildPerfect(treeHeight)), 2 ** (treeHeight + 1) - 1);
  assert.equal(countLeaves(buildPerfect(treeHeight)), 2 ** treeHeight);
}
console.log('6. a perfect tree of height 4 has', countNodes(buildPerfect(4)), 'nodes and', countLeaves(buildPerfect(4)), 'leaves');

// 7. A chain (every node has one child): recursion needs one call per node, a loop does not.
let chain = null;
for (let value = 0; value < 100000; value += 1) chain = new TreeNode(value, chain, null);
assert.equal(levelOrderGroups(chain).length, 100000);
assert.throws(() => height(chain), RangeError); // the call stack overflows
console.log('7. chain of 100000: the loop works, the recursion overflows the call stack');

console.log('\nAll examples passed.');
