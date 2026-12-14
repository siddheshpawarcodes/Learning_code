# Hashing, Hash Tables and Sets

> **Phase 5 · Topic 6 of 11 · Level 3 · Estimated time: 12 hours**
> **Prerequisites:** [Queues and Deques](../05-queues-and-deques/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

In the Map and Set lesson you asked a `Map` "do you have this key?" and the answer came back at once, even with a million entries. An array cannot do that: to find a name in an unsorted array you must look at every item. This topic opens the box and builds the machine behind the quick answer, the **hash table**.

You will meet hash tables everywhere:

- **Dictionaries and caches.** A browser keeps loaded images in a table keyed by web address. A program that has worked out `fib(40)` stores the answer instead of computing it again.
- **Counting and duplicates.** Word counts, "have I seen this ID before?", unique visitors per day.
- **Names inside programs.** An interpreter keeps a table from every variable name to its meaning. Objects, `Map` and `Set` use the same idea, and so do servers that look up a login cookie or an email address.
- **Interviews and later topics.** Phase 7 solves many problems with "store what I have seen in a hash table", and interviewers ask: *how does a hash map work, what happens on a collision, what is the worst case?* You will be able to answer, because you will have written the code.

## B. Prerequisites

- Objects, `Map` and `Set` as lookup tables (the outside view): [Objects as Lookup Tables](../../03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md), [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md), [Frequency Counters](../../03-javascript-for-dsa/07-frequency-counters/lesson.md).
- Letters as numbers: [Strings and Character Processing](../../03-javascript-for-dsa/04-strings-and-character-processing/lesson.md). The `fill([])` trap: [JavaScript Pitfalls](../../03-javascript-for-dsa/12-javascript-pitfalls/lesson.md).
- Resizing by doubling, the `class` primer, wrap-around with `%`: [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md). Chains of nodes: [Linked Lists](../03-linked-lists/lesson.md).
- Big O and amortized cost: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).

## C. Explanation from zero

### The hotel front desk

A small hotel keeps its guests' mail in **8 numbered pigeonholes** behind the desk. The clerk never searches them all. One fixed rule turns a guest's name into a number; divide by 8 and keep the **remainder**. "Maria" always gives 5, so her mail goes into box 5 and is collected from box 5. One rule, one box, no searching, however many guests stay.

| Hotel | Computer science |
|---|---|
| the rule that turns a name into a number | **hash function** |
| the number it produces | **hash code** |
| the pigeonholes | **buckets** (how many: the **capacity**) |
| the remainder after dividing by 8 | the **bucket index**: `hashCode % capacity` |
| the whole desk | a **hash table**: a **hash map** if each name has a value, a **hash set** if only names matter |

Sooner or later two guests share a box: a **collision**. It cannot be avoided (nine guests, eight boxes) and it happens long before every box is used. So a hash table is a rule to pick a box plus a plan for shared boxes. There are two classic plans.

- **Separate chaining.** Each pigeonhole holds a small pile of labelled envelopes and the clerk flips through the pile. A bucket is a short list (a cousin of the linked list; we use an array).
- **Open addressing.** Each box holds one envelope. If yours is taken, use the next free box along the row, wrapping from the last box to the first. To collect mail, start at your box and walk forward until you find your name or reach an empty box ("not here"). One box at a time is **linear probing**.

### What makes a good hash function

A good hash function is:

1. **Repeatable.** The same key gives the same number every time (no randomness, no clock), or stored entries cannot be found again.
2. **Spread out.** Different keys should give different numbers across the whole range, or one pile grows long.
3. **Fast.** It reads the key once.

A **whole number** is its own hash code (`Math.abs` removes a minus sign). For **text**, the hash must use every letter and its *position*. Adding up the letter codes is a weak first idea: "listen" and "silent" have the same letters, so the same sum, and so do "cat", "act" and "tac". The better rule reads a word like the digits of a number: multiply the running total by 31, then add the next letter's code. "cat" (codes 99, 97, 116) gives `((0 * 31 + 99) * 31 + 97) * 31 + 116`. Moving a letter changes its multiplier, so anagrams now differ. We take `% PRIME` (the prime 1,000,003) after every step: JavaScript numbers are exact only up to 9,007,199,254,740,991, which a ten-letter word would pass without it.

The hash code is large, so a second step squeezes it into the table: `index = hashCode % capacity`, a number from `0` to `capacity - 1`.

Two cautions. **Equal bucket does not mean equal key**: after opening a box, compare the stored key with the wanted key using `===`. And these hashes are built for speed; cryptographic hashes (passwords, file signatures) are a different subject.

### Why lookups are almost instant

If the hash function spreads `n` entries over `m` buckets, each bucket holds about `n / m` entries. That ratio is the **load factor**.

```text
load factor = number of entries / number of buckets
```

A lookup hashes the key, opens one bucket and compares the few keys inside. While the load factor stays below about 0.75 that is a handful of steps **whatever the size of the table**: "O(1) on average".

