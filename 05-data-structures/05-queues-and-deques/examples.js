'use strict';

// Queues and Deques: runnable examples for lesson.md. Run with:  node examples.js
// Every claim is checked with an assertion; a false claim stops the program with an AssertionError.

const assert = require('node:assert/strict');

// 1. Array queues. The FRONT leaves, the BACK joins. (One-line methods keep this file short.)
class ShiftQueue {
  constructor() { this.items = []; }
  enqueue(value) { this.items.push(value); }
  dequeue() { return this.items.shift(); } // undefined when empty; slides every other item left
  front() { return this.items[0]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
}

class HeadQueue {
  constructor() { this.items = []; this.head = 0; } // the front item is items[head]
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.isEmpty()) return undefined;
    const value = this.items[this.head];
    this.head += 1; // move a number instead of sliding items
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
}

console.log('1. Array queues');
const line = new ShiftQueue();
line.enqueue('Ana'); line.enqueue('Ben'); line.enqueue('Cy');
console.log(line.front(), line.size(), line.dequeue(), line.dequeue(), line.size());
assert.equal(line.dequeue(), 'Cy');
assert.equal(line.dequeue(), undefined); // empty: undefined, not a crash

const headLine = new HeadQueue();
headLine.enqueue('Ana'); headLine.enqueue('Ben'); headLine.enqueue('Cy');
headLine.dequeue(); headLine.dequeue();
console.log('size', headLine.size(), 'slots used', headLine.items.length, 'head', headLine.head);
assert.equal(headLine.front(), 'Cy');
assert.equal(headLine.items.length, 3); // dequeued slots still occupy memory

// 2. A linked queue: head is the FRONT, tail is the BACK.
class ListNode {
  constructor(value, next = null) { this.value = value; this.next = next; }
}

class LinkedQueue {
  constructor() { this.head = null; this.tail = null; this.count = 0; }
  enqueue(value) {
    const node = new ListNode(value);
    if (this.tail === null) this.head = node; // the first item is both front and back
    else this.tail.next = node; // link the old back to the newcomer
    this.tail = node;
    this.count += 1;
  }
  dequeue() {
    if (this.head === null) return undefined;
    const removed = this.head;
    this.head = removed.next;
    if (this.head === null) this.tail = null; // emptied: the back must be forgotten too
    this.count -= 1;
    return removed.value;
  }
  front() { return this.head === null ? undefined : this.head.value; }
  back() { return this.tail === null ? undefined : this.tail.value; }
  isEmpty() { return this.head === null; }
  size() { return this.count; }
  toArray() {
    const values = [];
    for (let node = this.head; node !== null; node = node.next) values.push(node.value);
    return values;
  }
}

console.log('2. Linked queue');
const jobs = new LinkedQueue();
for (const job of ['report', 'photo', 'invoice']) jobs.enqueue(job);
console.log(jobs.toArray().join(' < '), '| front', jobs.front(), '| back', jobs.back());
assert.deepEqual(jobs.toArray(), ['report', 'photo', 'invoice']);
jobs.dequeue(); jobs.dequeue(); jobs.dequeue();
assert.equal(jobs.tail, null); // forgetting this is the classic bug
jobs.enqueue('again');
assert.deepEqual(jobs.toArray(), ['again']);
assert.equal(jobs.back(), 'again');

// 3. A circular queue: fixed slots, a head index, a count, and % to wrap around.
class CircularQueue {
  constructor(capacity) { this.slots = new Array(capacity).fill(undefined); this.head = 0; this.count = 0; }
  isFull() { return this.count === this.slots.length; }
  isEmpty() { return this.count === 0; }
  enqueue(value) {
    if (this.isFull()) return false;
    this.slots[(this.head + this.count) % this.slots.length] = value;
    this.count += 1;
    return true;
  }
  dequeue() {
    if (this.isEmpty()) return undefined;
    const value = this.slots[this.head];
    this.slots[this.head] = undefined;
    this.head = (this.head + 1) % this.slots.length; // the next slot, wrapping past the end
    this.count -= 1;
    return value;
  }
  front() { return this.isEmpty() ? undefined : this.slots[this.head]; }
}

