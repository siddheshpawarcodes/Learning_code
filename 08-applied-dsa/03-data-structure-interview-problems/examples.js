// Runnable examples for "Mixed Data Structure Interview Problems".
// Run with: node examples.js
const assert = require('node:assert/strict');

// Example 1: MinStack. A second stack remembers the minimum at every depth.
class MinStack {
  constructor() {
    this.items = [];
    this.minimums = []; // minimums[i] = smallest value among items[0..i]
  }
  push(value) {
    const top = this.minimums.length - 1;
    const smallest = top < 0 ? value : Math.min(value, this.minimums[top]);
    this.items.push(value);
    this.minimums.push(smallest);
  }
  pop() {
    this.minimums.pop();
    return this.items.pop();
  }
  min() {
    return this.minimums[this.minimums.length - 1];
  }
}

const stack = new MinStack();
[5, 3, 7, 3, 9].forEach((value) => stack.push(value));
const before = stack.min();
for (let i = 0; i < 3; i++) stack.pop();
console.log('Example 1:', before, stack.min());
assert.equal(before, 3);
assert.equal(stack.min(), 3);

// Example 2: LRU cache = hash map (find fast) + doubly linked list (reorder fast).
class CacheNode {
  constructor(key, value) {
    this.key = key;
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

class LRUCache {
  constructor(capacity) {
    this.capacity = capacity;
    this.nodes = new Map();
    this.head = new CacheNode(null, null); // sentinel: most recent side
    this.tail = new CacheNode(null, null); // sentinel: least recent side
    this.head.next = this.tail;
    this.tail.prev = this.head;
  }
  unlink(node) {
    node.prev.next = node.next;
    node.next.prev = node.prev;
  }
  addFront(node) {
    node.next = this.head.next;
    node.prev = this.head;
    this.head.next.prev = node;
    this.head.next = node;
  }
  get(key) {
    if (!this.nodes.has(key)) return -1;
    const node = this.nodes.get(key);
    this.unlink(node);
    this.addFront(node);
    return node.value;
  }
  put(key, value) {
    if (this.nodes.has(key)) {
      const node = this.nodes.get(key);
      node.value = value;
      this.unlink(node);
      this.addFront(node);
      return;
    }
    if (this.nodes.size === this.capacity) {
      const oldest = this.tail.prev;
      this.unlink(oldest);
      this.nodes.delete(oldest.key);
    }
    const fresh = new CacheNode(key, value);
    this.nodes.set(key, fresh);
    this.addFront(fresh);
  }
}

const cache = new LRUCache(2);
cache.put('a', 1);
cache.put('b', 2);
cache.get('a'); // 'a' is now the most recent, so 'b' is the oldest
cache.put('c', 3); // evicts 'b'
console.log('Example 2:', cache.get('b'), cache.get('a'), cache.get('c'));
assert.equal(cache.get('b'), -1);
assert.equal(cache.get('a'), 1);

// Example 3: top k frequent = hash map (count) + small min-heap (keep k best).
class MinHeap {
  constructor(isBefore) {
    this.items = [];
    this.isBefore = isBefore; // isBefore(a, b) is true when a belongs closer to the top
  }
  size() {
    return this.items.length;
  }
  push(value) {
    this.items.push(value);
    let child = this.items.length - 1;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (!this.isBefore(this.items[child], this.items[parent])) break;
      [this.items[child], this.items[parent]] = [this.items[parent], this.items[child]];
      child = parent;
    }
  }
  pop() {
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      let parent = 0;
      while (true) {
        let best = parent;
        const left = 2 * parent + 1;
        const right = left + 1;
        if (left < this.items.length && this.isBefore(this.items[left], this.items[best])) best = left;
        if (right < this.items.length && this.isBefore(this.items[right], this.items[best])) best = right;
        if (best === parent) break;
        [this.items[parent], this.items[best]] = [this.items[best], this.items[parent]];
        parent = best;
      }
    }
    return top;
  }
}

function topKFrequent(words, k) {
  const counts = new Map();
  for (const word of words) counts.set(word, (counts.get(word) || 0) + 1);
  const weakestFirst = new MinHeap((a, b) => a[1] < b[1] || (a[1] === b[1] && a[0] > b[0]));
  for (const entry of counts) {
    weakestFirst.push(entry);
    if (weakestFirst.size() > k) weakestFirst.pop(); // drop the weakest of k + 1
  }
  const result = [];
  while (weakestFirst.size() > 0) result.push(weakestFirst.pop()[0]);
  return result.reverse();
}

const words = ['tea', 'cake', 'tea', 'jam', 'cake', 'tea', 'fig'];
console.log('Example 3:', topKFrequent(words, 2).join(' '));
assert.deepEqual(topKFrequent(words, 2), ['tea', 'cake']);
assert.deepEqual(topKFrequent([], 3), []);

// Example 4: graph modelling. Courses are vertices, "a before b" is an edge.
function canFinish(courseCount, prerequisites) {
  const leadsTo = Array.from({ length: courseCount }, () => []);
  const waitingFor = new Array(courseCount).fill(0);
  for (const [course, before] of prerequisites) {
    leadsTo[before].push(course);
    waitingFor[course] += 1;
  }
  const ready = [];
  for (let course = 0; course < courseCount; course++) {
    if (waitingFor[course] === 0) ready.push(course);
  }
  let finished = 0;
  for (let i = 0; i < ready.length; i++) { // the array grows while we walk it
    finished += 1;
    for (const next of leadsTo[ready[i]]) {
      waitingFor[next] -= 1;
      if (waitingFor[next] === 0) ready.push(next);
    }
  }
  return finished === courseCount;
}

console.log('Example 4:', canFinish(3, [[1, 0], [2, 1]]), canFinish(2, [[1, 0], [0, 1]]));
assert.equal(canFinish(3, [[1, 0], [2, 1]]), true);
assert.equal(canFinish(2, [[1, 0], [0, 1]]), false);
console.log('All examples passed');