The table protects the load factor by **resizing**: it builds a bigger bucket array (double the capacity) and **rehashes**, placing every entry again, because `hashCode % capacity` gives a different index once the capacity changes. A resize costs O(n) but happens only after the table has doubled, so inserts are **amortized O(1)**, the same argument as the dynamic array's doubling.

### Linear probing and tombstones

In open addressing the table is one array of slots. To **insert**, start at `hashCode % capacity` and step forward (wrapping around) to the first free slot. To **find**, start there and step forward until you see the key (found) or an empty slot (absent, because an insert would have used that slot).

**Deleting** needs care. Keys 3, 11 and 19 all start at slot 3 and sit in slots 3, 4 and 5. If deleting 11 empties slot 4, a search for 19 stops at that empty slot and wrongly says "not here". So a deletion leaves a **tombstone**: "an entry was here, keep walking". Searches step over tombstones, inserts may reuse them and a resize drops them. Probing entries bunch into runs called **clusters**, so such a table resizes earlier (about half full) than a chaining table (about three quarters).

| | Separate chaining | Linear probing |
|---|---|---|
| Where entries live | in a small list per bucket | in the slot array itself |
| Load factor | may pass 1.0; resize near 0.75 | must stay below 1.0; resize near 0.5 |
| Delete | remove from the list | leave a tombstone |
| Weak spot | one very long chain | clusters of neighbouring full slots |

### A set is a map that ignores the values

A **hash set** stores keys only: `add(x)` stores `x` with the value `true`, `has(x)` asks the map, `delete(x)` removes it. Everything about speed carries over.

### What the cost really is, and the limits

| Operation | Average | Worst case | Why |
|---|---|---|---|
| `get`, `set`, `has`, `delete` | O(1) | O(n) | one hash plus a short chain; the worst case puts all `n` keys in one bucket |
| resize | O(n) | O(n) | every entry is rehashed; rare, so amortized O(1) per insert |
| visit every entry | O(capacity + n) | same | every bucket and every entry |
| smallest key, sorted order, a range of keys | no direct support | | a hash table has **no order** |

The worst case is real. A bad hash function (every key to bucket 0) turns the table into one long list, and keys can be **chosen to collide**: someone who knows your function can send keys that share a bucket and slow a server down ("hash flooding"). Many languages defend with a secret random seed in their string hash, chosen once at start-up, so a key still hashes the same way for the whole run. Hashing a string reads all `L` of its letters, so strictly a lookup costs O(L), which we treat as a small constant. Iteration follows bucket order, which looks scrambled and **changes when the table resizes**, and keys must not change after they are stored.

### Where JavaScript's own tools fit

`Map` and `Set` are hash tables written by the engine's authors. Engines such as V8 (Chrome, Node) also link the entries in insertion order, which is why a `Map` remembers it. They accept any value as a key (objects are hashed by identity, so two look-alike objects are two different keys), resize automatically and treat `NaN` as equal to itself. A plain object is table-like too: an engine may keep a small object in a fast fixed layout and switch to a hash table ("dictionary mode") when it grows or loses properties. Its keys are strings or symbols, and it inherits keys such as `toString`. Details differ between engines, so rely on the guarantees (average O(1), insertion order) and not on internals.

Our classes are smaller on purpose: only strings and whole numbers as keys, no insertion order, and `set` returns nothing. In return you can see every step.

## D. Syntax and rules

Pieces you will use (all taught earlier; the class recap is in the dynamic-array lesson):

| Piece | Meaning here |
|---|---|
| `text.charCodeAt(i)` | the number for the letter at position `i` |
| `Number.isInteger(key)` | `true` for whole numbers; `false` for `1.5`, `NaN` and text |
| `buckets.push([])` in a loop | `capacity` separate empty lists |
| `new Array(n).fill(null)` | `n` empty slots (safe: `null` is one plain value) |
| `bucket.splice(i, 1)` | removes the entry at position `i` |
| `(index + 1) % capacity` | next slot, wrapping from the end to slot 0 |

The three loops every table method is made of:

```js
// 1. Chain walk: look through one bucket for the key.
function findInBucket(bucket, key) {
  for (const entry of bucket) {
    if (entry.key === key) {
      return entry;
    }
  }
  return undefined;
}

// 2. Probe walk: step forward from the start index, wrapping around, for at most capacity steps.
function probeSteps(startIndex, capacity) {
  let index = startIndex;
  for (let probes = 0; probes < capacity; probes += 1) {
    index = (index + 1) % capacity;
  }
  return index;
}

// 3. Rehash: place every old entry into a NEW, bigger array of buckets.
function rehash(oldBuckets, newBuckets, indexFor) {
  for (const bucket of oldBuckets) {
    for (const entry of bucket) {
      newBuckets[indexFor(entry.key)].push(entry);
    }
  }
}
```

Rules, each with its reason:

