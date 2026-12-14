'use strict';

// Arrays and Dynamic Arrays: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion. If a claim were false,
// the program would stop with an AssertionError instead of printing "all examples passed".

const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n=== ' + title + ' ===');
}

// 1. Index arithmetic: where does slot `index` live?
heading('1. Index arithmetic');
function slotAddress(startAddress, slotSize, index) {
  return startAddress + index * slotSize; // one multiplication, one addition: O(1)
}
assert.equal(slotAddress(1000, 4, 0), 1000);
assert.equal(slotAddress(1000, 4, 3), 1012);
assert.equal(slotAddress(1000, 4, 3000000), 12001000); // the cost does not depend on the index
console.log('slot 3 starts at address', slotAddress(1000, 4, 3));

// 2. Why the new capacity is doubled: count the items copied while growing.
heading('2. Growth policies');
function totalCopies(pushes, grow) {
  let capacity = 1;
  let size = 0;
  let copies = 0;
  for (let push = 1; push <= pushes; push += 1) {
    if (size === capacity) {
      copies += size; // a resize copies every item that is stored right now
      capacity = grow(capacity);
    }
    size += 1;
  }
  return copies;
}
const plusOne = (capacity) => capacity + 1;
const doubling = (capacity) => capacity * 2;
assert.equal(totalCopies(10, plusOne), 45);
assert.equal(totalCopies(10, doubling), 15);
assert.equal(totalCopies(1000, plusOne), 499500);
assert.equal(totalCopies(1000, doubling), 1023); // always less than twice the number of pushes
for (const pushes of [10, 100, 1000]) {
  console.log(pushes + ' pushes: +1 copies ' + totalCopies(pushes, plusOne) + ', doubling copies ' + totalCopies(pushes, doubling));
}

// 3. The DynamicArray class: size, capacity, a storage block that we pretend cannot grow.
heading('3. DynamicArray');
class DynamicArray {
  constructor(capacity = 4) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index, limit) {
    if (!Number.isInteger(index) || index < 0 || index >= limit) {
      throw new RangeError('index ' + index + ' is outside 0..' + (limit - 1));
    }
  }

  get(index) {
    this.checkIndex(index, this.size);
    return this.storage[index];
  }

  set(index, value) {
    this.checkIndex(index, this.size);
    this.storage[index] = value;
  }

  resize(newCapacity) {
    if (newCapacity < this.size) {
      throw new RangeError('capacity ' + newCapacity + ' cannot hold ' + this.size + ' items');
    }
    const newStorage = new Array(newCapacity).fill(undefined);
    for (let index = 0; index < this.size; index += 1) {
      newStorage[index] = this.storage[index];
    }
    this.storage = newStorage;
    this.capacity = newCapacity;
  }

  growIfFull() {
    if (this.size === this.capacity) {
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2); // 0 * 2 would stay 0
    }
  }

  push(value) {
    this.growIfFull();
    this.storage[this.size] = value;
    this.size += 1;
  }

  pop() {
    if (this.size === 0) {
      return undefined;
    }
    const last = this.storage[this.size - 1];
    this.storage[this.size - 1] = undefined; // clear the vacated slot
    this.size -= 1;
    return last;
  }

  insertAt(index, value) {
    this.checkIndex(index, this.size + 1); // index === size means "append"
    this.growIfFull();
    for (let slot = this.size; slot > index; slot -= 1) {
      this.storage[slot] = this.storage[slot - 1]; // slide from the back
    }
    this.storage[index] = value;
    this.size += 1;
  }

  removeAt(index) {
    this.checkIndex(index, this.size);
    const removed = this.storage[index];
    for (let slot = index; slot < this.size - 1; slot += 1) {
      this.storage[slot] = this.storage[slot + 1]; // slide from the front
    }
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    return removed;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}
const list = new DynamicArray(1);
const capacities = [];
for (let item = 1; item <= 9; item += 1) {
  list.push(item * 10);
  capacities.push(list.capacity);
}
assert.deepEqual(capacities, [1, 2, 4, 4, 8, 8, 8, 8, 16]);
list.insertAt(0, 5);
list.insertAt(3, 25);
assert.deepEqual(list.toArray(), [5, 10, 20, 25, 30, 40, 50, 60, 70, 80, 90]);
assert.deepEqual([list.removeAt(0), list.removeAt(2), list.pop()], [5, 25, 90]);
assert.equal(list.size, 8);
assert.throws(() => list.get(8), RangeError); // slot 8 exists in storage but is not in use
assert.throws(() => list.insertAt(9, 'x'), RangeError); // only 0..size is a valid insert position
console.log('capacity after each push:', capacities.join(' '), '| now:', list.toArray().join(' '));

// 4. A circular buffer: the newest items overwrite the oldest, indexes wrap with %.
heading('4. RingBuffer');
class RingBuffer {
  constructor(capacity) {
    this.capacity = capacity;
    this.storage = new Array(capacity).fill(undefined);
    this.start = 0; // index of the oldest item
    this.size = 0;
  }

  add(value) {
    if (this.size < this.capacity) {
      this.storage[(this.start + this.size) % this.capacity] = value;
      this.size += 1;
    } else {
      this.storage[this.start] = value; // full: replace the oldest item
      this.start = (this.start + 1) % this.capacity;
    }
  }

  toArray() {
    const items = [];
    for (let offset = 0; offset < this.size; offset += 1) {
      items.push(this.storage[(this.start + offset) % this.capacity]);
    }
    return items;
  }
}
const recent = new RingBuffer(3);
for (let reading = 1; reading <= 5; reading += 1) {
  recent.add(reading);
}
assert.deepEqual(recent.storage, [4, 5, 3]); // physical order
assert.deepEqual(recent.toArray(), [3, 4, 5]); // logical order, oldest first
console.log('physical', recent.storage.join(' '), '| logical', recent.toArray().join(' '));

// 5. JavaScript's own arrays and typed arrays.
heading('5. Real JavaScript arrays');
const bytes = new Int8Array(3); // a true static array: fixed length, one number type
bytes[1] = 128; // too big for one signed byte: wraps around
bytes[5] = 9; // outside the fixed length: silently ignored
assert.equal(bytes.length, 3);
assert.equal(bytes[1], -128);
assert.equal(bytes[5], undefined);
const stretched = [];
stretched[4] = 'x'; // a normal JS array grows, and leaves empty gaps (holes)
assert.equal(stretched.length, 5);
assert.equal(2 in stretched, false);
console.log('Int8Array holds 128 as', bytes[1], '| a stretched array has length', stretched.length);

console.log('\nall examples passed');
