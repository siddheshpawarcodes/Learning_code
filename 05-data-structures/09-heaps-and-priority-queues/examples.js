'use strict';
// Heaps and Priority Queues: runnable examples for lesson.md. Run with:  node examples.js
// Every claim is checked with an assertion; a false claim stops the program with an AssertionError.
const assert = require('node:assert/strict');

let swapCount = 0; // counts every swap so section 4 can compare two ways of building a heap
function swap(items, i, j) { swapCount += 1; const saved = items[i]; items[i] = items[j]; items[j] = saved; }

// 1. A complete binary tree lives in an array. Family members are found with arithmetic.
const parentOf = (index) => Math.floor((index - 1) / 2);
const leftChildOf = (index) => 2 * index + 1;

function isMinHeap(items) {
  for (let index = 1; index < items.length; index += 1) {
    if (items[index] < items[parentOf(index)]) return false; // a child above its parent breaks the rule
  }
  return true;
}

console.log('1. Index formulas: parent of 4 is', parentOf(4), '| left child of 2 is', leftChildOf(2));
assert.equal(parentOf(4), 1);
assert.equal(leftChildOf(2), 5);
assert.equal(isMinHeap([2, 5, 3, 9, 6, 8]), true);
assert.equal(isMinHeap([2, 5, 3, 1, 6, 8]), false); // 1 sits below its parent 5
assert.equal(isMinHeap([1, 5, 3]), true); // siblings need no order: a heap is not sorted

// 2. The heap class. compare(a, b) < 0 means "a belongs above b" (the same rule as sort comparators).
class Heap {
  constructor(compare = (a, b) => a - b) { this.items = []; this.compare = compare; }
  size() { return this.items.length; }
  isEmpty() { return this.items.length === 0; }
  peek() { return this.items[0]; }
  push(value) {
    this.items.push(value); // keep the shape complete: add at the end...
    this.siftUp(this.items.length - 1); // ...then repair the order upwards
  }
  pop() {
    if (this.items.length === 0) return undefined;
    const top = this.items[0];
    const last = this.items.pop(); // keep the shape complete: remove from the end...
    if (this.items.length > 0) { this.items[0] = last; this.siftDown(0); } // ...then repair downwards
    return top;
  }
  siftUp(index) {
    let child = index;
    while (child > 0) {
      const parent = parentOf(child);
      if (this.compare(this.items[child], this.items[parent]) >= 0) break;
      swap(this.items, child, parent);
      child = parent;
    }
  }
  siftDown(index) {
    let parent = index;
    while (leftChildOf(parent) < this.items.length) {
      const left = leftChildOf(parent);
      let better = left; // the child that would sit higher in the heap
      if (left + 1 < this.items.length && this.compare(this.items[left + 1], this.items[left]) < 0) better = left + 1;
      if (this.compare(this.items[better], this.items[parent]) >= 0) break;
      swap(this.items, parent, better);
      parent = better;
    }
  }
}

console.log('\n2. Push and pop on a min-heap');
const minHeap = new Heap();
for (const number of [5, 3, 8, 1, 9, 2]) {
  minHeap.push(number);
  console.log('push', number, '->', minHeap.items.join(' '));
}
assert.deepEqual(minHeap.items, [1, 3, 2, 5, 9, 8]);
const popped = [];
while (!minHeap.isEmpty()) popped.push(minHeap.pop());
console.log('pops:', popped.join(' '));
assert.deepEqual(popped, [1, 2, 3, 5, 8, 9]); // always the smallest left, so the output is sorted
assert.equal(minHeap.pop(), undefined); // empty: undefined, not a crash

// 3. A comparator turns the same class into a max-heap, or a priority queue of objects.
console.log('\n3. Comparators');
const maxHeap = new Heap((a, b) => b - a);
for (const number of [4, 9, 1, 7]) maxHeap.push(number);
console.log('max-heap array:', maxHeap.items.join(' '), '| top', maxHeap.peek());
assert.deepEqual(maxHeap.items, [9, 7, 1, 4]);