1. **Repeatable hashing.** The same key always gives the same hash code, or the entry cannot be found again.
2. **Hash first, then reduce.** `index = hashCode % capacity`, recomputed whenever the capacity changes.
3. **Check the key, not just the bucket.** Different keys share buckets, so compare `entry.key === key`.
4. **One array per bucket.** `new Array(8).fill([])` puts the *same* array in all eight places.
5. **Bound the load factor.** Resize by doubling and rehash every entry, so chains stay short.
6. **Tombstones, not holes.** In open addressing never empty a slot to delete, and bound every probe loop by the capacity.
7. **No order, no changing keys.** Never rely on iteration order, and never change a key after storing it (strings and numbers cannot change, so we accept only those).

## E. Code examples

### Example 1: Hash functions and the bucket index

**Problem.** Turn words and numbers into bucket indexes for 8 buckets, comparing the weak "add the letters" rule with the better "multiply by 31" rule.

**Plan.** `charCodeSum` adds the letter codes. `hashString` runs `hash = (hash * 31 + code) % PRIME` per letter. `hashNumber` drops the minus sign. The index is `hashCode % capacity`.

**Code and verified output.**

```js
const PRIME = 1000003;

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
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME;
  }
  return hash;
}

function hashNumber(number) {
  return Math.abs(number) % PRIME;
}

const capacity = 8;
for (const word of ['cat', 'act', 'dog', 'god']) {
  console.log(
    word,
    '| sum:', charCodeSum(word), '-> bucket', charCodeSum(word) % capacity,
    '| better:', hashString(word), '-> bucket', hashString(word) % capacity
  );
}
console.log(charCodeSum('listen') === charCodeSum('silent'), hashString('listen') === hashString('silent'));
console.log(hashNumber(42) % capacity, hashNumber(-42) % capacity, hashNumber(50) % capacity);
```

```output
cat | sum: 312 -> bucket 0 | better: 98262 -> bucket 6
act | sum: 312 -> bucket 0 | better: 96402 -> bucket 2
dog | sum: 314 -> bucket 2 | better: 99644 -> bucket 4
god | sum: 314 -> bucket 2 | better: 102524 -> bucket 4
true false
2 2 2
```

**Line-by-line explanation.**

1. `charCodeSum` adds each `charCodeAt(i)` to `total`. Order never matters, so "cat" and "act" are both `312`.
2. `hashString` multiplies by `31`, adds the code and keeps the remainder, for each letter. A letter's multiplier depends on its position, so "cat" is `98262` and "act" is `96402`.
3. In the loop, `% capacity` turns each hash code into a bucket index. The weak rule sends "cat" and "act" to bucket 0; the better rule separates them. But "dog" and "god" still share bucket 4: collisions happen even with a good function, so every table needs a plan for them.
4. `true false` shows the weak sum cannot tell "listen" from "silent" and the better hash can. The last line shows 42, -42 and 50 all landing in bucket 2.

### Example 2: A hash map with separate chaining and resizing

**Problem.** Build `HashMap` with `set`, `get`, `has` and `delete`. Show a collision inside a bucket, then a resize moving the entries.

**Plan.** Each bucket is an array of `{ key, value }` entries. `findEntry` walks one bucket comparing keys. `set` updates or pushes, then doubles the capacity when `size / capacity` is above `0.75`. `resize` places every entry again.

**Code and verified output.**

```js
const PRIME = 1000003;
const MAX_LOAD = 0.75;

function hashString(text) {
  let hash = 0;
  for (let i = 0; i < text.length; i += 1) {
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME;
  }
  return hash;
}

function hashNumber(number) {
  return Math.abs(number) % PRIME;
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  hash(key) {
    if (typeof key === 'string') {
      return hashString(key);
    }
    if (Number.isInteger(key)) {
      return hashNumber(key);
    }
    throw new TypeError('keys must be strings or whole numbers');
  }

  indexFor(key) {
    return this.hash(key) % this.capacity;
  }

  findEntry(key) {
    for (const entry of this.buckets[this.indexFor(key)]) {
      if (entry.key === key) {
        return entry;
      }
    }
    return undefined;
  }

  get(key) {
    const entry = this.findEntry(key);
    return entry === undefined ? undefined : entry.value;
  }

  has(key) {
    return this.findEntry(key) !== undefined;
  }

  set(key, value) {
    const entry = this.findEntry(key);
    if (entry !== undefined) {
      entry.value = value;
      return;
    }
    this.buckets[this.indexFor(key)].push({ key, value });
    this.size += 1;
    if (this.size / this.capacity > MAX_LOAD) {
      this.resize(this.capacity * 2);
    }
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
      for (const entry of bucket) {
        this.buckets[this.indexFor(entry.key)].push(entry);
      }
    }
  }
}

function showBuckets(map) {
  console.log('capacity', map.capacity, '| size', map.size);
  for (let i = 0; i < map.capacity; i += 1) {
    if (map.buckets[i].length > 0) {
      console.log('  bucket', i + ':', map.buckets[i].map((entry) => entry.key).join(', '));
    }
  }
}

const fruit = new HashMap();
for (const name of ['apple', 'plum', 'pear', 'fig', 'kiwi', 'lime']) {
  fruit.set(name, name.length);
}
showBuckets(fruit);
console.log(fruit.get('plum'), fruit.get('mango'), fruit.has('fig'));

fruit.set('mango', 5);
showBuckets(fruit);
console.log(fruit.delete('fig'), fruit.delete('fig'), fruit.size);
```

