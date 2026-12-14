'use strict';

// Binary Search Trees: runnable examples for lesson.md. Run with:  node examples.js
// Every claim is checked with an assertion; a false claim stops the program with an AssertionError.

const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

// Test helpers. shapeOf draws a tree as text: 8(3(1,6),10) means 8 with left child 3(1,6) and right child 10.
function shapeOf(node) {
  if (node === null) return '.';
  if (node.left === null && node.right === null) return String(node.value);
  return node.value + '(' + shapeOf(node.left) + ',' + shapeOf(node.right) + ')';
}
function inorderValues(node, visited = []) {
  if (node !== null) { inorderValues(node.left, visited); visited.push(node.value); inorderValues(node.right, visited); }
  return visited;
}
function height(node) { // edges on the longest path down, as in the trees lesson: leaf 0, empty tree -1
  if (node === null) return -1;
  return 1 + Math.max(height(node.left), height(node.right));
}

// 1. A hand-built tree and the search walk.
const sample = new TreeNode(8,
  new TreeNode(3, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7))),
  new TreeNode(10, null, new TreeNode(14, new TreeNode(13))));

function searchPath(root, target) {
  const visited = [];
  let current = root;
  while (current !== null) {
    visited.push(current.value);
    if (target === current.value) return { found: true, visited };
    if (target < current.value) current = current.left;
    else current = current.right;
  }
  return { found: false, visited };
}

console.log('1. Hand-built tree and search');
assert.equal(shapeOf(sample), '8(3(1,6(4,7)),10(.,14(13,.)))');
assert.deepEqual(searchPath(sample, 7), { found: true, visited: [8, 3, 6, 7] });
assert.deepEqual(searchPath(sample, 5), { found: false, visited: [8, 3, 6, 4] });
assert.deepEqual(inorderValues(sample), [1, 3, 4, 6, 7, 8, 10, 13, 14]); // inorder of a BST is sorted
console.log('path to 7:', searchPath(sample, 7).visited.join(' '), '| path to 5:', searchPath(sample, 5).visited.join(' '));

// 2. A class: insert (iterative), contains, smallest, largest. Insertion order decides the shape.
class BinarySearchTree {
  constructor() { this.root = null; this.size = 0; }
  insert(value) { // returns true if added, false if the value was already stored
    if (this.root === null) { this.root = new TreeNode(value); this.size += 1; return true; }
    let current = this.root;
    while (current.value !== value) {
      if (value < current.value) {
        if (current.left === null) { current.left = new TreeNode(value); this.size += 1; return true; }
        current = current.left;
      } else {
        if (current.right === null) { current.right = new TreeNode(value); this.size += 1; return true; }
        current = current.right;
      }
    }
    return false;
  }
  contains(value) {
    let current = this.root;
    while (current !== null && current.value !== value) {
      if (value < current.value) current = current.left;
      else current = current.right;
    }
    return current !== null;
  }
  smallest() { let c = this.root; while (c.left !== null) c = c.left; return c.value; } // assumes a non-empty tree
  largest() { let c = this.root; while (c.right !== null) c = c.right; return c.value; }
}

console.log('\n2. The BinarySearchTree class');
const bushy = new BinarySearchTree();
for (const v of [4, 2, 6, 1, 3, 5, 7]) bushy.insert(v);
const stick = new BinarySearchTree();
for (const v of [1, 2, 3, 4, 5, 6, 7]) stick.insert(v);
console.log('bushy:', shapeOf(bushy.root), '| height', height(bushy.root));
console.log('stick:', shapeOf(stick.root), '| height', height(stick.root));
assert.deepEqual(inorderValues(bushy.root), inorderValues(stick.root)); // same data, same sorted order
assert.equal(height(bushy.root), 2);
assert.equal(height(stick.root), 6);
assert.equal(bushy.insert(5), false); // duplicate ignored
assert.equal(bushy.size, 7);
assert.equal(bushy.contains(3) && !bushy.contains(8), true);
assert.equal(bushy.smallest() + bushy.largest(), 8);