class PriorityQueue {
  constructor() {
    // Lower priority number = more urgent. Equal priorities leave in arrival order.
    this.heap = new Heap((a, b) => (a.priority !== b.priority ? a.priority - b.priority : a.order - b.order));
    this.nextOrder = 0;
  }
  enqueue(item, priority) { this.heap.push({ item, priority, order: this.nextOrder }); this.nextOrder += 1; }
  dequeue() { const entry = this.heap.pop(); return entry === undefined ? undefined : entry.item; }
}
const waiting = new PriorityQueue();
waiting.enqueue('sprained ankle', 3);
waiting.enqueue('chest pain', 1);
waiting.enqueue('mild fever', 3);
waiting.enqueue('broken arm', 2);
waiting.enqueue('cardiac arrest', 1);
const served = [];
while (!waiting.heap.isEmpty()) served.push(waiting.dequeue());
console.log(served.join(', '));
assert.deepEqual(served, ['chest pain', 'cardiac arrest', 'broken arm', 'sprained ankle', 'mild fever']);

// 4. Heapify (bottom-up) and heap sort, in place on a plain array.
function siftDownMax(items, start, end) { // only the first `end` slots belong to the heap
  let parent = start;
  while (2 * parent + 1 < end) {
    let bigger = 2 * parent + 1;
    if (bigger + 1 < end && items[bigger + 1] > items[bigger]) bigger += 1;
    if (items[bigger] <= items[parent]) break;
    swap(items, parent, bigger);
    parent = bigger;
  }
}
function heapifyMax(items) {
  for (let index = Math.floor(items.length / 2) - 1; index >= 0; index -= 1) siftDownMax(items, index, items.length);
  return items;
}
function heapSort(items) {
  heapifyMax(items);
  for (let end = items.length - 1; end > 0; end -= 1) {
    swap(items, 0, end); // the biggest goes to its final slot
    siftDownMax(items, 0, end); // the heap is now one slot smaller
  }
  return items;
}
console.log('\n4. Heapify and heap sort');
console.log(heapifyMax([4, 10, 3, 5, 1, 8]).join(' '), '->', heapSort([4, 10, 3, 5, 1, 8]).join(' '));
assert.deepEqual(heapifyMax([4, 10, 3, 5, 1, 8]), [10, 5, 8, 4, 1, 3]);
assert.deepEqual(heapSort([4, 10, 3, 5, 1, 8]), [1, 3, 4, 5, 8, 10]);
assert.deepEqual(heapSort([]), []);

const ascending = [];
for (let number = 1; number <= 100; number += 1) ascending.push(number);
const byPushing = new Heap((a, b) => b - a); // a max-heap fed 1, 2, 3, ...: every push climbs to the top
swapCount = 0;
for (const number of ascending) byPushing.push(number);
const pushSwaps = swapCount;
swapCount = 0;
heapifyMax(ascending);
console.log('swaps to build a 100-item max-heap: pushes', pushSwaps, '| heapify', swapCount);
assert.ok(swapCount < 100 && pushSwaps > 400);

// 5. Patterns: the k-th largest with a small min-heap, and a running median with two heaps.
function kthLargest(numbers, k) {
  const keep = new Heap(); // holds the k largest seen so far; its top is the smallest of them
  for (const number of numbers) {
    keep.push(number);
    if (keep.size() > k) keep.pop();
  }
  return keep.peek();
}
const lower = new Heap((a, b) => b - a); // lower half: a max-heap
const upper = new Heap(); // upper half: a min-heap
function addToMedian(number) {
  if (lower.isEmpty() || number <= lower.peek()) lower.push(number); else upper.push(number);
  if (lower.size() > upper.size() + 1) upper.push(lower.pop());
  else if (upper.size() > lower.size()) lower.push(upper.pop());
  return lower.size() > upper.size() ? lower.peek() : (lower.peek() + upper.peek()) / 2;
}
console.log('\n5. Patterns');
console.log('3rd largest:', kthLargest([7, 2, 9, 4, 10, 6], 3));
assert.equal(kthLargest([7, 2, 9, 4, 10, 6], 3), 7);
const medians = [5, 15, 1, 3, 8].map(addToMedian);
console.log('running medians:', medians.join(' '));
assert.deepEqual(medians, [5, 10, 5, 4, 5]);

console.log('\nall examples passed');