```output
capacity 8 | size 6
  bucket 3: apple, plum
  bucket 4: fig, lime
  bucket 5: pear
  bucket 7: kiwi
4 undefined true
capacity 16 | size 7
  bucket 3: apple
  bucket 4: fig
  bucket 7: kiwi
  bucket 11: plum
  bucket 12: lime
  bucket 13: pear, mango
true false 6
```

**Line-by-line explanation.**

1. `makeBuckets` pushes a **new** `[]` each turn, so every bucket is its own list (rule 4). `hash` accepts only strings and whole numbers and throws a `TypeError` otherwise; `indexFor` reduces the hash code to a bucket index.
2. `findEntry` is the chain walk. It compares `entry.key === key`, so "apple" and "plum" can share bucket 3 without being confused. `get` and `has` wrap it and answer `undefined` and `false` for a missing key.
3. `set` first looks for an existing entry and overwrites its value (the size does not change). Otherwise it pushes a new entry, adds one to `size` and checks the load factor. Six entries in eight buckets is `0.75`, which is not **above** the limit.
4. The first printout shows collisions in buckets 3 and 4. `get('plum')` opens bucket 3 and compares "apple" (no), then "plum" (yes).
5. The seventh key makes `7 / 8` exceed `0.75`, so `resize(16)` rehashes every entry. "apple" and "plum" separate (buckets 3 and 11), while "mango" lands beside "pear" in bucket 13: different collisions, but shorter chains on average.
6. `delete` searches the bucket, removes the entry with `splice` and reduces `size`. The second `delete('fig')` finds nothing and returns `false`.

### Example 3: Open addressing with linear probing

**Problem.** Store entries in one array of slots. Show a collision resolved by moving forward, a tombstone keeping a search alive, and a resize rebuilding the table.

**Plan.** `findSlot` steps forward with wrap-around, stops at an empty slot (absent) or a matching key, and walks over tombstones. `place` writes into the first empty or tombstone slot. `delete` writes `TOMBSTONE`. `used` counts live entries plus tombstones; the table doubles when `used` would pass half the capacity.

**Code and verified output.**

```js
const PRIME = 1000003;

function hashString(text) {
  let hash = 0;
  for (let i = 0; i < text.length; i += 1) {
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME;
  }
  return hash;
}

function hashNumber(number) {
  return Math.abs(number) % PRIME;
}

const TOMBSTONE = { deleted: true };

class ProbingHashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.slots = new Array(capacity).fill(null);
    this.size = 0;
    this.used = 0;
  }

  startIndex(key) {
    const hashCode = typeof key === 'string' ? hashString(key) : hashNumber(key);
    return hashCode % this.capacity;
  }

  findSlot(key) {
    let index = this.startIndex(key);
    for (let probes = 0; probes < this.capacity; probes += 1) {
      const slot = this.slots[index];
      if (slot === null) {
        return -1;
      }
      if (slot !== TOMBSTONE && slot.key === key) {
        return index;
      }
      index = (index + 1) % this.capacity;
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
    if ((this.used + 1) / this.capacity > 0.5) {
      this.resize(this.capacity * 2);
    }
    this.place(key, value);
  }

  place(key, value) {
    let index = this.startIndex(key);
    while (this.slots[index] !== null && this.slots[index] !== TOMBSTONE) {
      index = (index + 1) % this.capacity;
    }
    if (this.slots[index] === null) {
      this.used += 1;
    }
    this.slots[index] = { key, value };
    this.size += 1;
  }

  delete(key) {
    const index = this.findSlot(key);
    if (index === -1) {
      return false;
    }
    this.slots[index] = TOMBSTONE;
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
      if (slot !== null && slot !== TOMBSTONE) {
        this.place(slot.key, slot.value);
      }
    }
  }
}

function showSlots(table) {
  const cells = table.slots.map((slot) => {
    if (slot === null) {
      return '_';
    }
    return slot === TOMBSTONE ? 'x' : String(slot.key);
  });
  console.log(cells.join(' '), '| size', table.size, '| used', table.used);
}

const table = new ProbingHashMap();
table.set(3, 'a');
table.set(11, 'b');
table.set(19, 'c');
showSlots(table);

table.delete(11);
showSlots(table);
console.log(table.get(19), table.get(11));

table.set(27, 'd');
showSlots(table);

table.set(40, 'e');
table.set(5, 'f');
showSlots(table);
console.log(table.capacity);
```