console.log('3. Circular queue');
const ring = new CircularQueue(3);
for (const letter of ['a', 'b', 'c']) ring.enqueue(letter);
console.log('fourth enqueue:', ring.enqueue('d'));
assert.equal(ring.enqueue('d'), false); // full: refused
assert.equal(ring.dequeue(), 'a');
assert.equal(ring.enqueue('d'), true); // the freed slot 0 is reused
console.log('slots', ring.slots.join(','), 'head', ring.head, 'front', ring.front());
assert.deepEqual(ring.slots, ['d', 'b', 'c']);
assert.equal(ring.head, 1);

// 4. A deque (double-ended queue) from a doubly linked list.
class DequeNode {
  constructor(value) { this.value = value; this.prev = null; this.next = null; }
}

class LinkedDeque {
  constructor() { this.head = null; this.tail = null; this.count = 0; }
  addFront(value) {
    const node = new DequeNode(value);
    node.next = this.head;
    if (this.head === null) this.tail = node; else this.head.prev = node;
    this.head = node;
    this.count += 1;
  }
  addBack(value) {
    const node = new DequeNode(value);
    node.prev = this.tail;
    if (this.tail === null) this.head = node; else this.tail.next = node;
    this.tail = node;
    this.count += 1;
  }
  removeFront() {
    if (this.head === null) return undefined;
    const removed = this.head;
    this.head = removed.next;
    if (this.head === null) this.tail = null; else this.head.prev = null;
    this.count -= 1;
    return removed.value;
  }
  removeBack() {
    if (this.tail === null) return undefined;
    const removed = this.tail;
    this.tail = removed.prev;
    if (this.tail === null) this.head = null; else this.tail.next = null;
    this.count -= 1;
    return removed.value;
  }
  peekFront() { return this.head === null ? undefined : this.head.value; }
  peekBack() { return this.tail === null ? undefined : this.tail.value; }
  size() { return this.count; }
}

console.log('4. Deque');
const deque = new LinkedDeque();
deque.addBack('B'); deque.addBack('C'); deque.addFront('A'); deque.addBack('D');
console.log(deque.peekFront(), deque.peekBack(), deque.size());
assert.equal(deque.removeFront(), 'A'); // used like a queue: leave at the front
assert.equal(deque.removeBack(), 'D'); // used like a stack: leave where it joined
assert.equal(deque.removeBack(), 'C');
assert.equal(deque.removeBack(), 'B');
assert.equal(deque.removeBack(), undefined);

// 5. A queue built from two stacks (arrays used with push and pop only).
class TwoStackQueue {
  constructor() { this.inbox = []; this.outbox = []; this.moves = 0; }
  enqueue(value) { this.inbox.push(value); }
  refill() { // refill the outbox only when it is empty, or the order breaks
    if (this.outbox.length === 0) {
      while (this.inbox.length > 0) {
        this.outbox.push(this.inbox.pop());
        this.moves += 1;
      }
    }
  }
  dequeue() { this.refill(); return this.outbox.pop(); }
  front() { this.refill(); return this.outbox[this.outbox.length - 1]; }
}

console.log('5. Queue from two stacks');
const twin = new TwoStackQueue();
twin.enqueue(1); twin.enqueue(2); twin.enqueue(3);
console.log(twin.dequeue(), twin.dequeue()); // 1 2: first in, first out
twin.enqueue(4);
console.log(twin.dequeue(), twin.dequeue(), 'moves:', twin.moves);
assert.equal(twin.dequeue(), undefined);
assert.equal(twin.moves, 4); // every item moved between the stacks exactly once

// 6. Hot potato: dequeue then enqueue is "go to the back of the line".
function hotPotato(names, passes) {
  const circle = new HeadQueue();
  for (const name of names) circle.enqueue(name);
  while (circle.size() > 1) {
    for (let pass = 0; pass < passes; pass += 1) circle.enqueue(circle.dequeue());
    circle.dequeue(); // whoever holds the potato is out
  }
  return circle.front();
}

console.log('6. Hot potato:', hotPotato(['Ana', 'Ben', 'Cy', 'Di'], 2));
assert.equal(hotPotato(['Ana', 'Ben', 'Cy', 'Di'], 2), 'Ana');
assert.equal(hotPotato(['solo'], 5), 'solo');
console.log('All examples passed');
