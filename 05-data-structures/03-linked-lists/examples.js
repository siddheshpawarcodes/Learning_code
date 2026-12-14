'use strict';

// Linked Lists: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If a claim were false,
// the program would stop with an AssertionError instead of printing "all examples passed".

const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n=== ' + title + ' ===');
}

// ---------------------------------------------------------------------------
// The building block: one node (one carriage of the train).
// ---------------------------------------------------------------------------

class ListNode {
  constructor(value, next = null) {
    this.value = value; // the data this node carries
    this.next = next; // a reference (arrow) to the next node, or null at the end
  }
}

// Test helpers used all through the lesson and the problems.
function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node; // the very first node becomes the head
    } else {
      tail.next = node; // later nodes are chained after the current tail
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

// ---------------------------------------------------------------------------
// 1. Three nodes linked by hand, then walked.
// ---------------------------------------------------------------------------

heading('1. Nodes linked by hand');

const bread = new ListNode('bread');
const milk = new ListNode('milk');
const eggs = new ListNode('eggs');
bread.next = milk;
milk.next = eggs;

let walker = bread;
while (walker !== null) {
  console.log('visiting', walker.value);
  walker = walker.next;
}
assert.equal(bread.next, milk); // "next" holds the very same object, not a copy
assert.equal(bread.next.next.value, 'eggs');
assert.equal(eggs.next, null);
assert.deepEqual(listToArray(bread), ['bread', 'milk', 'eggs']);

// ---------------------------------------------------------------------------
// 2. A singly linked list class with head, tail and size.
// ---------------------------------------------------------------------------

class SinglyLinkedList {
  constructor() {
    this.head = null;
    this.tail = null;
    this.size = 0;
  }

  prepend(value) {
    const node = new ListNode(value, this.head); // new node points at the old first node
    this.head = node;
    if (this.tail === null) {
      this.tail = node; // the list was empty, so the new node is also the last node
    }
    this.size += 1;
  }

  append(value) {
    const node = new ListNode(value);
    if (this.tail === null) {
      this.head = node;
      this.tail = node;
    } else {
      this.tail.next = node; // old last node points at the new one
      this.tail = node;
    }
    this.size += 1;
  }

  // Insert so that the new value ends up at position `index` (0 = front, size = back).
  insertAt(index, value) {
    if (index < 0 || index > this.size) {
      throw new RangeError('index ' + index + ' is outside 0..' + this.size);
    }
    if (index === 0) {
      this.prepend(value);
      return;
    }
    if (index === this.size) {
      this.append(value);
      return;
    }
    let before = this.head;
    for (let step = 0; step < index - 1; step += 1) {
      before = before.next; // stop on the node just before the gap
    }
    before.next = new ListNode(value, before.next); // new node first points forward
    this.size += 1;
  }

  removeFirst() {
    if (this.head === null) {
      return undefined;
    }
    const removed = this.head;
    this.head = removed.next;
    if (this.head === null) {
      this.tail = null; // the list became empty
    }
    this.size -= 1;
    return removed.value;
  }

  removeLast() {
    if (this.head === null) {
      return undefined;
    }
    if (this.head === this.tail) {
      return this.removeFirst(); // only one node: same as removing the first
    }
    let beforeLast = this.head;
    while (beforeLast.next !== this.tail) {
      beforeLast = beforeLast.next; // a singly list must walk to find the node before the tail
    }
    const removedValue = this.tail.value;
    beforeLast.next = null;
    this.tail = beforeLast;
    this.size -= 1;
    return removedValue;
  }

  // Remove the first node holding `target`. Returns true if something was removed.
  removeValue(target) {
    if (this.head === null) {
      return false;
    }
    if (this.head.value === target) {
      this.removeFirst();
      return true;
    }
    let before = this.head;
    while (before.next !== null && before.next.value !== target) {
      before = before.next;
    }
    if (before.next === null) {
      return false; // walked off the end: the value is not in the list
    }
    const removed = before.next;
    before.next = removed.next; // bypass the removed node
    if (removed === this.tail) {
      this.tail = before;
    }
    this.size -= 1;
    return true;
  }

  indexOf(target) {
    let current = this.head;
    let index = 0;
    while (current !== null) {
      if (current.value === target) {
        return index;
      }
      current = current.next;
      index += 1;
    }
    return -1;
  }

  contains(target) {
    return this.indexOf(target) !== -1;
  }

  reverse() {
    let previous = null;
    let current = this.head;
    this.tail = this.head; // the old first node becomes the last node
    while (current !== null) {
      const nextNode = current.next; // remember the rest before cutting the arrow
      current.next = previous; // turn the arrow around
      previous = current;
      current = nextNode;
    }
    this.head = previous;
  }

  toArray() {
    return listToArray(this.head);
  }
}

heading('2. The SinglyLinkedList class');

const trip = new SinglyLinkedList();
trip.append('B');
trip.append('C');
trip.prepend('A');
trip.append('E');
trip.insertAt(3, 'D');
console.log('after building:', trip.toArray().join(' -> '), '| size', trip.size);
assert.deepEqual(trip.toArray(), ['A', 'B', 'C', 'D', 'E']);
assert.equal(trip.size, 5);
assert.equal(trip.tail.value, 'E');

assert.equal(trip.removeFirst(), 'A');
assert.equal(trip.removeLast(), 'E');
assert.equal(trip.tail.value, 'D'); // the tail pointer moved back
assert.equal(trip.removeValue('C'), true);
assert.equal(trip.removeValue('Z'), false); // missing value: nothing changes
console.log('after removals: ', trip.toArray().join(' -> '), '| size', trip.size);
assert.deepEqual(trip.toArray(), ['B', 'D']);
assert.equal(trip.indexOf('D'), 1);
assert.equal(trip.contains('Q'), false);

trip.reverse();
console.log('after reverse:  ', trip.toArray().join(' -> '));
assert.deepEqual(trip.toArray(), ['D', 'B']);
assert.equal(trip.head.value, 'D');
assert.equal(trip.tail.value, 'B');

// Edge cases: empty list and one node.
const empty = new SinglyLinkedList();
assert.equal(empty.removeFirst(), undefined);
assert.equal(empty.removeLast(), undefined);
assert.equal(empty.removeValue(1), false);
empty.reverse();
assert.deepEqual(empty.toArray(), []);
const single = new SinglyLinkedList();
single.append(99);
assert.equal(single.removeLast(), 99);
assert.equal(single.head, null);
assert.equal(single.tail, null);
assert.throws(() => single.insertAt(2, 'x'), RangeError);

// ---------------------------------------------------------------------------
// 3. The "function style": functions that take the head and return the new head.
// ---------------------------------------------------------------------------

function deleteFirstMatch(head, target) {
  if (head === null) {
    return null; // empty list
  }
  if (head.value === target) {
    return head.next; // the head itself is removed: the second node becomes the head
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

heading('3. Function style: delete the first match');

let numbers = arrayToList([4, 7, 7, 9]);
numbers = deleteFirstMatch(numbers, 4); // removes the head, so we MUST use the returned head
assert.deepEqual(listToArray(numbers), [7, 7, 9]);
numbers = deleteFirstMatch(numbers, 7);
assert.deepEqual(listToArray(numbers), [7, 9]);
numbers = deleteFirstMatch(numbers, 100); // missing: unchanged
assert.deepEqual(listToArray(numbers), [7, 9]);
assert.equal(deleteFirstMatch(null, 1), null);
assert.equal(deleteFirstMatch(arrayToList([5]), 5), null);
console.log('delete 4, then 7, then 100:', listToArray(numbers));

// ---------------------------------------------------------------------------
// 4. Reversing by turning every arrow around.
// ---------------------------------------------------------------------------

function reverseList(head) {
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

heading('4. Reverse');

const original = arrayToList([1, 2, 3, 4]);
const reversed = reverseList(original);
console.log('reversed:', listToArray(reversed));
assert.deepEqual(listToArray(reversed), [4, 3, 2, 1]);
assert.equal(original.next, null); // the old head is now the last node
assert.equal(reverseList(null), null);
assert.deepEqual(listToArray(reverseList(arrayToList([8]))), [8]);

// ---------------------------------------------------------------------------
// 5. The dummy head (sentinel) technique.
// ---------------------------------------------------------------------------

function removeAllMatches(head, target) {
  const dummy = new ListNode(null, head); // a fake first node that holds no real data
  let previous = dummy;
  while (previous.next !== null) {
    if (previous.next.value === target) {
      previous.next = previous.next.next; // bypass; stay on `previous` and look again
    } else {
      previous = previous.next;
    }
  }
  return dummy.next; // the real head, even if the old head was removed
}

heading('5. Dummy head');

assert.deepEqual(listToArray(removeAllMatches(arrayToList([2, 2, 5, 2, 8, 2]), 2)), [5, 8]);
assert.equal(removeAllMatches(arrayToList([2, 2, 2]), 2), null);
assert.equal(removeAllMatches(null, 2), null);
assert.deepEqual(listToArray(removeAllMatches(arrayToList([1, 3]), 9)), [1, 3]);
console.log('removed every 2:', listToArray(removeAllMatches(arrayToList([2, 2, 5, 2, 8, 2]), 2)));

// ---------------------------------------------------------------------------
// 6. A doubly linked list: every node also remembers the node before it.
// ---------------------------------------------------------------------------

class DoublyNode {
  constructor(value) {
    this.value = value;
    this.prev = null; // arrow to the previous node
    this.next = null; // arrow to the next node
  }
}

class DoublyLinkedList {
  constructor() {
    this.head = null;
    this.tail = null;
    this.size = 0;
  }

  append(value) {
    const node = new DoublyNode(value);
    if (this.tail === null) {
      this.head = node;
      this.tail = node;
    } else {
      node.prev = this.tail; // new node points back at the old last node
      this.tail.next = node; // old last node points forward at the new one
      this.tail = node;
    }
    this.size += 1;
    return node;
  }

  prepend(value) {
    const node = new DoublyNode(value);
    if (this.head === null) {
      this.head = node;
      this.tail = node;
    } else {
      node.next = this.head;
      this.head.prev = node;
      this.head = node;
    }
    this.size += 1;
    return node;
  }

  // Remove a node you already hold. No walking is needed: the node knows both neighbours.
  removeNode(node) {
    if (node.prev === null) {
      this.head = node.next; // removing the first node
    } else {
      node.prev.next = node.next;
    }
    if (node.next === null) {
      this.tail = node.prev; // removing the last node
    } else {
      node.next.prev = node.prev;
    }
    node.prev = null; // cut the removed node loose so it keeps no stale arrows
    node.next = null;
    this.size -= 1;
  }

  toArray() {
    const values = [];
    for (let current = this.head; current !== null; current = current.next) {
      values.push(current.value);
    }
    return values;
  }

  toArrayBackwards() {
    const values = [];
    for (let current = this.tail; current !== null; current = current.prev) {
      values.push(current.value);
    }
    return values;
  }
}

heading('6. Doubly linked list');

const songs = new DoublyLinkedList();
songs.append('song 2');
const middleSong = songs.append('song 3');
songs.append('song 4');
songs.prepend('song 1');
console.log('forwards: ', songs.toArray());
console.log('backwards:', songs.toArrayBackwards());
assert.deepEqual(songs.toArray(), ['song 1', 'song 2', 'song 3', 'song 4']);
assert.deepEqual(songs.toArrayBackwards(), ['song 4', 'song 3', 'song 2', 'song 1']);

songs.removeNode(middleSong); // O(1): no search needed because we hold the node
assert.deepEqual(songs.toArray(), ['song 1', 'song 2', 'song 4']);
assert.deepEqual(songs.toArrayBackwards(), ['song 4', 'song 2', 'song 1']);
songs.removeNode(songs.head);
songs.removeNode(songs.tail);
assert.deepEqual(songs.toArray(), ['song 2']);
songs.removeNode(songs.head);
assert.equal(songs.head, null);
assert.equal(songs.tail, null);
assert.equal(songs.size, 0);

// ---------------------------------------------------------------------------
// 7. Counting the work: inserting at the front of an array versus a list.
// ---------------------------------------------------------------------------

function countFrontInsertWork(count) {
  // Array version: to put a value at index 0 every existing value must slide one slot right.
  const slots = [];
  let arrayMoves = 0;
  for (let value = 1; value <= count; value += 1) {
    for (let index = slots.length; index > 0; index -= 1) {
      slots[index] = slots[index - 1]; // one slide
      arrayMoves += 1;
    }
    slots[0] = value;
  }

  // List version: each insert creates one node and changes one head reference.
  let head = null;
  let listWrites = 0;
  for (let value = 1; value <= count; value += 1) {
    head = new ListNode(value, head);
    listWrites += 1;
  }
  assert.deepEqual(slots, listToArray(head)); // both ended up holding the same sequence
  return { arrayMoves, listWrites };
}

heading('7. Counting the work');

const smallCost = countFrontInsertWork(10);
const largeCost = countFrontInsertWork(100);
console.log('10 inserts :', smallCost);
console.log('100 inserts:', largeCost);
assert.deepEqual(smallCost, { arrayMoves: 45, listWrites: 10 }); // 0+1+...+9
assert.deepEqual(largeCost, { arrayMoves: 4950, listWrites: 100 }); // 0+1+...+99

// ---------------------------------------------------------------------------
// 8. Two names, one list: assignment copies the arrow, not the nodes.
// ---------------------------------------------------------------------------

heading('8. Aliasing');

const original3 = arrayToList([1, 2, 3]);
const sameList = original3; // NOT a copy: both names point at the same first node
sameList.value = 100;
assert.equal(original3.value, 100);
assert.equal(original3 === sameList, true);

function copyList(head) {
  return arrayToList(listToArray(head)); // brand-new nodes holding the same values
}
const independent = copyList(original3);
independent.value = -1;
assert.equal(original3.value, 100); // the copy did not touch the original
assert.equal(independent === original3, false);
console.log('original:', listToArray(original3), 'copy:', listToArray(independent));

console.log('\nAll linked-list examples passed.');
