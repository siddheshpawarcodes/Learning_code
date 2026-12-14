'use strict';

// Choosing the Right Data Structure: runnable examples for lesson.md
// Run with:  node examples.js
// Every claim the lesson makes is checked with an assertion.

const assert = require('node:assert/strict');

function heading(title) {
  console.log('\n=== ' + title + ' ===');
}

// 1. The same job with two structures, compared by COUNTING (not by a stopwatch).
heading('1. Inventory lookup: array scan versus Map');
function quantityFromArray(items, sku, stats) {
  for (const item of items) {
    stats.comparisons += 1; // one look at one item
    if (item.sku === sku) {
      return item.quantity;
    }
  }
  return 0;
}

function quantityFromMap(items, sku, stats) {
  stats.lookups += 1; // one lookup, however many items there are
  return items.has(sku) ? items.get(sku) : 0;
}

const itemList = [];
const itemMap = new Map();
for (let number = 0; number < 100; number += 1) {
  itemList.push({ sku: 'P' + number, quantity: number * 2 });
  itemMap.set('P' + number, number * 2);
}
const stats = { comparisons: 0, lookups: 0 };
for (const sku of ['P0', 'P50', 'P99', 'X1']) {
  assert.equal(quantityFromArray(itemList, sku, stats), quantityFromMap(itemMap, sku, stats));
}
console.log('array comparisons:', stats.comparisons, '| map lookups:', stats.lookups);
assert.equal(stats.comparisons, 1 + 51 + 100 + 100);
assert.equal(stats.lookups, 4);

// 2. The operation mix decides: two ways to build a "take the highest priority" scheduler.
heading('2. Scheduler: scan on take, or sorted on add');
class ScanScheduler {
  constructor() {
    this.tasks = []; // unsorted: adding is cheap, taking must look at everything
    this.work = 0;
  }

  add(priority) {
    this.tasks.push(priority);
    this.work += 1;
  }

  takeMax() {
    let bestIndex = 0;
    for (let index = 0; index < this.tasks.length; index += 1) {
      this.work += 1;
      if (this.tasks[index] > this.tasks[bestIndex]) {
        bestIndex = index;
      }
    }
    const best = this.tasks[bestIndex];
    this.tasks[bestIndex] = this.tasks[this.tasks.length - 1]; // order does not matter here
    this.tasks.pop();
    return best;
  }
}

class SortedScheduler {
  constructor() {
    this.tasks = []; // ascending: the highest priority sits at the end
    this.work = 0;
  }

  add(priority) {
    this.tasks.push(priority);
    let index = this.tasks.length - 1;
    while (index > 0 && this.tasks[index - 1] > priority) {
      this.tasks[index] = this.tasks[index - 1]; // slide a larger priority one place to the right
      this.work += 1;
      index -= 1;
    }
    this.tasks[index] = priority;
    this.work += 1;
  }

  takeMax() {
    this.work += 1;
    return this.tasks.pop();
  }
}

function runMix(scheduler, adds, takes) {
  const taken = [];
  for (let step = 0; step < adds; step += 1) {
    scheduler.add((step * 37) % 101); // a scrambled but repeatable order
  }
  for (let step = 0; step < takes; step += 1) {
    taken.push(scheduler.takeMax());
  }
  return { work: scheduler.work, taken };
}

const fewScan = runMix(new ScanScheduler(), 100, 3);
const fewSorted = runMix(new SortedScheduler(), 100, 3);
const allScan = runMix(new ScanScheduler(), 100, 100);
const allSorted = runMix(new SortedScheduler(), 100, 100);
console.log('100 adds,   3 takes -> scan', fewScan.work, '| sorted', fewSorted.work);
console.log('100 adds, 100 takes -> scan', allScan.work, '| sorted', allSorted.work);
assert.deepEqual(fewScan.taken, fewSorted.taken); // same answers, different cost
assert.ok(fewScan.work < fewSorted.work);
assert.ok(allSorted.work < allScan.work); // the winner flips with the mix

// 3. One structure doing two jobs: an LRU (least recently used) cache from a Map.
heading('3. LRU cache from a Map');
class LruCache {
  constructor(capacity) {
    this.capacity = capacity;
    this.entries = new Map(); // a Map remembers the order its keys were inserted
  }

  get(key) {
    if (!this.entries.has(key)) {
      return undefined;
    }
    const value = this.entries.get(key);
    this.entries.delete(key); // delete and set again: the key moves to the "newest" end
    this.entries.set(key, value);
    return value;
  }

  put(key, value) {
    if (this.entries.has(key)) {
      this.entries.delete(key);
    } else if (this.entries.size === this.capacity) {
      const oldestKey = this.entries.keys().next().value; // the first key is the oldest
      this.entries.delete(oldestKey);
    }
    this.entries.set(key, value);
  }

  keysNewestFirst() {
    return [...this.entries.keys()].reverse();
  }
}

const cache = new LruCache(2);
cache.put('a', 1);
cache.put('b', 2);
assert.equal(cache.get('a'), 1); // reading 'a' makes it the newest
cache.put('c', 3); // the cache is full: 'b' is the least recently used, so it goes
console.log(cache.keysNewestFirst().join(' '), '| b ->', cache.get('b'), '| size', cache.entries.size);
assert.deepEqual(cache.keysNewestFirst(), ['c', 'a']);
assert.equal(cache.get('b'), undefined);
assert.equal(cache.entries.size, 2);

// 4. Reading a cost table in code: total steps for an operation mix.
heading('4. Score each structure against a workload');
// Typical number of steps per operation when the structure holds about 1000 items.
const stepsFor1000Items = {
  'unsorted array': { add: 1, find: 500, takeSmallest: 1000 },
  'sorted array': { add: 500, find: 10, takeSmallest: 1 },
  'hash table': { add: 3, find: 3, takeSmallest: 1000 },
  'min-heap': { add: 10, find: 1000, takeSmallest: 10 },
};

function totalSteps(structureName, mix) {
  const costs = stepsFor1000Items[structureName];
  let total = 0;
  for (const operation of Object.keys(mix)) {
    total += mix[operation] * costs[operation];
  }
  return total;
}

function cheapestFor(mix) {
  let bestName = null;
  let bestTotal = Infinity;
  for (const name of Object.keys(stepsFor1000Items)) {
    const total = totalSteps(name, mix);
    if (total < bestTotal) {
      bestName = name;
      bestTotal = total;
    }
  }
  return bestName + ' (' + bestTotal + ' steps)';
}

console.log('inbox     ', cheapestFor({ add: 5000, find: 2 }));
console.log('dictionary', cheapestFor({ add: 1000, find: 20000 }));
console.log('scheduler ', cheapestFor({ add: 3000, takeSmallest: 3000 }));
assert.equal(cheapestFor({ add: 5000, find: 2 }), 'unsorted array (6000 steps)');
assert.equal(cheapestFor({ add: 1000, find: 20000 }), 'hash table (63000 steps)');
assert.equal(cheapestFor({ add: 3000, takeSmallest: 3000 }), 'min-heap (60000 steps)');

console.log('\nAll examples passed.');