// 3. Delete: leaf, one child, two children (the inorder successor takes the place).
function smallestNode(node) { while (node.left !== null) node = node.left; return node; }
function deleteValue(root, target) {
  if (root === null) return null; // not found: nothing to do
  if (target < root.value) { root.left = deleteValue(root.left, target); return root; }
  if (target > root.value) { root.right = deleteValue(root.right, target); return root; }
  if (root.left === null) return root.right; // leaf or only a right child
  if (root.right === null) return root.left; // only a left child
  const successor = smallestNode(root.right); // two children: copy the next larger value up...
  root.value = successor.value;
  root.right = deleteValue(root.right, successor.value); // ...then remove that value below
  return root;
}

console.log('\n3. Delete');
let tree = sample;
const steps = [[4, 'leaf'], [14, 'one child'], [3, 'two children'], [8, 'two children, the root']];
for (const [target, kind] of steps) {
  tree = deleteValue(tree, target);
  console.log('delete ' + target + ' (' + kind + '): ' + shapeOf(tree));
}
assert.equal(shapeOf(tree), '10(6(1,7),13)');
assert.deepEqual(inorderValues(tree), [1, 6, 7, 10, 13]);
assert.equal(deleteValue(null, 5), null);
assert.equal(deleteValue(new TreeNode(5), 5), null); // deleting the only node empties the tree

// 4. Validate: the local-only check is fooled, the bounds check is not.
function isValidLocal(node) {
  if (node === null) return true;
  if (node.left !== null && node.left.value >= node.value) return false;
  if (node.right !== null && node.right.value <= node.value) return false;
  return isValidLocal(node.left) && isValidLocal(node.right);
}
function isValidBst(node, low = -Infinity, high = Infinity) {
  if (node === null) return true;
  if (node.value <= low || node.value >= high) return false;
  return isValidBst(node.left, low, node.value) && isValidBst(node.right, node.value, high);
}

console.log('\n4. Validate');
const trap = new TreeNode(5, new TreeNode(1), new TreeNode(6, new TreeNode(4), new TreeNode(7)));
console.log('local-only check says', isValidLocal(trap), '| bounds check says', isValidBst(trap));
assert.equal(isValidLocal(trap), true); // wrong: 4 sits in the right subtree of 5
assert.equal(isValidBst(trap), false);
assert.equal(isValidBst(sample), true);
assert.equal(isValidBst(null), true);
assert.equal(isValidBst(new TreeNode(2, new TreeNode(2))), false); // equal values are rejected

// 5. Sorted array to a balanced tree, and why balance matters.
function sortedArrayToBst(sorted, from = 0, to = sorted.length - 1) {
  if (from > to) return null;
  const middle = Math.floor((from + to) / 2);
  return new TreeNode(sorted[middle], sortedArrayToBst(sorted, from, middle - 1), sortedArrayToBst(sorted, middle + 1, to));
}

console.log('\n5. Balanced versus stick');
const fifteen = [];
for (let n = 1; n <= 15; n += 1) fifteen.push(n);
const balanced = sortedArrayToBst(fifteen);
const line = new BinarySearchTree();
for (const n of fifteen) line.insert(n);
console.log('height: balanced', height(balanced), '| stick', height(line.root));
console.log('steps to find 15: balanced', searchPath(balanced, 15).visited.length, '| stick', searchPath(line.root, 15).visited.length);
assert.equal(height(balanced), 3);
assert.equal(height(line.root), 14);
assert.equal(searchPath(balanced, 15).visited.length, 4);
assert.equal(searchPath(line.root, 15).visited.length, 15);
assert.deepEqual(inorderValues(balanced), fifteen);
assert.equal(sortedArrayToBst([]), null);

console.log('\nAll binary-search-tree examples passed.');