```output
_ _ _ 3 11 19 _ _ | size 3 | used 3
_ _ _ 3 x 19 _ _ | size 2 | used 3
c undefined
_ _ _ 3 27 19 _ _ | size 3 | used 3
_ _ _ 3 19 5 _ _ 40 _ _ 27 _ _ _ _ | size 5 | used 5
16
```

**Line-by-line explanation.**

1. The slots start as `null` (empty). `TOMBSTONE` is one special object no real entry can equal. `size` counts live entries; `used` adds the tombstones.
2. Keys 3, 11 and 19 all have remainder 3 after dividing by 8. Key 3 takes slot 3, 11 finds it taken and moves to slot 4, and 19 moves on to slot 5.
3. `delete(11)` writes `x` into slot 4. `size` drops to 2 but `used` stays 3, because the slot is not empty.
4. `get(19)` checks slot 3 (key 3, no), passes slot 4 (tombstone) and finds 19 in slot 5. With a `null` in slot 4 it would have stopped there. `get(11)` reaches an empty slot and returns `undefined`.
5. `set(27)` walks the probe path to confirm 27 is absent, then `place` reuses the tombstone in slot 4. `used` stays 3, because `place` counts only truly empty slots.
6. After `40` is added, `used` is 4, so adding `5` (`5 / 8`, above one half) first runs `resize(16)`. It places 40, 3, 27, 19, then 5 into 16 slots; `19 % 16 = 3` collides with key 3, so 19 moves to slot 4. Tombstones would be skipped, so `size` and `used` are both 5.

### Example 4: A set, a counter and a cache built on your own HashMap

**Problem.** Use `HashMap` as a building block: a `HashSet` that ignores duplicates, a `Counter` that counts how often each key appears, and a `MemoCache` that remembers answers and counts hits and misses.

**Plan.** `HashSet.add` stores the value with `true`. `Counter.add` reads the count (`?? 0` when missing) and writes it back plus one. `MemoCache.get` returns a stored answer (a hit) or calls the slow function, stores the answer and counts a miss. The `HashMap` is pasted again from Example 2 so that this block runs alone.

**Code and verified output.**

```js
const PRIME = 1000003;
const MAX_LOAD = 0.75;

function hashString(text) {
  let hash = 0;
  for (let i = 0; i < text.length; i += 1) {
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME;
  }
  return hash;
}

function hashNumber(number) {
  return Math.abs(number) % PRIME;
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  hash(key) {
    if (typeof key === 'string') {
      return hashString(key);
    }
    if (Number.isInteger(key)) {
      return hashNumber(key);
    }
    throw new TypeError('keys must be strings or whole numbers');
  }

  indexFor(key) {
    return this.hash(key) % this.capacity;
  }

  findEntry(key) {
    for (const entry of this.buckets[this.indexFor(key)]) {
      if (entry.key === key) {
        return entry;
      }
    }
    return undefined;
  }

  get(key) {
    const entry = this.findEntry(key);
    return entry === undefined ? undefined : entry.value;
  }

  has(key) {
    return this.findEntry(key) !== undefined;
  }

  set(key, value) {
    const entry = this.findEntry(key);
    if (entry !== undefined) {
      entry.value = value;
      return;
    }
    this.buckets[this.indexFor(key)].push({ key, value });
    this.size += 1;
    if (this.size / this.capacity > MAX_LOAD) {
      this.resize(this.capacity * 2);
    }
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
      for (const entry of bucket) {
        this.buckets[this.indexFor(entry.key)].push(entry);
      }
    }
  }
}

class HashSet {
  constructor() {
    this.map = new HashMap();
    this.size = 0;
  }

  add(value) {
    this.map.set(value, true);
    this.size = this.map.size;
  }

  has(value) {
    return this.map.has(value);
  }

  delete(value) {
    const removed = this.map.delete(value);
    this.size = this.map.size;
    return removed;
  }
}

class Counter {
  constructor() {
    this.table = new HashMap();
  }

  add(key) {
    this.table.set(key, (this.table.get(key) ?? 0) + 1);
  }

  countOf(key) {
    return this.table.get(key) ?? 0;
  }
}

class MemoCache {
  constructor(compute) {
    this.compute = compute;
    this.table = new HashMap();
    this.hits = 0;
    this.misses = 0;
  }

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

const visitors = new HashSet();
for (const id of [4, 8, 4, 15, 8, 4]) {
  visitors.add(id);
}
console.log(visitors.size, visitors.has(15), visitors.has(16));

const letters = new Counter();
for (const letter of 'banana') {
  letters.add(letter);
}
console.log(letters.countOf('a'), letters.countOf('n'), letters.countOf('z'));

let slowCalls = 0;
const squares = new MemoCache((n) => {
  slowCalls += 1;
  return n * n;
});
console.log(squares.get(12), squares.get(12), squares.get(7));
console.log('hits', squares.hits, '| misses', squares.misses, '| slow calls', slowCalls);
```

