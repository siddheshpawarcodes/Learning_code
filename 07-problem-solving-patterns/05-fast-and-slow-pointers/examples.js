'use strict';

// Fast and Slow Pointers: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim in the lesson is checked with an assertion.

const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

// Builds a list from an array. cycleTo is the index the LAST node points back to (-1 means no loop).
function buildChain(values, cycleTo = -1) {
  const nodes = values.map((value) => new ListNode(value));
  for (let index = 0; index + 1 < nodes.length; index += 1) {
    nodes[index].next = nodes[index + 1];
  }
  if (cycleTo >= 0) {
    nodes[nodes.length - 1].next = nodes[cycleTo];
  }
  return nodes.length === 0 ? null : nodes[0];
}

function valueOf(node) {
  return node === null ? null : node.value;
}

// 1. Tortoise and hare: does the list loop back on itself?
function hasLoop(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next; // tortoise: one step
    fast = fast.next.next; // hare: two steps
    if (slow === fast) {
      return true; // the same NODE, not just equal values
    }
  }
  return false; // the hare fell off the end, so there is no loop
}

console.log('no loop:', hasLoop(buildChain([1, 2, 3, 4, 5])));
console.log('last node points back to index 2:', hasLoop(buildChain([1, 2, 3, 4, 5], 2)));
console.log('one node pointing at itself:', hasLoop(buildChain([7], 0)));
console.log('empty list:', hasLoop(null));
assert.equal(hasLoop(buildChain([1, 2, 3, 4, 5])), false);
assert.equal(hasLoop(buildChain([1, 2, 3, 4, 5], 2)), true);
assert.equal(hasLoop(buildChain([7], 0)), true);
assert.equal(hasLoop(null), false);
assert.equal(hasLoop(buildChain([4, 4, 4, 4])), false); // equal values are not a loop

// 2. The middle: when the hare reaches the end, the tortoise is halfway.
function middleNode(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  return slow; // for an even length this is the SECOND middle
}

function firstMiddleNode(head) {
  if (head === null) {
    return null;
  }
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  return slow; // for an even length this is the FIRST middle
}

for (const values of [[1, 2, 3, 4, 5], [1, 2, 3, 4], [9], []]) {
  const head = buildChain(values);
  console.log(`[${values.join(', ')}] -> second ${valueOf(middleNode(head))}, first ${valueOf(firstMiddleNode(head))}`);
}
assert.equal(middleNode(buildChain([1, 2, 3, 4, 5])).value, 3);
assert.equal(middleNode(buildChain([1, 2, 3, 4])).value, 3);
assert.equal(firstMiddleNode(buildChain([1, 2, 3, 4])).value, 2);
assert.equal(middleNode(null), null);

// 3. Where does the loop start, and how long is it?
function findLoop(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      // Phase 1 is over: they met somewhere inside the loop. Count one lap for the length.
      let length = 1;
      for (let walker = slow.next; walker !== slow; walker = walker.next) {
        length += 1;
      }
      // Phase 2: one pointer restarts at the head. Both now move ONE step at a time.
      let fromHead = head;
      let fromMeeting = slow;
      let leadIn = 0;
      while (fromHead !== fromMeeting) {
        fromHead = fromHead.next;
        fromMeeting = fromMeeting.next;
        leadIn += 1;
      }
      return { start: fromHead, leadIn, length };
    }
  }
  return null;
}

const looping = buildChain([10, 20, 30, 40, 50, 60, 70], 2);
const found = findLoop(looping);
console.log(`loop starts at ${found.start.value}, lead-in ${found.leadIn}, loop length ${found.length}`);
assert.equal(found.start.value, 30);
assert.equal(found.leadIn, 2);
assert.equal(found.length, 5);
assert.equal(findLoop(buildChain([1, 2, 3])), null);
assert.equal(findLoop(buildChain([1, 2, 3], 0)).start.value, 1); // the whole list is a ring

// 4. A number sequence is a list too: "next" is a rule instead of a pointer.
function digitSquareSum(number) {
  let total = 0;
  let rest = number;
  while (rest > 0) {
    const digit = rest % 10;
    total += digit * digit;
    rest = Math.floor(rest / 10);
  }
  return total;
}

function isHappy(number) {
  let slow = number;
  let fast = number;
  do {
    slow = digitSquareSum(slow);
    fast = digitSquareSum(digitSquareSum(fast));
  } while (slow !== fast);
  return slow === 1; // met at 1 means the sequence settled on 1; met elsewhere means a different loop
}

for (const number of [19, 2, 7, 1, 4]) {
  console.log(`${number} is happy: ${isHappy(number)}`);
}
assert.equal(isHappy(19), true);
assert.equal(isHappy(2), false);
assert.equal(isHappy(1), true);

// 5. A gap between the pointers: the nth node from the end in one pass.
function nthFromEnd(head, n) {
  let ahead = head;
  for (let step = 0; step < n; step += 1) {
    if (ahead === null) {
      return null; // the list is shorter than n
    }
    ahead = ahead.next;
  }
  let behind = head;
  while (ahead !== null) {
    ahead = ahead.next;
    behind = behind.next;
  }
  return behind;
}
assert.equal(nthFromEnd(buildChain([1, 2, 3, 4, 5]), 2).value, 4);
assert.equal(nthFromEnd(buildChain([1, 2, 3, 4, 5]), 5).value, 1);
assert.equal(nthFromEnd(buildChain([1, 2, 3, 4, 5]), 6), null);

console.log('\nAll fast-and-slow examples passed.');
