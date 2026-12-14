'use strict';

// Hashing, Hash Tables and Sets: runnable examples for lesson.md. Run with:  node examples.js
// Every claim is checked with an assertion; a false claim stops the program with an AssertionError.
// (One-line methods keep this file short. The lesson shows the same classes in full.)

const assert = require('node:assert/strict');

const PRIME = 1000003; // a big prime keeps every intermediate number small and exact
const MAX_LOAD = 0.75;

// 1. Hash functions: turn a key into a whole number (the hash code).
function charCodeSum(text) {
  let total = 0;
  for (let i = 0; i < text.length; i += 1) {
    total += text.charCodeAt(i);
  }
  return total;
}

function hashString(text) {
  let hash = 0;
  for (let i = 0; i < text.length; i += 1) {
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME; // every letter AND its position matter
  }
  return hash;
}

function hashNumber(number) {
  return Math.abs(number) % PRIME;
}

function hashKey(key) {
  if (typeof key === 'string') return hashString(key);
  if (Number.isInteger(key)) return hashNumber(key);
  throw new TypeError('keys must be strings or whole numbers');
}

console.log('1. Hash functions and bucket indexes');
assert.equal(charCodeSum('listen'), charCodeSum('silent')); // anagrams: same sum, always a collision
assert.notEqual(hashString('listen'), hashString('silent')); // position matters, so they differ
assert.equal(hashString('cat'), 98262);
assert.equal(hashString('cat'), hashString('cat')); // same key, same hash, every time
assert.equal(hashNumber(-42), hashNumber(42));
assert.equal(hashNumber(42) % 8, hashNumber(50) % 8); // 42 and 50 share bucket 2
console.log('cat ->', hashString('cat'), 'bucket', hashString('cat') % 8);

// 2. Separate chaining: each bucket is a small list of { key, value } entries.
function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]); // a NEW array each time; fill([]) would share one array
  }
  return buckets;
}

class HashMap {
  constructor(capacity = 8) { this.capacity = capacity; this.buckets = makeBuckets(capacity); this.size = 0; }
  indexFor(key) { return hashKey(key) % this.capacity; }
  has(key) { return this.findEntry(key) !== undefined; }

  findEntry(key) {
    for (const entry of this.buckets[this.indexFor(key)]) {
      if (entry.key === key) return entry; // same bucket is not enough: the key itself must match
    }
    return undefined;
  }

  get(key) {
    const entry = this.findEntry(key);
    return entry === undefined ? undefined : entry.value;
  }

  set(key, value) {
    const entry = this.findEntry(key);
    if (entry !== undefined) {
      entry.value = value;
      return;
    }
    this.buckets[this.indexFor(key)].push({ key, value });
    this.size += 1;
    if (this.size / this.capacity > MAX_LOAD) this.resize(this.capacity * 2);
  }

  delete(key) {
    const bucket = this.buckets[this.indexFor(key)];
    for (let i = 0; i < bucket.length; i += 1) {
      if (bucket[i].key === key) {
        bucket.splice(i, 1);
        this.size -= 1;
        return true;
      }
    }
    return false;
  }

  resize(newCapacity) {
    const oldBuckets = this.buckets;
    this.capacity = newCapacity;
    this.buckets = makeBuckets(newCapacity);
    for (const bucket of oldBuckets) {
      for (const entry of bucket) this.buckets[this.indexFor(entry.key)].push(entry); // rehash
    }
  }
}

console.log('2. Chaining and resizing');
const fruit = new HashMap();
for (const name of ['apple', 'plum', 'pear', 'fig', 'kiwi', 'lime']) fruit.set(name, name.length);
assert.equal(fruit.capacity, 8); // 6 / 8 = 0.75 is not above the limit
assert.deepEqual(fruit.buckets[3].map((entry) => entry.key), ['apple', 'plum']); // a collision
assert.equal(fruit.get('plum'), 4);
assert.equal(fruit.get('mango'), undefined);
fruit.set('mango', 5); // the 7th key: 7 / 8 is above 0.75
assert.equal(fruit.capacity, 16);
assert.equal(fruit.get('apple'), 5); // still found, because resize rehashed every entry
assert.equal(fruit.delete('fig'), true);
assert.equal(fruit.delete('fig'), false);
console.log('capacity', fruit.capacity, 'size', fruit.size);

// 3. Open addressing with linear probing: one array of slots, no lists.
const TOMBSTONE = { deleted: true }; // marks "an entry was here, keep walking"

class ProbingHashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.slots = new Array(capacity).fill(null); // null is a primitive, so fill is safe here
    this.size = 0; // live entries
    this.used = 0; // live entries + tombstones
  }

  findSlot(key) {
    let index = hashKey(key) % this.capacity;
    for (let probes = 0; probes < this.capacity; probes += 1) {
      const slot = this.slots[index];
      if (slot === null) return -1; // an empty slot ends the walk: the key was never placed beyond it
      if (slot !== TOMBSTONE && slot.key === key) return index;
      index = (index + 1) % this.capacity; // wrap around the end
    }
    return -1;
  }

  get(key) {
    const index = this.findSlot(key);
    return index === -1 ? undefined : this.slots[index].value;
  }

  set(key, value) {
    const found = this.findSlot(key);
    if (found !== -1) {
      this.slots[found].value = value;
      return;
    }
    if ((this.used + 1) / this.capacity > 0.5) this.resize(this.capacity * 2);
    this.place(key, value);
  }

  place(key, value) { // the key is known to be absent
    let index = hashKey(key) % this.capacity;
    while (this.slots[index] !== null && this.slots[index] !== TOMBSTONE) index = (index + 1) % this.capacity;
    if (this.slots[index] === null) this.used += 1; // a reused tombstone was already counted
    this.slots[index] = { key, value };
    this.size += 1;
  }

  delete(key) {
    const index = this.findSlot(key);
    if (index === -1) return false;
    this.slots[index] = TOMBSTONE; // never null: that would cut the walk for later keys
    this.size -= 1;
    return true;
  }

  resize(newCapacity) {
    const oldSlots = this.slots;
    this.capacity = newCapacity;
    this.slots = new Array(newCapacity).fill(null);
    this.size = 0;
    this.used = 0;
    for (const slot of oldSlots) {
      if (slot !== null && slot !== TOMBSTONE) this.place(slot.key, slot.value); // tombstones vanish
    }
  }
}

function slotKeys(table) {
  return table.slots.map((slot) => (slot === null ? '_' : slot === TOMBSTONE ? 'x' : slot.key)).join(' ');
}

console.log('3. Linear probing');
const probing = new ProbingHashMap();
probing.set(3, 'a');
probing.set(11, 'b'); // 11 % 8 = 3 is taken, so it moves to slot 4
probing.set(19, 'c'); // slots 3 and 4 are taken, so slot 5
assert.equal(slotKeys(probing), '_ _ _ 3 11 19 _ _');
probing.delete(11);
assert.equal(slotKeys(probing), '_ _ _ 3 x 19 _ _');
assert.equal(probing.get(19), 'c'); // the walk passes the tombstone and still finds 19
probing.set(27, 'd'); // 27 % 8 = 3: slot 4 holds a tombstone, which is reused
assert.equal(slotKeys(probing), '_ _ _ 3 27 19 _ _');
console.log(slotKeys(probing));

// 4. A set, a counter and a cache, all built on the HashMap above.
class HashSet {
  constructor() { this.map = new HashMap(); this.size = 0; }
  has(value) { return this.map.has(value); }
  add(value) { this.map.set(value, true); this.size = this.map.size; }

  delete(value) {
    const removed = this.map.delete(value);
    this.size = this.map.size;
    return removed;
  }
}

class Counter {
  constructor() { this.table = new HashMap(); }
  add(key) { this.table.set(key, (this.table.get(key) ?? 0) + 1); }
  countOf(key) { return this.table.get(key) ?? 0; }
}

class MemoCache {
  constructor(compute) { this.compute = compute; this.table = new HashMap(); this.hits = 0; this.misses = 0; }

  get(key) {
    if (this.table.has(key)) {
      this.hits += 1;
      return this.table.get(key);
    }
    this.misses += 1;
    const value = this.compute(key);
    this.table.set(key, value);
    return value;
  }
}

console.log('4. Set, counter and cache');
const seen = new HashSet();
for (const id of [4, 8, 4, 15, 8, 4]) seen.add(id);
assert.equal(seen.size, 3);
assert.equal(seen.has(15), true);
assert.equal(seen.has(16), false);
const letters = new Counter();
for (const letter of 'banana') letters.add(letter);
assert.equal(letters.countOf('a'), 3);
assert.equal(letters.countOf('z'), 0);
const squares = new MemoCache((n) => n * n);
assert.equal(squares.get(12), 144);
assert.equal(squares.get(12), 144);
assert.equal(squares.hits, 1);
assert.equal(squares.misses, 1);
const ours = new HashMap(); // our map and the built-in Map agree on a scripted run
const builtIn = new Map();
for (const [action, key, value] of [['set', 'a', 1], ['set', 'b', 2], ['set', 'a', 3], ['delete', 'b'], ['delete', 'zz']]) {
  if (action === 'set') {
    ours.set(key, value);
    builtIn.set(key, value);
  } else {
    assert.equal(ours.delete(key), builtIn.delete(key));
  }
  assert.equal(ours.size, builtIn.size);
}
assert.equal(ours.get('a'), builtIn.get('a'));
console.log('set size', seen.size, '| a count', letters.countOf('a'), '| cache hits', squares.hits);

// 5. Worst case: a hash function that sends every key to the same bucket.
function longestChainFor(keys, capacity, hashFunction) {
  const buckets = makeBuckets(capacity);
  for (const key of keys) buckets[hashFunction(key) % capacity].push(key);
  return Math.max(...buckets.map((bucket) => bucket.length));
}

console.log('5. Good and bad hash functions');
const keys = [];
for (let i = 0; i < 200; i += 1) keys.push('key' + i);
const badLongest = longestChainFor(keys, 256, () => 0);
const goodLongest = longestChainFor(keys, 256, hashString);
assert.equal(badLongest, 200); // one chain holds everything: a lookup is a full scan
assert.ok(goodLongest <= 6); // a spread-out table keeps every chain short
console.log('longest chain, bad hash:', badLongest, '| good hash:', goodLongest);

console.log('\nAll hash table examples passed.');