```output
3 true false
3 2 0
144 144 49
hits 1 | misses 2 | slow calls 2
```

**Line-by-line explanation.**

1. `HashSet` owns a `HashMap` and stores each value as a key with the value `true`. Adding `4` three times overwrites one entry, so `size` ends at 3 (copied from `this.map.size`, so it reads like a `Set`'s `size`).
2. `Counter.add` reads the count with `?? 0` (a key never seen counts as `0`), adds one and writes it back. "banana" has three `a` and two `n`; `countOf('z')` is `0`, not `undefined`.
3. `MemoCache.get` asks `has` first. A hit returns the stored answer and skips the slow function; a miss calls `compute`, stores the result and counts it. So `get(12)` (miss), `get(12)` (hit), `get(7)` (miss) ran the slow function twice, not three times.

### Example 5: A bad hash function and a good one

**Problem.** Put 200 keys into 256 buckets twice: with a hash function that sends every key to bucket 0, and with `hashString`. Measure the longest chain and the average comparisons needed to find a stored key.

**Plan.** Fill buckets with plain key arrays. A key at position `p` in its chain costs `p + 1` comparisons. Add up the costs and divide by the number of entries.

**Code and verified output.**

```js
const PRIME = 1000003;

function hashString(text) {
  let hash = 0;
  for (let i = 0; i < text.length; i += 1) {
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME;
  }
  return hash;
}

function fillBuckets(keys, capacity, hashFunction) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  for (const key of keys) {
    buckets[hashFunction(key) % capacity].push(key);
  }
  return buckets;
}

function describeChains(buckets) {
  let longest = 0;
  let comparisons = 0;
  let entries = 0;
  for (const bucket of buckets) {
    longest = Math.max(longest, bucket.length);
    for (let position = 0; position < bucket.length; position += 1) {
      comparisons += position + 1;
      entries += 1;
    }
  }
  return 'longest chain ' + longest + ', average comparisons per lookup ' + (comparisons / entries).toFixed(2);
}

const keys = [];
for (let i = 0; i < 200; i += 1) {
  keys.push('key' + i);
}

console.log('bad hash :', describeChains(fillBuckets(keys, 256, () => 0)));
console.log('good hash:', describeChains(fillBuckets(keys, 256, hashString)));
```

```output
bad hash : longest chain 200, average comparisons per lookup 100.50
good hash: longest chain 3, average comparisons per lookup 1.36
```

**Line-by-line explanation.**

1. `fillBuckets` drops each key into `buckets[hashFunction(key) % capacity]`; the hash function is a parameter, so one piece of code runs both experiments.
2. `() => 0` ignores its key and always answers `0`: repeatable, and useless. All 200 keys form one chain, and the average cost is `(1 + 2 + ... + 200) / 200 = 100.5`: a full scan, the O(n) worst case.
3. With `hashString` the longest chain is 3 and a lookup takes about 1.4 comparisons. The table is unchanged; only the hash function differs. **The quality of the hash function is the speed of the table.**

## F. Manual dry runs

### Dry run 1: Chaining with keys 3, 11, 5, 19, 13, then finding 19

Capacity 8, the number itself as hash code, so the index is `key % 8`. No resize happens: 5 entries in 8 buckets stay below the `0.75` limit.

| Step | key | `key % 8` | bucket after the step |
|---|---|---|---|
| set 3 | 3 | 3 | bucket 3: `3` |
| set 11 | 11 | 3 | bucket 3: `3, 11` (collision) |
| set 5 | 5 | 5 | bucket 5: `5` |
| set 19 | 19 | 3 | bucket 3: `3, 11, 19` |
| set 13 | 13 | 5 | bucket 5: `5, 13` |

`get(19)`: the index is `19 % 8 = 3`. Compare with `3` (no), `11` (no), `19` (yes): **3 comparisons**, and no other bucket is touched. `get(35)` also has index 3: it compares with all three keys, finds no match and answers `undefined`.

### Dry run 2: A probing table, looking for a missing key

Capacity 8. After `set 3`, `set 11`, `set 19`, `delete 11` the slots are `_ _ _ 3 x 19 _ _`. Trace `get(35)`:

| Probe | index | slot holds | Decision |
|---|---|---|---|
| start | `35 % 8 = 3` | | |
| 1 | 3 | key 3 | not 35, move on |
| 2 | 4 | tombstone | an entry used to be here, move on |
| 3 | 5 | key 19 | not 35, move on |
| 4 | 6 | empty | stop: 35 was never placed, return `undefined` |

`set(27)` would walk the same slots, then `place` writes into the **first** reusable slot: the tombstone at index 4.

### Dry run 3: Rehashing 4 buckets into 8

Capacity 4, keys 5, 9, 2, 14 (index `key % 4`). Three keys fit (`3 / 4 = 0.75`); the fourth makes `4 / 4 = 1`, so the table resizes to 8 and every key is placed again with `key % 8`:

| key | old index (`% 4`) | new index (`% 8`) |
|---|---|---|
| 5 | 1 | 5 |
| 9 | 1 | 1 |
| 2 | 2 | 2 |
| 14 | 2 | 6 |

Before, buckets 1 and 2 held two keys each; afterwards every key has its own bucket. Key 5 moved although nothing about 5 changed: the **capacity** changed, so its index changed. That is why a resize must rehash.

## G. Common mistakes

### Mistake 1: `new Array(8).fill([])`

**What you will see.** Adding a key to one bucket makes it appear in every bucket.

```js
// WRONG: fill puts the SAME array into all eight places
const buckets = new Array(8).fill([]);
buckets[0].push('apple');
console.log(buckets[5].length); // prints 1, not 0
```

**Why.** `fill` copies the reference to the one array, not the array (the aliasing rule from the references lesson).

**Fix.** Build the buckets in a loop with `buckets.push([])`. `fill(null)` is fine for open addressing because `null` is a plain value.

### Mistake 2: Trusting the bucket instead of checking the key

**What you will see.** `get('plum')` returns the value that belongs to `'apple'`.

```js
// WRONG: returns the first entry of the bucket without comparing keys
function getWrong(map, key) {
  const bucket = map.buckets[map.indexFor(key)];
  return bucket.length > 0 ? bucket[0].value : undefined;
}
```

**Why.** Sharing a bucket only means the remainders matched, and different keys share buckets all the time.

**Fix.** Walk the bucket and compare `entry.key === key`. A missing key must give `undefined`, never someone else's value.

### Mistake 3: Using the hash code as the index

**What you will see.**

```text
TypeError: Cannot read properties of undefined (reading 'push')
```

**Why.** `this.buckets[this.hash(key)]` uses a hash code such as `98262` as a position in an array of 8 buckets. No such position exists, so the result is `undefined`.

**Fix.** Always reduce: `this.buckets[this.hash(key) % this.capacity]`. Keep that expression in one method (`indexFor`) so you cannot forget it.

### Mistake 4: Resizing without rehashing

**What you will see.** After the table grows, keys stored a moment ago are reported missing.

```js
// WRONG: entries are copied to the same positions, but the index rule has changed
function resizeWrong(map) {
  const bigger = makeBuckets(map.capacity * 2);
  for (let i = 0; i < map.buckets.length; i += 1) {
    bigger[i] = map.buckets[i];
  }
  map.buckets = bigger;
  map.capacity = bigger.length;
}
```

**Why.** After the capacity changes, `hashCode % capacity` points at different buckets (Dry run 3), so a key left in its old bucket is never looked for there.

**Fix.** Create new empty buckets, then call `indexFor` again for every entry, as `resize` does in Example 2.

### Mistake 5: Deleting from an open-addressing table by emptying the slot

**What you will see.** A key that is still stored cannot be found after an unrelated deletion.

```text
slots: _ _ _ 3 11 19 _ _     delete(11) by writing null into slot 4
slots: _ _ _ 3 _  19 _ _     get(19): slot 3 is key 3, slot 4 is empty, so the search stops: undefined
```

**Why.** An empty slot means "the walk ends here". Writing `null` into the middle of a probe path cuts it in two.

**Fix.** Write a tombstone. Searches walk over it and inserts can reuse it.

### Mistake 6: Expecting sorted or stable order

**What you will see.** You insert `9, 2, 5` and list them, but they come back as `9, 5, 2` from a table with capacity 4 and as `9, 2, 5` from capacity 8.

**Why.** Entries are visited bucket by bucket, and the capacity is part of the formula: with capacity 4, keys 9 and 5 share bucket 1 and key 2 sits in bucket 2; with capacity 8 they sit in buckets 1, 2, 5.

**Fix.** Treat the order as meaningless. For sorted keys, copy them into an array and sort it; for insertion order, use `Map` or `Set`.

## H. Guided exercises

### Guided exercise 1: Predict the buckets

A chaining table has capacity 5 and uses the number itself as hash code. Assume no resizing. Insert 7, 12, 3, 22, 8. What does each bucket hold, and how many comparisons does `get(22)` need?

<details><summary>Check your answer</summary>

The indexes are `7 % 5 = 2`, `12 % 5 = 2`, `3 % 5 = 3`, `22 % 5 = 2`, `8 % 5 = 3`. Bucket 2 holds `7, 12, 22`, bucket 3 holds `3, 8`, the rest are empty. `get(22)` compares with 7, 12 and 22: **3 comparisons**. The load factor is 1.0, so a real `HashMap` would have resized earlier; resizing is what stops chains like these.

</details>

### Guided exercise 2: Why is this a bad hash function?

```js
function hashByLength(text) {
  return text.length;
}
```

Name two problems, using the words "cat", "dog" and "fig" as examples.

<details><summary>Check your answer</summary>

It is repeatable, but it spreads badly. "cat", "dog" and "fig" all have length 3, so they collide whatever the capacity. Real words have only a few dozen different lengths, so a million words produce a few dozen hash codes: most buckets stay empty, the rest grow huge and lookups turn into scans. A good function uses every letter and its position.

</details>

### Guided exercise 3: Predict the probing table

Capacity 8, hash code = the number itself, no resizing. Insert 10, 18, 2 and 26. Then delete 18, call `get(2)` and set 34. Draw the slots after each step.

<details><summary>Check your answer</summary>

All four keys have remainder 2, so they fill slots 2 to 5: `_ _ 10 18 2 26 _ _`. `delete(18)` leaves a tombstone: `_ _ 10 x 2 26 _ _`. `get(2)` checks slot 2 (key 10, no), slot 3 (tombstone, keep walking) and slot 4 (key 2, found). `set(34)` (`34 % 8 = 2`) walks 10, tombstone, 2, 26 and reaches the empty slot 6, so 34 is absent; it goes into the first reusable slot, the tombstone: `_ _ 10 34 2 26 _ _`.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They run from bucket indexes and hash functions through chaining, resizing, sets, counters and linear probing to caches, an ordered map, an LRU cache and a full `HashMap` class.

Suggested pacing: **problems 1-10** after sections C to E (draw the buckets on paper first); **11-20**, then re-read section G; **21-30** after redoing dry runs 1 and 2 by hand; **31-40** slowly; then one of **41-50** per sitting.

## J. Mastery checklist

- [ ] I can say what makes a hash function good and compute the bucket index for a number key (including a negative one) and a text key.
- [ ] I can explain why adding up letter codes is a weak hash and what multiplying by 31 fixes.
- [ ] I can show a collision and resolve it with a chain and with linear probing.
- [ ] I can compute a load factor, say when a table should resize and why every entry is rehashed.
- [ ] I can write `set`, `get`, `has` and `delete` for a chaining table, including overwriting an existing key.
- [ ] I can explain what a tombstone is and why open-addressing deletion needs one.
- [ ] I can build a set, a counter and a cache on top of my own hash map.
- [ ] I can state the average and worst-case cost of a lookup and what triggers the worst case.
- [ ] I can say what `Map`, `Set` and plain objects add to a hand-built table, and why a hash table has no useful order.

## K. Revision

### Recap

A hash table stores each entry in the bucket chosen by `hashCode % capacity`, so a lookup opens one bucket instead of scanning everything. Keys that share a bucket (a collision) are handled by chaining (a small list per bucket) or open addressing (the next free slot, with tombstones for deletions). Resizing keeps the load factor low: the table doubles and rehashes every entry, so inserts are O(1) amortized and lookups O(1) on average. The worst case is O(n), and there is no useful order. A set is a map that keeps only keys; counters and caches are maps with a rule for the values.

### Rules to remember

- Same key, same hash code, every time. Hash first, then `% capacity`.
- A shared bucket never proves a matching key: compare the keys.
- Build every bucket as its own array; never `fill([])`.
- Load factor is entries divided by buckets. Resize by doubling and rehash every entry.
- In open addressing, deletion leaves a tombstone and probe loops are bounded.
- Average O(1), worst case O(n). No order, and keys must not change after storing.

### Self-test

1. What does a hash function do, and which property must it never break?

<details><summary>Answer</summary>

It turns a key into a whole number (the hash code), which the table reduces with `% capacity` to pick a bucket. It must stay repeatable: the same key always gives the same number.

</details>

2. What is a collision, and what are two ways to handle one?

<details><summary>Answer</summary>

Two different keys that belong to the same bucket. Chaining keeps a small list per bucket; open addressing moves a colliding key to the next free slot.

</details>

3. A chaining table has capacity 16 and 12 entries, with a limit of 0.75. What is its load factor, and what happens on the next new key?

<details><summary>Answer</summary>

`12 / 16 = 0.75`, exactly at the limit. The next new key makes it `13 / 16`, so the table doubles to capacity 32 and rehashes every entry.

</details>

4. Why can a resize not simply copy the old buckets into a bigger array?

<details><summary>Answer</summary>

The index is `hashCode % capacity`, so it changes with the capacity. Each key must move to its new bucket, or lookups would open the wrong one and miss it.

</details>

5. When does a lookup cost O(n), and how do you avoid it?

<details><summary>Answer</summary>

When many keys land in one bucket (a bad hash function, keys chosen to collide, or a table that never resizes). Use a hash function that spreads keys and keep the load factor bounded by resizing.

</details>

**Previous:** [Queues and Deques](../05-queues-and-deques/lesson.md) · **Next:** [Trees and Binary Trees](../07-trees-and-binary-trees/lesson.md)
