# Hashing, Hash Tables and Sets: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Queues and Deques](../05-queues-and-deques/lesson.md) and everything before it. Read the [Hashing, Hash Tables and Sets lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Turn number and text keys into hash codes and bucket indexes, and explain why some hash functions spread keys better than others.
- Find, count and predict collisions, and explain why keys that share a bucket still need a key comparison.
- Build a hash map with **separate chaining**: `set`, `get`, `has`, `delete`, with automatic resizing and rehashing.
- Compute load factors, decide when to grow or shrink a table, and count the work that resizing costs.
- Build a table with **open addressing** (linear probing): wrap-around probing, tombstones, clusters and growth.
- Build a hash set, a counter and several caches (hit counting, FIFO, LRU, expiry, rate limiting) on top of your own hash map.
- Show the O(n) worst case on purpose, and see why iteration order, mutable keys and key choice matter.
- Compare your own table with the built-in `Map`, and explain what the built-ins add.

## The concept in brief

A **hash table** stores entries in an array of **buckets**. A **hash function** turns a key into a whole number (the **hash code**), and `hashCode % capacity` picks the bucket. Looking up a key means computing that index and checking only the few entries stored there, so lookups cost O(1) **on average**.

```text
key "plum" --hash function--> 444107 --% 8--> bucket 3
   bucket 3: [ apple, plum ]     <- a collision: two keys, one bucket, so compare the keys
```

Two keys in one bucket (a **collision**) are handled by **chaining** (each bucket is a small list) or by **open addressing** (an entry moves to the next free slot, and deletions leave tombstones). The **load factor**, entries divided by buckets, stays low because the table doubles and **rehashes** when it fills. The worst case is O(n) when many keys share a bucket, and a hash table has no order.

## Syntax and important rules

```text
index = hashCode % capacity       the bucket for a key
load factor = size / capacity     resize when it goes ABOVE the limit (0.75 for chaining)
chain walk:  for (const entry of bucket) if (entry.key === key) ...
probe step:  index = (index + 1) % capacity     wrap from the last slot to slot 0
```

1. **Same key, same hash code.** Never use randomness or the clock in a hash function.
2. **Reduce after hashing**, and recompute indexes whenever the capacity changes.
3. **Compare the key itself** inside a bucket: a shared bucket never proves equality.
4. **One array per bucket.** Never `new Array(n).fill([])`.
5. **Rehash on resize**: every entry is placed again with the new capacity.
6. **Tombstones, not holes**: never set a probing slot back to `null` to delete.
7. **Bound every probe loop** by the capacity, so a full table cannot loop forever.
8. **No order:** do not depend on the order of keys, and do not change a key after storing it.

## Worked examples

### Worked Example 1: Bucket sizes

**Restate the task.** Given a list of whole-number keys and a capacity, return an array with one number per bucket: how many keys land there. The bucket for a key is `Math.abs(key) % capacity`.

**Inputs and outputs.** Input: `keys` (whole numbers, may repeat or be negative) and `capacity` (1 or more). Output: an array of `capacity` numbers.

**Solve it by hand first.** Keys `3, 11, 5, 19, 13` with capacity 8: the remainders are 3, 3, 5, 3, 5. So bucket 3 holds three keys, bucket 5 holds two, and the other six buckets hold none: `0 0 0 3 0 2 0 0`. With no keys the answer is all zeros.

**Pseudocode.**

```text
sizes = capacity zeros
for each key: sizes[abs(key) % capacity] = sizes[abs(key) % capacity] + 1
return sizes
```

**Code, with its verified output.**

```js
function bucketSizes(keys, capacity) {
  const sizes = [];
  for (let i = 0; i < capacity; i += 1) {
    sizes.push(0);
  }
  for (const key of keys) {
    sizes[Math.abs(key) % capacity] += 1;
  }
  return sizes;
}

console.log(bucketSizes([3, 11, 5, 19, 13], 8).join(' '));
console.log(bucketSizes([], 4).join(' '));
console.log(bucketSizes([-4, 4, 8], 4).join(' '));
```

```output
0 0 0 3 0 2 0 0
0 0 0 0
3 0 0 0
```

**Test.** A typical list, no keys, and keys that collide because `-4` and `4` share a bucket. **Cost.** O(capacity + n) time, O(capacity) extra space for the answer.

### Worked Example 2: Place a number in a probing table

**Restate the task.** A table is an array of slots; `null` means empty. Place a non-negative whole-number key in the first empty slot found by starting at `key % slots.length` and stepping forward, wrapping around. Return the slot index, or `-1` (changing nothing) when every slot is taken.

**Solve it by hand first.** Slots `_ _ _ 3 11 19 _ _` and key 27: start at `27 % 8 = 3`; slots 3, 4 and 5 are taken; slot 6 is empty, so 27 goes to 6. For key 15 in `8 _ _ _ _ _ _ 7`: start at 7 (taken), wrap to 0 (taken), then slot 1 is free.

**Pseudocode.**

```text
index = key % capacity
repeat at most capacity times:
    if slot[index] is empty: write key, return index
    index = (index + 1) % capacity
return -1
```

**Code, with its verified output.**

```js
function placeInSlots(slots, key) {
  const capacity = slots.length;
  let index = key % capacity;
  for (let probes = 0; probes < capacity; probes += 1) {
    if (slots[index] === null) {
      slots[index] = key;
      return index;
    }
    index = (index + 1) % capacity;
  }
  return -1;
}

const slots = [null, null, null, 3, 11, 19, null, null];
console.log(placeInSlots(slots, 27), slots.map((s) => (s === null ? '_' : s)).join(' '));
const ring = [8, null, null, null, null, null, null, 7];
console.log(placeInSlots(ring, 15), ring.map((s) => (s === null ? '_' : s)).join(' '));
const full = [1, 2, 3];
console.log(placeInSlots(full, 4), full.join(' '));
```

```output
6 _ _ _ 3 11 19 27 _
1 8 15 _ _ _ _ _ 7
-1 1 2 3
```

**Test.** A normal collision, a wrap-around and a full table. **Cost.** O(capacity) worst case, one probe on an empty home slot; O(1) extra space.

## How to use this file

1. **Set up once.** Create `practice.js` and paste the **kit** below. It holds the hash functions, `makeBuckets`, and `HashMap`: the chaining table from lesson Example 2, plus a `keys()` method that lists the keys in bucket order.

   ```js
   const assert = require('node:assert/strict');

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

   function hashKey(key) {
     if (typeof key === 'string') {
       return hashString(key);
     }
     if (Number.isInteger(key)) {
       return hashNumber(key);
     }
     throw new TypeError('keys must be strings or whole numbers');
   }

   function makeBuckets(capacity) {
     const buckets = [];
     for (let i = 0; i < capacity; i += 1) {
       buckets.push([]);
     }
     return buckets;
   }

   const MAX_LOAD = 0.75;

   class HashMap {
     constructor(capacity = 8) {
       this.capacity = capacity;
       this.buckets = makeBuckets(capacity);
       this.size = 0;
     }

     indexFor(key) {
       return hashKey(key) % this.capacity;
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

     keys() {
       const result = [];
       for (const bucket of this.buckets) {
         for (const entry of bucket) {
           result.push(entry.key);
         }
       }
       return result;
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
   ```

2. **One file per problem.** Paste the kit, then the starter code. A starter comment such as `// hashKey and makeBuckets (the kit) are available here` means those pieces come from the kit. Where a starter declares a name that the kit also declares (`PRIME` in Problems 8 and 20, `MAX_LOAD` in Problem 22, `makeBuckets` in Problem 7), keep only one copy. The classes in starters (`ChainTable`, `ProbingTable`, `LruCache` and so on) are complete except for the methods marked `TODO`; use the kit's `HashMap` only where the starter says it is available.
3. **Notation.** A bucket is an array of `{ key, value }` entries (or plain keys, when the problem says so). A probing slot is `null` (empty), a tombstone, or an entry. `_` in a drawing means an empty slot and `x` a tombstone.
4. **Try first, on paper.** Draw 4 or 8 buckets and place the keys by hand before you code.
5. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
6. **Test the edges yourself:** empty input, one key, keys that collide, a missing key, a full or empty table.
7. **No built-in shortcuts.** Where a problem asks you to build a table, do not use `Map`, `Set` or object keys inside it. The built-ins appear only in tests, as the correct answer to compare with.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add variations and reasoning). Problems 21-30 are Basic. Problems 31-40 are Intermediate. Problems 41-50 are Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Bucket for a Number | Beginner | index from a number key, negative keys |
| 2 | Sum of Character Codes | Beginner | the first, weak text hash |
| 3 | Bucket for a Word | Beginner | hash code, then `% capacity` |
| 4 | Do Two Words Collide | Beginner | defining a collision, anagrams |
| 5 | Load Factor | Beginner | entries divided by buckets, invalid capacity |
| 6 | Time to Resize | Beginner | strictly above the limit |
| 7 | Fix the Shared Buckets | Beginner | the `fill([])` aliasing bug |
| 8 | Position Matters | Beginner | the multiply-by-31 text hash |
| 9 | Find in a Bucket | Beginner | the chain walk, a stored zero |
| 10 | Put in a Bucket | Beginner | update or add, reporting which |
| 11 | Distribute the Words | Beginner | building buckets from a hash |
| 12 | Longest Chain | Beginner | the worst bucket |
| 13 | Count the Collisions | Beginner | keys minus occupied buckets |
| 14 | Scan or Jump | Beginner | why hashing is fast, counting comparisons |
| 15 | Which Keys Move | Beginner | why a resize must rehash |
| 16 | Capacity After Many Inserts | Beginner | simulating load-factor growth |
| 17 | Get from a Chained Table | Beginner | `get` and `has`, stored `undefined` |
| 18 | Delete from a Chained Table | Beginner | removing an entry, the size |
| 19 | Fix the Size Counter | Beginner | overwriting must not count twice |
| 20 | Order Matters for Pairs | Beginner | hashing two numbers |
| 21 | Resize and Rehash | Basic | moving every entry to new buckets |
| 22 | Grow Automatically | Basic | the load-factor rule inside `set` |
| 23 | Keys in Bucket Order | Basic | iteration order is bucket order |
| 24 | A HashSet on Your HashMap | Basic | a set as a map of `true` |
| 25 | Word Counter | Basic | a counter on top of a table |
| 26 | Cache Hit Rate | Basic | hits, misses and a ratio |
| 27 | Linear Probing: Find the Slot | Basic | probing a ring, stopping at an empty slot |
| 28 | Probe Counts | Basic | counting slots examined |
| 29 | Delete Without Breaking the Chain | Basic | tombstones |
| 30 | Check Against the Built-In Map | Basic | testing a table against `Map` |
| 31 | Same Contents, Different Layout | Intermediate | equality by content, not by layout |
| 32 | Count the Key Comparisons | Intermediate | the worst case with a bad hash |
| 33 | Spread of Two Hash Functions | Intermediate | comparing hash quality |
| 34 | Chain Length Histogram | Intermediate | a picture of how full buckets are |
| 35 | Longest Cluster | Intermediate | runs of full slots on a ring |
| 36 | Reuse a Tombstone | Intermediate | insert after a full search |
| 37 | Linked Chains in the Buckets | Intermediate | nodes instead of arrays |
| 38 | Pick the Capacity | Intermediate | patterned keys and the table size |
| 39 | Capped FIFO Cache | Intermediate | eviction with a table and a queue |
| 40 | Keys Must Not Change | Intermediate | copying a key on insert |
| 41 | Session Store with Expiry | Medium | lazy expiry and purging |
| 42 | Insertion-Ordered HashMap | Medium | a table plus a doubly linked list |
| 43 | LRU Cache | Medium | recency order in O(1) |
| 44 | Open Addressing Table with Growth | Medium | a complete probing map |
| 45 | Rate Limiter by Fixed Window | Medium | counters that reset per window |
| 46 | Hash Flooding: Build Colliding Words | Medium | the worst case on purpose |
| 47 | Rehash Cost Over Time | Medium | counting the work of growth |
| 48 | Shrink After Many Deletes | Medium | a shrink rule that avoids thrashing |
| 49 | Load Factor Trade-off | Medium | speed against memory |
| 50 | Design a HashMap Class | Medium | a complete map and its tests |

## Problems

### Problem 01: Bucket for a Number

- **Difficulty:** Beginner
- **Concepts:** `%`, `Math.abs`, bucket index
- **Problem description:** A hash table with `capacity` buckets numbered `0` to `capacity - 1` must choose a bucket for a whole-number key. Use the number itself as its hash code (without a minus sign) and reduce it with the remainder operator, so that the answer always lands inside the table.
- **Input:** `key`, a whole number that may be negative; `capacity`, the number of buckets.
- **Output:** The bucket index, from `0` to `capacity - 1`.
- **Constraints:** `capacity >= 1`; `-1000000 <= key <= 1000000`. Negative keys use their absolute value, so `-42` and `42` share a bucket.
- **Example:**

  ```text
  Input:  bucketForNumber(42, 8)
  Output: 2
  Input:  bucketForNumber(-42, 8)
  Output: 2
  Input:  bucketForNumber(16, 8)
  Output: 0
  ```

- **Explanation:** `42 = 5 * 8 + 2`, so the remainder is `2`. For `-42` the minus sign is dropped first, because `-42 % 8` is `-2`, which is not a bucket. `16` divides evenly by `8`, so the remainder is `0`.
- **Hints:**
  - **Hint 1:** What values can `x % 8` give for a positive `x`? What does `-42 % 8` give?
  - **Hint 2:** Remove the minus sign with `Math.abs` before using `%`.
  - **Hint 3:** Take the absolute value of `key`, then return its remainder after dividing by `capacity`.
- **Starter code:**

  ```js
  function bucketForNumber(key, capacity) {
    // TODO: return the bucket index for key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Sum of Character Codes

- **Difficulty:** Beginner
- **Concepts:** `charCodeAt`, loop, accumulator, a first (weak) hash function
- **Problem description:** The simplest hash function for text adds up the code of every letter. Write `charCodeSum`. It ignores the order of the letters, which is exactly its weakness: you will see why in Problem 4.
- **Input:** `text`, a string (possibly empty).
- **Output:** The sum of `text.charCodeAt(i)` over every position `i`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  charCodeSum('ab')
  Output: 195
  Input:  charCodeSum('')
  Output: 0
  Input:  charCodeSum('cat')   and   charCodeSum('act')
  Output: 312   and   312
  ```

- **Explanation:** `'a'` is code 97 and `'b'` is 98, and `97 + 98 = 195`. The empty string has no letters, so the total stays at its start value `0`. "cat" and "act" use the same letters, so their sums are equal.
- **Hints:**
  - **Hint 1:** `text.charCodeAt(i)` gives the number for the letter at position `i`.
  - **Hint 2:** Keep a running total that starts at `0` and loop over every position.
  - **Hint 3:** `total = 0; for i from 0 while i < text.length: total = total + text.charCodeAt(i); return total`.
- **Starter code:**

  ```js
  function charCodeSum(text) {
    // TODO: add up the character code of every letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Bucket for a Word

- **Difficulty:** Beginner
- **Concepts:** hash code, `% capacity`, reusing a helper
- **Problem description:** Combine two steps. First turn the word into a hash code by adding up its letter codes (the function from Problem 2). Then squeeze the hash code into the table with the remainder operator. Return the bucket index.
- **Input:** `word`, a string; `capacity`, the number of buckets.
- **Output:** The bucket index, from `0` to `capacity - 1`.
- **Constraints:** `capacity >= 1`; `0 <= word.length <= 1000`.
- **Example:**

  ```text
  Input:  bucketForWord('cat', 8)
  Output: 0
  Input:  bucketForWord('dog', 8)
  Output: 2
  Input:  bucketForWord('', 5)
  Output: 0
  ```

- **Explanation:** The codes of "cat" add up to `312`, and `312 % 8 = 0`. "dog" adds up to `314`, and `314 % 8 = 2`. The empty word has hash code `0`, so its bucket is `0`.
- **Hints:**
  - **Hint 1:** Two steps: hash code first, then reduce.
  - **Hint 2:** Reuse `charCodeSum` (copy it from your Problem 2 solution) so that you do not rewrite the loop.
  - **Hint 3:** The hash code is the letter sum of the word; the answer is the remainder of that sum after dividing by `capacity`.
- **Starter code:**

  ```js
  // charCodeSum from Problem 2 is available here.
  function bucketForWord(word, capacity) {
    // TODO: hash the word, then reduce the hash code to a bucket index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Do Two Words Collide

- **Difficulty:** Beginner
- **Concepts:** collision, bucket comparison, anagrams
- **Problem description:** Two **different** keys collide when they are sent to the same bucket. Using the weak letter-sum hash and a table with `capacity` buckets, decide whether two words collide. A word compared with itself is one key, not a collision.
- **Input:** `wordA` and `wordB`, strings; `capacity`, the number of buckets.
- **Output:** `true` when the words are different and share a bucket, otherwise `false`.
- **Constraints:** `capacity >= 1`; words have at most 1000 letters.
- **Example:**

  ```text
  Input:  wordsCollide('listen', 'silent', 8)
  Output: true
  Input:  wordsCollide('cat', 'dog', 8)
  Output: false
  Input:  wordsCollide('cat', 'cat', 8)
  Output: false
  ```

- **Explanation:** "listen" and "silent" have the same letters, so the same sum (`655`) and the same bucket, whatever the capacity. "cat" goes to bucket 0 and "dog" to bucket 2. The last pair is the same word, so there is only one key.
- **Hints:**
  - **Hint 1:** A collision needs two conditions. Which two?
  - **Hint 2:** Compare the words with `!==` and the buckets with `===`.
  - **Hint 3:** Work out the bucket of each word (letter sum, then remainder). The answer is true when the words are not the same word and the two buckets are the same number.
- **Starter code:**

  ```js
  // charCodeSum from Problem 2 is available here.
  function wordsCollide(wordA, wordB, capacity) {
    // TODO: true only for two different words in the same bucket
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Load Factor

- **Difficulty:** Beginner
- **Concepts:** load factor, division, validating input
- **Problem description:** The **load factor** of a hash table is its number of entries divided by its number of buckets. Compute it. A table with fewer than one bucket makes no sense, so throw a `RangeError` with the message `capacity must be at least 1`.
- **Input:** `size`, the number of entries (`0` or more); `capacity`, the number of buckets.
- **Output:** `size / capacity`, a number that may exceed `1` for a chaining table.
- **Constraints:** `size >= 0`, whole numbers. If `capacity < 1`, throw a `RangeError`.
- **Example:**

  ```text
  Input:  loadFactor(6, 8)
  Output: 0.75
  Input:  loadFactor(10, 4)
  Output: 2.5
  Input:  loadFactor(3, 0)
  Output: throws RangeError: capacity must be at least 1
  ```

- **Explanation:** `6 / 8` is `0.75`. Ten entries in four buckets means `2.5` entries per bucket on average, which is allowed for chaining. With zero buckets the division would give `Infinity`, so the function refuses it.
- **Hints:**
  - **Hint 1:** What should happen before the division when `capacity` is `0`?
  - **Hint 2:** Use `throw new RangeError('...')` as you did in the error-handling lesson.
  - **Hint 3:** If `capacity < 1`, throw the error; otherwise return `size / capacity`.
- **Starter code:**

  ```js
  function loadFactor(size, capacity) {
    // TODO: return size / capacity, or throw a RangeError for capacity < 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Time to Resize

- **Difficulty:** Beginner
- **Concepts:** load factor, strict comparison, a resize rule
- **Problem description:** A chaining table resizes when its load factor goes **above** a limit called `maxLoad` (the lesson uses `0.75`). Write the test that the table runs after every insert. Being exactly at the limit is still acceptable, so the comparison must be strict.
- **Input:** `size`, the number of entries; `capacity`, the number of buckets; `maxLoad`, the limit.
- **Output:** `true` when `size / capacity` is greater than `maxLoad`, otherwise `false`.
- **Constraints:** `capacity >= 1`; `size >= 0`; `0 < maxLoad <= 2`. All tests use values such as `0.75` and `0.5` that division represents exactly.
- **Example:**

  ```text
  Input:  needsResize(7, 8, 0.75)
  Output: true
  Input:  needsResize(6, 8, 0.75)
  Output: false
  Input:  needsResize(0, 8, 0.75)
  Output: false
  ```

- **Explanation:** `7 / 8 = 0.875`, which is above `0.75`. `6 / 8 = 0.75` is equal to the limit, not above it, so the table waits. An empty table has load factor `0`.
- **Hints:**
  - **Hint 1:** Which comparison operator means "strictly greater"?
  - **Hint 2:** Compute the load factor first, then compare it with `maxLoad`.
  - **Hint 3:** Divide `size` by `capacity` to get the load factor, then answer whether that number is bigger than `maxLoad`.
- **Starter code:**

  ```js
  function needsResize(size, capacity, maxLoad) {
    // TODO: true only when the load factor is above maxLoad
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Fix the Shared Buckets

- **Difficulty:** Beginner
- **Concepts:** aliasing, `fill` with an array, separate buckets
- **Problem description:** A hash table needs `capacity` empty buckets. This version of `makeBuckets` looks fine, but after `buckets[0].push('x')` every bucket contains `'x'`. Find out why and fix it so that every bucket is its own array.
- **Input:** `capacity`, the number of buckets.
- **Output:** An array of `capacity` separate empty arrays.
- **Constraints:** `0 <= capacity <= 1000`.
- **Example:**

  ```text
  Input:  const b = makeBuckets(3); b[0].push('x'); b
  Output: [ [ 'x' ], [], [] ]
  Input:  makeBuckets(0)
  Output: []
  ```

- **Explanation:** `fill([])` creates **one** empty array and puts a reference to that same array in every position (the aliasing rule from the references lesson). Pushing into `b[0]` therefore changes all of them. Each position needs its own `[]`.
- **Hints:**
  - **Hint 1:** How many times is the expression `[]` evaluated by `fill([])`?
  - **Hint 2:** Build the array in a loop and create a new `[]` on every turn.
  - **Hint 3:** `buckets = []; repeat capacity times: buckets.push([])`; return `buckets`.
- **Starter code:**

  ```js
  function makeBuckets(capacity) {
    // BUG: fill puts the very same array into every position.
    return new Array(capacity).fill([]);
    // TODO: fix it so that every bucket is its own array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Position Matters

- **Difficulty:** Beginner
- **Concepts:** polynomial hash, running value, `% PRIME`
- **Problem description:** The letter-sum hash cannot tell "cat" from "act". A better rule reads the word like the digits of a number. Start with `hash = 0`. For every letter, in order, replace `hash` with `(hash * 31 + letterCode) % PRIME`, where `PRIME` is `1000003`. Because the earlier letters keep being multiplied by `31`, the position of each letter changes the result.
- **Input:** `text`, a string (possibly empty).
- **Output:** The hash code, a whole number from `0` to `1000002`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  polynomialHash('cat')
  Output: 98262
  Input:  polynomialHash('act')
  Output: 96402
  Input:  polynomialHash('')
  Output: 0
  ```

- **Explanation:** For "cat": `99`, then `99 * 31 + 97 = 3166`, then `3166 * 31 + 116 = 98262`. For "act" the same letters in a different order give `96402`, so the two words no longer collide. The empty word never enters the loop and stays `0`.
- **Hints:**
  - **Hint 1:** You need one variable that carries the hash from letter to letter.
  - **Hint 2:** Multiply by `31` **before** adding the new letter's code, and take `% PRIME` inside the loop.
  - **Hint 3:** `hash = 0; for each position i: hash = (hash * 31 + text.charCodeAt(i)) % PRIME`; return `hash`.
- **Starter code:**

  ```js
  const PRIME = 1000003;

  function polynomialHash(text) {
    // TODO: fold every letter into a running hash with * 31 and % PRIME
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Find in a Bucket

- **Difficulty:** Beginner
- **Concepts:** chain walk, comparing keys, `undefined` for missing
- **Problem description:** In a chaining table a bucket is an array of `{ key, value }` entries. Write the search that every `get` is built on: return the value stored for `key` in this bucket, or `undefined` when the key is not there. Several keys can share one bucket, so the keys must be compared.
- **Input:** `bucket`, an array of `{ key, value }` entries; `key`, the key to find.
- **Output:** The value of the entry whose key is strictly equal to `key`, or `undefined`.
- **Constraints:** The bucket holds at most 100 entries and no key appears twice. A stored value may be `0`, `''` or `false`.
- **Example:**

  ```text
  Input:  bucketGet([{ key: 'a', value: 1 }, { key: 'b', value: 2 }], 'b')
  Output: 2
  Input:  bucketGet([{ key: 'a', value: 1 }], 'z')
  Output: undefined
  Input:  bucketGet([{ key: 'z', value: 0 }], 'z')
  Output: 0
  ```

- **Explanation:** The walk skips `'a'` and stops at `'b'`. For `'z'` it reaches the end and gives up. In the last case the key is found and its value is `0`, which is a real stored value.
- **Hints:**
  - **Hint 1:** Visit the entries one by one and compare `entry.key` with `key`.
  - **Hint 2:** Return as soon as you find a match. Do not decide by whether the value is truthy.
  - **Hint 3:** `for each entry in bucket: if entry.key === key, return entry.value`; after the loop `return undefined`.
- **Starter code:**

  ```js
  function bucketGet(bucket, key) {
    // TODO: return the value stored for key, or undefined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Put in a Bucket

- **Difficulty:** Beginner
- **Concepts:** update or insert, reporting what happened, mutating a bucket
- **Problem description:** Write the insert that every `set` is built on. If an entry with `key` already exists in the bucket, replace its value. Otherwise add a new `{ key, value }` entry at the end. Return `true` when a **new** entry was added and `false` when an old one was updated, so the table knows whether its size grew.
- **Input:** `bucket`, an array of `{ key, value }` entries (changed in place); `key`; `value`.
- **Output:** `true` if a new entry was added, `false` if an existing entry was updated.
- **Constraints:** No key appears twice in the bucket.
- **Example:**

  ```text
  Input:  const bucket = [];  bucketPut(bucket, 'a', 1)
  Output: true      (bucket is now [{ key: 'a', value: 1 }])
  Input:  bucketPut(bucket, 'a', 5)
  Output: false     (bucket is now [{ key: 'a', value: 5 }])
  ```

- **Explanation:** The first call finds no `'a'`, so it pushes a new entry. The second call finds `'a'` and only changes its value, so the bucket still has one entry.
- **Hints:**
  - **Hint 1:** Search first, change second.
  - **Hint 2:** If the search finds an entry, assign `entry.value = value` and return `false`.
  - **Hint 3:** `for each entry: if entry.key === key, set entry.value, return false`; after the loop `bucket.push({ key, value })` and `return true`.
- **Starter code:**

  ```js
  function bucketPut(bucket, key, value) {
    // TODO: update the existing entry or add a new one; report which happened
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Distribute the Words

- **Difficulty:** Beginner
- **Concepts:** building buckets, placing keys by their hash, insertion order inside a bucket
- **Problem description:** Put a list of words into a table with `capacity` buckets, using the letter-sum hash and `% capacity` to choose each bucket. Return the buckets: an array of `capacity` arrays, each holding the words that landed there, in the order they were given. Every word is stored, so repeated words are repeated.
- **Input:** `words`, an array of strings; `capacity`, the number of buckets.
- **Output:** An array of `capacity` arrays of words.
- **Constraints:** `capacity >= 1`; `0 <= words.length <= 1000`.
- **Example:**

  ```text
  Input:  distributeWords(['cat', 'dog', 'act'], 4)
  Output: [ [ 'cat', 'act' ], [], [ 'dog' ], [] ]
  Input:  distributeWords([], 3)
  Output: [ [], [], [] ]
  ```

- **Explanation:** "cat" and "act" both have letter sum `312`, and `312 % 4 = 0`, so they share bucket 0 in the order they arrived. "dog" has sum `314`, and `314 % 4 = 2`. The other buckets stay empty. With no words the result is just empty buckets.
- **Hints:**
  - **Hint 1:** Create the buckets first, each one a separate array (Problem 7).
  - **Hint 2:** For each word, find its bucket as in Problem 3 and push the word there.
  - **Hint 3:** `buckets = capacity separate empty arrays; for each word: buckets[letterSum(word) % capacity].push(word)`; return `buckets`.
- **Starter code:**

  ```js
  // charCodeSum (Problem 2) and makeBuckets (Problem 7) are available here.
  function distributeWords(words, capacity) {
    // TODO: return the buckets with every word placed in its bucket
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Longest Chain

- **Difficulty:** Beginner
- **Concepts:** the longest bucket, running maximum, worst-case lookup
- **Problem description:** The cost of a lookup in a chaining table is the length of the chain it must walk, so the **longest chain** is the table's worst case. Given the buckets, return the length of the longest one. A table with no entries has a longest chain of `0`.
- **Input:** `buckets`, an array of arrays (the items inside do not matter).
- **Output:** The largest `bucket.length`, or `0` when there are no buckets or all are empty.
- **Constraints:** `0 <= buckets.length <= 1000`.
- **Example:**

  ```text
  Input:  longestChain([['a', 'b'], [], ['c']])
  Output: 2
  Input:  longestChain([[], []])
  Output: 0
  Input:  longestChain([])
  Output: 0
  ```

- **Explanation:** The chains have lengths `2`, `0` and `1`, and the largest is `2`. In the other two examples there is no entry at all, so the answer starts and stays at `0`.
- **Hints:**
  - **Hint 1:** You need one variable that remembers the longest length seen so far.
  - **Hint 2:** What should that variable start at, so that an empty list of buckets still gives the right answer?
  - **Hint 3:** `longest = 0; for each bucket: if bucket.length > longest, longest = bucket.length`; return `longest`.
- **Starter code:**

  ```js
  function longestChain(buckets) {
    // TODO: return the length of the longest bucket
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Count the Collisions

- **Difficulty:** Beginner
- **Concepts:** collision counting, tracking used buckets
- **Problem description:** Insert whole-number keys one at a time into a table with `capacity` buckets, where the bucket of a key is `key % capacity`. A key **collides** when it arrives at a bucket that already holds an earlier key. Return how many keys collide.
- **Input:** `keys`, an array of distinct non-negative whole numbers; `capacity`, the number of buckets.
- **Output:** The number of keys that land in an already occupied bucket.
- **Constraints:** `capacity >= 1`; `0 <= keys.length <= 1000`.
- **Example:**

  ```text
  Input:  countCollisions([3, 11, 19, 5], 8)
  Output: 2
  Input:  countCollisions([1, 2, 3], 8)
  Output: 0
  Input:  countCollisions([0, 8, 16, 24], 8)
  Output: 3
  ```

- **Explanation:** `3 % 8 = 3` takes bucket 3. `11 % 8 = 3` and `19 % 8 = 3` arrive at an occupied bucket, so that is two collisions. `5` is alone in bucket 5. In the last example all four keys want bucket 0: the first is fine and the other three collide.
- **Hints:**
  - **Hint 1:** You need to remember which buckets have been used so far.
  - **Hint 2:** An array of `capacity` booleans, all `false` at the start, works as the memory.
  - **Hint 3:** `for each key: index = key % capacity; if used[index], collisions + 1; otherwise used[index] = true`.
- **Starter code:**

  ```js
  function countCollisions(keys, capacity) {
    // TODO: count the keys that arrive at an already used bucket
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Scan or Jump

- **Difficulty:** Beginner
- **Concepts:** why hashing is fast, counting comparisons, bucket index
- **Problem description:** Count the work of finding one number in a chaining table, two ways. Bucket `i` holds the stored numbers whose remainder after dividing by `buckets.length` is `i`, in insertion order. **Scan** walks bucket 0, bucket 1, and so on until it reaches the key. **Jump** goes straight to the key's own bucket. Count the numbers each method examines (the key itself counts when found; a missing key means examining everything the method walks).
- **Input:** `buckets`, an array of arrays of numbers placed as described; `key`, a non-negative whole number.
- **Output:** An object `{ scan, jump }` with the two counts.
- **Constraints:** `1 <= buckets.length <= 1000`; the buckets are consistent with the placement rule.
- **Example:**

  ```text
  Input:  buckets = [[8], [9, 1], [], [3, 11, 19]]  and  key = 19
  Output: { scan: 6, jump: 3 }
  Input:  same buckets, key = 7 (absent)
  Output: { scan: 6, jump: 3 }
  Input:  same buckets, key = 8
  Output: { scan: 1, jump: 1 }
  ```

- **Explanation:** For `19`, the scan examines `8, 9, 1, 3, 11, 19` (six numbers); the jump opens bucket `19 % 4 = 3` and examines `3, 11, 19` (three). For the absent `7`, the scan examines all six and the jump all of bucket 3. `8` is both the first number and alone in its bucket.
- **Hints:**
  - **Hint 1:** Do the two counts separately; they are two small loops.
  - **Hint 2:** For the scan, stop as soon as you examine the key. For the jump, compute `key % buckets.length` first.
  - **Hint 3:** `scan: for each bucket, for each number: scan + 1; stop everything if the number is the key`. `jump: look only inside bucket key % length, counting up to and including the key`.
- **Starter code:**

  ```js
  function scanAndJumpCosts(buckets, key) {
    // TODO: return { scan, jump }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Which Keys Move

- **Difficulty:** Beginner
- **Concepts:** rehashing, capacity change, bucket comparison
- **Problem description:** When a table grows, a key stays in its bucket only if its index happens to come out the same with the new capacity. List the keys whose bucket changes. This is why a resize must **rehash** every entry instead of copying the old buckets.
- **Input:** `keys`, an array of non-negative whole numbers; `oldCapacity` and `newCapacity`, both at least `1`. The bucket of a key is `key % capacity`.
- **Output:** The keys whose bucket differs between the two capacities, in the order given.
- **Constraints:** `0 <= keys.length <= 1000`.
- **Example:**

  ```text
  Input:  keysThatMove([5, 9, 2, 14], 4, 8)
  Output: [ 5, 14 ]
  Input:  keysThatMove([1, 2, 3], 8, 8)
  Output: []
  Input:  keysThatMove([0, 8, 16], 8, 16)
  Output: [ 8 ]
  ```

- **Explanation:** With capacity 4 the buckets are `1, 1, 2, 2`; with capacity 8 they are `5, 1, 2, 6`. Keys `5` and `14` changed bucket; `9` and `2` did not. If the capacity does not change, nothing moves. For `[0, 8, 16]` going from 8 to 16 buckets, only `8` moves (from bucket 0 to bucket 8).
- **Hints:**
  - **Hint 1:** Compute each key's bucket twice, once per capacity.
  - **Hint 2:** Keep the key when the two buckets are different. Build the answer in the same order as the input.
  - **Hint 3:** `result = []; for each key: if key % oldCapacity !== key % newCapacity, push key`.
- **Starter code:**

  ```js
  function keysThatMove(keys, oldCapacity, newCapacity) {
    // TODO: return the keys whose bucket changes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Capacity After Many Inserts

- **Difficulty:** Beginner
- **Concepts:** load-factor growth, simulation with a loop, doubling
- **Problem description:** A chaining table starts empty with `startCapacity` buckets. Insert `inserts` new distinct keys, one at a time. After each insert, **while** the load factor `size / capacity` is above `maxLoad`, double the capacity. Return the capacity at the end.
- **Input:** `startCapacity`, `inserts`, `maxLoad`.
- **Output:** The final capacity, a whole number.
- **Constraints:** `1 <= startCapacity <= 1000`; `0 <= inserts <= 100000`; `0 < maxLoad <= 2`.
- **Example:**

  ```text
  Input:  capacityAfterInserts(8, 6, 0.75)
  Output: 8
  Input:  capacityAfterInserts(8, 13, 0.75)
  Output: 32
  Input:  capacityAfterInserts(4, 0, 0.75)
  Output: 4
  ```

- **Explanation:** Six entries in eight buckets is exactly `0.75`, not above it, so nothing grows. The 7th insert makes `7 / 8` too big, so the capacity becomes 16. The 13th insert makes `13 / 16 = 0.8125`, so it doubles again to 32. With no inserts the capacity never changes.
- **Hints:**
  - **Hint 1:** Simulate the inserts: keep a `size` and a `capacity`.
  - **Hint 2:** After each insert, test the load factor. Why might one doubling not be enough when `startCapacity` is tiny? (Think of `1` bucket and `maxLoad` of `0.25`.)
  - **Hint 3:** `size = 0; repeat inserts times: size + 1; while size / capacity > maxLoad: capacity * 2`; return `capacity`.
- **Starter code:**

  ```js
  function capacityAfterInserts(startCapacity, inserts, maxLoad) {
    // TODO: simulate the inserts and return the final capacity
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Get from a Chained Table

- **Difficulty:** Beginner
- **Concepts:** `get` and `has`, chain walk, a stored `undefined`
- **Problem description:** The class `ChainTable` below is a chaining table that never resizes. Its constructor and `set` are finished. Write `get(key)`, which returns the stored value or `undefined` when the key is missing, and `has(key)`, which tells whether the key is stored. A key can be stored **with** the value `undefined`, so `has` cannot be written as `get(key) !== undefined`.
- **Input:** `key`, a string or a whole number.
- **Output:** `get`: the value or `undefined`. `has`: `true` or `false`.
- **Constraints:** Keys are strings or whole numbers; values are anything.
- **Example:**

  ```text
  Input:  table.set('a', 1);  table.set('b', undefined);
          table.get('a')   table.get('zz')   table.has('b')   table.has('zz')
  Output: 1                undefined         true             false
  ```

- **Explanation:** `'a'` is found in its bucket, so `get` gives `1`. `'zz'` is not stored, so `get` gives `undefined`. `'b'` **is** stored, with the value `undefined`, so `has('b')` must be `true` even though `get('b')` also gives `undefined`.
- **Hints:**
  - **Hint 1:** Both methods start by finding the key's bucket with `indexFor` and walking it.
  - **Hint 2:** `has` should answer "did the walk find an entry?", not "is the value defined?".
  - **Hint 3:** Walk `this.buckets[this.indexFor(key)]`; when `entry.key === key`, `get` returns `entry.value` and `has` returns `true`; after the walk, `get` returns `undefined` and `has` returns `false`.
- **Starter code:**

  ```js
  // hashKey and makeBuckets (the kit) are available here.
  class ChainTable {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.buckets = makeBuckets(capacity);
      this.size = 0;
    }

    indexFor(key) {
      return hashKey(key) % this.capacity;
    }

    set(key, value) {
      const bucket = this.buckets[this.indexFor(key)];
      for (const entry of bucket) {
        if (entry.key === key) {
          entry.value = value;
          return;
        }
      }
      bucket.push({ key, value });
      this.size += 1;
    }

    get(key) {
      // TODO: return the stored value, or undefined when the key is missing
    }

    has(key) {
      // TODO: return true when the key is stored, even if its value is undefined
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Delete from a Chained Table

- **Difficulty:** Beginner
- **Concepts:** removing from a chain, `splice`, keeping `size` correct
- **Problem description:** In this `ChainTable`, `set` and `get` are finished. Write `delete(key)`. It removes the entry for `key` from its bucket and reduces `size`. It returns `true` when something was removed and `false` when the key was not stored. The other entries in the same bucket must stay.
- **Input:** `key`, a string or a whole number.
- **Output:** `true` if the key was removed, otherwise `false`.
- **Constraints:** Keys are strings or whole numbers; the table never resizes.
- **Example:**

  ```text
  Input:  table.set(3, 'a'); table.set(11, 'b'); table.set(19, 'c');   (all in bucket 3)
          table.delete(11)   table.delete(11)   table.get(19)   table.size
  Output: true               false              'c'             2
  ```

- **Explanation:** Keys 3, 11 and 19 all land in bucket 3 (capacity 8), so the chain is `3, 11, 19`. Deleting 11 removes the middle entry and leaves `3, 19`. A second delete finds nothing, so it returns `false` and the size stays `2`.
- **Hints:**
  - **Hint 1:** Find the bucket, then look for the position of the entry inside it.
  - **Hint 2:** `bucket.splice(position, 1)` removes one entry at `position`. Reduce `size` only when you removed something.
  - **Hint 3:** `for each position i in the bucket: if bucket[i].key === key, remove position i, size - 1, return true`; after the loop `return false`.
- **Starter code:**

  ```js
  // hashKey and makeBuckets (the kit) are available here.
  class ChainTable {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.buckets = makeBuckets(capacity);
      this.size = 0;
    }

    indexFor(key) {
      return hashKey(key) % this.capacity;
    }

    set(key, value) {
      const bucket = this.buckets[this.indexFor(key)];
      for (const entry of bucket) {
        if (entry.key === key) {
          entry.value = value;
          return;
        }
      }
      bucket.push({ key, value });
      this.size += 1;
    }

    get(key) {
      for (const entry of this.buckets[this.indexFor(key)]) {
        if (entry.key === key) {
          return entry.value;
        }
      }
      return undefined;
    }

    delete(key) {
      // TODO: remove the entry for key; return true if removed, false if it was missing
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Size Counter

- **Difficulty:** Beginner
- **Concepts:** update versus insert, early `return`, keeping `size` honest
- **Problem description:** This `ChainTable.set` has a bug. After `set('a', 1)` and `set('a', 2)` the table reports `size` `2` and holds two entries for the key `'a'`, but a table stores each key once. Fix `set` so that setting an existing key only updates its value.
- **Input:** `key` and `value` for `set`.
- **Output:** `set` returns nothing. Afterwards `size` counts each distinct key once, and `get(key)` returns the newest value.
- **Constraints:** Keys are strings or whole numbers; the table never resizes.
- **Example:**

  ```text
  Input:  table.set('a', 1);  table.set('a', 2);  table.set('b', 3);
          table.size   table.get('a')   table.get('b')
  Output: 2            2                3
  ```

- **Explanation:** There are two distinct keys, `'a'` and `'b'`, so `size` must be `2`. The buggy version updates `'a'` and then still pushes a second entry and adds one to `size`, giving `3`.
- **Hints:**
  - **Hint 1:** Trace `set('a', 2)` by hand when `'a'` is already stored. Which lines run after the value is updated?
  - **Hint 2:** Once an existing entry has been updated, the method has nothing left to do.
  - **Hint 3:** Inside the loop, after changing `entry.value`, leave the method immediately (a `return`) so that the push and the size change are skipped.
- **Starter code:**

  ```js
  // hashKey and makeBuckets (the kit) are available here.
  class ChainTable {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.buckets = makeBuckets(capacity);
      this.size = 0;
    }

    indexFor(key) {
      return hashKey(key) % this.capacity;
    }

    set(key, value) {
      const bucket = this.buckets[this.indexFor(key)];
      for (const entry of bucket) {
        if (entry.key === key) {
          entry.value = value;
        }
      }
      // BUG: the lines below also run when the key was already stored.
      bucket.push({ key, value });
      this.size += 1;
      // TODO: an existing key must be updated in place, with no new entry and no size change
    }

    get(key) {
      for (const entry of this.buckets[this.indexFor(key)]) {
        if (entry.key === key) {
          return entry.value;
        }
      }
      return undefined;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Order Matters for Pairs

- **Difficulty:** Beginner
- **Concepts:** hashing two numbers, order sensitivity, `% PRIME`
- **Problem description:** A grid program wants to store points `(x, y)` in a hash table, so it needs a hash code for a pair of numbers. Adding the two numbers is a poor idea, because `(1, 2)` and `(2, 1)` would collide, and so would every pair with the same sum. Use the same trick as the text hash: `(x * 31 + y) % PRIME`, with `PRIME` equal to `1000003`.
- **Input:** `x` and `y`, non-negative whole numbers.
- **Output:** The hash code `(x * 31 + y) % 1000003`.
- **Constraints:** `0 <= x, y <= 1000000`.
- **Example:**

  ```text
  Input:  hashPair(1, 2)
  Output: 33
  Input:  hashPair(2, 1)
  Output: 63
  Input:  hashPair(1000000, 5)
  Output: 999915
  ```

- **Explanation:** `1 * 31 + 2 = 33` and `2 * 31 + 1 = 63`: swapping the numbers changes the hash code, so the two points no longer collide automatically. For `(1000000, 5)` the product `31000005` is larger than `PRIME`, so the remainder `999915` is returned.
- **Hints:**
  - **Hint 1:** Think of `x` as the "earlier letter" and `y` as the "next letter" of a two-letter word.
  - **Hint 2:** Multiply `x` by `31`, add `y`, and reduce the result with `%`.
  - **Hint 3:** Compute `x * 31 + y`, then return its remainder after dividing by `PRIME`.
- **Starter code:**

  ```js
  const PRIME = 1000003;

  function hashPair(x, y) {
    // TODO: return a hash code for the pair that depends on the order of x and y
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Resize and Rehash

- **Difficulty:** Basic
- **Concepts:** `resize`, rehashing, changing `capacity` before computing indexes
- **Problem description:** This `ChainTable` never grows by itself. Write `resize(newCapacity)`, the method a growing table calls. It must create `newCapacity` empty buckets and place **every** entry again, using the new capacity. Visit the old buckets from bucket 0 upward and each bucket from front to back, so the result is predictable. `size` does not change.
- **Input:** `newCapacity`, a whole number of at least `1`.
- **Output:** Nothing. Afterwards `capacity` is `newCapacity`, every key is still found by `get`, and the entries sit in the buckets that `key % newCapacity` chooses (for whole-number keys below `1000003`).
- **Constraints:** The table holds at most 1000 entries. Keys are strings or whole numbers.
- **Example:**

  ```text
  Input:  const table = new ChainTable(4);  set 5, 9, 2, 14;  table.resize(8);
          table.capacity   table.buckets[1]   table.buckets[5]   table.buckets[6]
  Output: 8                [ 9 ]              [ 5 ]              [ 14 ]
  ```

- **Explanation:** With 4 buckets the keys sit as `1: 5, 9` and `2: 2, 14`. With 8 buckets the indexes are `5 % 8 = 5`, `9 % 8 = 1`, `2 % 8 = 2` and `14 % 8 = 6`. Copying the old buckets would leave `5` in bucket 1, where a lookup for `5` would never look.
- **Hints:**
  - **Hint 1:** The index of a key depends on `this.capacity`. What must be true about `this.capacity` before you call `indexFor` for the new buckets?
  - **Hint 2:** Keep the old buckets in a local variable, assign the new empty buckets to `this.buckets`, then walk the old ones.
  - **Hint 3:** `oldBuckets = this.buckets; this.capacity = newCapacity; this.buckets = new empty buckets; for each old bucket, for each entry: push the entry onto this.buckets[this.indexFor(entry.key)]`.
- **Starter code:**

  ```js
  // hashKey and makeBuckets (the kit) are available here.
  class ChainTable {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.buckets = makeBuckets(capacity);
      this.size = 0;
    }

    indexFor(key) {
      return hashKey(key) % this.capacity;
    }

    set(key, value) {
      const bucket = this.buckets[this.indexFor(key)];
      for (const entry of bucket) {
        if (entry.key === key) {
          entry.value = value;
          return;
        }
      }
      bucket.push({ key, value });
      this.size += 1;
    }

    get(key) {
      for (const entry of this.buckets[this.indexFor(key)]) {
        if (entry.key === key) {
          return entry.value;
        }
      }
      return undefined;
    }

    resize(newCapacity) {
      // TODO: place every entry again, using the new capacity
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Grow Automatically

- **Difficulty:** Basic
- **Concepts:** the load-factor rule inside `set`, overwrite versus insert
- **Problem description:** This `ChainTable` already has a working `resize`. Finish `set` so that the table grows by itself: after adding a **new** key, if `size / capacity` is above `MAX_LOAD` (`0.75`), call `resize(this.capacity * 2)`. Updating the value of an existing key must not change the size and must not trigger a resize.
- **Input:** `key` and `value`.
- **Output:** Nothing. After the call the load factor is at most `0.75`.
- **Constraints:** Keys are strings or whole numbers; the starting capacity is at least `1`.
- **Example:**

  ```text
  Input:  const table = new ChainTable(4);  set 1, 2, 3, then 4, then 5, 6, then 7
  Output: capacity after 3 keys: 4,  after 4: 8,  after 6: 8,  after 7: 16
  Input:  set an existing key again when the table is exactly at the limit
  Output: capacity unchanged
  ```

- **Explanation:** Three keys in four buckets is `0.75`, which is not above the limit. The 4th key makes `4 / 4 = 1`, so the capacity doubles to 8. Six keys in eight buckets is `0.75` again, and the 7th key makes `7 / 8` too big, so it doubles to 16. Overwriting a key adds nothing, so the load factor cannot have grown.
- **Hints:**
  - **Hint 1:** In `set`, which line is reached only for a brand-new key?
  - **Hint 2:** The growth check belongs right after the size is increased, not before.
  - **Hint 3:** After `bucket.push(...)` and `size + 1`, if `size / capacity > MAX_LOAD`, call `this.resize(this.capacity * 2)`.
- **Starter code:**

  ```js
  // hashKey and makeBuckets (the kit) are available here.
  const MAX_LOAD = 0.75;

  class ChainTable {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.buckets = makeBuckets(capacity);
      this.size = 0;
    }

    indexFor(key) {
      return hashKey(key) % this.capacity;
    }

    set(key, value) {
      const bucket = this.buckets[this.indexFor(key)];
      for (const entry of bucket) {
        if (entry.key === key) {
          entry.value = value;
          return;
        }
      }
      bucket.push({ key, value });
      this.size += 1;
      // TODO: grow the table when the load factor is above MAX_LOAD
    }

    get(key) {
      for (const entry of this.buckets[this.indexFor(key)]) {
        if (entry.key === key) {
          return entry.value;
        }
      }
      return undefined;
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
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Keys in Bucket Order

- **Difficulty:** Basic
- **Concepts:** iteration order, walking all buckets, entries as pairs
- **Problem description:** Add two methods that list what the table holds. `keys()` returns every key and `entries()` returns every `[key, value]` pair, in **bucket order**: bucket 0 first, then bucket 1, and so on, and inside a bucket from front to back. This is not insertion order, and it changes when the capacity changes. Return new arrays; the table must not change.
- **Input:** None.
- **Output:** `keys()`: an array of keys. `entries()`: an array of `[key, value]` pairs in the same order.
- **Constraints:** Keys are strings or whole numbers. The table in this problem never resizes.
- **Example:**

  ```text
  Input:  const small = new ChainTable(4);  set 9 'a', 2 'b', 5 'c';  small.keys()
  Output: [ 9, 5, 2 ]
  Input:  const wide = new ChainTable(8);   same three sets;           wide.keys()
  Output: [ 9, 2, 5 ]
  Input:  new ChainTable().keys()
  Output: []
  ```

- **Explanation:** With 4 buckets, `9` and `5` share bucket 1 (`9` arrived first) and `2` is in bucket 2, so the walk reads `9, 5, 2`. With 8 buckets they sit in buckets 1, 2 and 5, so the walk reads `9, 2, 5`. A real `Map` would give `9, 2, 5` for both, because it remembers insertion order on purpose.
- **Hints:**
  - **Hint 1:** Visit `this.buckets` in order with a loop, and each bucket in order with an inner loop.
  - **Hint 2:** Start with an empty result array and push as you go.
  - **Hint 3:** `result = []; for each bucket: for each entry: push entry.key` (for `entries`, push `[entry.key, entry.value]`).
- **Starter code:**

  ```js
  // hashKey and makeBuckets (the kit) are available here.
  class ChainTable {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.buckets = makeBuckets(capacity);
      this.size = 0;
    }

    indexFor(key) {
      return hashKey(key) % this.capacity;
    }

    set(key, value) {
      const bucket = this.buckets[this.indexFor(key)];
      for (const entry of bucket) {
        if (entry.key === key) {
          entry.value = value;
          return;
        }
      }
      bucket.push({ key, value });
      this.size += 1;
    }

    keys() {
      // TODO: return every key in bucket order
    }

    entries() {
      // TODO: return every [key, value] pair in bucket order
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: A HashSet on Your HashMap

- **Difficulty:** Basic
- **Concepts:** a set as a map of `true`, reusing a class, a boolean answer from `add`
- **Problem description:** Build `HashSet` on top of the kit's `HashMap`. It stores each distinct value once. `add(value)` returns `true` when the value is new and `false` when it was already there. `has(value)` and `delete(value)` behave like the `Set` methods (`delete` returns whether something was removed). `size` is the number of stored values and `toArray()` lists them in the map's bucket order.
- **Input:** Values are strings or whole numbers.
- **Output:** As described for each method; `size` is a property that is always up to date.
- **Constraints:** At most 1000 distinct values.
- **Example:**

  ```text
  Input:  set.add(4)  set.add(8)  set.add(4)  set.has(8)  set.delete(8)  set.delete(8)  set.size
  Output: true        true        false       true        true          false          1
  ```

- **Explanation:** The second `add(4)` finds `4` already stored, so it answers `false` and the set keeps one `4`. Deleting `8` the first time removes it (`true`); the second time it is gone (`false`). One value, `4`, remains.
- **Hints:**
  - **Hint 1:** A set only needs keys. What value can you store with each key?
  - **Hint 2:** `add` must check `has` first, to know whether the value is new. Copy `this.map.size` into `this.size` after each change.
  - **Hint 3:** `add`: if the map has the value, answer false; otherwise `map.set(value, true)`, update `size`, answer true. `toArray`: ask the map for its keys.
- **Starter code:**

  ```js
  // HashMap (the kit) is available here.
  class HashSet {
    constructor() {
      this.map = new HashMap();
      this.size = 0;
    }

    add(value) {
      // TODO: store the value; return true if it was new, false if already present
    }

    has(value) {
      // TODO
    }

    delete(value) {
      // TODO: return true if the value was removed, false if it was not there
    }

    toArray() {
      // TODO: the stored values, in the map's bucket order
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Word Counter

- **Difficulty:** Basic
- **Concepts:** a counter on a table, default of zero, scanning keys for a maximum
- **Problem description:** Build `WordCounter` on top of the kit's `HashMap`. `add(word)` counts one more occurrence of the word. `countOf(word)` returns how many times it was added (`0` if never). `distinct()` is the number of different words and `total()` the number of `add` calls. `mostCommon()` returns the word with the highest count; if several tie, the one that comes first in alphabetical order (`<`); on an empty counter it returns `undefined`.
- **Input:** Words are strings.
- **Output:** As described for each method.
- **Constraints:** At most 1000 words.
- **Example:**

  ```text
  Input:  add each of: the cat and the hat and the bat
          countOf('the')   countOf('dog')   distinct()   total()   mostCommon()
  Output: 3                0                5            8         'the'
  ```

- **Explanation:** "the" appears 3 times, "and" 2 times, and "cat", "hat" and "bat" once each: five different words and eight additions. `'dog'` was never added, so its count is `0`, not `undefined`. If "and" and "the" were tied, "and" would win alphabetically.
- **Hints:**
  - **Hint 1:** The table maps a word to its count. What is the count of a word you have not seen?
  - **Hint 2:** `this.table.get(word) ?? 0` supplies the default. Keep a separate `totalAdds` number for `total()`.
  - **Hint 3:** `mostCommon`: walk `this.table.keys()`, remember the best word and its count; replace the best when a word has a larger count, or an equal count and a smaller spelling.
- **Starter code:**

  ```js
  // HashMap (the kit) is available here.
  class WordCounter {
    constructor() {
      this.table = new HashMap();
      this.totalAdds = 0;
    }

    add(word) {
      // TODO: count one more occurrence of word
    }

    countOf(word) {
      // TODO: how many times word was added (0 if never)
    }

    distinct() {
      // TODO: the number of different words
    }

    total() {
      // TODO: the number of add calls
    }

    mostCommon() {
      // TODO: the word with the highest count (alphabetical on ties), or undefined when empty
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Cache Hit Rate

- **Difficulty:** Basic
- **Concepts:** a cache on a table, hits and misses, a ratio with a zero case
- **Problem description:** A **cache** remembers answers so that they need not be fetched again. Build `StatsCache` on top of the kit's `HashMap`. `put(key, value)` stores a value. `lookup(key)` returns the stored value, or `undefined` when the key is missing, and counts a **hit** when the key was stored and a **miss** otherwise. `hitRate()` returns `hits / (hits + misses)`, or `0` before any lookup. A stored value such as `0` or `undefined` still counts as a hit.
- **Input:** Keys are strings or whole numbers; values are anything.
- **Output:** As described for each method.
- **Constraints:** At most 1000 entries.
- **Example:**

  ```text
  Input:  cache.put('a', 1);  cache.lookup('a');  cache.lookup('b');  cache.lookup('a');
          cache.hits   cache.misses   cache.hitRate()
  Output: 2            1              0.6666666666666666
  Input:  new StatsCache().hitRate()
  Output: 0
  ```

- **Explanation:** Two of the three lookups found their key, so the hit rate is `2 / 3`. With no lookups the denominator would be `0`, so the method answers `0` instead of `NaN`.
- **Hints:**
  - **Hint 1:** Decide hit or miss by asking the table whether the **key** is there, not by looking at the value.
  - **Hint 2:** `has` first, then `get`. Add one to `hits` or to `misses` before returning.
  - **Hint 3:** `lookup`: if the table has the key, hits + 1 and return its value; otherwise misses + 1 and return `undefined`. `hitRate`: if there were no lookups return 0, else hits divided by the lookups.
- **Starter code:**

  ```js
  // HashMap (the kit) is available here.
  class StatsCache {
    constructor() {
      this.table = new HashMap();
      this.hits = 0;
      this.misses = 0;
    }

    put(key, value) {
      // TODO: store the value
    }

    lookup(key) {
      // TODO: return the stored value (or undefined); count a hit or a miss
    }

    hitRate() {
      // TODO: hits / (hits + misses), or 0 when there have been no lookups
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Linear Probing: Find the Slot

- **Difficulty:** Basic
- **Concepts:** linear probing, wrap-around, stopping at an empty slot, a bounded loop
- **Problem description:** An open-addressing table is an array of slots, each `null` (empty) or a whole-number key. A key is stored by starting at slot `key % slots.length` and stepping forward (wrapping from the last slot to slot 0) to the first empty slot, so a search follows the same walk. Return the index of the slot holding `key`, or `-1`. An empty slot ends the search, and a table with no empty slot must not loop forever.
- **Input:** `slots`, an array of `null` or non-negative whole numbers; `key`, a non-negative whole number.
- **Output:** The slot index, or `-1`.
- **Constraints:** `1 <= slots.length <= 1000`. No key is stored twice.
- **Example:**

  ```text
  Input:  findKeySlot([null, null, null, 3, 11, 19, null, null], 19)
  Output: 5
  Input:  findKeySlot([null, null, null, 3, 11, 19, null, null], 35)
  Output: -1
  Input:  findKeySlot([15, null, null, null, null, null, null, 7], 15)
  Output: 0
  ```

- **Explanation:** `19 % 8 = 3`: slots 3, 4, 5 hold `3`, `11`, `19`, so 19 is at slot 5. For `35` the walk passes those three and reaches the empty slot 6: absent. In the last example `15 % 8 = 7` holds `7`, so the search wraps to slot 0, which holds `15`.
- **Hints:**
  - **Hint 1:** Start at `key % slots.length` and step with `(index + 1) % slots.length`.
  - **Hint 2:** Stop in three situations: the slot equals the key, the slot is `null`, or you have looked at every slot.
  - **Hint 3:** `index = key % length; repeat at most length times: if slot is null return -1; if slot equals key return index; index = (index + 1) % length`; then `return -1`.
- **Starter code:**

  ```js
  function findKeySlot(slots, key) {
    // TODO: return the index of key, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Probe Counts

- **Difficulty:** Basic
- **Concepts:** counting probes, cost of open addressing, the end of a search
- **Problem description:** The cost of a lookup in a probing table is the number of slots it examines. For each key in a list, count the slots examined by the search of Problem 27 (start at `key % slots.length`, step forward with wrap-around, stop at the key or at an empty slot). The slot that ends the search counts, and a full table with an absent key costs one lap. Return the counts in the order of the keys.
- **Input:** `slots`, as in Problem 27; `keys`, an array of non-negative whole numbers.
- **Output:** An array with one probe count per key.
- **Constraints:** `1 <= slots.length <= 1000`; `0 <= keys.length <= 1000`.
- **Example:**

  ```text
  Input:  probeCounts([null, null, null, 3, 11, 19, null, null], [3, 19, 35, 6])
  Output: [ 1, 3, 4, 1 ]
  Input:  probeCounts([1, 2, 3], [4])
  Output: [ 3 ]
  ```

- **Explanation:** `3` sits in its own start slot: 1 probe. `19` needs slots 3, 4, 5: 3 probes. `35` examines slots 3, 4, 5 and the empty slot 6: 4 probes. `6` starts at the empty slot 6: 1 probe. In the full table `[1, 2, 3]` the key `4` starts at slot 1 and examines slots 1, 2, 0 before giving up: 3 probes.
- **Hints:**
  - **Hint 1:** This is the walk from Problem 27 with a counter instead of an index result.
  - **Hint 2:** Count a slot **before** deciding whether it ends the search.
  - **Hint 3:** For each key: `probes = 0; index = key % length; repeat at most length times: probes + 1; if the slot is empty or equals the key, stop; else index = (index + 1) % length`; push `probes`.
- **Starter code:**

  ```js
  function probeCounts(slots, keys) {
    // TODO: return the number of slots examined for each key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Delete Without Breaking the Chain

- **Difficulty:** Basic
- **Concepts:** tombstones, deletion in open addressing, probe chains
- **Problem description:** This `ProbingTable` stores `{ key, value }` entries in `slots` and uses a shared `TOMBSTONE` object. Its `set`, `get` and `findSlot` are finished (`findSlot` walks past tombstones and stops at an empty slot). Write `delete(key)`. It must **not** write `null` into the slot, because that would cut the probe path of keys stored after it. Write `TOMBSTONE` instead, reduce `size`, and return `true`. Return `false` when the key is not stored.
- **Input:** `key`, a string or whole number.
- **Output:** `true` if the key was deleted, otherwise `false`.
- **Constraints:** The table never holds more than `capacity - 1` live entries and never resizes.
- **Example:**

  ```text
  Input:  table.set(3, 'a'); table.set(11, 'b'); table.set(19, 'c');   (slots 3, 4, 5)
          table.delete(11)   table.get(19)   table.get(11)   table.delete(11)   table.size
  Output: true               'c'             undefined       false              2
  ```

- **Explanation:** Keys 3, 11 and 19 all start at slot 3, so they occupy slots 3, 4 and 5. After `delete(11)` slot 4 holds a tombstone, so the search for 19 still walks 3, 4 (tombstone, keep going), 5 and finds it. Writing `null` instead would stop that search at slot 4 and lose `19`.
- **Hints:**
  - **Hint 1:** Reuse `findSlot` to locate the entry.
  - **Hint 2:** If it returns `-1`, there is nothing to delete.
  - **Hint 3:** `index = this.findSlot(key); if index is -1, return false; otherwise slots[index] = TOMBSTONE, size - 1, return true`.
- **Starter code:**

  ```js
  // hashKey (the kit) is available here.
  const TOMBSTONE = { deleted: true };

  class ProbingTable {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.slots = new Array(capacity).fill(null);
      this.size = 0;
    }

    startIndex(key) {
      return hashKey(key) % this.capacity;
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
      let index = this.startIndex(key);
      while (this.slots[index] !== null) {
        index = (index + 1) % this.capacity;
      }
      this.slots[index] = { key, value };
      this.size += 1;
    }

    delete(key) {
      // TODO: leave a tombstone; return true if deleted, false if the key was missing
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Check Against the Built-In Map

- **Difficulty:** Basic
- **Concepts:** testing a data structure against a trusted one, `Map` as the reference
- **Problem description:** Test a hand-built table by running the same operations on it and on a built-in `Map`. Write `firstMismatch(createTable, operations)`. `createTable` returns a new table with `set`, `get`, `has`, `delete` and a `size` property. Each operation is an array: `['set', key, value]`, `['get', key]`, `['has', key]` or `['delete', key]`. Run them in order on a fresh table and a fresh `Map`. After each operation compare what `get`, `has` and `delete` returned, and the two sizes. Return the index of the first operation after which anything differs, or `-1`.
- **Input:** `createTable`, a function; `operations`, an array of operations.
- **Output:** The index of the first mismatching operation, or `-1`.
- **Constraints:** Keys are strings or whole numbers; `0 <= operations.length <= 1000`.
- **Example:**

  ```text
  Input:  firstMismatch(() => new HashMap(), [['set','a',1], ['get','a'], ['delete','a'], ['has','a']])
  Output: -1
  Input:  firstMismatch(() => new FirstWriteWinsTable(),
                        [['set','a',1], ['set','a',2], ['get','a']])
  Output: 2
  ```

- **Explanation:** A correct table agrees with `Map` everywhere, so the answer is `-1`. `FirstWriteWinsTable` is a table whose `set` ignores keys that already exist: after `set('a', 2)` the `Map` holds `2` but the table still holds `1`, so the first difference is the `get` at index 2 (the sizes still agree at index 1).
- **Hints:**
  - **Hint 1:** Keep two objects, the table and a `Map`, and apply every operation to both.
  - **Hint 2:** `set` returns nothing worth comparing, so compare only the sizes after it. For the other three, compare the two returned values with `!==`.
  - **Hint 3:** `for each operation i: run it on both and remember the two answers (undefined for set); if the answers differ or table.size !== reference.size, return i`; after the loop `return -1`.
- **Starter code:**

  ```js
  function firstMismatch(createTable, operations) {
    // TODO: return the index of the first operation where the table and a Map disagree, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Same Contents, Different Layout

- **Difficulty:** Intermediate
- **Concepts:** equality by content, `has` versus a stored `undefined`, layout is not content
- **Problem description:** Two hash maps can hold exactly the same keys and values while looking completely different inside: different capacity, different bucket order, different chains. Write `sameContents(tableA, tableB)` for two kit `HashMap`s. It returns `true` when both have the same number of entries and every key of `tableA` is in `tableB` with a strictly equal value. Do not compare buckets or capacities.
- **Input:** `tableA` and `tableB`, two `HashMap` objects.
- **Output:** `true` or `false`.
- **Constraints:** Each table holds at most 1000 entries. Values may be `undefined`.
- **Example:**

  ```text
  Input:  A (capacity 8)  holds a:1, b:2, c:3 inserted in that order
          B (capacity 32) holds c:3, b:2, a:1 inserted in that order
          sameContents(A, B)
  Output: true
  Input:  A holds x:undefined      B holds y:undefined
  Output: false
  ```

- **Explanation:** The first two tables store the same pairs in different layouts, so they are equal as maps. In the second pair both tables have one entry and `get` gives `undefined` for every key in both, but table `B` has no key `x`. Comparing only `get` results would wrongly say `true`; `has` tells a stored `undefined` from a missing key.
- **Hints:**
  - **Hint 1:** If the sizes differ, the answer is already `false`.
  - **Hint 2:** Walk `tableA.keys()`. For each key, `tableB` must have it **and** return the same value.
  - **Hint 3:** `if sizes differ, return false; for each key of A: if B does not have the key, or B's value !== A's value, return false`; after the loop `return true`.
- **Starter code:**

  ```js
  // HashMap (the kit) is available here.
  function sameContents(tableA, tableB) {
    // TODO: true when both tables hold the same keys with the same values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Count the Key Comparisons

- **Difficulty:** Intermediate
- **Concepts:** the worst case, an injectable hash function, counting comparisons
- **Problem description:** `CountingTable` is a chaining table whose hash function is given to its constructor; `set` is finished (it is only called with new keys). Write `get(key)` so that it counts in `this.comparisons` every stored key it compares with `key` while walking the bucket, **including** the matching one. Then watch what a bad hash function does: one that sends every key to bucket `0` makes each lookup a scan of the whole table.
- **Input:** `key`, a string.
- **Output:** The stored value, or `undefined`; `this.comparisons` has grown by the number of keys compared.
- **Constraints:** Keys are strings; `set` is only called with keys that are not stored yet.
- **Example:**

  ```text
  Input:  const bad = new CountingTable(8, () => 0);  set 'a','b','c','d','e';  then get each of them
  Output: bad.comparisons is 15        (1 + 2 + 3 + 4 + 5)
  Input:  const good = new CountingTable(64, hashString);  same five keys, then get each
  Output: good.comparisons is 5        (one comparison each)
  ```

- **Explanation:** With the bad hash all five keys form one chain `a, b, c, d, e`. Finding `'a'` compares 1 key, `'b'` compares 2, and `'e'` compares 5: a total of `15`. With `hashString` and 64 buckets the five keys land in different buckets (`97 % 64` is `33`, and `98`, `99`, `100`, `101` give `34` to `37`), so each lookup compares exactly one key.
- **Hints:**
  - **Hint 1:** The only change to the usual chain walk is a counter.
  - **Hint 2:** Add one to `this.comparisons` **before** testing each stored key, so that the matching key is counted too.
  - **Hint 3:** `for each entry in the bucket: comparisons + 1; if entry.key === key, return entry.value`; after the loop `return undefined` (a missing key still costs the whole chain).
- **Starter code:**

  ```js
  // makeBuckets (the kit) is available here.
  class CountingTable {
    constructor(capacity, hashFunction) {
      this.capacity = capacity;
      this.hashFunction = hashFunction;
      this.buckets = makeBuckets(capacity);
      this.comparisons = 0;
    }

    indexFor(key) {
      return this.hashFunction(key) % this.capacity;
    }

    set(key, value) {
      this.buckets[this.indexFor(key)].push({ key, value });
    }

    get(key) {
      // TODO: walk the bucket, counting every key you compare
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Spread of Two Hash Functions

- **Difficulty:** Intermediate
- **Concepts:** judging hash quality, longest chain, anagrams
- **Problem description:** A hash function is good for a data set when it spreads the keys, which shows up as a short longest chain. Write `betterHash(words, capacity)`. Place the words in `capacity` buckets twice: with the weak letter-sum hash (`charCodeSum`) and with the multiply-by-31 `hashString` (both reduced with `% capacity`). Return `'sum'` if the sum hash gives the shorter longest chain, `'polynomial'` if `hashString` does, and `'tie'` if the longest chains are equal.
- **Input:** `words`, an array of strings; `capacity`, the number of buckets.
- **Output:** `'sum'`, `'polynomial'` or `'tie'`.
- **Constraints:** `capacity >= 1`; `1 <= words.length <= 1000`.
- **Example:**

  ```text
  Input:  betterHash(all 24 arrangements of the letters 'abcd', 32)
  Output: 'polynomial'
  Input:  betterHash(['ad', 'ae', 'ba'], 4)
  Output: 'sum'
  Input:  betterHash(['ab'], 8)
  Output: 'tie'
  ```

- **Explanation:** All 24 arrangements of `abcd` have the same letter sum, so they pile into one bucket (longest chain 24), while `hashString` spreads them (longest chain 6). The second list shows that no hash function wins every time: for these three words and four buckets the sum hash happens to spread better (longest chain 1 against 2). One word gives a longest chain of 1 either way.
- **Hints:**
  - **Hint 1:** Write one helper that returns the longest chain for a given hash function.
  - **Hint 2:** Count words per bucket with an array of counters, then take the largest counter.
  - **Hint 3:** `chainFor(f) = counters = capacity zeros; for each word: counters[f(word) % capacity] + 1; return the maximum`. Compare `chainFor(sum)` with `chainFor(hashString)`.
- **Starter code:**

  ```js
  // charCodeSum (Problem 2) and hashString (the kit) are available here.
  function betterHash(words, capacity) {
    // TODO: return 'sum', 'polynomial' or 'tie'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Chain Length Histogram

- **Difficulty:** Intermediate
- **Concepts:** counting counts, a picture of how full the buckets are
- **Problem description:** A single number such as the longest chain hides how a table is really filled. A **histogram** shows it: `histogram[k]` is the number of buckets that hold exactly `k` entries. The array runs from `0` up to the longest chain, so its length is the longest chain plus one. When there are no buckets at all, return `[0]`.
- **Input:** `buckets`, an array of arrays.
- **Output:** The histogram, an array of whole numbers.
- **Constraints:** `0 <= buckets.length <= 1000`.
- **Example:**

  ```text
  Input:  chainLengthHistogram([['a', 'b'], [], ['c'], [], [], ['d', 'e']])
  Output: [ 3, 1, 2 ]
  Input:  chainLengthHistogram([[], [], []])
  Output: [ 3 ]
  Input:  chainLengthHistogram([])
  Output: [ 0 ]
  ```

- **Explanation:** The chain lengths are `2, 0, 1, 0, 0, 2`. Three buckets have length 0, one has length 1 and two have length 2, which gives `[3, 1, 2]`. Three empty buckets give `[3]`, because the longest chain is `0`.
- **Hints:**
  - **Hint 1:** First find the longest chain; that decides how many counters you need.
  - **Hint 2:** Make `longest + 1` counters that start at `0`, then add one to the counter whose index is each bucket's length.
  - **Hint 3:** `longest = largest bucket length; histogram = longest + 1 zeros; for each bucket: histogram[bucket.length] + 1`.
- **Starter code:**

  ```js
  function chainLengthHistogram(buckets) {
    // TODO: return the histogram of bucket lengths
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Longest Cluster

- **Difficulty:** Intermediate
- **Concepts:** clusters in linear probing, circular arrays, wrap-around runs
- **Problem description:** In a linear-probing table, entries bunch into **clusters**: runs of neighbouring occupied slots, and a long cluster means long probe walks. The slots form a **ring**, so a run can wrap from the last slot to the first. Given the slots (`null` for empty, anything else for occupied), return the length of the longest run of consecutive occupied slots, counting the wrap-around. A table with no empty slot is one cluster as long as the table.
- **Input:** `slots`, an array.
- **Output:** The length of the longest cluster, `0` when nothing is occupied.
- **Constraints:** `0 <= slots.length <= 1000`.
- **Example:**

  ```text
  Input:  longestCluster(['a', 'b', null, null, 'c', 'd', 'e'])
  Output: 5
  Input:  longestCluster([null, 'a', 'b', null, 'c'])
  Output: 2
  Input:  longestCluster(['x', 'y'])
  Output: 2
  ```

- **Explanation:** In the first example `c, d, e` at the end continues into `a, b` at the start of the ring, so the run is five slots long. In the second, `a, b` has length 2 and `c` is alone; slot 4 and slot 0 do not join because slot 0 is empty. With no empty slot the whole ring is one cluster.
- **Hints:**
  - **Hint 1:** A run that wraps around is awkward to count if the scan starts in the middle of it.
  - **Hint 2:** Find an empty slot and start scanning just after it. Then no run is cut by the end of the array. If there is no empty slot, the answer is the length.
  - **Hint 3:** `if no empty slot: return length; start = (firstEmpty + 1) % length; walk length slots from start: if occupied, run + 1, else run = 0; remember the largest run`.
- **Starter code:**

  ```js
  function longestCluster(slots) {
    // TODO: return the length of the longest run of occupied slots on the ring
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Reuse a Tombstone

- **Difficulty:** Intermediate
- **Concepts:** insert in open addressing, tombstone reuse, search before insert, `used` count
- **Problem description:** This `ProbingTable` keeps `size` (live entries) and `used` (live entries plus tombstones). `delete`, `get` and `findSlot` are finished. Write `set(key, value)`. If the key is already stored, update it **in place**, even when a tombstone lies earlier on its probe path. Otherwise place a new entry in the **first reusable slot** of the probe path: the first tombstone, or else the first empty slot. A reused tombstone leaves `used` unchanged; an empty slot adds one.
- **Input:** `key` (string or whole number) and `value`.
- **Output:** Nothing. `size`, `used` and `slots` are updated.
- **Constraints:** The table never becomes completely full of live entries and tombstones, and it never resizes.
- **Example:**

  ```text
  Input:  set 3, 11, 19 (slots 3, 4, 5);  delete(11);  set(27, 'd')      (all start at slot 3)
  Output: slots: _ _ _ 3 27 19 _ _     size 3     used 3
  Input:  set 3, 11, 19;  delete(11);  set(19, 'C')
  Output: slots: _ _ _ 3 x 19 _ _     size 2     used 3     (the entry for 19 now holds 'C': updated, not duplicated)
  ```

- **Explanation:** In the first example the tombstone at slot 4 is the first reusable slot, so `27` goes there and `used` stays `3`. In the second, `19` already exists beyond the tombstone. If `set` stopped at the tombstone and inserted there, the table would hold `19` twice, so it must finish the search first.
- **Hints:**
  - **Hint 1:** Two jobs, in this order: "is the key already here?" and "if not, where does it go?".
  - **Hint 2:** The first job is exactly what `findSlot` already does.
  - **Hint 3:** `found = findSlot(key); if found !== -1: update its value and stop`. Otherwise walk from `startIndex(key)` while the slot is neither empty nor a tombstone; if the slot you stop on was empty, `used + 1`; write the entry; `size + 1`.
- **Starter code:**

  ```js
  // hashKey (the kit) is available here.
  const TOMBSTONE = { deleted: true };

  class ProbingTable {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.slots = new Array(capacity).fill(null);
      this.size = 0;
      this.used = 0;
    }

    startIndex(key) {
      return hashKey(key) % this.capacity;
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

    delete(key) {
      const index = this.findSlot(key);
      if (index === -1) {
        return false;
      }
      this.slots[index] = TOMBSTONE;
      this.size -= 1;
      return true;
    }

    set(key, value) {
      // TODO: update an existing key, or place a new entry in the first reusable slot
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Linked Chains in the Buckets

- **Difficulty:** Intermediate
- **Concepts:** nodes instead of arrays, chain head, deleting with a previous node
- **Problem description:** Real chaining tables often store each bucket as a linked list. `LinkedChainMap` keeps in each bucket the first node of a chain (`null` for an empty bucket). Write `set`, `get` and `delete`. `set` updates an existing key's value; a **new** key becomes the **first** node of its chain. `delete` returns `true` or `false` and must repair the chain whether the node is first, in the middle or last.
- **Input:** Keys are strings or whole numbers.
- **Output:** `get`: the value or `undefined`. `delete`: whether a node was removed. `size` counts nodes.
- **Constraints:** The table never resizes; `capacity >= 1`.
- **Example:**

  ```text
  Input:  set 3, 11, 19 (all in bucket 3 of 8);  the chain reads
  Output: 19 -> 11 -> 3
  Input:  delete(11);  delete(19);  delete(99);  get(3);  size
  Output: true         true         false        'c'      1
  ```

- **Explanation:** Each new key is put in front, so the chain after inserting 3, 11, 19 starts at 19. Deleting `11` (the middle) links `19` straight to `3`. Deleting `19` (the first node) moves the bucket's head to `3`. `99` was never stored.
- **Hints:**
  - **Hint 1:** Review the linked-list topic: a node's `next` points at the following node, and deleting needs the node **before**.
  - **Hint 2:** Walk with `current` and `previous`. When `previous` is `null`, the node to delete is the head and the bucket itself must change.
  - **Hint 3:** `delete`: `previous = null; current = head; while current: if match, then (previous ? previous.next = current.next : bucket = current.next), size - 1, return true; previous = current; current = current.next`; finally `return false`.
- **Starter code:**

  ```js
  // hashKey (the kit) is available here.
  class ChainNode {
    constructor(key, value, next = null) {
      this.key = key;
      this.value = value;
      this.next = next;
    }
  }

  class LinkedChainMap {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.buckets = new Array(capacity).fill(null);
      this.size = 0;
    }

    indexFor(key) {
      return hashKey(key) % this.capacity;
    }

    set(key, value) {
      // TODO: update an existing node, or put a new node at the front of the chain
    }

    get(key) {
      // TODO: walk the chain; return the value or undefined
    }

    delete(key) {
      // TODO: unlink the node; return true if removed, false if missing
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Pick the Capacity

- **Difficulty:** Intermediate
- **Concepts:** patterned keys, capacity choice, collision counting, tie-breaking
- **Problem description:** Keys are often not random: if every key is a multiple of 8 and the table has 8 buckets, every key lands in bucket 0. Given distinct non-negative keys and a list of candidate capacities, return the candidate with the **fewest collisions** (a key collides when it arrives at a bucket already holding an earlier key; the bucket of a key is `key % capacity`). Ties go to the smallest candidate.
- **Input:** `keys`, an array of distinct non-negative whole numbers; `candidates`, a non-empty array of positive whole numbers.
- **Output:** The best capacity.
- **Constraints:** `0 <= keys.length <= 1000`; `1 <= candidates.length <= 50`.
- **Example:**

  ```text
  Input:  bestCapacity([0, 8, 16, 24, 32, 40], [8, 11, 16])
  Output: 11
  Input:  bestCapacity([10, 20, 30, 40, 50], [10, 7, 9, 11])
  Output: 7
  ```

- **Explanation:** With 8 buckets all six keys go to bucket 0 (5 collisions); with 16 they use buckets 0 and 8 only (4 collisions); with 11 they land in six different buckets (0 collisions), so `11` wins. In the second example 10 buckets gives 4 collisions, while 7, 9 and 11 all give 0, and the smallest of the three is `7`.
- **Hints:**
  - **Hint 1:** Counting collisions for one capacity is the job of Problem 13. Write that as a helper.
  - **Hint 2:** Try every candidate and remember the best so far. Replace it only when a candidate is strictly better, or equally good and smaller.
  - **Hint 3:** `best = none; for each candidate c: n = collisions(keys, c); if best is none, or n < bestCount, or (n === bestCount and c < best), then best = c, bestCount = n`.
- **Starter code:**

  ```js
  function bestCapacity(keys, candidates) {
    // TODO: return the candidate capacity with the fewest collisions (smallest on ties)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Capped FIFO Cache

- **Difficulty:** Intermediate
- **Concepts:** bounded cache, eviction order, a table plus a queue
- **Problem description:** A cache cannot grow forever. `FifoCache(limit)` holds at most `limit` entries. `put(key, value)` adds an entry; when the cache is full and the key is new, it first **evicts the oldest inserted key** (first in, first out). Updating a cached key changes no age and evicts nothing. `get(key)` returns the value or `undefined` and changes no age. Use the kit's `HashMap` for the values and an array as the queue of keys, oldest first.
- **Input:** Keys are strings or whole numbers.
- **Output:** As described for each method.
- **Constraints:** `1 <= limit <= 1000`.
- **Example:**

  ```text
  Input:  const cache = new FifoCache(2);  put('a',1)  put('b',2)  put('c',3)
          cache.get('a')   cache.get('b')   cache.size
  Output: undefined        2                2
  Input:  then put('b', 20)  put('d', 4)
          cache.get('b')   cache.get('c')   cache.get('d')
  Output: undefined        3                4
  ```

- **Explanation:** Adding `'c'` to a full cache evicts `'a'`, the oldest. Then `put('b', 20)` only updates `'b'`: it is still the oldest key. Adding `'d'` therefore evicts `'b'`, leaving `c` and `d`.
- **Hints:**
  - **Hint 1:** The map answers "what is the value?", the queue answers "who is oldest?".
  - **Hint 2:** In `put`, check for an existing key first. For a new key on a full cache, remove the front of the queue from both structures.
  - **Hint 3:** `put`: if the map has the key, set the value and stop. If `size === limit`, `oldest = queue.shift(); map.delete(oldest)`. Then `map.set`, `queue.push(key)`, update `size`.
- **Starter code:**

  ```js
  // HashMap (the kit) is available here.
  class FifoCache {
    constructor(limit) {
      this.limit = limit;
      this.map = new HashMap();
      this.queue = [];
      this.size = 0;
    }

    put(key, value) {
      // TODO: add or update; evict the oldest key when a new key arrives at a full cache
    }

    get(key) {
      // TODO: the cached value, or undefined
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Keys Must Not Change

- **Difficulty:** Intermediate
- **Concepts:** mutable keys, defensive copy, hashing by content, aliasing
- **Problem description:** `PointSet` stores points `{ x, y }` in buckets chosen by their **content**: `(x * 31 + y) % capacity`. Its `add` has a bug. It stores the caller's own object, so if the caller later changes `point.x`, the stored point is still in the bucket for its **old** coordinates while its content is new: the table can no longer find it. Fix `add` so that the set keeps its own copy of the point.
- **Input:** `point`, an object with non-negative whole numbers `x` and `y`.
- **Output:** `add` returns `true` when the point was new and `false` when it was already stored; `has` tells whether a point with those coordinates is stored.
- **Constraints:** At most 1000 points.
- **Example:**

  ```text
  Input:  const p = { x: 1, y: 2 };  set.add(p);  p.x = 9;
          set.has({ x: 1, y: 2 })   set.has({ x: 9, y: 2 })   set.size
  Output: true                      false                     1
  ```

- **Explanation:** The set must treat `(1, 2)` as stored, whatever the caller does with `p` afterwards. With the bug, `p.x = 9` changes the stored object to `(9, 2)` while it sits in the bucket for `(1, 2)`: both lookups fail and the point is lost.
- **Hints:**
  - **Hint 1:** Who else holds a reference to the object you stored?
  - **Hint 2:** Store a **new** object that has the same `x` and `y`.
  - **Hint 3:** In `add`, when the point is new, push an object built from the coordinates (`x` and `y` copied out) instead of the argument itself.
- **Starter code:**

  ```js
  // makeBuckets (the kit) is available here.
  class PointSet {
    constructor(capacity = 16) {
      this.capacity = capacity;
      this.buckets = makeBuckets(capacity);
      this.size = 0;
    }

    indexFor(point) {
      return (point.x * 31 + point.y) % this.capacity;
    }

    has(point) {
      for (const stored of this.buckets[this.indexFor(point)]) {
        if (stored.x === point.x && stored.y === point.y) {
          return true;
        }
      }
      return false;
    }

    add(point) {
      if (this.has(point)) {
        return false;
      }
      // BUG: this stores the caller's own object, which the caller can change later.
      this.buckets[this.indexFor(point)].push(point);
      this.size += 1;
      return true;
      // TODO: store a copy instead
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Session Store with Expiry

- **Difficulty:** Medium
- **Concepts:** a cache with a time limit, lazy expiry, purging while iterating a key list
- **Problem description:** A web server keeps a login session per user id, valid for `ttl` seconds after it was set. Build `SessionStore(ttl)` on the kit's `HashMap`. The time is always passed in (`now`, in seconds). `set(id, data, now)` stores or replaces a session and restarts its timer. `get(id, now)` returns the data if `now - createdAt < ttl`; otherwise the session is **expired**: remove it and return `undefined` (missing ids also give `undefined`). `purge(now)` removes every expired session and returns how many. `size` counts stored sessions, including expired ones nobody has touched.
- **Input:** `id`, a string; `data`, anything; `now`, a number of seconds, never decreasing between calls.
- **Output:** As described for each method.
- **Constraints:** `ttl >= 1`; at most 1000 sessions.
- **Example:**

  ```text
  Input:  const store = new SessionStore(10);  set('s1', {user:'ann'}, 0);  set('s2', {user:'bob'}, 5);
          store.get('s1', 9)   store.get('s1', 10)   store.size   store.purge(15)   store.size
  Output: { user: 'ann' }      undefined             1            1               0
  ```

- **Explanation:** At time 9 the session `s1` is 9 seconds old, which is below 10, so it is valid. At time 10 it is exactly 10 seconds old: expired, so it is removed on the spot and `size` drops to `1`. `purge(15)` finds `s2` (set at 5) exactly 10 seconds old, removes it and reports `1`.
- **Hints:**
  - **Hint 1:** Store each session as an object with the data and the time it was created.
  - **Hint 2:** Write a small helper that answers "is this session expired at time `now`?" and use it in both `get` and `purge`.
  - **Hint 3:** `purge`: take the list of keys first (`map.keys()` gives a fresh array), then for each id, if its session is expired, delete it and count it; finally refresh `size`.
- **Starter code:**

  ```js
  // HashMap (the kit) is available here.
  class SessionStore {
    constructor(ttl) {
      this.ttl = ttl;
      this.map = new HashMap();
      this.size = 0;
    }

    set(id, data, now) {
      // TODO: store { data, createdAt: now } for id
    }

    get(id, now) {
      // TODO: the data if the session is still valid; otherwise remove it and return undefined
    }

    purge(now) {
      // TODO: remove every expired session; return how many were removed
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Insertion-Ordered HashMap

- **Difficulty:** Medium
- **Concepts:** table plus doubly linked list, O(1) delete, insertion order, why `Map` remembers order
- **Problem description:** A hash table has no order, but a built-in `Map` remembers insertion order. How: every entry is also a node in a **doubly linked list**, and the table maps each key to its node. Finish `OrderedMap`. `set(key, value)` updates an existing key **in place** or appends a new node at the tail. `delete(key)` unlinks the node in O(1) using its `prev` and `next` and returns `true` (or `false` for a missing key). `keys()` returns the keys from head to tail. `get` and `has` are given.
- **Input:** Keys are strings or whole numbers; values are anything.
- **Output:** As described for each method.
- **Constraints:** At most 1000 entries.
- **Example:**

  ```text
  Input:  set a 1, b 2, c 3;  keys()
  Output: [ 'a', 'b', 'c' ]
  Input:  set b 20;  keys();  delete('b');  keys();  set b 5;  keys()
  Output: [ 'a', 'b', 'c' ]   true          [ 'a', 'c' ]       [ 'a', 'c', 'b' ]
  ```

- **Explanation:** Updating `b` changes only its value. After `delete('b')` the node for `a` points straight at the node for `c`. Setting `b` again adds it as a **new** entry at the end, exactly as a built-in `Map` would.
- **Hints:**
  - **Hint 1:** The table stores nodes: `this.map.get(key)` gives you the node of a key in O(1).
  - **Hint 2:** Deleting a node needs its neighbours. Handle the cases "node is the head" and "node is the tail" so that `head` and `tail` stay correct.
  - **Hint 3:** `delete`: `if entry.prev is null, head = entry.next, else entry.prev.next = entry.next; if entry.next is null, tail = entry.prev, else entry.next.prev = entry.prev`; remove the key from the map; `size - 1`.
- **Starter code:**

  ```js
  // HashMap (the kit) is available here.
  class OrderedEntry {
    constructor(key, value) {
      this.key = key;
      this.value = value;
      this.prev = null;
      this.next = null;
    }
  }

  class OrderedMap {
    constructor() {
      this.map = new HashMap(); // key -> OrderedEntry
      this.head = null;
      this.tail = null;
      this.size = 0;
    }

    has(key) {
      return this.map.has(key);
    }

    get(key) {
      const entry = this.map.get(key);
      return entry === undefined ? undefined : entry.value;
    }

    set(key, value) {
      // TODO: update in place, or append a new entry at the tail
    }

    delete(key) {
      // TODO: unlink the entry in O(1); return true if removed, false if missing
    }

    keys() {
      // TODO: the keys from head to tail
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: LRU Cache

- **Difficulty:** Medium
- **Concepts:** least recently used eviction, table plus doubly linked list, O(1) recency updates
- **Problem description:** A **least recently used** cache holds at most `limit` entries and, when full, evicts the entry unused the longest. `get` and `put` both count as a use. Build `LruCache(limit)`: a table finds an entry in O(1), and a doubly linked list orders the entries by use (head most recent, tail least). The helpers `detach(node)` and `addToFront(node)` are given. Write `get(key)` (the value or `undefined`; moves a found node to the front), `put(key, value)` (update and move to the front, or add at the front and evict the tail when the cache was full) and `keys()` (most recent to least recent).
- **Input:** Keys are strings or whole numbers; values are anything.
- **Output:** As described for each method.
- **Constraints:** `1 <= limit <= 1000`.
- **Example:**

  ```text
  Input:  const cache = new LruCache(2);  put('a',1)  put('b',2)  get('a')  put('c',3)
          cache.get('b')   cache.keys()
  Output: undefined        [ 'c', 'a' ]
  Input:  put('a', 10)  put('d', 4)   cache.get('c')   cache.keys()
  Output: undefined                  [ 'd', 'a' ]
  ```

- **Explanation:** After `put a`, `put b` the order is `b, a`. `get('a')` makes `a` the most recent: `a, b`. Adding `c` to the full cache evicts the tail `b`, leaving `c, a`. Updating `a` moves it to the front: `a, c`. Adding `d` then evicts `c`, the least recent, leaving `d, a`. Compare Problem 39: there, reads and updates did not change a key's age.
- **Hints:**
  - **Hint 1:** Every use of a key means "move its node to the front".
  - **Hint 2:** Moving a node is `detach(node)` followed by `addToFront(node)`.
  - **Hint 3:** `put` of a new key: if `size === limit`, take the `tail`, `detach` it and delete its key from the map; then create the node, `addToFront`, store it in the map, `size + 1`.
- **Starter code:**

  ```js
  // HashMap (the kit) is available here.
  class LruNode {
    constructor(key, value) {
      this.key = key;
      this.value = value;
      this.prev = null;
      this.next = null;
    }
  }

  class LruCache {
    constructor(limit) {
      this.limit = limit;
      this.map = new HashMap(); // key -> LruNode
      this.head = null; // most recently used
      this.tail = null; // least recently used
      this.size = 0;
    }

    detach(node) {
      if (node.prev !== null) {
        node.prev.next = node.next;
      } else {
        this.head = node.next;
      }
      if (node.next !== null) {
        node.next.prev = node.prev;
      } else {
        this.tail = node.prev;
      }
      node.prev = null;
      node.next = null;
    }

    addToFront(node) {
      node.next = this.head;
      if (this.head !== null) {
        this.head.prev = node;
      } else {
        this.tail = node;
      }
      this.head = node;
    }

    get(key) {
      // TODO: return the value (or undefined) and mark the entry as most recently used
    }

    put(key, value) {
      // TODO: add or update; evict the least recently used entry when a new key arrives at a full cache
    }

    keys() {
      // TODO: keys from most recent to least recent
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Open Addressing Table with Growth

- **Difficulty:** Medium
- **Concepts:** a complete linear-probing map, tombstones, rebuilding, `used` versus `size`
- **Problem description:** Build the whole of `ProbingMap`. `set`, `get`, `has` and `delete` follow Problems 27, 29 and 36: linear probing with wrap-around, tombstones for deleted entries, and a new entry placed in the first tombstone or empty slot after a search proves the key absent. Keep `size` (live entries) and `used` (live entries plus tombstones). **Rebuild** before adding a new key whenever `(used + 1) / capacity` would exceed `0.5`: re-insert every live entry into fresh slots (dropping all tombstones). The new capacity is `capacity * 2` when `(size + 1) * 4 > capacity` (the live entries need room), otherwise the same (mostly tombstones: cleaning is enough).
- **Input:** Keys are strings or whole numbers.
- **Output:** `get`: the value or `undefined`. `has` and `delete`: booleans, as for `Map`.
- **Constraints:** At most 1000 live entries. The table must never loop forever.
- **Example:**

  ```text
  Input:  set(i, i * 2) for i from 0 to 99;  size  capacity  get(37)
  Output: 100                                256    74
  Input:  repeat 50 times: set 'a', set 'b', delete 'a', delete 'b';  capacity
  Output: 8     (the table never grows, because it holds no live entries for long)
  ```

- **Explanation:** A table that keeps at most half its slots in use needs more than 200 slots for 100 entries, so the capacity goes 8, 16, 32, 64, 128, 256. In the second example tombstones pile up and trigger rebuilds, but `(size + 1) * 4` is never more than `8`, so every rebuild keeps the capacity at `8` and merely clears the tombstones.
- **Hints:**
  - **Hint 1:** Write helpers: `findSlot(key)` (the Problem 27 walk, skipping tombstones), `place(key, value)` (first empty or tombstone slot) and `rebuild(newCapacity)`.
  - **Hint 2:** `rebuild` creates fresh slots, resets `size` and `used` to `0`, then `place`s every live entry from the old slots.
  - **Hint 3:** `set`: if `findSlot` finds the key, update it. Otherwise, if `(used + 1) / capacity > 0.5`, call `rebuild(...)` with the capacity chosen by the rule above; then `place` the entry.
- **Starter code:**

  ```js
  // hashKey (the kit) is available here.
  const TOMBSTONE = { deleted: true };

  class ProbingMap {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.slots = new Array(capacity).fill(null);
      this.size = 0; // live entries
      this.used = 0; // live entries plus tombstones
    }

    set(key, value) {
      // TODO
    }

    get(key) {
      // TODO
    }

    has(key) {
      // TODO
    }

    delete(key) {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Rate Limiter by Fixed Window

- **Difficulty:** Medium
- **Concepts:** counters per key, resetting by window, a table of small records
- **Problem description:** A server allows each user at most `limit` requests per window of `windowSeconds` seconds. Windows are fixed: the window of time `t` is `Math.floor(t / windowSeconds)`. Build `RateLimiter(limit, windowSeconds)` on the kit's `HashMap`. `allow(user, nowSeconds)` returns `true` and counts the request when the user has made fewer than `limit` allowed requests in the current window, otherwise `false` (a refused request is not counted). A new window starts a fresh count, and users never affect each other.
- **Input:** `user`, a string; `nowSeconds`, a non-negative number that never decreases between calls.
- **Output:** `true` if the request is allowed, `false` if it is refused.
- **Constraints:** `limit >= 0`; `windowSeconds >= 1`.
- **Example:**

  ```text
  Input:  const limiter = new RateLimiter(3, 10);  allow('ann', t) for t = 1, 2, 3, 4, 9
  Output: true, true, true, false, false
  Input:  allow('bob', 4)   allow('ann', 10)
  Output: true              true
  ```

- **Explanation:** Times 0 to 9 are window 0. Ann's first three requests use her allowance, so the 4th (`t = 4`) and the one at `t = 9` are refused. Bob has his own count. At `t = 10` the window number becomes `1`, so Ann starts again.
- **Hints:**
  - **Hint 1:** Each user needs a small record: which window it belongs to and how many requests were allowed in it.
  - **Hint 2:** On each call compute the current window. If the user's stored window is different (or the user is new), replace the record with a fresh `{ window, count: 0 }`.
  - **Hint 3:** Then `if count < limit: count + 1, return true`, otherwise `return false`. The record is an object, so changing `record.count` changes what the table holds.
- **Starter code:**

  ```js
  // HashMap (the kit) is available here.
  class RateLimiter {
    constructor(limit, windowSeconds) {
      this.limit = limit;
      this.windowSeconds = windowSeconds;
      this.table = new HashMap();
    }

    allow(user, nowSeconds) {
      // TODO: true if the user may make a request now, false if refused
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Hash Flooding: Build Colliding Words

- **Difficulty:** Medium
- **Concepts:** the O(n) worst case on purpose, finding collisions, why real systems randomize hashes
- **Problem description:** Someone who knows your hash function can send you keys that all land in one bucket, turning every lookup into a scan. This is called **hash flooding**. Show it for the kit's `hashString`. Write `collidingWords(count)` so that it returns `count` **different** strings that all have exactly the same `hashString` value, and therefore share a bucket for every possible capacity. Look for a pair of two-letter strings with the same hash first, then build longer strings from them.
- **Input:** `count`, how many strings to return.
- **Output:** An array of `count` distinct strings, all with the same `hashString` value.
- **Constraints:** `1 <= count <= 64`. Any valid answer is accepted.
- **Example:**

  ```text
  Input:  collidingWords(4)
  Output: four different strings, for instance  AaAaAaAaAaAa, BBAaAaAaAaAa, AaBBAaAaAaAa, BBBBAaAaAaAa
  Input:  new Set(collidingWords(64).map(hashString)).size
  Output: 1
  ```

- **Explanation:** `'Aa'` and `'BB'` have the same hash: `65 * 31 + 97` and `66 * 31 + 66` are both `2112`. After any prefix the two blocks change the running hash in exactly the same way, so they are interchangeable. Any string of six blocks, each `'Aa'` or `'BB'`, has the same hash as any other: `2 ** 6 = 64` strings.
- **Hints:**
  - **Hint 1:** Compute the hash by hand for two-letter strings. Is there a pair with different letters but an equal result?
  - **Hint 2:** If two blocks have the same effect on the running hash, you can swap one for the other anywhere in a string.
  - **Hint 3:** Write the string number `n` in binary using six digits; for each digit, append `'Aa'` when it is `0` and `'BB'` when it is `1`. Different numbers give different strings.
- **Starter code:**

  ```js
  // hashString (the kit) is available here.
  function collidingWords(count) {
    // TODO: return count different strings that all have the same hashString value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Rehash Cost Over Time

- **Difficulty:** Medium
- **Concepts:** the cost of resizing, amortized analysis, growth policies, functions as parameters
- **Problem description:** Resizing moves every entry, so how a table grows decides what inserting costs. Insert `inserts` new keys one at a time into a chaining table that starts with `startCapacity` buckets. After an insert, if `size / capacity` is above `maxLoad`, keep replacing `capacity` by `grow(capacity)` until the load factor fits, then rebuild the table once, which moves all `size` entries. Return the total number of entries moved by all rebuilds. `grow` is a function: `(c) => c * 2` doubles, `(c) => c + 8` adds eight buckets.
- **Input:** `inserts`, `startCapacity`, `maxLoad`, `grow` (a function that always returns a larger capacity).
- **Output:** The total number of entries moved.
- **Constraints:** `0 <= inserts <= 100000`; `1 <= startCapacity <= 1000`; `0 < maxLoad <= 2`.
- **Example:**

  ```text
  Input:  rehashWork(7, 8, 0.75, (c) => c * 2)
  Output: 7
  Input:  rehashWork(13, 8, 0.75, (c) => c * 2)
  Output: 20
  Input:  rehashWork(1000, 8, 0.75, (c) => c * 2)     and     rehashWork(1000, 8, 0.75, (c) => c + 8)
  Output: 1538                                                83332
  ```

- **Explanation:** The 7th insert pushes `7 / 8` above `0.75`: one rebuild moves 7 entries. The 13th (`13 / 16`) triggers another that moves 13, so the total is `20`. For 1000 inserts doubling moves 1538 entries, under two per insert (amortized O(1)). Adding only 8 buckets each time rebuilds so often that the total is 83332, about 83 moves per insert, and it keeps growing.
- **Hints:**
  - **Hint 1:** Keep `size`, `capacity` and `moves`, and loop once per insert as in Problem 16.
  - **Hint 2:** When the load factor is above the limit, grow the capacity (as many times as needed), and add the **current** `size` to `moves` once.
  - **Hint 3:** `for each insert: size + 1; if size / capacity > maxLoad: while size / capacity > maxLoad, capacity = grow(capacity); moves = moves + size`; return `moves`.
- **Starter code:**

  ```js
  function rehashWork(inserts, startCapacity, maxLoad, grow) {
    // TODO: return the total number of entries moved by all the rebuilds
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Shrink After Many Deletes

- **Difficulty:** Medium
- **Concepts:** shrinking a table, two thresholds, avoiding thrashing
- **Problem description:** A table that only grows wastes memory after many deletions. This `ShrinkingTable` already grows (above load factor `0.75`) and has a `resize` that also counts calls in `this.resizes`. Write `delete(key)`: remove the entry and return `true` (`false` for a missing key). After a successful removal, if `capacity > MIN_CAPACITY` and `size / capacity < 0.25`, halve the capacity with `resize(Math.max(MIN_CAPACITY, capacity / 2))`. Shrinking at `0.25` but growing at `0.75` leaves a wide gap, so a table hovering around one size does not resize back and forth ("thrashing").
- **Input:** `key`, a string or whole number.
- **Output:** `true` if the key was removed, otherwise `false`.
- **Constraints:** The initial capacity is a power of two, at least `MIN_CAPACITY` (4).
- **Example:**

  ```text
  Input:  insert keys 0 to 99 (capacity 256);  delete them from 99 down to 0, noting each new capacity
  Output: capacities seen: 256, 128, 64, 32, 16, 8, 4
  Input:  5 keys in a table of capacity 8;  20 times: set(100) then delete(100);  table.resizes
  Output: unchanged (no resize at all)
  ```

- **Explanation:** Each halving happens when the table is less than a quarter full, and the new load factor is then below one half, far from the growth limit of `0.75`. In the second example the load factor moves between `5 / 8` and `6 / 8`: neither crosses `0.75` going up nor `0.25` going down, so nothing resizes.
- **Hints:**
  - **Hint 1:** First get the removal right (it is Problem 18); the shrink rule comes after it.
  - **Hint 2:** Shrink only after a **successful** removal. A failed delete changes nothing.
  - **Hint 3:** After `splice` and `size - 1`: `if capacity > MIN_CAPACITY and size / capacity < 0.25, call resize with half the capacity (but never below MIN_CAPACITY)`; then `return true`.
- **Starter code:**

  ```js
  // hashKey and makeBuckets (the kit) are available here.
  const MIN_CAPACITY = 4;

  class ShrinkingTable {
    constructor(capacity = 8) {
      this.capacity = capacity;
      this.buckets = makeBuckets(capacity);
      this.size = 0;
      this.resizes = 0;
    }

    indexFor(key) {
      return hashKey(key) % this.capacity;
    }

    set(key, value) {
      const bucket = this.buckets[this.indexFor(key)];
      for (const entry of bucket) {
        if (entry.key === key) {
          entry.value = value;
          return;
        }
      }
      bucket.push({ key, value });
      this.size += 1;
      if (this.size / this.capacity > 0.75) {
        this.resize(this.capacity * 2);
      }
    }

    get(key) {
      for (const entry of this.buckets[this.indexFor(key)]) {
        if (entry.key === key) {
          return entry.value;
        }
      }
      return undefined;
    }

    resize(newCapacity) {
      const oldBuckets = this.buckets;
      this.capacity = newCapacity;
      this.buckets = makeBuckets(newCapacity);
      this.resizes += 1;
      for (const bucket of oldBuckets) {
        for (const entry of bucket) {
          this.buckets[this.indexFor(entry.key)].push(entry);
        }
      }
    }

    delete(key) {
      // TODO: remove the entry; shrink when the table is less than a quarter full
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Load Factor Trade-off

- **Difficulty:** Medium
- **Concepts:** speed against memory, the load-factor limit, measuring chains
- **Problem description:** The growth limit `maxLoad` is a dial: a low limit keeps chains short (fast) but wastes buckets (memory); a high limit saves memory but lengthens chains. `TunableTable` is a finished chaining table whose limit is a constructor argument. Write `averageComparisons(table)`: the average, over all stored entries, of the comparisons a successful lookup needs (an entry at position `p` in its chain costs `p + 1`), or `0` for an empty table. Then write `tradeoff(keys, maxLoads)`: for each limit build a fresh table, insert every key (value `true`), and report `{ maxLoad, capacity, average }` with `average` rounded by `Number(x.toFixed(2))`.
- **Input:** `keys`, an array of distinct strings; `maxLoads`, an array of limits.
- **Output:** An array with one result object per limit, in the same order.
- **Constraints:** `0 <= keys.length <= 1000`; every limit is between `0.25` and `4`.
- **Example:**

  ```text
  Input:  tradeoff(['k0', 'k1', ..., 'k199'], [0.5, 1, 2, 4])
  Output: [ { maxLoad: 0.5, capacity: 512, average: 1 },
            { maxLoad: 1,   capacity: 256, average: 1.07 },
            { maxLoad: 2,   capacity: 128, average: 1.48 },
            { maxLoad: 4,   capacity: 64,  average: 2.35 } ]
  ```

- **Explanation:** Doubling the allowed load halves the number of buckets. The table with the limit `0.5` uses 512 buckets for 200 keys and every lookup needs about one comparison; the table with the limit `4` uses only 64 buckets, and lookups need about 2.35 comparisons. Both are fast: the average stays small as long as the load factor is bounded.
- **Hints:**
  - **Hint 1:** For the average, walk every bucket and every position, adding `position + 1` to a total and `1` to an entry count.
  - **Hint 2:** For `tradeoff`, create `new TunableTable(maxLoad)` inside the loop, so each limit starts from an empty table.
  - **Hint 3:** `for each limit: table = new TunableTable(limit); for each key: table.set(key, true); push { maxLoad: limit, capacity: table.capacity, average: rounded average }`.
- **Starter code:**

  ```js
  // hashKey and makeBuckets (the kit) are available here.
  class TunableTable {
    constructor(maxLoad) {
      this.maxLoad = maxLoad;
      this.capacity = 4;
      this.buckets = makeBuckets(4);
      this.size = 0;
    }

    indexFor(key) {
      return hashKey(key) % this.capacity;
    }

    set(key, value) {
      const bucket = this.buckets[this.indexFor(key)];
      for (const entry of bucket) {
        if (entry.key === key) {
          entry.value = value;
          return;
        }
      }
      bucket.push({ key, value });
      this.size += 1;
      if (this.size / this.capacity > this.maxLoad) {
        this.resize(this.capacity * 2);
      }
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

  function averageComparisons(table) {
    // TODO: the average cost, in key comparisons, of finding each stored key
  }

  function tradeoff(keys, maxLoads) {
    // TODO: return one { maxLoad, capacity, average } per limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a HashMap Class

- **Difficulty:** Medium
- **Concepts:** putting everything together, growth and shrink, a `Map`-like interface, testing against `Map`
- **Problem description:** Write a complete `FullHashMap` with separate chaining and a `Map`-like interface. `set(key, value)` stores or updates; `get` returns the value or `undefined`; `has` and `delete` return booleans; `size` counts entries. `clear()` empties the map and returns to the **initial capacity**. `keys()`, `values()` and `entries()` return arrays in bucket order (`entries` gives `[key, value]` pairs). `forEach(callback)` calls `callback(value, key)`, like `Map`. Double the capacity when `size / capacity` goes above `0.75`; after a successful delete halve it when `size / capacity < 0.25`, never below the initial capacity. Keys that are not strings or whole numbers throw a `TypeError`.
- **Input:** `capacity` (optional, default `8`) is the initial capacity.
- **Output:** As described for each method.
- **Constraints:** `1 <= capacity <= 1024`; at most 100000 operations.
- **Example:**

  ```text
  Input:  const map = new FullHashMap();  map.set('a', 1);  map.set(7, 'seven');  map.get('a')  map.has(7)  map.delete(7)  map.size
  Output: 1   true   true   1
  Input:  map.set(1.5, 'x')
  Output: throws TypeError
  Input:  after 100 sets then clear();  map.size   map.capacity
  Output: 0   8
  ```

- **Explanation:** The map behaves like a `Map` restricted to string and whole-number keys. After 100 entries the capacity has grown (to 256); `clear()` forgets the entries **and** the growth, so the capacity is `8` again.
- **Hints:**
  - **Hint 1:** Reuse what you wrote in Problems 17 to 23 and 48. Keep one place (`indexFor`) that computes bucket indexes, and one `resize` that rehashes.
  - **Hint 2:** `entries()` is the only walk over the buckets; `keys()`, `values()` and `forEach` can all be built from it.
  - **Hint 3:** Remember `initialCapacity` in the constructor. `clear()` resets `capacity`, `buckets` and `size`. A successful `delete` checks the shrink rule after `size - 1`.
- **Starter code:**

  ```js
  // hashKey and makeBuckets (the kit) are available here.
  class FullHashMap {
    constructor(capacity = 8) {
      this.initialCapacity = capacity;
      this.capacity = capacity;
      this.buckets = makeBuckets(capacity);
      this.size = 0;
    }

    set(key, value) {
      // TODO: store or update; grow when the load factor is above 0.75
    }

    get(key) {
      // TODO
    }

    has(key) {
      // TODO
    }

    delete(key) {
      // TODO: remove; shrink when below 0.25 (never under the initial capacity)
    }

    clear() {
      // TODO: remove everything and go back to the initial capacity
    }

    keys() {
      // TODO: keys in bucket order
    }

    values() {
      // TODO: values in bucket order
    }

    entries() {
      // TODO: [key, value] pairs in bucket order
    }

    forEach(callback) {
      // TODO: call callback(value, key) for every entry
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can compute the bucket index for a number key and a text key, and write the multiply-by-31 hash from memory. (Problems 1-3, 8, 20)
- [ ] I can find and count collisions and explain why keys must still be compared. (Problems 4, 9, 10, 12, 13)
- [ ] I can compute a load factor, decide when to resize and say why every entry must be rehashed. (Problems 5, 6, 15, 16, 21, 22)
- [ ] I can write `set`, `get`, `has` and `delete` for a chaining table, including overwriting a key. (Problems 17-19, 37)
- [ ] I can build a set, a counter and a cache on top of my own hash map. (Problems 24-26, 39, 41, 45)
- [ ] I can probe a ring of slots, delete with a tombstone and reuse a tombstone correctly. (Problems 27-29, 35, 36, 44)
- [ ] I can show and measure the worst case, and say what a good hash function changes. (Problems 14, 32, 33, 34, 46)
- [ ] I can say why order, mutable keys and the capacity matter. (Problems 23, 31, 38, 40)
- [ ] I can design a table with ordering, recency or a shrink rule, and test it against the built-in `Map`. (Problems 30, 42, 43, 47-50)

## Solutions and Explanations

### Solution 01: Bucket for a Number

```js
const assert = require('node:assert/strict');

function bucketForNumber(key, capacity) {
  return Math.abs(key) % capacity;
}

assert.equal(bucketForNumber(42, 8), 2);
assert.equal(bucketForNumber(-42, 8), 2);
assert.equal(bucketForNumber(16, 8), 0);
assert.equal(bucketForNumber(0, 5), 0); // zero is a valid key
assert.equal(bucketForNumber(-8, 8), 0); // without Math.abs this would be -0, which is not equal to 0
assert.equal(bucketForNumber(7, 1), 0); // one bucket: everything lands in it
console.log('Solution 01: all tests passed');
```

**Approach:** The number is its own hash code. The remainder operator maps any non-negative whole number into `0` to `capacity - 1`. A negative key would give a negative remainder (`-42 % 8` is `-2`), so we remove the minus sign first with `Math.abs`.

**Dry run:** `bucketForNumber(-42, 8)`:

| Step | Value |
|---|---|
| start | `key = -42`, `capacity = 8` |
| `Math.abs(key)` | `42` |
| `42 % 8` | `2` (since `5 * 8 = 40`, remainder 2) |
| returned | `2` |

**Time complexity:** O(1). Two arithmetic operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Key `0` gives `0`. Key `-8` gives `0` (a plain `0`, not `-0`, because the absolute value is taken first). With one bucket every key gives `0`.

**Additional test:** `bucketForNumber(-8, 8)` returns `0` (asserted above).

### Solution 02: Sum of Character Codes

```js
const assert = require('node:assert/strict');

function charCodeSum(text) {
  let total = 0;
  for (let i = 0; i < text.length; i += 1) {
    total += text.charCodeAt(i);
  }
  return total;
}

assert.equal(charCodeSum('ab'), 195);
assert.equal(charCodeSum(''), 0);
assert.equal(charCodeSum('cat'), 312);
assert.equal(charCodeSum('act'), charCodeSum('cat')); // order is ignored
assert.equal(charCodeSum('A'), 65); // one letter
console.log('Solution 02: all tests passed');
```

**Approach:** Start a total at `0` and add the code of each letter in turn. Because addition does not care about order, any rearrangement of the same letters gives the same total, which makes this a weak hash function.

**Dry run:** `charCodeSum('ab')`:

| Step | `i` | `text.charCodeAt(i)` | `total` after |
|---|---|---|---|
| start | | | 0 |
| 1 | 0 | 97 | 97 |
| 2 | 1 | 98 | 195 |
| end | 2 | loop ends | return 195 |

**Time complexity:** O(L), where L is the length of the text. Each letter is read once.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty string skips the loop and returns `0`. A one-letter string returns that letter's code.

**Additional test:** `charCodeSum('act')` equals `charCodeSum('cat')` (asserted above).

### Solution 03: Bucket for a Word

```js
const assert = require('node:assert/strict');

function charCodeSum(text) {
  let total = 0;
  for (let i = 0; i < text.length; i += 1) {
    total += text.charCodeAt(i);
  }
  return total;
}

function bucketForWord(word, capacity) {
  return charCodeSum(word) % capacity;
}

assert.equal(bucketForWord('cat', 8), 0);
assert.equal(bucketForWord('dog', 8), 2);
assert.equal(bucketForWord('', 5), 0);
assert.equal(bucketForWord('zebra', 1), 0); // a single bucket
assert.equal(bucketForWord('act', 8), bucketForWord('cat', 8)); // same letters, same bucket
console.log('Solution 03: all tests passed');
```

**Approach:** A hash table always does two steps: **hash** the key into a (possibly large) whole number, then **reduce** that number into the table with `%`. We reuse `charCodeSum` for the first step so the new function is one line.

**Dry run:** `bucketForWord('dog', 8)`:

| Step | Value |
|---|---|
| `charCodeSum('dog')` | `100 + 111 + 103 = 314` |
| `314 % 8` | `2` (`39 * 8 = 312`, remainder 2) |
| returned | `2` |

**Time complexity:** O(L) for a word of L letters (the hashing); the remainder is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty word hashes to `0`, so it goes to bucket `0`. With `capacity = 1` every word goes to bucket `0`.

**Additional test:** `bucketForWord('act', 8)` equals `bucketForWord('cat', 8)` (asserted above).

### Solution 04: Do Two Words Collide

```js
const assert = require('node:assert/strict');

function charCodeSum(text) {
  let total = 0;
  for (let i = 0; i < text.length; i += 1) {
    total += text.charCodeAt(i);
  }
  return total;
}

function wordsCollide(wordA, wordB, capacity) {
  const sameBucket = charCodeSum(wordA) % capacity === charCodeSum(wordB) % capacity;
  return wordA !== wordB && sameBucket;
}

assert.equal(wordsCollide('listen', 'silent', 8), true);
assert.equal(wordsCollide('cat', 'dog', 8), false);
assert.equal(wordsCollide('cat', 'cat', 8), false); // one key, not two
assert.equal(wordsCollide('act', 'tac', 1000), true); // anagrams collide for every capacity
assert.equal(wordsCollide('a', 'b', 1), true); // one bucket: different keys always collide
console.log('Solution 04: all tests passed');
```

**Approach:** A collision needs two facts: the keys are different, and their buckets are equal. Anagrams always collide under the letter-sum hash because their sums are equal before the remainder is even taken, so no capacity can separate them.

**Dry run:** `wordsCollide('listen', 'silent', 8)`:

| Step | Value |
|---|---|
| `charCodeSum('listen') % 8` | `655 % 8 = 7` |
| `charCodeSum('silent') % 8` | `655 % 8 = 7` |
| `sameBucket` | `true` |
| `'listen' !== 'silent'` | `true`, so return `true` |

**Time complexity:** O(L), for L the longer word's length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Identical words return `false`. With one bucket any two different words collide.

**Additional test:** `wordsCollide('act', 'tac', 1000)` is `true` (asserted above).

### Solution 05: Load Factor

```js
const assert = require('node:assert/strict');

function loadFactor(size, capacity) {
  if (capacity < 1) {
    throw new RangeError('capacity must be at least 1');
  }
  return size / capacity;
}

assert.equal(loadFactor(6, 8), 0.75);
assert.equal(loadFactor(10, 4), 2.5);
assert.equal(loadFactor(0, 8), 0);
assert.throws(() => loadFactor(3, 0), RangeError);
assert.throws(() => loadFactor(3, 0), /capacity must be at least 1/);
console.log('Solution 05: all tests passed');
```

**Approach:** Guard first, divide second. A capacity below 1 would divide by zero (giving `Infinity`) or by a negative number, so we throw a clear error before computing anything.

**Dry run:** `loadFactor(6, 8)` and `loadFactor(3, 0)`:

| Call | `capacity < 1` | Result |
|---|---|---|
| `loadFactor(6, 8)` | false | `6 / 8 = 0.75` |
| `loadFactor(3, 0)` | true | throws `RangeError` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty table (`size = 0`) has load factor `0`. A chaining table can have a load factor above `1`.

**Additional test:** `loadFactor(0, 8)` returns `0` (asserted above).

### Solution 06: Time to Resize

```js
const assert = require('node:assert/strict');

function needsResize(size, capacity, maxLoad) {
  return size / capacity > maxLoad;
}

assert.equal(needsResize(7, 8, 0.75), true);
assert.equal(needsResize(6, 8, 0.75), false);
assert.equal(needsResize(0, 8, 0.75), false);
assert.equal(needsResize(3, 4, 0.75), false); // exactly at the limit is allowed
assert.equal(needsResize(4, 4, 0.75), true);
assert.equal(needsResize(1, 2, 0.5), false);
console.log('Solution 06: all tests passed');
```

**Approach:** The rule is "resize when the load factor is **above** the limit". Compute `size / capacity` and compare with `>`. Using `>=` would resize one insert too early, at exactly `0.75`.

**Dry run:** `needsResize(6, 8, 0.75)` and `needsResize(7, 8, 0.75)`:

| Call | `size / capacity` | `> 0.75` | Result |
|---|---|---|---|
| `(6, 8, 0.75)` | `0.75` | false (equal) | `false` |
| `(7, 8, 0.75)` | `0.875` | true | `true` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty table never needs a resize. The exact-limit case is the one beginners get wrong.

**Additional test:** `needsResize(3, 4, 0.75)` is `false` (asserted above).

### Solution 07: Fix the Shared Buckets

```js
const assert = require('node:assert/strict');

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]); // a brand-new array on every turn
  }
  return buckets;
}

const buckets = makeBuckets(3);
buckets[0].push('x');
assert.deepEqual(buckets, [['x'], [], []]);
assert.notEqual(buckets[0], buckets[1]); // separate arrays, not one shared array
assert.deepEqual(makeBuckets(0), []);
assert.equal(makeBuckets(5).length, 5);
console.log('Solution 07: all tests passed');
```

**Approach:** `new Array(n).fill([])` evaluates `[]` once and stores a reference to that single array in every slot. A loop that runs `buckets.push([])` evaluates `[]` again on every turn, so each bucket is a different array. (`fill(null)` would be fine, because `null` is a plain value, not an object that can be changed.)

**Dry run:** `makeBuckets(3)`:

| Step | `i` | Action | `buckets` |
|---|---|---|---|
| start | | | `[]` |
| 1 | 0 | push new `[]` (call it A) | `[A]` |
| 2 | 1 | push new `[]` (B) | `[A, B]` |
| 3 | 2 | push new `[]` (C) | `[A, B, C]` |
| end | 3 | loop ends | A, B and C are three different arrays |

**Time complexity:** O(capacity). One push per bucket.

**Space complexity:** O(capacity) for the result (total space). Auxiliary space is O(1) beyond the result.

**Edge cases:** `makeBuckets(0)` returns an empty array. The `assert.notEqual` check proves the buckets are not aliases.

**Additional test:** `makeBuckets(5).length` is `5` (asserted above).

### Solution 08: Position Matters

```js
const assert = require('node:assert/strict');

const PRIME = 1000003;

function polynomialHash(text) {
  let hash = 0;
  for (let i = 0; i < text.length; i += 1) {
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME;
  }
  return hash;
}

assert.equal(polynomialHash('cat'), 98262);
assert.equal(polynomialHash('act'), 96402);
assert.equal(polynomialHash(''), 0);
assert.equal(polynomialHash('a'), 97); // one letter is just its code
assert.notEqual(polynomialHash('listen'), polynomialHash('silent')); // anagrams now differ
assert.equal(polynomialHash('abcdefghijklmnopqrstuvwxyz'), 791761); // % PRIME keeps long words small
console.log('Solution 08: all tests passed');
```

**Approach:** Treat the word like digits of a number written in base 31: each new letter pushes the earlier ones one place to the left (`* 31`) and then adds its own code. The remainder after every step keeps the running value below `PRIME`, so the arithmetic stays exact however long the word is.

**Dry run:** `polynomialHash('act')`:

| Step | letter | `hash * 31 + code` | `hash` after `% PRIME` |
|---|---|---|---|
| start | | | 0 |
| 1 | `a` (97) | `0 * 31 + 97 = 97` | 97 |
| 2 | `c` (99) | `97 * 31 + 99 = 3106` | 3106 |
| 3 | `t` (116) | `3106 * 31 + 116 = 96402` | 96402 |

**Time complexity:** O(L) for L letters.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty string returns `0`. A very long word never overflows, because every intermediate value is below `1000003 * 31 + 65535`.

**Additional test:** `polynomialHash('abcdefghijklmnopqrstuvwxyz')` is `791761` (asserted above).

### Solution 09: Find in a Bucket

```js
const assert = require('node:assert/strict');

function bucketGet(bucket, key) {
  for (const entry of bucket) {
    if (entry.key === key) {
      return entry.value;
    }
  }
  return undefined;
}

const bucket = [{ key: 'a', value: 1 }, { key: 'b', value: 2 }];
assert.equal(bucketGet(bucket, 'b'), 2);
assert.equal(bucketGet(bucket, 'z'), undefined);
assert.equal(bucketGet([{ key: 'z', value: 0 }], 'z'), 0); // a stored 0 is found, not "missing"
assert.equal(bucketGet([], 'a'), undefined); // empty bucket
assert.equal(bucketGet([{ key: 'k', value: '' }], 'k'), ''); // an empty string is a real value
console.log('Solution 09: all tests passed');
```

**Approach:** Walk the entries in order and compare each stored key with the wanted key using `===`. Return the value at the first match. Matching on the **key** (not on the value being truthy) keeps stored `0`, `''` and `false` working. If the loop ends, no entry matched.

**Dry run:** `bucketGet([{a:1},{b:2}], 'b')`:

| Step | `entry.key` | `=== 'b'` | Action |
|---|---|---|---|
| 1 | `'a'` | false | continue |
| 2 | `'b'` | true | return `2` |

**Time complexity:** O(k), where k is the number of entries in the bucket (the chain length). With a good hash function k is small on average.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty bucket returns `undefined`. Stored falsy values are returned unchanged.

**Additional test:** `bucketGet([{ key: 'z', value: 0 }], 'z')` returns `0` (asserted above).

### Solution 10: Put in a Bucket

```js
const assert = require('node:assert/strict');

function bucketPut(bucket, key, value) {
  for (const entry of bucket) {
    if (entry.key === key) {
      entry.value = value;
      return false;
    }
  }
  bucket.push({ key, value });
  return true;
}

const bucket = [];
assert.equal(bucketPut(bucket, 'a', 1), true);
assert.deepEqual(bucket, [{ key: 'a', value: 1 }]);
assert.equal(bucketPut(bucket, 'a', 5), false); // update, not a new entry
assert.deepEqual(bucket, [{ key: 'a', value: 5 }]);
assert.equal(bucketPut(bucket, 'b', 2), true);
assert.equal(bucket.length, 2);
console.log('Solution 10: all tests passed');
```

**Approach:** Search before inserting. A key may appear only once, so finding it means "update the value and report `false`". Reaching the end of the loop means the key is new: push an entry and report `true`. The boolean lets the table add one to its `size` only when something was really added.

**Dry run:** the three calls above:

| Call | Entry found? | Action | Bucket after | Returns |
|---|---|---|---|---|
| `put('a', 1)` | no (empty) | push | `[a:1]` | `true` |
| `put('a', 5)` | yes | set value | `[a:5]` | `false` |
| `put('b', 2)` | no | push | `[a:5, b:2]` | `true` |

**Time complexity:** O(k) for a bucket of k entries (the search).

**Space complexity:** O(1) auxiliary (one new entry when adding).

**Edge cases:** An empty bucket always adds. Updating never changes the bucket's length.

**Additional test:** after `put('b', 2)` the bucket has `2` entries (asserted above).

### Solution 11: Distribute the Words

```js
const assert = require('node:assert/strict');

function charCodeSum(text) {
  let total = 0;
  for (let i = 0; i < text.length; i += 1) {
    total += text.charCodeAt(i);
  }
  return total;
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

function distributeWords(words, capacity) {
  const buckets = makeBuckets(capacity);
  for (const word of words) {
    buckets[charCodeSum(word) % capacity].push(word);
  }
  return buckets;
}

assert.deepEqual(distributeWords(['cat', 'dog', 'act'], 4), [['cat', 'act'], [], ['dog'], []]);
assert.deepEqual(distributeWords([], 3), [[], [], []]);
assert.deepEqual(distributeWords(['a', 'a'], 2), [[], ['a', 'a']]); // repeats are stored again
assert.equal(distributeWords(['x', 'y', 'z'], 1)[0].length, 3); // one bucket holds everything
console.log('Solution 11: all tests passed');
```

**Approach:** Build `capacity` separate buckets, then for each word compute its bucket with the letter-sum hash and push the word at the end, which keeps insertion order inside each bucket. Using `makeBuckets` (not `fill([])`) matters, or all words would pile into one shared array.

**Dry run:** `distributeWords(['cat', 'dog', 'act'], 4)`:

| Step | word | `charCodeSum` | `% 4` | Buckets after |
|---|---|---|---|---|
| start | | | | `[] [] [] []` |
| 1 | cat | 312 | 0 | `[cat] [] [] []` |
| 2 | dog | 314 | 2 | `[cat] [] [dog] []` |
| 3 | act | 312 | 0 | `[cat, act] [] [dog] []` |

**Time complexity:** O(capacity + total letters). Creating the buckets costs `capacity`, and hashing reads every letter once.

**Space complexity:** O(capacity + n) total for the buckets and the stored words; the result is the output.

**Edge cases:** No words gives empty buckets. Repeated words are stored repeatedly. One bucket receives everything.

**Additional test:** `distributeWords(['a', 'a'], 2)` stores `'a'` twice in bucket `97 % 2 = 1` (asserted above).

### Solution 12: Longest Chain

```js
const assert = require('node:assert/strict');

function longestChain(buckets) {
  let longest = 0;
  for (const bucket of buckets) {
    if (bucket.length > longest) {
      longest = bucket.length;
    }
  }
  return longest;
}

assert.equal(longestChain([['a', 'b'], [], ['c']]), 2);
assert.equal(longestChain([[], []]), 0);
assert.equal(longestChain([]), 0);
assert.equal(longestChain([['a'], ['b'], ['c']]), 1);
assert.equal(longestChain([[1, 2, 3, 4], [5]]), 4);
console.log('Solution 12: all tests passed');
```

**Approach:** Keep a running maximum that starts at `0`. That start value is the right answer for "no buckets" and "all buckets empty", so no special case is needed. Each bucket either beats the current record or not.

**Dry run:** `longestChain([['a', 'b'], [], ['c']])`:

| Step | `bucket.length` | `longest` after |
|---|---|---|
| start | | 0 |
| 1 | 2 | 2 |
| 2 | 0 | 2 |
| 3 | 1 | 2 |

**Time complexity:** O(m), where m is the number of buckets (reading each `length` is O(1)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No buckets and all-empty buckets both return `0`. Ties return the shared length.

**Additional test:** `longestChain([[1, 2, 3, 4], [5]])` returns `4` (asserted above).

### Solution 13: Count the Collisions

```js
const assert = require('node:assert/strict');

function countCollisions(keys, capacity) {
  const used = new Array(capacity).fill(false); // false is a plain value, so fill is safe here
  let collisions = 0;
  for (const key of keys) {
    const index = key % capacity;
    if (used[index]) {
      collisions += 1;
    } else {
      used[index] = true;
    }
  }
  return collisions;
}

assert.equal(countCollisions([3, 11, 19, 5], 8), 2);
assert.equal(countCollisions([1, 2, 3], 8), 0);
assert.equal(countCollisions([0, 8, 16, 24], 8), 3);
assert.equal(countCollisions([], 8), 0);
assert.equal(countCollisions([4, 9], 1), 1); // one bucket: every key after the first collides
console.log('Solution 13: all tests passed');
```

**Approach:** Remember which buckets are occupied. A key whose bucket is already marked collides; otherwise it marks the bucket. The count equals `keys.length` minus the number of distinct buckets used, but marking as we go makes each decision visible.

**Dry run:** `countCollisions([3, 11, 19, 5], 8)`:

| Step | key | `key % 8` | already used? | `collisions` after |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 3 | 3 | no, mark | 0 |
| 2 | 11 | 3 | yes | 1 |
| 3 | 19 | 3 | yes | 2 |
| 4 | 5 | 5 | no, mark | 2 |

**Time complexity:** O(capacity + n): creating the marks costs `capacity`, then one step per key.

**Space complexity:** O(capacity) auxiliary for the marks.

**Edge cases:** No keys gives `0`. With one bucket the answer is `keys.length - 1` (for a non-empty list).

**Additional test:** `countCollisions([4, 9], 1)` is `1` (asserted above).

### Solution 14: Scan or Jump

```js
const assert = require('node:assert/strict');

function scanAndJumpCosts(buckets, key) {
  let scan = 0;
  let found = false;
  for (const bucket of buckets) {
    for (const stored of bucket) {
      scan += 1;
      if (stored === key) {
        found = true;
        break;
      }
    }
    if (found) {
      break;
    }
  }

  let jump = 0;
  for (const stored of buckets[key % buckets.length]) {
    jump += 1;
    if (stored === key) {
      break;
    }
  }
  return { scan, jump };
}

const buckets = [[8], [9, 1], [], [3, 11, 19]];
assert.deepEqual(scanAndJumpCosts(buckets, 19), { scan: 6, jump: 3 });
assert.deepEqual(scanAndJumpCosts(buckets, 7), { scan: 6, jump: 3 });
assert.deepEqual(scanAndJumpCosts(buckets, 8), { scan: 1, jump: 1 });

const big = [];
for (let i = 0; i < 100; i += 1) {
  big.push([]);
}
for (let key = 0; key < 1000; key += 1) {
  big[key % 100].push(key);
}
assert.deepEqual(scanAndJumpCosts(big, 999), { scan: 1000, jump: 10 }); // the gap grows with the table
console.log('Solution 14: all tests passed');
```

**Approach:** Two small searches. The scan visits every stored number in bucket order and stops at the key, because without a hash function you have no idea where to look. The jump computes `key % buckets.length` and visits only that bucket. A `found` flag lets the scan stop both loops. Both count every number they examine, including the key itself.

**Dry run:** `key = 19`, buckets `[[8], [9, 1], [], [3, 11, 19]]`:

| Method | Numbers examined, in order | Count |
|---|---|---|
| scan | `8`, `9`, `1`, `3`, `11`, `19` (stop) | 6 |
| jump (bucket `19 % 4 = 3`) | `3`, `11`, `19` (stop) | 3 |

**Time complexity:** The scan is O(n) for n stored keys. The jump is O(c), where c is the chain length of one bucket, which is small when the table is spread out.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing key makes the scan examine all stored numbers, and the jump examine its whole bucket. In the 1000-key table the scan costs `1000` while the jump costs `10`.

**Additional test:** `scanAndJumpCosts(big, 999)` gives `{ scan: 1000, jump: 10 }` (asserted above).

### Solution 15: Which Keys Move

```js
const assert = require('node:assert/strict');

function keysThatMove(keys, oldCapacity, newCapacity) {
  const moved = [];
  for (const key of keys) {
    if (key % oldCapacity !== key % newCapacity) {
      moved.push(key);
    }
  }
  return moved;
}

assert.deepEqual(keysThatMove([5, 9, 2, 14], 4, 8), [5, 14]);
assert.deepEqual(keysThatMove([1, 2, 3], 8, 8), []);
assert.deepEqual(keysThatMove([0, 8, 16], 8, 16), [8]);
assert.deepEqual(keysThatMove([], 4, 8), []);
assert.deepEqual(keysThatMove([3, 10], 7, 14), [10]); // 10 % 7 = 3 but 10 % 14 = 10
console.log('Solution 15: all tests passed');
```

**Approach:** The bucket of a key is a function of the capacity, so compute it for both capacities and keep the keys whose two answers differ. Each key is judged independently, and the loop keeps the input order.

**Dry run:** `keysThatMove([5, 9, 2, 14], 4, 8)`:

| Step | key | `% 4` | `% 8` | Moves? | `moved` after |
|---|---|---|---|---|---|
| start | | | | | `[]` |
| 1 | 5 | 1 | 5 | yes | `[5]` |
| 2 | 9 | 1 | 1 | no | `[5]` |
| 3 | 2 | 2 | 2 | no | `[5]` |
| 4 | 14 | 2 | 6 | yes | `[5, 14]` |

**Time complexity:** O(n) for n keys.

**Space complexity:** O(k) for the answer (k moved keys); O(1) auxiliary beyond it.

**Edge cases:** No keys gives `[]`. Equal capacities move nothing. Doubling a capacity moves about half the keys on average, so a resize is a real O(n) job.

**Additional test:** `keysThatMove([3, 10], 7, 14)` is `[10]` (asserted above).

### Solution 16: Capacity After Many Inserts

```js
const assert = require('node:assert/strict');

function capacityAfterInserts(startCapacity, inserts, maxLoad) {
  let capacity = startCapacity;
  let size = 0;
  for (let insert = 0; insert < inserts; insert += 1) {
    size += 1;
    while (size / capacity > maxLoad) {
      capacity *= 2;
    }
  }
  return capacity;
}

assert.equal(capacityAfterInserts(8, 6, 0.75), 8);
assert.equal(capacityAfterInserts(8, 7, 0.75), 16);
assert.equal(capacityAfterInserts(8, 13, 0.75), 32);
assert.equal(capacityAfterInserts(4, 0, 0.75), 4);
assert.equal(capacityAfterInserts(1, 1, 0.25), 4); // one doubling is not enough: 1 -> 2 -> 4
assert.equal(capacityAfterInserts(8, 100, 0.75), 256);
console.log('Solution 16: all tests passed');
```

**Approach:** Replay the inserts. After each one the table has one more entry, so we test the load factor. A `while` (not an `if`) keeps doubling until the load factor is acceptable, which matters when the capacity is tiny compared with the limit.

**Dry run:** `capacityAfterInserts(4, 7, 0.75)`:

| Insert | `size` | `size / capacity` | Action | `capacity` after |
|---|---|---|---|---|
| 1 | 1 | 0.25 | none | 4 |
| 2 | 2 | 0.5 | none | 4 |
| 3 | 3 | 0.75 | none (equal) | 4 |
| 4 | 4 | 1.0 | double | 8 |
| 5 | 5 | 0.625 | none | 8 |
| 6 | 6 | 0.75 | none | 8 |
| 7 | 7 | 0.875 | double | 16 |

**Time complexity:** O(inserts + log(final capacity / startCapacity)), which is O(n) for n inserts, because each insert does one load-factor check and the doublings are rare.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero inserts returns the starting capacity. A tiny start capacity and a small limit need several doublings after one insert.

**Additional test:** `capacityAfterInserts(1, 1, 0.25)` is `4` (asserted above).

### Solution 17: Get from a Chained Table

```js
const assert = require('node:assert/strict');

const PRIME = 1000003;

function hashString(text) {
  let hash = 0;
  for (let i = 0; i < text.length; i += 1) {
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME;
  }
  return hash;
}

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return Math.abs(key) % PRIME;
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class ChainTable {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
  }

  set(key, value) {
    const bucket = this.buckets[this.indexFor(key)];
    for (const entry of bucket) {
      if (entry.key === key) {
        entry.value = value;
        return;
      }
    }
    bucket.push({ key, value });
    this.size += 1;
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
}

const table = new ChainTable();
table.set('a', 1);
table.set('b', undefined);
assert.equal(table.get('a'), 1);
assert.equal(table.get('zz'), undefined);
assert.equal(table.has('b'), true); // stored, even though its value is undefined
assert.equal(table.has('zz'), false);
assert.equal(table.get('b'), undefined);
table.set(3, 0);
assert.equal(table.has(3), true);
assert.equal(table.get(3), 0); // a stored zero is not "missing"
console.log('Solution 17: all tests passed');
```

**Approach:** Both methods need the same walk, so one helper `findEntry` does it and returns the entry object or `undefined`. `get` then unwraps the value, and `has` only asks whether an entry was found. That is why a stored `undefined` still counts: `has` looks at the **entry**, not at the value.

**Dry run:** `has('b')` after `set('a', 1)` and `set('b', undefined)`:

| Step | Value |
|---|---|
| `indexFor('b')` | `hashKey('b') % 8 = 98 % 8 = 2` (and `'a'` went to bucket `97 % 8 = 1`) |
| `findEntry('b')` | walks bucket 2 and finds `{ key: 'b', value: undefined }` |
| `has` | the entry is not `undefined`, so `true` |
| `get('b')` | the entry's value, `undefined` |

**Time complexity:** O(1) average (one hash and a short chain); O(n) worst case if every key shares a bucket.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Missing key: `get` gives `undefined` and `has` gives `false`. Stored falsy values (`0`, `undefined`) are reported correctly by `has`.

**Additional test:** `table.set(3, 0)` then `table.get(3)` is `0` and `table.has(3)` is `true` (asserted above).

### Solution 18: Delete from a Chained Table

```js
const assert = require('node:assert/strict');

const PRIME = 1000003;

function hashString(text) {
  let hash = 0;
  for (let i = 0; i < text.length; i += 1) {
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME;
  }
  return hash;
}

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return Math.abs(key) % PRIME;
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class ChainTable {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
  }

  set(key, value) {
    const bucket = this.buckets[this.indexFor(key)];
    for (const entry of bucket) {
      if (entry.key === key) {
        entry.value = value;
        return;
      }
    }
    bucket.push({ key, value });
    this.size += 1;
  }

  get(key) {
    for (const entry of this.buckets[this.indexFor(key)]) {
      if (entry.key === key) {
        return entry.value;
      }
    }
    return undefined;
  }

  delete(key) {
    const bucket = this.buckets[this.indexFor(key)];
    for (let position = 0; position < bucket.length; position += 1) {
      if (bucket[position].key === key) {
        bucket.splice(position, 1);
        this.size -= 1;
        return true;
      }
    }
    return false;
  }
}

const table = new ChainTable();
table.set(3, 'a');
table.set(11, 'b');
table.set(19, 'c');
assert.equal(table.delete(11), true);
assert.equal(table.delete(11), false);
assert.equal(table.get(19), 'c'); // neighbours in the chain survive
assert.equal(table.get(3), 'a');
assert.equal(table.size, 2);
assert.equal(table.delete(99), false); // never stored
assert.equal(table.size, 2);
console.log('Solution 18: all tests passed');
```

**Approach:** Look through the key's bucket by position. When the key matches, `splice(position, 1)` removes just that entry, the size drops by one and we return `true`. Reaching the end means the key was never stored: change nothing and return `false`. Because we `return` right after the removal, we never keep walking over a list we just changed.

**Dry run:** `delete(11)` with bucket 3 holding `3, 11, 19`:

| Step | `position` | `bucket[position].key` | Match? | Action |
|---|---|---|---|---|
| 1 | 0 | 3 | no | continue |
| 2 | 1 | 11 | yes | `splice(1, 1)`, `size` becomes 2, return `true` |

The bucket is now `3, 19`.

**Time complexity:** O(c) for a chain of c entries (O(1) on average). `splice` shifts the entries after the removed one, which is also O(c).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Deleting a missing key returns `false` and leaves `size` alone. Deleting the only entry of a bucket leaves an empty bucket (still a valid array).

**Additional test:** `table.delete(99)` returns `false` and `size` stays `2` (asserted above).

### Solution 19: Fix the Size Counter

```js
const assert = require('node:assert/strict');

const PRIME = 1000003;

function hashString(text) {
  let hash = 0;
  for (let i = 0; i < text.length; i += 1) {
    hash = (hash * 31 + text.charCodeAt(i)) % PRIME;
  }
  return hash;
}

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return Math.abs(key) % PRIME;
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class ChainTable {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
  }

  set(key, value) {
    const bucket = this.buckets[this.indexFor(key)];
    for (const entry of bucket) {
      if (entry.key === key) {
        entry.value = value;
        return; // an existing key is finished: no new entry, no size change
      }
    }
    bucket.push({ key, value });
    this.size += 1;
  }

  get(key) {
    for (const entry of this.buckets[this.indexFor(key)]) {
      if (entry.key === key) {
        return entry.value;
      }
    }
    return undefined;
  }
}

const table = new ChainTable();
table.set('a', 1);
table.set('a', 2);
table.set('b', 3);
assert.equal(table.size, 2);
assert.equal(table.get('a'), 2);
assert.equal(table.get('b'), 3);
const bucketOfA = table.buckets[table.indexFor('a')];
let copiesOfA = 0;
for (const entry of bucketOfA) {
  if (entry.key === 'a') {
    copiesOfA += 1;
  }
}
assert.equal(copiesOfA, 1); // exactly one entry per key
table.set('a', 9);
assert.equal(table.size, 2); // another overwrite changes nothing but the value
console.log('Solution 19: all tests passed');
```

**Approach:** The bug is a missing `return`. After the loop updated the value, execution carried on to `bucket.push` and `size += 1`, as if the key were new. Returning inside the loop right after the update ends the method for existing keys. Only a key that survives the whole search reaches the push.

**Dry run:** `set('a', 2)` when `'a'` is already stored, before and after the fix:

| Version | Loop finds `'a'` | Then runs | `size` and entries |
|---|---|---|---|
| buggy | updates the value, keeps looping | `push` and `size += 1` | size 2, two `'a'` entries |
| fixed | updates the value, `return` | nothing else | size 1, one `'a'` entry |

**Time complexity:** O(c) for a chain of c entries, O(1) on average.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A brand-new key still reaches the push. Repeated overwrites never change `size`.

**Additional test:** `table.set('a', 9)` leaves `size` at `2` (asserted above).

### Solution 20: Order Matters for Pairs

```js
const assert = require('node:assert/strict');

const PRIME = 1000003;

function hashPair(x, y) {
  return (x * 31 + y) % PRIME;
}

assert.equal(hashPair(1, 2), 33);
assert.equal(hashPair(2, 1), 63);
assert.equal(hashPair(1000000, 5), 999915);
assert.equal(hashPair(0, 0), 0);
assert.notEqual(hashPair(3, 4), hashPair(4, 3)); // order matters, unlike x + y
assert.equal(hashPair(1000, 1000), 32000);
console.log('Solution 20: all tests passed');
```

**Approach:** The pair is a two-letter word. The first number is multiplied by `31` so that it counts for more than the second, and the second is added on. Swapping the numbers changes the result, which `x + y` can never do. The remainder keeps the code below `PRIME`.

**Dry run:** `hashPair(1000000, 5)`:

| Step | Value |
|---|---|
| `x * 31` | `31000000` |
| `x * 31 + y` | `31000005` |
| `31000005 % 1000003` | `999915` (`30 * 1000003 = 30000090`, and `31000005 - 30000090 = 999915`) |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `(0, 0)` gives `0`. Different pairs can still collide (any hash must), but pairs that differ only in order usually do not.

**Additional test:** `hashPair(3, 4)` is `97` and `hashPair(4, 3)` is `127`, so they differ (asserted above with `notEqual`).

### Solution 21: Resize and Rehash

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class ChainTable {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
  }

  set(key, value) {
    const bucket = this.buckets[this.indexFor(key)];
    for (const entry of bucket) {
      if (entry.key === key) {
        entry.value = value;
        return;
      }
    }
    bucket.push({ key, value });
    this.size += 1;
  }

  get(key) {
    for (const entry of this.buckets[this.indexFor(key)]) {
      if (entry.key === key) {
        return entry.value;
      }
    }
    return undefined;
  }

  resize(newCapacity) {
    const oldBuckets = this.buckets;
    this.capacity = newCapacity; // before indexFor runs, so the new indexes use the new capacity
    this.buckets = makeBuckets(newCapacity);
    for (const bucket of oldBuckets) {
      for (const entry of bucket) {
        this.buckets[this.indexFor(entry.key)].push(entry);
      }
    }
  }
}

function keysIn(bucket) {
  return bucket.map((entry) => entry.key);
}

const table = new ChainTable(4);
for (const key of [5, 9, 2, 14]) {
  table.set(key, 'v' + key);
}
table.resize(8);
assert.equal(table.capacity, 8);
assert.deepEqual(keysIn(table.buckets[1]), [9]);
assert.deepEqual(keysIn(table.buckets[5]), [5]);
assert.deepEqual(keysIn(table.buckets[6]), [14]);
assert.equal(table.size, 4); // resizing never changes the number of entries
for (const key of [5, 9, 2, 14]) {
  assert.equal(table.get(key), 'v' + key);
}
table.resize(2); // shrinking works with the same code
assert.deepEqual(keysIn(table.buckets[0]), [2, 14]);
assert.deepEqual(keysIn(table.buckets[1]), [9, 5]);
assert.equal(table.get(14), 'v14');
console.log('Solution 21: all tests passed');
```

**Approach:** The bucket of a key is `hashCode % capacity`, so every bucket number changes when the capacity changes. We keep the old buckets aside, install the new empty ones, **set the new capacity first** (otherwise `indexFor` would still use the old one) and push every old entry into the bucket its new index selects. The entry objects are reused, so values are not copied.

**Dry run:** `resize(8)` on buckets `1: [5, 9]`, `2: [2, 14]` (capacity 4):

| Step | Old bucket | entry | `key % 8` | New bucket after |
|---|---|---|---|---|
| 1 | 1 | 5 | 5 | `5: [5]` |
| 2 | 1 | 9 | 1 | `1: [9]` |
| 3 | 2 | 2 | 2 | `2: [2]` |
| 4 | 2 | 14 | 6 | `6: [14]` |

**Time complexity:** O(newCapacity + n), where n is the number of entries: create the buckets, then place each entry once.

**Space complexity:** O(newCapacity) for the new bucket array (the entry objects are reused).

**Edge cases:** An empty table just gets empty buckets. Shrinking works the same way. Setting `this.capacity` after the loop would send every entry to a wrong bucket.

**Additional test:** `resize(2)` gives `0: [2, 14]` and `1: [9, 5]` (asserted above).

### Solution 22: Grow Automatically

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class ChainTable {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
  }

  set(key, value) {
    const bucket = this.buckets[this.indexFor(key)];
    for (const entry of bucket) {
      if (entry.key === key) {
        entry.value = value;
        return;
      }
    }
    bucket.push({ key, value });
    this.size += 1;
    if (this.size / this.capacity > MAX_LOAD) {
      this.resize(this.capacity * 2);
    }
  }

  get(key) {
    for (const entry of this.buckets[this.indexFor(key)]) {
      if (entry.key === key) {
        return entry.value;
      }
    }
    return undefined;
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

const table = new ChainTable(4);
const capacities = [];
for (let key = 1; key <= 7; key += 1) {
  table.set(key, key);
  capacities.push(table.capacity);
}
assert.deepEqual(capacities, [4, 4, 4, 8, 8, 8, 16]);
table.set(7, 'again'); // an overwrite: no new entry, so no growth
assert.equal(table.capacity, 16);
assert.equal(table.size, 7);
for (let key = 1; key <= 6; key += 1) {
  assert.equal(table.get(key), key); // everything survived the resizes
}
assert.equal(table.get(7), 'again');

const atLimit = new ChainTable(4);
atLimit.set(1, 1);
atLimit.set(2, 2);
atLimit.set(3, 3); // exactly 0.75
atLimit.set(3, 'x');
assert.equal(atLimit.capacity, 4);
console.log('Solution 22: all tests passed');
```

**Approach:** The check belongs directly after a **new** entry is counted, because only a new key can raise the load factor. Updates `return` earlier in the method and never reach it. We use `>` so that a table exactly at `0.75` waits, and we double so that the cost of resizing stays amortized O(1).

**Dry run:** inserting keys `1` to `7` into `ChainTable(4)`:

| Insert | `size` | `size / capacity` | Resize? | `capacity` after |
|---|---|---|---|---|
| 1 | 1 | 0.25 | no | 4 |
| 2 | 2 | 0.5 | no | 4 |
| 3 | 3 | 0.75 | no (not above) | 4 |
| 4 | 4 | 1.0 | yes | 8 |
| 5 | 5 | 0.625 | no | 8 |
| 6 | 6 | 0.75 | no | 8 |
| 7 | 7 | 0.875 | yes | 16 |

**Time complexity:** O(1) amortized per `set` (average chain length), with an occasional O(n) resize.

**Space complexity:** O(n) total for the entries; O(1) auxiliary per call apart from a resize's new buckets.

**Edge cases:** Overwriting an existing key at exactly the limit does not grow the table. Growth is checked after each insert, so the load factor never stays above `0.75`.

**Additional test:** overwriting key `3` in a table sitting at `0.75` leaves the capacity at `4` (asserted above).

### Solution 23: Keys in Bucket Order

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class ChainTable {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
  }

  set(key, value) {
    const bucket = this.buckets[this.indexFor(key)];
    for (const entry of bucket) {
      if (entry.key === key) {
        entry.value = value;
        return;
      }
    }
    bucket.push({ key, value });
    this.size += 1;
  }

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
  }

  entries() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push([entry.key, entry.value]);
      }
    }
    return result;
  }
}

const small = new ChainTable(4);
const wide = new ChainTable(8);
for (const [key, value] of [[9, 'a'], [2, 'b'], [5, 'c']]) {
  small.set(key, value);
  wide.set(key, value);
}
assert.deepEqual(small.keys(), [9, 5, 2]);
assert.deepEqual(wide.keys(), [9, 2, 5]); // same inserts, different capacity, different order
assert.deepEqual(small.entries(), [[9, 'a'], [5, 'c'], [2, 'b']]);
assert.deepEqual(new ChainTable().keys(), []);
const copy = small.keys();
copy.push(99); // changing the answer must not change the table
assert.equal(small.keys().length, 3);
console.log('Solution 23: all tests passed');
```

**Approach:** An outer loop visits the buckets in index order and an inner loop visits each chain from front to back, pushing keys (or key-value pairs) into a brand-new array. The order is whatever the hash function and the capacity produce, which is why a hash table gives no useful ordering. A built-in `Map` adds a separate insertion-order list to give you one.

**Dry run:** `small.keys()` with buckets `1: [9, 5]`, `2: [2]` (capacity 4):

| Bucket | Entries | `result` after |
|---|---|---|
| 0 | none | `[]` |
| 1 | 9, 5 | `[9, 5]` |
| 2 | 2 | `[9, 5, 2]` |
| 3 | none | `[9, 5, 2]` |

**Time complexity:** O(capacity + n). Every bucket is visited and every entry once.

**Space complexity:** O(n) for the returned array (auxiliary space beyond the output is O(1)).

**Edge cases:** An empty table returns `[]`. Each call builds a fresh array, so callers cannot corrupt the table.

**Additional test:** `wide.keys()` is `[9, 2, 5]` while `small.keys()` is `[9, 5, 2]` for the same inserts (asserted above).

### Solution 24: A HashSet on Your HashMap

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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
    if (this.map.has(value)) {
      return false;
    }
    this.map.set(value, true);
    this.size = this.map.size;
    return true;
  }

  has(value) {
    return this.map.has(value);
  }

  delete(value) {
    const removed = this.map.delete(value);
    this.size = this.map.size;
    return removed;
  }

  toArray() {
    return this.map.keys();
  }
}

const set = new HashSet();
assert.equal(set.add(4), true);
assert.equal(set.add(8), true);
assert.equal(set.add(4), false);
assert.equal(set.has(8), true);
assert.equal(set.delete(8), true);
assert.equal(set.delete(8), false);
assert.equal(set.size, 1);
assert.deepEqual(set.toArray(), [4]);

const many = new HashSet();
for (let i = 0; i < 50; i += 1) {
  many.add(i % 20); // 20 distinct values, added repeatedly
}
assert.equal(many.size, 20);
assert.deepEqual(many.toArray().sort((a, b) => a - b), [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]);
assert.equal(many.has(20), false);
console.log('Solution 24: all tests passed');
```

**Approach:** A set only needs to know "is this value present?", which is exactly what a map's keys answer. We store each value as a key with the placeholder value `true`. `add` asks `has` first so that it can report whether the value was new, and `size` mirrors the map's own size after each change. Everything about speed is inherited from the map: average O(1) per operation.

**Dry run:**

| Call | Map keys after | Returns | `size` |
|---|---|---|---|
| `add(4)` | 4 | `true` | 1 |
| `add(8)` | 4, 8 (bucket order) | `true` | 2 |
| `add(4)` | 4, 8 | `false` | 2 |
| `delete(8)` | 4 | `true` | 1 |
| `delete(8)` | 4 | `false` | 1 |

**Time complexity:** O(1) average for `add`, `has` and `delete`; O(capacity + n) for `toArray`.

**Space complexity:** O(n) total for the stored values; O(1) auxiliary per operation.

**Edge cases:** Adding the same value again changes nothing. Deleting a missing value returns `false`. Growth of the underlying map is invisible to the set.

**Additional test:** 50 additions of 20 distinct values leave `size` at `20` (asserted above).

### Solution 25: Word Counter

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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

class WordCounter {
  constructor() {
    this.table = new HashMap();
    this.totalAdds = 0;
  }

  add(word) {
    this.table.set(word, (this.table.get(word) ?? 0) + 1);
    this.totalAdds += 1;
  }

  countOf(word) {
    return this.table.get(word) ?? 0;
  }

  distinct() {
    return this.table.size;
  }

  total() {
    return this.totalAdds;
  }

  mostCommon() {
    let bestWord;
    let bestCount = 0;
    for (const word of this.table.keys()) {
      const count = this.table.get(word);
      if (count > bestCount || (count === bestCount && word < bestWord)) {
        bestWord = word;
        bestCount = count;
      }
    }
    return bestWord;
  }
}

const counter = new WordCounter();
for (const word of ['the', 'cat', 'and', 'the', 'hat', 'and', 'the', 'bat']) {
  counter.add(word);
}
assert.equal(counter.countOf('the'), 3);
assert.equal(counter.countOf('dog'), 0);
assert.equal(counter.distinct(), 5);
assert.equal(counter.total(), 8);
assert.equal(counter.mostCommon(), 'the');

const tie = new WordCounter();
for (const word of ['b', 'a', 'b', 'a']) {
  tie.add(word);
}
assert.equal(tie.mostCommon(), 'a'); // equal counts: alphabetical order decides
assert.equal(new WordCounter().mostCommon(), undefined);
console.log('Solution 25: all tests passed');
```

**Approach:** The table maps each word to a count. Reading a missing word gives `undefined`, and `?? 0` turns that into the starting count. `mostCommon` scans the keys once, remembering the best word so far. A word replaces the best when its count is larger, or equal with a smaller spelling (`word < bestWord`). On the first word `bestCount` is `0`, so any real count beats it, and `bestWord` is still `undefined` at that moment, so the tie test is never reached.

**Dry run:** adding `the`, `cat`, `the`, then `mostCommon()`:

| Step | `table` after | Notes |
|---|---|---|
| `add('the')` | the: 1 | `total` 1 |
| `add('cat')` | the: 1, cat: 1 | `total` 2, `distinct` 2 |
| `add('the')` | the: 2, cat: 1 | `total` 3 |
| `mostCommon()` | | keys visited in bucket order; `the` (2) beats `cat` (1) whichever comes first |

**Time complexity:** `add` and `countOf` are O(1) on average. `mostCommon` is O(capacity + n) because it visits all keys.

**Space complexity:** O(d) total for d distinct words; O(1) auxiliary per call.

**Edge cases:** An empty counter returns `undefined` from `mostCommon`. A never-seen word counts as `0`.

**Additional test:** the tie `b, a, b, a` returns `'a'` (asserted above).

### Solution 26: Cache Hit Rate

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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

class StatsCache {
  constructor() {
    this.table = new HashMap();
    this.hits = 0;
    this.misses = 0;
  }

  put(key, value) {
    this.table.set(key, value);
  }

  lookup(key) {
    if (this.table.has(key)) {
      this.hits += 1;
      return this.table.get(key);
    }
    this.misses += 1;
    return undefined;
  }

  hitRate() {
    const lookups = this.hits + this.misses;
    return lookups === 0 ? 0 : this.hits / lookups;
  }
}

const cache = new StatsCache();
cache.put('a', 1);
assert.equal(cache.lookup('a'), 1);
assert.equal(cache.lookup('b'), undefined);
assert.equal(cache.lookup('a'), 1);
assert.equal(cache.hits, 2);
assert.equal(cache.misses, 1);
assert.equal(cache.hitRate(), 2 / 3);
assert.equal(new StatsCache().hitRate(), 0); // no lookups yet: 0, not NaN

const falsy = new StatsCache();
falsy.put('zero', 0);
falsy.lookup('zero');
assert.equal(falsy.hits, 1); // a stored 0 is still a hit
console.log('Solution 26: all tests passed');
```

**Approach:** A hit means "the key is stored", so `lookup` asks `has` rather than testing the value. That keeps stored `0`, `''` and `undefined` values counting as hits. The rate divides hits by all lookups, with a guard for the case where nothing has been looked up yet.

**Dry run:** the three lookups in the example:

| Call | `has` | `hits` | `misses` | Returns |
|---|---|---|---|---|
| `lookup('a')` | true | 1 | 0 | `1` |
| `lookup('b')` | false | 1 | 1 | `undefined` |
| `lookup('a')` | true | 2 | 1 | `1` |
| `hitRate()` | | | | `2 / 3` |

**Time complexity:** O(1) average per `put` and `lookup`; O(1) for `hitRate`.

**Space complexity:** O(n) total for n stored entries; O(1) auxiliary per call.

**Edge cases:** No lookups gives `0`. A value of `0` is a hit.

**Additional test:** a stored `0` increases `hits` (asserted above).

### Solution 27: Linear Probing: Find the Slot

```js
const assert = require('node:assert/strict');

function findKeySlot(slots, key) {
  const capacity = slots.length;
  let index = key % capacity;
  for (let probes = 0; probes < capacity; probes += 1) {
    if (slots[index] === null) {
      return -1; // an empty slot: the key would have been placed here
    }
    if (slots[index] === key) {
      return index;
    }
    index = (index + 1) % capacity; // wrap from the last slot back to slot 0
  }
  return -1; // every slot was examined and none held the key
}

const slots = [null, null, null, 3, 11, 19, null, null];
assert.equal(findKeySlot(slots, 19), 5);
assert.equal(findKeySlot(slots, 35), -1);
assert.equal(findKeySlot([15, null, null, null, null, null, null, 7], 15), 0); // found after wrapping
assert.equal(findKeySlot(slots, 3), 3);
assert.equal(findKeySlot([1, 2, 3], 4), -1); // full table, absent key: must stop
assert.equal(findKeySlot([7], 7), 0);
console.log('Solution 27: all tests passed');
```

**Approach:** Follow the exact path an insert would have followed: start at `key % capacity`, step forward, wrap around. If the slot holds the key, we are done. If it is empty, the key cannot be further along, so it is absent. The loop runs at most `capacity` times, which also covers a full table where no empty slot exists to stop on.

**Dry run:** `findKeySlot([15, _, _, _, _, _, _, 7], 15)`:

| Probe | `index` | slot | Decision |
|---|---|---|---|
| start | `15 % 8 = 7` | | |
| 1 | 7 | `7` | not `15`, move to `(7 + 1) % 8 = 0` |
| 2 | 0 | `15` | match: return `0` |

**Time complexity:** O(c) for a run of c occupied slots (O(1) on average at a low load factor); O(capacity) worst case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A full table with an absent key ends after `capacity` probes. A one-slot table works too.

**Additional test:** `findKeySlot([1, 2, 3], 4)` returns `-1` and terminates (asserted above).

### Solution 28: Probe Counts

```js
const assert = require('node:assert/strict');

function probeCounts(slots, keys) {
  const capacity = slots.length;
  const counts = [];
  for (const key of keys) {
    let probes = 0;
    let index = key % capacity;
    while (probes < capacity) {
      probes += 1; // this slot is examined whatever happens next
      if (slots[index] === null || slots[index] === key) {
        break;
      }
      index = (index + 1) % capacity;
    }
    counts.push(probes);
  }
  return counts;
}

const slots = [null, null, null, 3, 11, 19, null, null];
assert.deepEqual(probeCounts(slots, [3, 19, 35, 6]), [1, 3, 4, 1]);
assert.deepEqual(probeCounts([1, 2, 3], [4]), [3]);
assert.deepEqual(probeCounts(slots, [11]), [2]);
assert.deepEqual(probeCounts(slots, []), []);
assert.deepEqual(probeCounts([null], [5]), [1]);
console.log('Solution 28: all tests passed');
```

**Approach:** The search of Problem 27 with a counter. We add one **before** testing the slot, because the slot that ends the search (the key or an empty slot) was still looked at. The `while` bound of `capacity` stops a search of a full table after one lap.

**Dry run:** `probeCounts(slots, [35])` with slots `_ _ _ 3 11 19 _ _`:

| Step | `index` | slot | `probes` | Ends? |
|---|---|---|---|---|
| start | 3 | | 0 | |
| 1 | 3 | `3` | 1 | no (not `35`, not empty) |
| 2 | 4 | `11` | 2 | no |
| 3 | 5 | `19` | 3 | no |
| 4 | 6 | `null` | 4 | yes: empty slot, push `4` |

**Time complexity:** O(k * c) for k keys and an average search of c probes; at most O(k * capacity).

**Space complexity:** O(k) for the answer; O(1) auxiliary.

**Edge cases:** No keys gives `[]`. A key that sits in its own start slot costs `1`. A full table with an absent key costs `capacity`.

**Additional test:** `probeCounts(slots, [11])` is `[2]` (asserted above).

### Solution 29: Delete Without Breaking the Chain

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

const TOMBSTONE = { deleted: true };

class ProbingTable {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.slots = new Array(capacity).fill(null);
    this.size = 0;
  }

  startIndex(key) {
    return hashKey(key) % this.capacity;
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
    let index = this.startIndex(key);
    while (this.slots[index] !== null) {
      index = (index + 1) % this.capacity;
    }
    this.slots[index] = { key, value };
    this.size += 1;
  }

  delete(key) {
    const index = this.findSlot(key);
    if (index === -1) {
      return false;
    }
    this.slots[index] = TOMBSTONE; // not null: later keys may be stored beyond this slot
    this.size -= 1;
    return true;
  }
}

const table = new ProbingTable();
table.set(3, 'a');
table.set(11, 'b');
table.set(19, 'c');
assert.equal(table.delete(11), true);
assert.equal(table.slots[4], TOMBSTONE); // the slot is marked, not emptied
assert.equal(table.get(19), 'c'); // the walk passes the tombstone and still finds 19
assert.equal(table.get(11), undefined);
assert.equal(table.delete(11), false);
assert.equal(table.size, 2);
assert.equal(table.delete(99), false); // 99 also starts at slot 3 but was never stored
assert.equal(table.size, 2);
console.log('Solution 29: all tests passed');
```

**Approach:** A search ends at the first empty slot, so an empty slot in the middle of a probe path hides everything stored after it. Deleting must therefore leave a marker that means "something was here, keep walking". `findSlot` already steps over `TOMBSTONE`, so `delete` locates the entry, overwrites the slot with the marker and reduces `size`.

**Dry run:** `delete(11)` with slots `_ _ _ 3 11 19 _ _`:

| Step | Value |
|---|---|
| `findSlot(11)` | starts at slot 3 (key 3, no), slot 4 (key 11, yes): returns `4` |
| `this.slots[4] = TOMBSTONE` | slots become `_ _ _ 3 x 19 _ _` |
| `size` | 3 becomes 2 |
| later `get(19)` | slot 3 (no), slot 4 (tombstone, keep going), slot 5 (found) |

**Time complexity:** O(c) for the probe path of length c (O(1) on average at a low load factor).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Deleting a missing key returns `false` and changes nothing. If we had written `null` instead, `get(19)` would stop at slot 4 and wrongly return `undefined`. Tombstones keep occupying slots until a rebuild removes them (Problems 36 and 44).

**Additional test:** `table.delete(99)` returns `false` and `size` stays `2` (asserted above).

### Solution 30: Check Against the Built-In Map

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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

function firstMismatch(createTable, operations) {
  const table = createTable();
  const reference = new Map();
  for (let i = 0; i < operations.length; i += 1) {
    const [action, key, value] = operations[i];
    let ours;
    let expected;
    if (action === 'set') {
      table.set(key, value);
      reference.set(key, value);
    } else if (action === 'get') {
      ours = table.get(key);
      expected = reference.get(key);
    } else if (action === 'has') {
      ours = table.has(key);
      expected = reference.has(key);
    } else {
      ours = table.delete(key);
      expected = reference.delete(key);
    }
    if (ours !== expected || table.size !== reference.size) {
      return i;
    }
  }
  return -1;
}

// A table with a deliberate bug: set never updates a key that already exists.
class FirstWriteWinsTable {
  constructor() {
    this.map = new HashMap();
    this.size = 0;
  }

  set(key, value) {
    if (!this.map.has(key)) {
      this.map.set(key, value);
    }
    this.size = this.map.size;
  }

  get(key) {
    return this.map.get(key);
  }

  has(key) {
    return this.map.has(key);
  }

  delete(key) {
    const removed = this.map.delete(key);
    this.size = this.map.size;
    return removed;
  }
}

const simple = [['set', 'a', 1], ['get', 'a'], ['delete', 'a'], ['has', 'a']];
assert.equal(firstMismatch(() => new HashMap(), simple), -1);
assert.equal(firstMismatch(() => new FirstWriteWinsTable(), [['set', 'a', 1], ['set', 'a', 2], ['get', 'a']]), 2);
assert.equal(firstMismatch(() => new HashMap(), []), -1);

const longRun = [];
for (let i = 0; i < 40; i += 1) {
  longRun.push(['set', 'key' + i, i]); // enough inserts to trigger several resizes
}
for (let i = 0; i < 40; i += 1) {
  longRun.push(['get', 'key' + i]);
  if (i % 2 === 0) {
    longRun.push(['delete', 'key' + i]);
  }
  longRun.push(['has', 'key' + i]);
}
longRun.push(['set', 7, 'seven'], ['get', 7], ['set', '7', 'text'], ['get', 7], ['get', '7']);
assert.equal(firstMismatch(() => new HashMap(), longRun), -1);
console.log('Solution 30: all tests passed');
```

**Approach:** The built-in `Map` is trusted, so it is the **oracle**: whatever it answers, the table must answer too. We apply each operation to both and compare. `set` has nothing to compare except the sizes, which we check after every operation, so a table that forgets to update its `size` is caught at once. The first operation after which the two disagree gives the index; if none disagrees, `-1`.

**Dry run:** `firstWriteWins` with `set a 1`, `set a 2`, `get a`:

| Index | Operation | Table | `Map` | Agree? |
|---|---|---|---|---|
| 0 | `set a 1` | holds `a: 1`, size 1 | `a: 1`, size 1 | yes |
| 1 | `set a 2` | still `a: 1`, size 1 | `a: 2`, size 1 | yes (sizes match; nothing returned) |
| 2 | `get a` | `1` | `2` | **no**: return `2` |

**Time complexity:** O(k) table operations for k operations (average O(1) each).

**Space complexity:** O(n) for the reference `Map` and the table, where n is the number of live keys.

**Edge cases:** An empty operation list returns `-1`. The number `7` and the string `'7'` are different keys in both structures, which the long run checks.

**Additional test:** the 40-key run with deletions and mixed key types agrees with `Map` everywhere (asserted above).

### Solution 31: Same Contents, Different Layout

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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

function sameContents(tableA, tableB) {
  if (tableA.size !== tableB.size) {
    return false;
  }
  for (const key of tableA.keys()) {
    if (!tableB.has(key) || tableB.get(key) !== tableA.get(key)) {
      return false;
    }
  }
  return true;
}

const small = new HashMap(8);
const large = new HashMap(32);
for (const [key, value] of [['a', 1], ['b', 2], ['c', 3]]) {
  small.set(key, value);
}
for (const [key, value] of [['c', 3], ['b', 2], ['a', 1]]) {
  large.set(key, value);
}
assert.equal(sameContents(small, large), true); // different capacity and insertion order
large.set('b', 99);
assert.equal(sameContents(small, large), false); // a value differs
large.set('b', 2);
large.set('d', 4);
assert.equal(sameContents(small, large), false); // sizes differ

const hasX = new HashMap();
hasX.set('x', undefined);
const hasY = new HashMap();
hasY.set('y', undefined);
assert.equal(sameContents(hasX, hasY), false); // a stored undefined is not the same as a missing key
assert.equal(sameContents(new HashMap(), new HashMap(4)), true); // two empty tables
console.log('Solution 31: all tests passed');
```

**Approach:** Content equality means "same size and, for every key of one, the other has that key with the same value". If the sizes match and every key of A is present in B, then B has no key that A lacks, so we only need to walk A. `has` is required because `get` returns `undefined` both for a missing key and for a stored `undefined`.

**Dry run:** `sameContents(small, large)` for `a:1, b:2, c:3` in both:

| Step | Check | Result |
|---|---|---|
| 1 | `3 !== 3` | equal sizes, continue |
| 2 | key `a`: B has it, `1 === 1` | continue |
| 3 | key `b`: B has it, `2 === 2` | continue |
| 4 | key `c`: B has it, `3 === 3` | continue |
| end | no difference found | `true` |

**Time complexity:** O(capacityA + n) to list A's keys, plus O(1) average per lookup in B, so O(capacityA + n) overall.

**Space complexity:** O(n) auxiliary, for the key list returned by `keys()`.

**Edge cases:** Two empty tables are equal. Different sizes are rejected immediately. A stored `undefined` counts as present.

**Additional test:** the `x` versus `y` tables, both holding `undefined`, give `false` (asserted above).

### Solution 32: Count the Key Comparisons

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class CountingTable {
  constructor(capacity, hashFunction) {
    this.capacity = capacity;
    this.hashFunction = hashFunction;
    this.buckets = makeBuckets(capacity);
    this.comparisons = 0;
  }

  indexFor(key) {
    return this.hashFunction(key) % this.capacity;
  }

  set(key, value) {
    this.buckets[this.indexFor(key)].push({ key, value });
  }

  get(key) {
    for (const entry of this.buckets[this.indexFor(key)]) {
      this.comparisons += 1; // counted before the test, so a match costs one too
      if (entry.key === key) {
        return entry.value;
      }
    }
    return undefined;
  }
}

const keys = ['a', 'b', 'c', 'd', 'e'];

const bad = new CountingTable(8, () => 0);
for (const key of keys) {
  bad.set(key, key.toUpperCase());
}
assert.equal(bad.comparisons, 0); // building the table costs no lookups
for (const key of keys) {
  assert.equal(bad.get(key), key.toUpperCase());
}
assert.equal(bad.comparisons, 15); // 1 + 2 + 3 + 4 + 5: every lookup walks the whole chain so far

bad.comparisons = 0;
assert.equal(bad.get('zz'), undefined);
assert.equal(bad.comparisons, 5); // a missing key walks the entire chain

const good = new CountingTable(64, hashString);
for (const key of keys) {
  good.set(key, key.toUpperCase());
}
for (const key of keys) {
  good.get(key);
}
assert.equal(good.comparisons, 5); // one comparison per lookup
console.log('Solution 32: all tests passed');
```

**Approach:** The method is the ordinary chain walk plus one line that counts each comparison. The experiment is the point: with a hash function that gives every key the same bucket the table degenerates into one list and the total grows like `1 + 2 + ... + n = n (n + 1) / 2`. With a function that spreads the keys, every lookup costs about one comparison.

**Dry run:** `bad.get('c')` with the chain `a, b, c, d, e`:

| Step | `entry.key` | `comparisons` after | Match? |
|---|---|---|---|
| 1 | `a` | +1 | no |
| 2 | `b` | +1 | no |
| 3 | `c` | +1 | yes: return `'C'` |

That lookup cost 3 comparisons. All five lookups cost `1 + 2 + 3 + 4 + 5 = 15`.

**Time complexity:** One `get` costs O(c) for a chain of c entries: O(1) with a good hash function, O(n) in the worst case, which `() => 0` demonstrates.

**Space complexity:** O(1) auxiliary per call.

**Edge cases:** A missing key compares with every key in its bucket. `comparisons` can be reset to `0` between experiments.

**Additional test:** after resetting, `bad.get('zz')` adds `5` comparisons (asserted above).

### Solution 33: Spread of Two Hash Functions

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function charCodeSum(text) {
  let total = 0;
  for (let i = 0; i < text.length; i += 1) {
    total += text.charCodeAt(i);
  }
  return total;
}

function longestChainFor(words, capacity, hashFunction) {
  const counters = [];
  for (let i = 0; i < capacity; i += 1) {
    counters.push(0);
  }
  for (const word of words) {
    counters[hashFunction(word) % capacity] += 1;
  }
  let longest = 0;
  for (const count of counters) {
    if (count > longest) {
      longest = count;
    }
  }
  return longest;
}

function betterHash(words, capacity) {
  const sumChain = longestChainFor(words, capacity, charCodeSum);
  const polynomialChain = longestChainFor(words, capacity, hashString);
  if (sumChain < polynomialChain) {
    return 'sum';
  }
  if (polynomialChain < sumChain) {
    return 'polynomial';
  }
  return 'tie';
}

function arrangements(letters) {
  if (letters.length <= 1) {
    return [letters];
  }
  const result = [];
  for (let i = 0; i < letters.length; i += 1) {
    const rest = letters.slice(0, i) + letters.slice(i + 1);
    for (const tail of arrangements(rest)) {
      result.push(letters[i] + tail);
    }
  }
  return result;
}

const anagrams = arrangements('abcd');
assert.equal(anagrams.length, 24);
assert.equal(longestChainFor(anagrams, 32, charCodeSum), 24); // all anagrams share one bucket
assert.equal(longestChainFor(anagrams, 32, hashString), 6);
assert.equal(betterHash(anagrams, 32), 'polynomial');
assert.equal(betterHash(['ad', 'ae', 'ba'], 4), 'sum'); // no hash wins every data set
assert.equal(betterHash(['ab'], 8), 'tie');
assert.equal(betterHash(['a', 'b'], 1), 'tie'); // one bucket: both chains hold everything
console.log('Solution 33: all tests passed');
```

**Approach:** "Quality" is measured by the symptom that matters: the longest chain. One helper counts words per bucket for any hash function. `betterHash` runs it for both functions and compares. The test data shows both sides: anagrams are the weakness of the sum hash, yet a short list such as `ad, ae, ba` with four buckets happens to favour it. A hash function is judged on the data it will see.

**Dry run:** `betterHash(['ad', 'ae', 'ba'], 4)`:

| Word | `charCodeSum % 4` | `hashString % 4` |
|---|---|---|
| ad | `197 % 4 = 1` | `3107 % 4 = 3` |
| ae | `198 % 4 = 2` | `3108 % 4 = 0` |
| ba | `195 % 4 = 3` | `3135 % 4 = 3` |

The sum hash uses buckets 1, 2, 3 (longest chain 1). `hashString` puts `ad` and `ba` together in bucket 3 (longest chain 2). `1 < 2`, so the answer is `'sum'`.

**Time complexity:** O(capacity + total letters in the words), for two passes.

**Space complexity:** O(capacity) auxiliary for the counters.

**Edge cases:** A single word is always a tie. With `capacity = 1` both functions put everything into one bucket, a tie.

**Additional test:** `betterHash(['a', 'b'], 1)` is `'tie'` (asserted above).

### Solution 34: Chain Length Histogram

```js
const assert = require('node:assert/strict');

function chainLengthHistogram(buckets) {
  let longest = 0;
  for (const bucket of buckets) {
    if (bucket.length > longest) {
      longest = bucket.length;
    }
  }
  const histogram = [];
  for (let length = 0; length <= longest; length += 1) {
    histogram.push(0);
  }
  for (const bucket of buckets) {
    histogram[bucket.length] += 1;
  }
  return histogram;
}

assert.deepEqual(chainLengthHistogram([['a', 'b'], [], ['c'], [], [], ['d', 'e']]), [3, 1, 2]);
assert.deepEqual(chainLengthHistogram([[], [], []]), [3]);
assert.deepEqual(chainLengthHistogram([]), [0]);
assert.deepEqual(chainLengthHistogram([[1, 2, 3, 4]]), [0, 0, 0, 0, 1]);
assert.deepEqual(chainLengthHistogram([['x'], ['y'], ['z']]), [0, 3]);
console.log('Solution 34: all tests passed');
```

**Approach:** First find the longest chain so we know how many counters to make: indexes `0` through `longest`. Then each bucket adds one to the counter that matches its own length. The histogram sums to the number of buckets, which is a handy self-check, and it shows more than one number can: a table with a long tail of crowded buckets looks different from one with a single crowded bucket.

**Dry run:** `[['a', 'b'], [], ['c'], [], [], ['d', 'e']]`:

| Step | `bucket.length` | `histogram` after |
|---|---|---|
| setup (longest is 2) | | `[0, 0, 0]` |
| bucket 0 | 2 | `[0, 0, 1]` |
| bucket 1 | 0 | `[1, 0, 1]` |
| bucket 2 | 1 | `[1, 1, 1]` |
| bucket 3 | 0 | `[2, 1, 1]` |
| bucket 4 | 0 | `[3, 1, 1]` |
| bucket 5 | 2 | `[3, 1, 2]` |

**Time complexity:** O(m + L), where m is the number of buckets and L the longest chain.

**Space complexity:** O(L) for the histogram.

**Edge cases:** No buckets gives `[0]` (longest chain 0, no bucket to count). All-empty buckets give `[m]`.

**Additional test:** `chainLengthHistogram([[1, 2, 3, 4]])` is `[0, 0, 0, 0, 1]` (asserted above).

### Solution 35: Longest Cluster

```js
const assert = require('node:assert/strict');

function longestCluster(slots) {
  const length = slots.length;
  let firstEmpty = -1;
  for (let i = 0; i < length; i += 1) {
    if (slots[i] === null) {
      firstEmpty = i;
      break;
    }
  }
  if (length === 0) {
    return 0;
  }
  if (firstEmpty === -1) {
    return length; // no empty slot: the whole ring is one cluster
  }

  let longest = 0;
  let run = 0;
  let index = (firstEmpty + 1) % length; // start just after an empty slot, so no run wraps past the start
  for (let step = 0; step < length; step += 1) {
    if (slots[index] === null) {
      run = 0;
    } else {
      run += 1;
      if (run > longest) {
        longest = run;
      }
    }
    index = (index + 1) % length;
  }
  return longest;
}

assert.equal(longestCluster(['a', 'b', null, null, 'c', 'd', 'e']), 5);
assert.equal(longestCluster([null, 'a', 'b', null, 'c']), 2);
assert.equal(longestCluster(['x', 'y']), 2);
assert.equal(longestCluster([]), 0);
assert.equal(longestCluster([null, null]), 0);
assert.equal(longestCluster(['a', null, 'b']), 2); // b and a are neighbours on the ring
console.log('Solution 35: all tests passed');
```

**Approach:** On a ring a run can straddle the end of the array, which a plain left-to-right scan would split in two. If we begin the scan at the slot **after** an empty slot, every run lies entirely inside one lap, so an ordinary "reset to zero on an empty slot, otherwise add one" scan is correct. A table with no empty slot is one cluster of full length.

**Dry run:** `['a', 'b', null, null, 'c', 'd', 'e']` (first empty slot is index 2, so the scan starts at 3):

| Step | `index` | slot | `run` | `longest` |
|---|---|---|---|---|
| 1 | 3 | null | 0 | 0 |
| 2 | 4 | `c` | 1 | 1 |
| 3 | 5 | `d` | 2 | 2 |
| 4 | 6 | `e` | 3 | 3 |
| 5 | 0 | `a` | 4 | 4 |
| 6 | 1 | `b` | 5 | 5 |
| 7 | 2 | null | 0 | 5 |

**Time complexity:** O(n) for n slots (one search for an empty slot, one lap).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns `0`. All empty returns `0`. A full ring returns its length. A run split by the array end is counted whole.

**Additional test:** `longestCluster(['a', null, 'b'])` is `2`, because `b` (index 2) and `a` (index 0) touch across the end of the ring (asserted above).

### Solution 36: Reuse a Tombstone

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

const TOMBSTONE = { deleted: true };

class ProbingTable {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.slots = new Array(capacity).fill(null);
    this.size = 0;
    this.used = 0;
  }

  startIndex(key) {
    return hashKey(key) % this.capacity;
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

  delete(key) {
    const index = this.findSlot(key);
    if (index === -1) {
      return false;
    }
    this.slots[index] = TOMBSTONE;
    this.size -= 1;
    return true;
  }

  set(key, value) {
    const found = this.findSlot(key); // search the WHOLE probe path first
    if (found !== -1) {
      this.slots[found].value = value;
      return;
    }
    let index = this.startIndex(key);
    while (this.slots[index] !== null && this.slots[index] !== TOMBSTONE) {
      index = (index + 1) % this.capacity;
    }
    if (this.slots[index] === null) {
      this.used += 1; // a reused tombstone was already counted in used
    }
    this.slots[index] = { key, value };
    this.size += 1;
  }
}

function show(table) {
  return table.slots.map((slot) => (slot === null ? '_' : slot === TOMBSTONE ? 'x' : String(slot.key))).join(' ');
}

const table = new ProbingTable();
table.set(3, 'a');
table.set(11, 'b');
table.set(19, 'c');
table.delete(11);
table.set(27, 'd');
assert.equal(show(table), '_ _ _ 3 27 19 _ _');
assert.equal(table.size, 3);
assert.equal(table.used, 3); // the tombstone slot was reused: no new used slot
table.set(35, 'e'); // 35 % 8 = 3: no tombstone left, so the first empty slot is used
assert.equal(show(table), '_ _ _ 3 27 19 35 _');
assert.equal(table.used, 4);

const second = new ProbingTable();
second.set(3, 'a');
second.set(11, 'b');
second.set(19, 'c');
second.delete(11);
second.set(19, 'C'); // exists beyond the tombstone: update, do not duplicate
assert.equal(show(second), '_ _ _ 3 x 19 _ _');
assert.equal(second.get(19), 'C');
assert.equal(second.size, 2);
assert.equal(second.used, 3);
console.log('Solution 36: all tests passed');
```

**Approach:** Two jobs in a fixed order. First ask `findSlot` whether the key exists anywhere on its probe path (it walks past tombstones and stops at an empty slot). If it does, update it and stop. Only a key that is truly absent gets a new slot: the first tombstone or empty slot from its start index. Stopping at the first tombstone **before** searching would create duplicates of keys stored further along.

**Dry run:** `set(27, 'd')` on `_ _ _ 3 x 19 _ _` (`size` 2, `used` 3):

| Step | What happens |
|---|---|
| `findSlot(27)` | slots 3 (key 3), 4 (tombstone), 5 (key 19), 6 (empty): `-1`, absent |
| walk from `27 % 8 = 3` | slot 3 occupied, slot 4 is a tombstone: stop at 4 |
| slot 4 was not `null` | `used` stays 3 |
| write entry, `size + 1` | slots `_ _ _ 3 27 19 _ _`, `size` 3 |

**Time complexity:** O(c) for a probe path of c slots (two walks, both O(c)); O(1) on average at a low load factor.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Updating a key that lies beyond a tombstone changes only its value. A reused tombstone leaves `used` unchanged; an empty slot adds one.

**Additional test:** `second.set(19, 'C')` leaves `size` `2` and `used` `3`, with one `19` (asserted above).

### Solution 37: Linked Chains in the Buckets

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

class ChainNode {
  constructor(key, value, next = null) {
    this.key = key;
    this.value = value;
    this.next = next;
  }
}

class LinkedChainMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = new Array(capacity).fill(null);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
  }

  set(key, value) {
    const index = this.indexFor(key);
    let current = this.buckets[index];
    while (current !== null) {
      if (current.key === key) {
        current.value = value;
        return;
      }
      current = current.next;
    }
    this.buckets[index] = new ChainNode(key, value, this.buckets[index]); // new node in front
    this.size += 1;
  }

  get(key) {
    let current = this.buckets[this.indexFor(key)];
    while (current !== null) {
      if (current.key === key) {
        return current.value;
      }
      current = current.next;
    }
    return undefined;
  }

  delete(key) {
    const index = this.indexFor(key);
    let previous = null;
    let current = this.buckets[index];
    while (current !== null) {
      if (current.key === key) {
        if (previous === null) {
          this.buckets[index] = current.next; // removing the first node changes the bucket itself
        } else {
          previous.next = current.next;
        }
        this.size -= 1;
        return true;
      }
      previous = current;
      current = current.next;
    }
    return false;
  }
}

function chainKeys(map, index) {
  const keys = [];
  for (let node = map.buckets[index]; node !== null; node = node.next) {
    keys.push(node.key);
  }
  return keys;
}

const map = new LinkedChainMap();
map.set(3, 'a');
map.set(11, 'b');
map.set(19, 'c');
assert.deepEqual(chainKeys(map, 3), [19, 11, 3]); // newest first
assert.equal(map.delete(11), true); // middle node
assert.deepEqual(chainKeys(map, 3), [19, 3]);
assert.equal(map.delete(19), true); // first node
assert.deepEqual(chainKeys(map, 3), [3]);
assert.equal(map.delete(99), false);
assert.equal(map.get(3), 'a');
assert.equal(map.size, 1);
map.set(3, 'A'); // overwrite keeps one node
assert.equal(map.get(3), 'A');
assert.equal(map.size, 1);
assert.equal(map.delete(3), true); // last node of the chain
assert.equal(map.buckets[3], null);
console.log('Solution 37: all tests passed');
```

**Approach:** The bucket array stores the first node of each chain, or `null`. `set` walks the chain looking for the key; if it is not found, a new node is built that **already points at the old first node** and becomes the new first node (the linked-list rule "connect forward first"). `delete` walks with a `previous` node. If `previous` is `null`, the doomed node is the head, so the bucket slot is rewritten; otherwise `previous.next` skips it.

**Dry run:** `delete(11)` on the chain `19 -> 11 -> 3`:

| Step | `previous` | `current` | Match? | Action |
|---|---|---|---|---|
| start | null | 19 | | |
| 1 | null | 19 | no | move: `previous = 19`, `current = 11` |
| 2 | 19 | 11 | yes | `previous.next = current.next` (19 now points at 3), `size - 1`, return `true` |

Result: `19 -> 3`.

**Time complexity:** O(c) for a chain of c nodes (O(1) on average at a low load factor). `set` of a new key costs the same search, then O(1) to add the node.

**Space complexity:** O(1) auxiliary; each stored entry costs one node.

**Edge cases:** Deleting the head, a middle node and the last node all work. Deleting from an empty bucket returns `false`. Overwriting never changes `size`.

**Additional test:** deleting the last remaining node leaves `map.buckets[3]` equal to `null` (asserted above).

### Solution 38: Pick the Capacity

```js
const assert = require('node:assert/strict');

function countCollisions(keys, capacity) {
  const used = new Array(capacity).fill(false);
  let collisions = 0;
  for (const key of keys) {
    const index = key % capacity;
    if (used[index]) {
      collisions += 1;
    } else {
      used[index] = true;
    }
  }
  return collisions;
}

function bestCapacity(keys, candidates) {
  let best;
  let bestCollisions = 0;
  for (const capacity of candidates) {
    const collisions = countCollisions(keys, capacity);
    const isBetter = best === undefined || collisions < bestCollisions || (collisions === bestCollisions && capacity < best);
    if (isBetter) {
      best = capacity;
      bestCollisions = collisions;
    }
  }
  return best;
}

assert.equal(bestCapacity([0, 8, 16, 24, 32, 40], [8, 11, 16]), 11);
assert.equal(bestCapacity([10, 20, 30, 40, 50], [10, 7, 9, 11]), 7);
assert.equal(bestCapacity([1, 2, 3], [8, 4]), 4); // both avoid collisions: the smaller wins
assert.equal(bestCapacity([], [5, 3]), 3);
assert.equal(bestCapacity([4, 8], [1]), 1); // a single candidate
console.log('Solution 38: all tests passed');
```

**Approach:** Count collisions for each candidate (the Problem 13 helper) and keep the best. A candidate replaces the current best when it has fewer collisions, or the same number and a smaller capacity, which gives the required tie-break regardless of the order of `candidates`. The lesson: keys with a common factor (`8, 16, 24, ...`) only ever reach buckets that share that factor with the capacity, so a capacity sharing no factor with the keys (a prime such as 11) uses all its buckets.

**Dry run:** `bestCapacity([0, 8, 16, 24, 32, 40], [8, 11, 16])`:

| Candidate | Buckets of the keys | Collisions | New best? |
|---|---|---|---|
| 8 | 0, 0, 0, 0, 0, 0 | 5 | yes (first candidate) |
| 11 | 0, 8, 5, 2, 10, 7 | 0 | yes (0 < 5) |
| 16 | 0, 8, 0, 8, 0, 8 | 4 | no |

The answer is `11`.

**Time complexity:** O(c * (k + m)) for c candidates, k keys and capacity m per candidate (the cost of the marks array).

**Space complexity:** O(m) auxiliary for the largest candidate capacity.

**Edge cases:** No keys means every candidate has `0` collisions, so the smallest candidate wins. A single candidate is returned as is.

**Additional test:** `bestCapacity([1, 2, 3], [8, 4])` is `4` (asserted above).

### Solution 39: Capped FIFO Cache

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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

class FifoCache {
  constructor(limit) {
    this.limit = limit;
    this.map = new HashMap();
    this.queue = []; // keys, oldest first
    this.size = 0;
  }

  put(key, value) {
    if (this.map.has(key)) {
      this.map.set(key, value); // an update keeps the key's age
      return;
    }
    if (this.size === this.limit) {
      const oldest = this.queue.shift();
      this.map.delete(oldest);
    }
    this.map.set(key, value);
    this.queue.push(key);
    this.size = this.map.size;
  }

  get(key) {
    return this.map.get(key);
  }
}

const cache = new FifoCache(2);
cache.put('a', 1);
cache.put('b', 2);
cache.put('c', 3);
assert.equal(cache.get('a'), undefined); // the oldest was evicted
assert.equal(cache.get('b'), 2);
assert.equal(cache.size, 2);
cache.put('b', 20); // an update: no eviction, 'b' keeps its age
cache.put('d', 4); // evicts 'b', the oldest
assert.equal(cache.get('b'), undefined);
assert.equal(cache.get('c'), 3);
assert.equal(cache.get('d'), 4);
assert.equal(cache.size, 2);

const single = new FifoCache(1);
single.put(1, 'x');
single.put(2, 'y');
assert.equal(single.get(1), undefined);
assert.equal(single.get(2), 'y');
console.log('Solution 39: all tests passed');
```

**Approach:** Two structures with two jobs: the `HashMap` answers lookups in O(1), and an array used as a queue remembers the insertion order, oldest key first. A new key arriving at a full cache removes the front of the queue from the queue and the map. Updating an existing key touches only the map, so its position in the queue (its age) does not change. That is the difference between FIFO and the LRU cache of Problem 43.

**Dry run:** limit 2, `put a`, `put b`, `put c`, `put b (20)`, `put d`:

| Call | Eviction | `queue` after | Cached keys |
|---|---|---|---|
| `put('a', 1)` | none | `[a]` | a |
| `put('b', 2)` | none | `[a, b]` | a, b |
| `put('c', 3)` | `a` | `[b, c]` | b, c |
| `put('b', 20)` | none (update) | `[b, c]` | b, c |
| `put('d', 4)` | `b` | `[c, d]` | c, d |

**Time complexity:** O(1) average per `get`; `put` is O(1) average plus the `shift` on the queue, which is O(limit) for a plain array (a linked-list or circular queue from the previous topic would make it O(1)).

**Space complexity:** O(limit) total for the map and the queue.

**Edge cases:** A limit of `1` evicts on every new key. Updating the oldest key does not protect it from eviction.

**Additional test:** with `limit = 1`, a second key evicts the first (asserted above).

### Solution 40: Keys Must Not Change

```js
const assert = require('node:assert/strict');

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class PointSet {
  constructor(capacity = 16) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(point) {
    return (point.x * 31 + point.y) % this.capacity;
  }

  has(point) {
    for (const stored of this.buckets[this.indexFor(point)]) {
      if (stored.x === point.x && stored.y === point.y) {
        return true;
      }
    }
    return false;
  }

  add(point) {
    if (this.has(point)) {
      return false;
    }
    this.buckets[this.indexFor(point)].push({ x: point.x, y: point.y }); // our own copy
    this.size += 1;
    return true;
  }
}

const set = new PointSet();
const p = { x: 1, y: 2 };
assert.equal(set.add(p), true);
p.x = 9; // the caller changes its own object afterwards
assert.equal(set.has({ x: 1, y: 2 }), true); // the set kept (1, 2)
assert.equal(set.has({ x: 9, y: 2 }), false);
assert.equal(set.size, 1);
assert.equal(set.add({ x: 1, y: 2 }), false); // already stored
assert.equal(set.add(p), true); // (9, 2) is a different point
assert.equal(set.size, 2);
console.log('Solution 40: all tests passed');
```

**Approach:** The bucket for a point is computed from its content when it is stored. If the stored object were the caller's own, any later change would leave it in the wrong bucket: the table would look for it in one place while its content says another. Storing a **copy** (a new object with the same `x` and `y`) makes the stored key private to the set, so no outside code can change it. The same reason is why our `HashMap` accepts only strings and numbers, which cannot be changed at all.

**Dry run:** `add(p)` then `p.x = 9`:

| Step | Caller's `p` | Stored object | Bucket |
|---|---|---|---|
| `add(p)` | `(1, 2)` | copy `(1, 2)` | `(1 * 31 + 2) % 16 = 1` |
| `p.x = 9` | `(9, 2)` | still `(1, 2)` | still bucket 1 |
| `has({ x: 1, y: 2 })` | | | opens bucket 1 and finds `(1, 2)`: `true` |
| `has({ x: 9, y: 2 })` | | | opens bucket `(9 * 31 + 2) % 16 = 9`: nothing, `false` |

**Time complexity:** O(c) for a chain of c points (O(1) on average).

**Space complexity:** O(n) for n stored points; each `add` allocates one small object.

**Edge cases:** Adding the same coordinates twice stores one point. A point whose coordinates were changed by the caller is a different point and can be added separately.

**Additional test:** `set.add(p)` after `p.x = 9` returns `true` and the size becomes `2` (asserted above).

### Solution 41: Session Store with Expiry

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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

class SessionStore {
  constructor(ttl) {
    this.ttl = ttl;
    this.map = new HashMap();
    this.size = 0;
  }

  isExpired(session, now) {
    return now - session.createdAt >= this.ttl;
  }

  set(id, data, now) {
    this.map.set(id, { data, createdAt: now });
    this.size = this.map.size;
  }

  get(id, now) {
    const session = this.map.get(id);
    if (session === undefined) {
      return undefined;
    }
    if (this.isExpired(session, now)) {
      this.map.delete(id); // lazy expiry: removed when someone asks for it
      this.size = this.map.size;
      return undefined;
    }
    return session.data;
  }

  purge(now) {
    let removed = 0;
    for (const id of this.map.keys()) { // keys() is a fresh array, so deleting inside the loop is safe
      if (this.isExpired(this.map.get(id), now)) {
        this.map.delete(id);
        removed += 1;
      }
    }
    this.size = this.map.size;
    return removed;
  }
}

const store = new SessionStore(10);
store.set('s1', { user: 'ann' }, 0);
store.set('s2', { user: 'bob' }, 5);
assert.deepEqual(store.get('s1', 9), { user: 'ann' });
assert.equal(store.get('s1', 10), undefined); // exactly 10 seconds old: expired
assert.equal(store.size, 1);
assert.deepEqual(store.get('s2', 14), { user: 'bob' }); // 9 seconds old: still valid
assert.equal(store.purge(14), 0);
assert.equal(store.purge(15), 1);
assert.equal(store.size, 0);
store.set('s3', 'first', 20);
store.set('s3', 'second', 25); // replacing a session restarts its timer
assert.equal(store.get('s3', 30), 'second');
assert.equal(store.get('missing', 30), undefined);
console.log('Solution 41: all tests passed');
```

**Approach:** Each session is stored with its creation time. "Expired" is one comparison, `now - createdAt >= ttl`, kept in one helper so that `get` and `purge` cannot disagree. `get` removes an expired session when it meets it (**lazy** expiry, no timer needed). `purge` sweeps everything: it loops over a snapshot of the keys, because deleting from the table while walking its own buckets would be risky, and a snapshot taken first is never changed by the deletes.

**Dry run:** `ttl = 10`:

| Call | Age | Result | `size` |
|---|---|---|---|
| `set('s1', .., 0)` | | stored | 1 |
| `set('s2', .., 5)` | | stored | 2 |
| `get('s1', 9)` | 9 | `< 10`: returns the data | 2 |
| `get('s1', 10)` | 10 | expired: removed, `undefined` | 1 |
| `purge(15)` | `s2` is 10 | expired: removed, returns `1` | 0 |

**Time complexity:** `set` and `get` are O(1) on average. `purge` is O(capacity + n) to list the keys and then O(1) per session.

**Space complexity:** O(n) for the sessions; `purge` uses O(n) auxiliary for the key list.

**Edge cases:** A session of age exactly `ttl` is expired. An expired session that nobody asks about stays in the table (and in `size`) until a `purge`. Setting an id again replaces the old session.

**Additional test:** replacing `s3` restarts its timer, so `get('s3', 30)` returns `'second'` (asserted above).

### Solution 42: Insertion-Ordered HashMap

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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

class OrderedEntry {
  constructor(key, value) {
    this.key = key;
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

class OrderedMap {
  constructor() {
    this.map = new HashMap(); // key -> OrderedEntry
    this.head = null;
    this.tail = null;
    this.size = 0;
  }

  has(key) {
    return this.map.has(key);
  }

  get(key) {
    const entry = this.map.get(key);
    return entry === undefined ? undefined : entry.value;
  }

  set(key, value) {
    const existing = this.map.get(key);
    if (existing !== undefined) {
      existing.value = value; // in place: the position does not change
      return;
    }
    const entry = new OrderedEntry(key, value);
    if (this.tail === null) {
      this.head = entry;
    } else {
      entry.prev = this.tail;
      this.tail.next = entry;
    }
    this.tail = entry;
    this.map.set(key, entry);
    this.size += 1;
  }

  delete(key) {
    const entry = this.map.get(key);
    if (entry === undefined) {
      return false;
    }
    if (entry.prev === null) {
      this.head = entry.next;
    } else {
      entry.prev.next = entry.next;
    }
    if (entry.next === null) {
      this.tail = entry.prev;
    } else {
      entry.next.prev = entry.prev;
    }
    this.map.delete(key);
    this.size -= 1;
    return true;
  }

  keys() {
    const result = [];
    for (let entry = this.head; entry !== null; entry = entry.next) {
      result.push(entry.key);
    }
    return result;
  }
}

const ordered = new OrderedMap();
ordered.set('a', 1);
ordered.set('b', 2);
ordered.set('c', 3);
assert.deepEqual(ordered.keys(), ['a', 'b', 'c']);
ordered.set('b', 20); // update: position unchanged
assert.deepEqual(ordered.keys(), ['a', 'b', 'c']);
assert.equal(ordered.get('b'), 20);
assert.equal(ordered.delete('b'), true);
assert.deepEqual(ordered.keys(), ['a', 'c']);
ordered.set('b', 5); // a fresh entry goes to the end
assert.deepEqual(ordered.keys(), ['a', 'c', 'b']);
assert.equal(ordered.delete('a'), true); // the head
assert.equal(ordered.delete('b'), true); // the tail
assert.deepEqual(ordered.keys(), ['c']);
assert.equal(ordered.delete('c'), true);
assert.deepEqual(ordered.keys(), []);
assert.equal(ordered.head, null);
assert.equal(ordered.tail, null);
assert.equal(ordered.delete('zz'), false);
ordered.set('u', undefined);
assert.equal(ordered.has('u'), true); // a stored undefined value is still an entry
assert.equal(ordered.size, 1);
console.log('Solution 42: all tests passed');
```

**Approach:** The hash table gives O(1) access, the doubly linked list gives order, and each side points at the other: the table stores the **node** for every key. Appending is O(1) because we keep a `tail`. Deleting is O(1) because the node already knows its neighbours (`prev` and `next`), which is exactly what a singly linked list could not do. The `head` and `tail` checks keep the ends correct. A built-in `Map` works in the same spirit: a table for lookup, plus an order for iteration.

**Dry run:** `delete('b')` on the list `a <-> b <-> c`:

| Step | Action | List |
|---|---|---|
| lookup | `map.get('b')` gives the node for `b` | `a <-> b <-> c` |
| `prev` is `a` (not null) | `a.next = b.next` (so `a.next` is `c`) | `a -> c` |
| `next` is `c` (not null) | `c.prev = b.prev` (so `c.prev` is `a`) | `a <-> c` |
| finish | remove `b` from the table, `size - 1` | `a <-> c` |

**Time complexity:** `set`, `get`, `has` and `delete` are O(1) on average. `keys()` is O(n).

**Space complexity:** O(n): one table entry and one list node per key.

**Edge cases:** Deleting the only node empties both `head` and `tail`. Updating a key never moves it. A stored `undefined` value is distinguished from a missing key because the table holds the **node**, not the value.

**Additional test:** after deleting every key, `head` and `tail` are `null` (asserted above).

### Solution 43: LRU Cache

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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

class LruNode {
  constructor(key, value) {
    this.key = key;
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

class LruCache {
  constructor(limit) {
    this.limit = limit;
    this.map = new HashMap(); // key -> LruNode
    this.head = null; // most recently used
    this.tail = null; // least recently used
    this.size = 0;
  }

  detach(node) {
    if (node.prev !== null) {
      node.prev.next = node.next;
    } else {
      this.head = node.next;
    }
    if (node.next !== null) {
      node.next.prev = node.prev;
    } else {
      this.tail = node.prev;
    }
    node.prev = null;
    node.next = null;
  }

  addToFront(node) {
    node.next = this.head;
    if (this.head !== null) {
      this.head.prev = node;
    } else {
      this.tail = node;
    }
    this.head = node;
  }

  get(key) {
    const node = this.map.get(key);
    if (node === undefined) {
      return undefined;
    }
    this.detach(node); // a read counts as a use: move to the front
    this.addToFront(node);
    return node.value;
  }

  put(key, value) {
    const existing = this.map.get(key);
    if (existing !== undefined) {
      existing.value = value;
      this.detach(existing);
      this.addToFront(existing);
      return;
    }
    if (this.size === this.limit) {
      const oldest = this.tail;
      this.detach(oldest);
      this.map.delete(oldest.key);
      this.size -= 1;
    }
    const node = new LruNode(key, value);
    this.addToFront(node);
    this.map.set(key, node);
    this.size += 1;
  }

  keys() {
    const result = [];
    for (let node = this.head; node !== null; node = node.next) {
      result.push(node.key);
    }
    return result;
  }
}

const cache = new LruCache(2);
cache.put('a', 1);
cache.put('b', 2);
assert.equal(cache.get('a'), 1);
cache.put('c', 3); // full: evicts 'b', the least recently used
assert.equal(cache.get('b'), undefined);
assert.deepEqual(cache.keys(), ['c', 'a']);
cache.put('a', 10); // an update is a use too
assert.deepEqual(cache.keys(), ['a', 'c']);
cache.put('d', 4);
assert.equal(cache.get('c'), undefined);
assert.deepEqual(cache.keys(), ['d', 'a']);
assert.equal(cache.size, 2);

const single = new LruCache(1);
single.put(1, 'x');
single.put(2, 'y');
assert.equal(single.get(1), undefined);
assert.equal(single.get(2), 'y');
console.log('Solution 43: all tests passed');
```

**Approach:** The two structures split the work. The table finds a node by key in O(1). The doubly linked list keeps the order of use, head newest and tail oldest, and can move any node to the front in O(1) because it can be detached from where it is. `get` and `put` both end by moving their node to the front. When a new key arrives at a full cache, the tail is by definition the least recently used, so we detach it and delete its key from the table before adding the new node.

**Dry run:** limit 2:

| Call | List (front to back) | Notes |
|---|---|---|
| `put('a', 1)` | `a` | new |
| `put('b', 2)` | `b, a` | new node goes to the front |
| `get('a')` | `a, b` | `a` moved to the front |
| `put('c', 3)` | `c, a` | full: tail `b` evicted first, then `c` added |
| `get('b')` | `c, a` | `undefined`: `b` is gone |

**Time complexity:** O(1) average for `get` and `put`. `keys()` is O(n).

**Space complexity:** O(limit) for the table and the list.

**Edge cases:** A limit of `1` evicts on every new key. Updating a key never evicts. A `get` for a missing key changes nothing.

**Additional test:** with `limit = 1`, `put(2, 'y')` evicts key `1` (asserted above).

### Solution 44: Open Addressing Table with Growth

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

const TOMBSTONE = { deleted: true };

class ProbingMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.slots = new Array(capacity).fill(null);
    this.size = 0; // live entries
    this.used = 0; // live entries plus tombstones
  }

  findSlot(key) {
    let index = hashKey(key) % this.capacity;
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

  has(key) {
    return this.findSlot(key) !== -1;
  }

  place(key, value) { // the key is known to be absent
    let index = hashKey(key) % this.capacity;
    while (this.slots[index] !== null && this.slots[index] !== TOMBSTONE) {
      index = (index + 1) % this.capacity;
    }
    if (this.slots[index] === null) {
      this.used += 1;
    }
    this.slots[index] = { key, value };
    this.size += 1;
  }

  set(key, value) {
    const found = this.findSlot(key);
    if (found !== -1) {
      this.slots[found].value = value;
      return;
    }
    if ((this.used + 1) / this.capacity > 0.5) {
      const needsRoom = (this.size + 1) * 4 > this.capacity;
      this.rebuild(needsRoom ? this.capacity * 2 : this.capacity);
    }
    this.place(key, value);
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

  rebuild(newCapacity) {
    const oldSlots = this.slots;
    this.capacity = newCapacity;
    this.slots = new Array(newCapacity).fill(null);
    this.size = 0;
    this.used = 0;
    for (const slot of oldSlots) {
      if (slot !== null && slot !== TOMBSTONE) {
        this.place(slot.key, slot.value); // tombstones are not copied
      }
    }
  }
}

const big = new ProbingMap();
for (let i = 0; i < 100; i += 1) {
  big.set(i, i * 2);
}
assert.equal(big.size, 100);
assert.equal(big.capacity, 256);
for (let i = 0; i < 100; i += 1) {
  assert.equal(big.get(i), i * 2);
}

const churn = new ProbingMap();
for (let round = 0; round < 50; round += 1) {
  churn.set('a', round);
  churn.set('b', round);
  churn.delete('a');
  churn.delete('b');
}
assert.equal(churn.capacity, 8); // tombstones are cleaned without growing
assert.equal(churn.size, 0);

// Compare with the built-in Map on a scripted sequence (a tiny deterministic generator, no randomness).
const reference = new Map();
const mine = new ProbingMap();
let seed = 7;
for (let step = 0; step < 2000; step += 1) {
  seed = (seed * 75 + 74) % 65537;
  const key = seed % 40;
  const action = Math.floor(seed / 8) % 4;
  if (action <= 1) {
    mine.set(key, step);
    reference.set(key, step);
  } else if (action === 2) {
    assert.equal(mine.delete(key), reference.delete(key));
  } else {
    assert.equal(mine.get(key), reference.get(key));
    assert.equal(mine.has(key), reference.has(key));
  }
  assert.equal(mine.size, reference.size);
  assert.ok(mine.used < mine.capacity); // there is always an empty slot, so searches stop
}
console.log('Solution 44: all tests passed');
```

**Approach:** The invariants are what make it work. (1) `used` (live entries plus tombstones) is kept at no more than half the capacity, so some slot is always empty and every search ends. (2) A search always runs the whole probe path before an insert, so a key is never stored twice. (3) When the half-full limit would be crossed, `rebuild` re-places only the live entries into fresh slots. The size of the new table is chosen by what is really inside: if `(size + 1) * 4 > capacity` the live entries need more room and the capacity doubles; if the table is mostly tombstones, cleaning at the **same** capacity is enough, which keeps churn (add, delete, add, delete) from growing the table forever.

**Dry run:** the decision inside `set` for a new key:

| `capacity` | `size` | `used` | `(used + 1) / capacity` | Action |
|---|---|---|---|---|
| 8 | 3 | 3 | 0.5 | no rebuild (not above 0.5) |
| 8 | 4 | 4 | 0.625 | rebuild; `(4 + 1) * 4 = 20 > 8`: double to 16 |
| 8 | 1 | 4 | 0.625 | rebuild; `(1 + 1) * 4 = 8`, not above 8: stay at 8, tombstones cleared (`used` becomes 1) |

**Time complexity:** O(1) amortized for `set`, `get`, `has` and `delete` at a bounded load factor; a rebuild costs O(capacity + n) and is rare.

**Space complexity:** O(capacity) for the slots, which stays within a constant factor of the live entries.

**Edge cases:** Overwriting an existing key never rebuilds. Deleting a missing key returns `false`. The table never becomes completely full, so the probe loops always end.

**Additional test:** 100 inserts end at capacity `256`, and a 2000-step scripted run matches the built-in `Map` at every step (asserted above).

### Solution 45: Rate Limiter by Fixed Window

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MAX_LOAD = 0.75;

class HashMap {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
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

  keys() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push(entry.key);
      }
    }
    return result;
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

class RateLimiter {
  constructor(limit, windowSeconds) {
    this.limit = limit;
    this.windowSeconds = windowSeconds;
    this.table = new HashMap(); // user -> { window, count }
  }

  allow(user, nowSeconds) {
    const window = Math.floor(nowSeconds / this.windowSeconds);
    let record = this.table.get(user);
    if (record === undefined || record.window !== window) {
      record = { window, count: 0 }; // a new user, or a new window: start counting again
      this.table.set(user, record);
    }
    if (record.count < this.limit) {
      record.count += 1;
      return true;
    }
    return false;
  }
}

const limiter = new RateLimiter(3, 10);
assert.deepEqual([1, 2, 3, 4, 9].map((t) => limiter.allow('ann', t)), [true, true, true, false, false]);
assert.equal(limiter.allow('bob', 4), true); // separate users have separate counts
assert.equal(limiter.allow('ann', 10), true); // window 1 begins
assert.equal(limiter.allow('ann', 19), true);
assert.equal(limiter.allow('ann', 19), true);
assert.equal(limiter.allow('ann', 19), false);
assert.equal(new RateLimiter(0, 5).allow('x', 1), false); // a limit of zero refuses everything
console.log('Solution 45: all tests passed');
```

**Approach:** Per user, the table keeps a record: the window number it belongs to and the allowed requests so far. The window of a time `t` is `Math.floor(t / windowSeconds)`, so all times in the same block of seconds share one number. When the stored window differs from the current one (or the user is new) the record is replaced by a fresh one, which is the "reset". Then the rule is just `count < limit`. A refused request does not add to the count, and because the record is an object, changing `record.count` changes what the table holds.

**Dry run:** `limit = 3`, `windowSeconds = 10`, user `ann`:

| Time | Window | Stored record before | Action | Returns |
|---|---|---|---|---|
| 1 | 0 | none | new record `{0, 0}`, count 1 | `true` |
| 2 | 0 | `{0, 1}` | count 2 | `true` |
| 3 | 0 | `{0, 2}` | count 3 | `true` |
| 4 | 0 | `{0, 3}` | `3 < 3` is false | `false` |
| 9 | 0 | `{0, 3}` | refused | `false` |
| 10 | 1 | `{0, 3}` | window differs: new record `{1, 0}`, count 1 | `true` |

**Time complexity:** O(1) average per call.

**Space complexity:** O(u) for u distinct users seen (old records are replaced, never accumulated per window).

**Edge cases:** A limit of `0` refuses everything. A user returning after many windows simply starts a new window. A fixed window can allow up to `2 * limit` requests across a window boundary (the last seconds of one window and the first seconds of the next): a known weakness of this design.

**Additional test:** in the window that started at `t = 10`, two more requests at `t = 19` are allowed and the next one is refused (asserted above).

### Solution 46: Hash Flooding: Build Colliding Words

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function collidingWords(count) {
  const words = [];
  for (let n = 0; n < count; n += 1) {
    let rest = n;
    let word = '';
    for (let block = 0; block < 6; block += 1) {
      word += rest % 2 === 0 ? 'Aa' : 'BB'; // the two blocks have the same effect on the hash
      rest = Math.floor(rest / 2);
    }
    words.push(word);
  }
  return words;
}

assert.equal(hashString('Aa'), hashString('BB')); // the key discovery
assert.deepEqual(collidingWords(4), ['AaAaAaAaAaAa', 'BBAaAaAaAaAa', 'AaBBAaAaAaAa', 'BBBBAaAaAaAa']);
for (const count of [1, 5, 64]) {
  const words = collidingWords(count);
  assert.equal(new Set(words).size, count); // all different
  assert.equal(new Set(words.map(hashString)).size, 1); // all with the same hash
}

// The result: whatever the capacity, they fill one single bucket.
for (const capacity of [8, 64, 1000]) {
  const buckets = new Array(capacity).fill(0);
  for (const word of collidingWords(64)) {
    buckets[hashString(word) % capacity] += 1;
  }
  assert.equal(Math.max(...buckets), 64);
}
console.log('Solution 46: all tests passed');
```

**Approach:** The hash is a running value updated letter by letter. Two letters turn a running value `h` into `(h * 31 + a) * 31 + b = h * 961 + (31a + b)`, so any two-letter block has an effect that depends only on the number `31a + b`. For `'Aa'` that is `31 * 65 + 97 = 2112` and for `'BB'` it is `31 * 66 + 66 = 2112`: equal. The `% PRIME` after each step keeps the equality. So at every position the two blocks are interchangeable, and a string of six blocks, each chosen freely, has `2 ** 6 = 64` variants with one shared hash. We choose the blocks by the binary digits of `n`. Real hash tables and languages defend against this attack with a secret random seed that an attacker cannot know.

**Dry run:** `collidingWords(4)`, writing `n` as binary digits from the lowest bit:

| `n` | Binary digits used (first block first) | String |
|---|---|---|
| 0 | `0 0 0 0 0 0` | `AaAaAaAaAaAa` |
| 1 | `1 0 0 0 0 0` | `BBAaAaAaAaAa` |
| 2 | `0 1 0 0 0 0` | `AaBBAaAaAaAa` |
| 3 | `1 1 0 0 0 0` | `BBBBAaAaAaAa` |

**Time complexity:** O(count): six blocks per word.

**Space complexity:** O(count) for the output; O(1) auxiliary.

**Edge cases:** `count = 1` gives a single string. `count = 64` uses every possible combination of six blocks. The strings differ, so the table cannot treat them as one key; it must keep all of them in one chain.

**Additional test:** for capacities 8, 64 and 1000 all 64 words land in the same bucket (asserted above).

### Solution 47: Rehash Cost Over Time

```js
const assert = require('node:assert/strict');

function rehashWork(inserts, startCapacity, maxLoad, grow) {
  let capacity = startCapacity;
  let size = 0;
  let moves = 0;
  for (let insert = 0; insert < inserts; insert += 1) {
    size += 1;
    if (size / capacity > maxLoad) {
      while (size / capacity > maxLoad) {
        capacity = grow(capacity);
      }
      moves += size; // one rebuild moves every entry once
    }
  }
  return moves;
}

const double = (capacity) => capacity * 2;
const addEight = (capacity) => capacity + 8;

assert.equal(rehashWork(7, 8, 0.75, double), 7);
assert.equal(rehashWork(13, 8, 0.75, double), 20);
assert.equal(rehashWork(6, 8, 0.75, double), 0);
assert.equal(rehashWork(0, 8, 0.75, double), 0);
assert.equal(rehashWork(100, 4, 0.75, double), 195); // 4 + 7 + 13 + 25 + 49 + 97
assert.equal(rehashWork(1000, 8, 0.75, double), 1538);
assert.equal(rehashWork(1000, 8, 0.75, addEight), 83332);
assert.ok(rehashWork(10000, 8, 0.75, double) < 2 * 10000); // doubling: under two moves per insert
assert.ok(rehashWork(10000, 8, 0.75, addEight) > 100 * 10000); // adding a fixed amount: far worse
console.log('Solution 47: all tests passed');
```

**Approach:** Replay the inserts, as in Problem 16, and charge each rebuild for the number of entries it moves, which is the current `size`. The `while` loop supports a growth function that might need several steps before the load factor is acceptable, but only **one** rebuild happens per insert. With doubling, the rebuilds happen at sizes roughly `n/2, n/4, n/8, ...` back from the end, and their costs add up to less than `2n`: the table does a constant amount of rebuilding per insert on average (**amortized O(1)**). Growing by a fixed amount rebuilds every few inserts, and each rebuild moves the whole table, so the total is quadratic.

**Dry run:** `rehashWork(13, 8, 0.75, double)`:

| Insert | `size` | `size / capacity` | Rebuild? | `moves` after | `capacity` after |
|---|---|---|---|---|---|
| 1 to 6 | 1 to 6 | up to 0.75 | no | 0 | 8 |
| 7 | 7 | 0.875 | yes, moves 7 | 7 | 16 |
| 8 to 12 | 8 to 12 | up to 0.75 | no | 7 | 16 |
| 13 | 13 | 0.8125 | yes, moves 13 | 20 | 32 |

**Time complexity:** O(inserts) plus the number of growth calls, which is O(log) for doubling and up to O(inserts) for fixed-step growth.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No inserts moves nothing. A table that never goes above the limit moves nothing. A growth function must increase the capacity, otherwise the `while` loop would never end.

**Additional test:** 10000 inserts cost fewer than 20000 moves with doubling and more than a million with `+ 8` (asserted above).

### Solution 48: Shrink After Many Deletes

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

const MIN_CAPACITY = 4;

class ShrinkingTable {
  constructor(capacity = 8) {
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
    this.resizes = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
  }

  set(key, value) {
    const bucket = this.buckets[this.indexFor(key)];
    for (const entry of bucket) {
      if (entry.key === key) {
        entry.value = value;
        return;
      }
    }
    bucket.push({ key, value });
    this.size += 1;
    if (this.size / this.capacity > 0.75) {
      this.resize(this.capacity * 2);
    }
  }

  get(key) {
    for (const entry of this.buckets[this.indexFor(key)]) {
      if (entry.key === key) {
        return entry.value;
      }
    }
    return undefined;
  }

  resize(newCapacity) {
    const oldBuckets = this.buckets;
    this.capacity = newCapacity;
    this.buckets = makeBuckets(newCapacity);
    this.resizes += 1;
    for (const bucket of oldBuckets) {
      for (const entry of bucket) {
        this.buckets[this.indexFor(entry.key)].push(entry);
      }
    }
  }

  delete(key) {
    const bucket = this.buckets[this.indexFor(key)];
    for (let position = 0; position < bucket.length; position += 1) {
      if (bucket[position].key === key) {
        bucket.splice(position, 1);
        this.size -= 1;
        if (this.capacity > MIN_CAPACITY && this.size / this.capacity < 0.25) {
          this.resize(Math.max(MIN_CAPACITY, this.capacity / 2));
        }
        return true;
      }
    }
    return false; // nothing removed, so no shrink check
  }
}

const table = new ShrinkingTable();
for (let key = 0; key < 100; key += 1) {
  table.set(key, key);
}
assert.equal(table.capacity, 256);
const capacities = [];
for (let key = 99; key >= 0; key -= 1) {
  table.delete(key);
  if (capacities.length === 0 || capacities[capacities.length - 1] !== table.capacity) {
    capacities.push(table.capacity);
  }
}
assert.deepEqual(capacities, [256, 128, 64, 32, 16, 8, 4]);
assert.equal(table.size, 0);

const steady = new ShrinkingTable();
for (let key = 0; key < 5; key += 1) {
  steady.set(key, key);
}
const resizesBefore = steady.resizes;
for (let round = 0; round < 20; round += 1) {
  steady.set(100, 'x');
  steady.delete(100);
}
assert.equal(steady.resizes, resizesBefore); // no thrashing between the two thresholds
assert.equal(steady.delete(12345), false); // a failed delete never resizes
assert.equal(steady.resizes, resizesBefore);

const partial = new ShrinkingTable();
for (let key = 0; key < 100; key += 1) {
  partial.set(key, key);
}
for (let key = 0; key < 90; key += 1) {
  partial.delete(key);
}
assert.equal(partial.capacity, 32);
assert.equal(partial.size, 10);
for (let key = 90; key < 100; key += 1) {
  assert.equal(partial.get(key), key); // the survivors are still found after the shrinks
}
console.log('Solution 48: all tests passed');
```

**Approach:** First remove the entry exactly as in Problem 18. Only after a **successful** removal do we ask whether the table has become too empty: capacity above the floor and `size / capacity < 0.25`. The new capacity is half, never below `MIN_CAPACITY`, and `resize` rehashes everything. The two thresholds are far apart on purpose. After a shrink the load factor is just below `0.5`, which is a long way from the growth limit `0.75`, so a table that keeps adding and removing one entry does not resize back and forth. If both thresholds were close together, every insert or delete near the boundary would trigger an O(n) rebuild.

**Dry run:** deleting from a table of capacity 16:

| After the delete | `size` | `size / capacity` | `< 0.25`? | Action |
|---|---|---|---|---|
| (before) | 5 | 0.3125 | | |
| 1 | 4 | 0.25 | no (equal) | nothing |
| 2 | 3 | 0.1875 | yes | `resize(8)`: load becomes 0.375 |
| 3 | 2 | 0.25 | no | nothing |

**Time complexity:** O(chain) per delete, plus an O(capacity + n) rebuild on each shrink; the rebuilds are rare, so deletes are O(1) amortized.

**Space complexity:** O(n) total, and the capacity follows the number of entries down.

**Edge cases:** A missing key returns `false` without a shrink check. The capacity never goes below `MIN_CAPACITY`. A table at the floor never shrinks.

**Additional test:** after deleting 90 of 100 keys the capacity is `32` and the 10 survivors are still found (asserted above).

### Solution 49: Load Factor Trade-off

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class TunableTable {
  constructor(maxLoad) {
    this.maxLoad = maxLoad;
    this.capacity = 4;
    this.buckets = makeBuckets(4);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity;
  }

  set(key, value) {
    const bucket = this.buckets[this.indexFor(key)];
    for (const entry of bucket) {
      if (entry.key === key) {
        entry.value = value;
        return;
      }
    }
    bucket.push({ key, value });
    this.size += 1;
    if (this.size / this.capacity > this.maxLoad) {
      this.resize(this.capacity * 2);
    }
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

function averageComparisons(table) {
  let comparisons = 0;
  let entries = 0;
  for (const bucket of table.buckets) {
    for (let position = 0; position < bucket.length; position += 1) {
      comparisons += position + 1; // the entry at position p needs p + 1 comparisons
      entries += 1;
    }
  }
  return entries === 0 ? 0 : comparisons / entries;
}

function tradeoff(keys, maxLoads) {
  const results = [];
  for (const maxLoad of maxLoads) {
    const table = new TunableTable(maxLoad); // a fresh table for every limit
    for (const key of keys) {
      table.set(key, true);
    }
    results.push({
      maxLoad,
      capacity: table.capacity,
      average: Number(averageComparisons(table).toFixed(2)),
    });
  }
  return results;
}

const keys = [];
for (let i = 0; i < 200; i += 1) {
  keys.push('k' + i);
}
assert.deepEqual(tradeoff(keys, [0.5, 1, 2, 4]), [
  { maxLoad: 0.5, capacity: 512, average: 1 },
  { maxLoad: 1, capacity: 256, average: 1.07 },
  { maxLoad: 2, capacity: 128, average: 1.48 },
  { maxLoad: 4, capacity: 64, average: 2.35 },
]);
assert.deepEqual(tradeoff(['a', 'e'], [1, 0.25]), [
  { maxLoad: 1, capacity: 4, average: 1.5 },
  { maxLoad: 0.25, capacity: 8, average: 1 },
]);
assert.deepEqual(tradeoff([], [1]), [{ maxLoad: 1, capacity: 4, average: 0 }]);
assert.equal(averageComparisons({ buckets: [[1, 2], [3]] }), 4 / 3); // (1 + 2 + 1) / 3
console.log('Solution 49: all tests passed');
```

**Approach:** `averageComparisons` walks every bucket and every position: an entry at position `p` costs `p + 1` comparisons, so we add `p + 1` to a total and `1` to a count and divide at the end (with a guard for the empty table). `tradeoff` builds a new table for every limit so that the runs do not influence each other, then records the final capacity (memory) beside the average cost (speed). The rounding `Number(x.toFixed(2))` makes the numbers readable and exact enough to compare. The pattern in the results is the point: a lower limit means more buckets and shorter chains, a higher limit means fewer buckets and longer chains, and both stay small while the load factor is bounded.

**Dry run:** `tradeoff(['a', 'e'], [1, 0.25])` (hash codes `97` and `101`):

| Limit | Table steps | Chains at the end | Capacity | Average |
|---|---|---|---|---|
| 1 | both keys fit in 4 buckets (`97 % 4 = 1`, `101 % 4 = 1`) | bucket 1: `a, e` | 4 | `(1 + 2) / 2 = 1.5` |
| 0.25 | 2nd key makes `2 / 4 = 0.5 > 0.25`: resize to 8 (`97 % 8 = 1`, `101 % 8 = 5`) | bucket 1: `a`; bucket 5: `e` | 8 | `(1 + 1) / 2 = 1` |

**Time complexity:** O(L * n) to build the tables for L limits and n keys (plus rebuilds), and O(capacity + n) to measure each one.

**Space complexity:** O(capacity + n) for the largest table, and O(L) for the results.

**Edge cases:** No keys gives `average` `0` and the starting capacity. A table with no collisions has an average of exactly `1`.

**Additional test:** `tradeoff(['a', 'e'], [1, 0.25])` gives averages `1.5` and `1` (asserted above).

### Solution 50: Design a HashMap Class

```js
const assert = require('node:assert/strict');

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

function hashKey(key) {
  if (typeof key === 'string') {
    return hashString(key);
  }
  if (Number.isInteger(key)) {
    return hashNumber(key);
  }
  throw new TypeError('keys must be strings or whole numbers');
}

function makeBuckets(capacity) {
  const buckets = [];
  for (let i = 0; i < capacity; i += 1) {
    buckets.push([]);
  }
  return buckets;
}

class FullHashMap {
  constructor(capacity = 8) {
    this.initialCapacity = capacity;
    this.capacity = capacity;
    this.buckets = makeBuckets(capacity);
    this.size = 0;
  }

  indexFor(key) {
    return hashKey(key) % this.capacity; // also rejects keys that are not strings or whole numbers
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
    if (this.size / this.capacity > 0.75) {
      this.resize(this.capacity * 2);
    }
  }

  delete(key) {
    const bucket = this.buckets[this.indexFor(key)];
    for (let position = 0; position < bucket.length; position += 1) {
      if (bucket[position].key === key) {
        bucket.splice(position, 1);
        this.size -= 1;
        if (this.capacity > this.initialCapacity && this.size / this.capacity < 0.25) {
          this.resize(Math.max(this.initialCapacity, Math.floor(this.capacity / 2)));
        }
        return true;
      }
    }
    return false;
  }

  clear() {
    this.capacity = this.initialCapacity;
    this.buckets = makeBuckets(this.capacity);
    this.size = 0;
  }

  entries() {
    const result = [];
    for (const bucket of this.buckets) {
      for (const entry of bucket) {
        result.push([entry.key, entry.value]);
      }
    }
    return result;
  }

  keys() {
    return this.entries().map((pair) => pair[0]);
  }

  values() {
    return this.entries().map((pair) => pair[1]);
  }

  forEach(callback) {
    for (const [key, value] of this.entries()) {
      callback(value, key);
    }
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

const map = new FullHashMap();
map.set('a', 1);
map.set(7, 'seven');
assert.equal(map.get('a'), 1);
assert.equal(map.has(7), true);
assert.equal(map.delete(7), true);
assert.equal(map.delete(7), false);
assert.equal(map.size, 1);
assert.throws(() => map.set(1.5, 'x'), TypeError);
assert.throws(() => map.get(null), TypeError);

const seen = [];
map.forEach((value, key) => seen.push(key + '=' + value));
assert.deepEqual(seen, ['a=1']);

const big = new FullHashMap();
for (let i = 0; i < 100; i += 1) {
  big.set(i, i);
}
assert.equal(big.capacity, 256);
big.clear();
assert.equal(big.size, 0);
assert.equal(big.capacity, 8); // clear forgets the growth too
assert.deepEqual(big.entries(), []);

const small = new FullHashMap(4);
for (let i = 0; i < 20; i += 1) {
  small.set(i, i);
}
for (let i = 0; i < 20; i += 1) {
  small.delete(i);
}
assert.equal(small.capacity, 4); // shrinking stops at the initial capacity

// Compare with the built-in Map over a scripted run of mixed string and number keys.
const mine = new FullHashMap();
const reference = new Map();
const keyspace = [];
for (let i = 0; i < 30; i += 1) {
  keyspace.push(i);
  keyspace.push('s' + i);
}
let seed = 11;
for (let step = 0; step < 3000; step += 1) {
  seed = (seed * 75 + 74) % 65537;
  const key = keyspace[seed % keyspace.length];
  const action = Math.floor(seed / 64) % 5;
  if (action <= 1) {
    mine.set(key, step);
    reference.set(key, step);
  } else if (action === 2) {
    assert.equal(mine.delete(key), reference.delete(key));
  } else {
    assert.equal(mine.get(key), reference.get(key));
    assert.equal(mine.has(key), reference.has(key));
  }
  assert.equal(mine.size, reference.size);
  assert.ok(mine.size / mine.capacity <= 0.75);
  assert.ok(mine.capacity >= 8);
}
assert.deepEqual(mine.keys().map(String).sort(), [...reference.keys()].map(String).sort());
assert.equal(mine.values().length, reference.size);
console.log('Solution 50: all tests passed');
```

**Approach:** One idea per method, with two shared helpers. `indexFor` is the only place a bucket index is computed (and the only place keys are validated), and `resize` is the only place entries are rehashed. `set` grows the table above load `0.75`; `delete` shrinks it below `0.25` but never under the capacity it started with; `clear` returns to that starting point. Every listing method is built from the single walk in `entries()`, and `forEach` calls `callback(value, key)` in the same argument order as the built-in `Map`. The test compares the class with a real `Map` over 3000 scripted steps, the same technique as Problem 30.

**Dry run:** capacity changes during the examples:

| Operation | `size` | `capacity` | Why |
|---|---|---|---|
| `new FullHashMap()` | 0 | 8 | initial |
| 6th `set` | 6 | 8 | `6 / 8 = 0.75`, not above |
| 7th `set` | 7 | 16 | `7 / 8 > 0.75`: grow |
| 100th `set` | 100 | 256 | grown at sizes 7, 13, 25, 49, 97 |
| `clear()` | 0 | 8 | back to the initial capacity |

**Time complexity:** `set`, `get`, `has` and `delete` are O(1) amortized (average chain length bounded by the load factor); `clear` is O(initial capacity); `keys`, `values`, `entries` and `forEach` are O(capacity + n).

**Space complexity:** O(capacity + n), with the capacity within a small constant factor of `size` (between about 1.3 and 4 times the entries).

**Edge cases:** A key such as `1.5` or `null` throws a `TypeError` from `hashKey`. The capacity never drops below the initial one. A stored `undefined` value is still found by `has`.

**Additional test:** `new FullHashMap(4)` filled with 20 keys and emptied again ends at capacity `4` (asserted above).
