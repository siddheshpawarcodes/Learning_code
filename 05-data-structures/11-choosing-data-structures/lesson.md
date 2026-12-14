# Choosing the Right Data Structure

> **Phase 5 · Topic 11 of 11 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Graph Fundamentals](../10-graph-fundamentals/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

You have now built ten kinds of containers by hand. Each is good at something and bad at something else. In a real program the question is rarely "how do I write a stack?" It is "which container should this feature use?", and the answer decides whether the feature feels instant or freezes. The same feature can cost a thousand times more or less depending on the choice:

- **A search box that suggests words.** In a sorted array the matches sit side by side, so you read one short block. In an unsorted array you test every word on every key press.
- **A cache that forgets the least recently used entry.** A plain array finds an entry by scanning; a map plus a usage order finds, refreshes and evicts without scanning.
- **A task scheduler, a rate limiter, a leaderboard, an undo history, browser tabs, a playlist.** Each has one operation that happens all the time and others that happen rarely.

Interviewers ask "which structure would you use, and why?" because the answer shows whether you can connect what a program *does* to what a structure *costs*. This topic practises that, using only structures you have already built.

## B. Prerequisites

You should be comfortable with every earlier Phase 5 structure and with counting the cost of an operation:

- Arrays, growth and shifting, and the class primer: [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md).
- [Linked Lists](../03-linked-lists/lesson.md), [Stacks](../04-stacks/lesson.md) and [Queues and Deques](../05-queues-and-deques/lesson.md).
- [Hashing, Hash Tables and Sets](../06-hash-tables-and-sets/lesson.md), and the earlier [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- [Trees](../07-trees-and-binary-trees/lesson.md), [Binary Search Trees](../08-binary-search-trees/lesson.md), [Heaps](../09-heaps-and-priority-queues/lesson.md) and [Graphs](../10-graph-fundamentals/lesson.md): here you only need their costs and what each is good at.
- [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md), [Brute Force vs Optimized](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md) and [Sorting Basics](../../03-javascript-for-dsa/03-sorting-basics/lesson.md).

## C. Explanation from zero

### The kitchen

Cutlery goes in a drawer with compartments, because you grab "a fork" without caring which. Plates sit in a stack: you take the top one. Spices sit on a labelled rack so you find the cumin by name. The bakery counter has a queue: whoever arrived first is served first. The layout follows from **how you use things**, and so does the choice of a data structure. So the first step is not to look at structures. It is to **write down the operations** the feature needs, and roughly how often each happens.

### Step 1: list the operations and their mix

An **operation** is one thing the program does to the data: add an item, find an item by id, remove the oldest, list everything in order. The **operation mix** (or workload) is how many times each happens. A product catalogue might add 100 products a day and look them up 100,000 times; a print queue adds and removes equally often and never looks anything up. For each operation ask:

1. **How do I identify the item I want?** By position ("tab number 3"), by key ("barcode 4901"), by rank ("the most urgent"), by age ("the oldest"), or by order ("everything starting with `ca`")?
2. **How often does it happen compared with the others?** The most frequent operation must be cheap. A rare one may be slow.

### Step 2: read the cost tables

Costs use *n* for the number of items stored. "Average" for hash tables means "when the hash function spreads keys well". These are the costs you met in the earlier topics, now side by side.

**Sequences (items identified by position or age):**

| Operation | Dynamic array | Singly list (head + tail) | Doubly list (head + tail) | Stack | Queue |
|---|---|---|---|---|---|
| Read the item at position *i* | O(1) | O(n) | O(n) | top only: O(1) | front only: O(1) |
| Search for a value | O(n) | O(n) | O(n) | O(n) | O(n) |
| Add at the end | O(1) amortized | O(1) | O(1) | O(1) (push) | O(1) (enqueue) |
| Add at the front | O(n) | O(1) | O(1) | not offered | not offered |
| Remove the last item | O(1) | O(n) | O(1) | O(1) (pop) | not offered |
| Remove the first item | O(n) | O(1) | O(1) | not offered | O(1) (dequeue) |
| Remove a node you already hold | O(n) | O(n) | O(1) | not offered | not offered |

**Lookup, order and priority (items identified by a key or a rank):**

| Operation | Hash table | Sorted array | Balanced BST | Min-heap |
|---|---|---|---|---|
| Find by key or value | O(1) average | O(log n) | O(log n) | O(n) |
| Insert | O(1) average | O(n) (shifting) | O(log n) | O(log n) |
| Delete a known key | O(1) average | O(n) | O(log n) | O(log n) for the top, O(n) to find another |
| Smallest or largest | O(n) | O(1) (the ends) | O(log n) | O(1) for the smallest |
| Remove the smallest | O(n) | O(n) at the front, O(1) if stored largest-first | O(log n) | O(log n) |
| All items in sorted order | O(n log n) (sort first) | O(n) | O(n) | O(n log n) (n removals) |
| Next larger than *x*, or a range | O(n) | O(log n) plus the answer size | O(log n) plus the answer size | O(n) |
| Remembers insertion order | Map and Set do | no | no | no |

And for relationships, a graph with V vertices and E edges:

| | Adjacency list | Adjacency matrix |
|---|---|---|
| Memory | O(V + E) | O(V²) |
| Is there an edge from *u* to *v*? | O(degree of *u*) | O(1) |
| List the neighbours of *u* | O(degree of *u*) | O(V) |

Three honest notes:

- "O(log n) search in a sorted array" comes from **halving** the range again and again. You will write that algorithm in Phase 6 (binary search); here you only need its cost, and problems that need it hand you the helper.
- A balanced BST is O(log n) only while it stays balanced; a plain BST fed sorted values becomes a chain. JavaScript has no built-in balanced tree, so a sorted array stands in when data changes rarely.
- Array `shift` and `unshift` are listed as O(n) because, as an idea, every item slides. Real engines optimise some cases, so measure before relying on a trick.

### Step 3: ask the questions in a sensible order

```text
1. Do I find items by a KEY (an id, a name, a word)?        -> hash table (Map or Set)
2. Do I need SORTED order, neighbours or a RANGE?           -> sorted array (rare inserts) or BST
3. Do I only ever want the SMALLEST / LARGEST / most urgent? -> heap
4. Do I only touch the NEWEST (undo) or the OLDEST (queue)?  -> stack or queue (deque for both ends)
5. Do I need the item at POSITION i?                         -> array
6. Do I insert or remove in the MIDDLE using a handle?       -> doubly linked list
7. Is the data about RELATIONSHIPS between items?            -> graph
8. None fits on its own?                                     -> combine two, and keep them in sync
```

Order matters because the answers can conflict: "find by key" and "oldest first" can both be true of one data set, and then no single structure is best.

### Step 4: combine structures when needs conflict

Real features often have two access patterns, and the usual answer is two structures that cover each other's weakness:

| Feature | Needs | Combination |
|---|---|---|
| LRU cache | find by key **and** know which entry is oldest | a `Map` plus a usage order (a doubly linked list, or the `Map`'s own insertion order) |
| Two-way lookup | find by name **and** find by id | two `Map`s, one for each direction |
| Random-access set | find by value **and** item at a position | a `Map` from value to index plus an array |
| Cancellable task queue | most urgent task **and** cancel by id | a heap plus a `Map`; skip cancelled tasks when they reach the top |
| Undo history with jumps | newest first **and** jump to step *k* | an array plus a cursor index |

The price is **synchronisation**: every operation must update *both* structures. The statement that must stay true (for example "the Map and the array hold exactly the same ids") is an **invariant**. Keep it true with one method that performs every update, and a test that compares the two parts.

### Step 5: Big O is not the whole story

- **Small *n* hides differences.** With 8 items a scan is as fast as anything and much simpler. Choose the simplest structure that is fast enough for the sizes you really have.
- **Constants and memory.** A `Map` entry uses more memory than an array slot, and a list node is an object plus references.
- **Average versus worst case.** Hash tables are O(1) on average, and a dynamic array's push is O(1) *amortized*: one push occasionally copies everything.

### Step 6: compare by counting, not by stopwatch

Give each structure a **counter**: add one for each comparison, each item slid, each node touched. Counts are identical on every computer and every run, so they can sit inside `assert` tests; stopwatch times jump around. A count models the cost rather than predicting milliseconds, but its winner usually wins once *n* is large.

### Step 7: write the justification down

A good choice comes with a short comment: what you chose, why, and what you gave up.

```text
// Choice: Map from sku to quantity.
// Why: lookups by sku are ~1000x more frequent than adds, and order does not matter.
// Cost: O(1) average per lookup and add.   Gave up: listing the products in sorted order.
```

## D. Syntax and rules

You already know the tools. Here they are with the costs that matter for this topic.

| Tool | Use it for | Cost to remember |
|---|---|---|
| `array.push(x)`, `array.pop()`, `array[i]` | stack top, end of a sequence, position access | O(1) |
| `array.includes(x)`, `array.indexOf(x)`, a scanning `for` loop | finding a value | O(n) |
| `array.shift()`, `array.unshift(x)`, `array.splice(i, 1)` | front and middle changes | O(n) as an idea |
| `array.sort(compare)` | putting everything in order once | O(n log n) |
| `new Map()` and `new Set()`: `set`/`add`, `get`, `has`, `delete`, `.size` | lookup by any key; membership | O(1) average |
| `map.keys().next().value` | the **oldest-inserted** key of a Map | O(1) |
| `class Name { constructor() { ... } method() { ... } }` | a system that bundles structures and keeps them in sync | depends on its parts |

Rules, each with its reason:

1. **List the operations before choosing.** A structure is only "good" for a stated mix.
2. **The most frequent operation drives the choice.** Then check the others for "can I live with this cost?".
3. **Say what *n* is** in every cost: items stored, or operations performed.
4. **Prefer the simplest structure that is fast enough.** Extra structures mean extra code and extra bugs.
5. **Every method of a combined structure updates every part**, so the invariant holds after each call.
6. **A `Map` lists keys in insertion order. An object lists integer-like keys such as `'2'` first, in ascending order**, then the other keys. Objects also turn every key into a string, so `1` and `'1'` collide. Use a `Map` when order or non-string keys matter.
7. **A sorted array stays sorted only if every insert goes to the right position.** One stray `push` breaks every search that assumes order.
8. **Compare choices by counting** (comparisons, slides, node touches), so tests are deterministic.

The **counter pattern** used in every example: pass a plain object such as `const stats = { comparisons: 0 };` into a function, add `stats.comparisons += 1;` where one item is examined, and read `stats.comparisons` afterwards in the test.

## E. Code examples

### Example 1: The same job with two structures, counted

**Problem.** A shop keeps 100 products with ids `P0` to `P99`. Answer "how many are in stock for this id?" with (a) an array of `{ sku, quantity }` records and (b) a `Map`, and count the work of four lookups.

**Plan.** Both return `0` for an unknown id. The array version adds one to `comparisons` per record examined; the map version adds one to `lookups` per call.

**Code and verified output.**

```js
function quantityFromArray(items, sku, stats) {
  for (const item of items) {
    stats.comparisons += 1;
    if (item.sku === sku) {
      return item.quantity;
    }
  }
  return 0;
}

function quantityFromMap(items, sku, stats) {
  stats.lookups += 1;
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
  const fromArray = quantityFromArray(itemList, sku, stats);
  const fromMap = quantityFromMap(itemMap, sku, stats);
  console.log(sku, fromArray, fromMap);
}
console.log('array comparisons:', stats.comparisons);
console.log('map lookups:', stats.lookups);
```

```output
P0 0 0
P50 100 100
P99 198 198
X1 0 0
array comparisons: 252
map lookups: 4
```

**Line-by-line explanation.**

1. `stats.comparisons += 1;` runs once per record looked at, *before* the test, so a hit on the first record costs 1.
2. `return 0;` after the loop handles a missing id, after the scan has paid for **every** record: the worst case.
3. `quantityFromMap` always costs one lookup, however many products exist.
4. Both structures are filled in the same loop, so the printed answers agree on every line.
5. The counts: `P0` costs 1, `P50` costs 51, `P99` costs 100 and the missing `X1` costs 100, so 1 + 51 + 100 + 100 = 252 against 4 lookups. With 100,000 products the array's number grows a thousandfold and the map's does not.

### Example 2: The operation mix decides

**Problem.** A scheduler stores task priorities and hands out the highest. Build it two ways: **unsorted** (cheap to add, a scan to take) and **sorted** (shifting to add, cheap to take). Count the work for a mix with few takes and for a mix that takes everything.

**Plan.** `ScanScheduler`: `add` pushes (1 unit); `takeMax` examines every task (1 unit each) and moves the last task into the hole. `SortedScheduler`: `add` pushes, then slides larger priorities one place right until the new one fits (1 unit per slide plus 1 for the final write); `takeMax` pops the end (1 unit). Priorities are `(step * 37) % 101`, a scrambled but repeatable order.

**Code and verified output.**

```js
class ScanScheduler {
  constructor() {
    this.tasks = [];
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
    this.tasks[bestIndex] = this.tasks[this.tasks.length - 1];
    this.tasks.pop();
    return best;
  }
}

class SortedScheduler {
  constructor() {
    this.tasks = [];
    this.work = 0;
  }

  add(priority) {
    this.tasks.push(priority);
    let index = this.tasks.length - 1;
    while (index > 0 && this.tasks[index - 1] > priority) {
      this.tasks[index] = this.tasks[index - 1];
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
  for (let step = 0; step < adds; step += 1) {
    scheduler.add((step * 37) % 101);
  }
  for (let step = 0; step < takes; step += 1) {
    scheduler.takeMax();
  }
  return scheduler.work;
}

console.log('100 adds,   3 takes -> scan', runMix(new ScanScheduler(), 100, 3), '| sorted', runMix(new SortedScheduler(), 100, 3));
console.log('100 adds, 100 takes -> scan', runMix(new ScanScheduler(), 100, 100), '| sorted', runMix(new SortedScheduler(), 100, 100));
```

```output
100 adds,   3 takes -> scan 397 | sorted 2515
100 adds, 100 takes -> scan 5150 | sorted 2612
```

**Line-by-line explanation.**

1. `takeMax` of the scan version must find the winner, so its loop looks at every task: 100 units for the first take, then 99, then 98.
2. `this.tasks[bestIndex] = this.tasks[this.tasks.length - 1]; this.tasks.pop();` fills the hole with the last task. Order does not matter here, so nothing slides.
3. `SortedScheduler.add` pushes at the end, then walks `index` left while the neighbour is larger, copying that neighbour one place right. Each copy is a unit, plus one for the final `this.tasks[index] = priority;`.
4. `SortedScheduler.takeMax` is a single `pop`: the largest priority is always at the end.
5. With 3 takes the scan version pays 100 + 297 = 397, while the sorted version pays about 2,400 slides to keep in order a list that nobody reads. When every task is taken, the scan pays 100 + (100 + 99 + ... + 1) = 5,150 and the sorted version is cheaper. **Same answers, and the winner flips with the mix.** A heap keeps both operations at about log *n* steps, so it is the safe choice when the mix is not known in advance.

### Example 3: One structure doing two jobs (an LRU cache)

**Problem.** A cache holds at most `capacity` entries. When it is full and a new key arrives, it evicts the **least recently used** entry (the one touched longest ago). Both `get` and `put` count as "using" a key. Find entries without scanning.

**Plan.** We need lookup by key (a hash table's job) **and** an order of use (a queue-like job). A `Map` remembers the order in which keys were inserted, so if every use deletes the key and inserts it again, the first key is always the least recently used. (Problem 41 builds a related cache that evicts the least *frequently* used entry instead.)

**Code and verified output.**

```js
class LruCache {
  constructor(capacity) {
    this.capacity = capacity;
    this.entries = new Map();
  }

  get(key) {
    if (!this.entries.has(key)) {
      return undefined;
    }
    const value = this.entries.get(key);
    this.entries.delete(key);
    this.entries.set(key, value);
    return value;
  }

  put(key, value) {
    if (this.entries.has(key)) {
      this.entries.delete(key);
    } else if (this.entries.size === this.capacity) {
      const oldestKey = this.entries.keys().next().value;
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
console.log(cache.keysNewestFirst().join(' '));
console.log(cache.get('a'));
console.log(cache.keysNewestFirst().join(' '));
cache.put('c', 3);
console.log(cache.keysNewestFirst().join(' '));
console.log(cache.get('b'));
```

```output
b a
1
a b
c a
undefined
```

**Line-by-line explanation.**

1. One `Map` holds everything, so there is nothing to keep in sync: lookup and order live together.
2. `get` deletes and re-sets a present key, which moves it to the "newest" end of the insertion order. A missing key returns `undefined`.
3. `put` of an existing key deletes it first, so the re-insert counts as a use. A new key in a full cache evicts `this.entries.keys().next().value`, the oldest key, *before* inserting.
4. `keysNewestFirst` reverses the keys only so the output reads newest first.
5. After two puts the order is `b a`. Reading `a` gives `a b`. Putting `c` into the full cache evicts `b`, leaving `c a`, so `get('b')` is `undefined`.

### Example 4: Scoring each structure against a workload

**Problem.** Given typical step counts for four structures holding about 1,000 items, and a mix of operations, find the total steps each structure needs and name the cheapest.

**Plan.** Store the costs in an object of objects. `totalSteps` multiplies each operation's count in the mix by that structure's cost and adds up. `cheapestFor` keeps the smallest total (a tie keeps the first structure listed).

**Code and verified output.**

```js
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
```

```output
inbox      unsorted array (6000 steps)
dictionary hash table (63000 steps)
scheduler  min-heap (60000 steps)
```

**Line-by-line explanation.**

1. Each inner object is one row of the cost table: *steps per single operation*, rounded. The sorted array's `add: 500` is the typical number of slides, half of 1,000.
2. `Object.keys(mix)` visits only the operations in the mix, so an inbox that never calls `takeSmallest` never pays for it.
3. `total += mix[operation] * costs[operation];` is the whole model: count times cost.
4. `Infinity` as the starting best means the first real total always wins; after that only a strictly smaller one replaces it.
5. An inbox with 5,000 adds and two finds is best served by the plain array (5,000 + 2 x 500 = 6,000 steps). A dictionary with 20,000 finds wants the hash table; a scheduler that adds and takes the smallest wants the heap. **Three workloads, three winners.** The model is crude (real costs have constants this table ignores), but it forces you to state the mix.

## F. Manual dry runs

### Dry run 1: `SortedScheduler` adds 30, 10 and 20, then takes the maximum

Using the class from Example 2. `index` walks left from the new item's slot:

| Step | `tasks` after | Shifts this step | Final write | `work` |
|---|---|---|---|---|
| `add(30)` | `[30]` | 0 | `tasks[0] = 30` | 1 |
| `add(10)`, push gives `[30, 10]` | `[10, 30]` | 1 (`30 > 10`: copy 30 right) | `tasks[0] = 10` | 3 |
| `add(20)`, push gives `[10, 30, 20]` | `[10, 20, 30]` | 1 (`30 > 20`; `10 > 20` is false, stop) | `tasks[1] = 20` | 5 |
| `takeMax()` | `[10, 20]` | 0 | returns 30 | 6 |

`ScanScheduler` for the same three adds and one take: 3 units to add, then a scan of 3 tasks, also **6**. With 3 items the two choices tie; the difference appears as the data grows, which is why Example 2 uses 100.

### Dry run 2: the LRU cache of capacity 2

Using `LruCache` from Example 3. The Map's order is shown oldest to newest:

| Call | What happens | Map order | Returns |
|---|---|---|---|
| `put('a', 1)` | not present, size 0 is below 2, set | `a` | |
| `put('b', 2)` | not present, size 1, set | `a b` | |
| `get('a')` | present: read 1, delete `a`, set `a` again | `b a` | `1` |
| `put('c', 3)` | not present, size equals capacity: oldest key is `b`, delete it, set `c` | `a c` | |
| `get('b')` | not present | `a c` | `undefined` |

Printed newest first, the last order is `c a`, matching Example 3.

## G. Common mistakes

### Mistake 1: Choosing the structure you used last time

**What you will see.** A feature that works on test data and crawls on real data, such as a loop that finds each order's customer with `find`:

```js
function attachCustomerNames(orders, customers) {
  return orders.map((order) => {
    const customer = customers.find((candidate) => candidate.id === order.customerId);
    return { orderId: order.id, name: customer ? customer.name : 'unknown' };
  });
}
```

**Why.** Every order scans the customer array: 10,000 orders and 10,000 customers is up to 100 million comparisons. The code never asked "how do I identify a customer?" (by id: a key).

**Fix.** Build a `Map` from id to customer once, then look each order up in O(1) (Problem 28).

### Mistake 2: Optimising the rare operation

**What you will see.** A sorted structure chosen "because searching is fast", in a program that inserts 100,000 times and searches twice. Nearly all its time goes to shifting.

**Why.** An operation's cost matters in proportion to how often it happens. Example 2 showed two schedulers swapping places when only the mix changed.

**Fix.** Write the mix down with rough counts, score the candidates (Example 4), then choose.

### Mistake 3: Two structures that drift apart

**What you will see.** A tab manager that says a tab is open when it is closed, or refuses to reopen it.

```js
class Tabs {
  constructor() {
    this.order = [];
    this.openUrls = new Set();
  }

  close(index) {
    this.order.splice(index, 1); // WRONG: the Set still contains the url
  }
}
```

**Why.** The array and the Set must describe the same tabs; `close` changed one and forgot the other.

**Fix.** Read the url first, then remove it from the array **and** the Set in the same method, and test that `order.length === openUrls.size` after every operation.

### Mistake 4: Trusting Big O for tiny inputs

**What you will see.** Forty lines of Map, heap and linked-list code to remember the last 5 searches.

**Why.** Big O says how cost *grows*. With 5 items a scan costs five steps, and the extra structures add code that can hide bugs.

**Fix.** Ask "how large will *n* really be?" first. Use the simple structure and note in a comment what size would make you change your mind.

### Mistake 5: Assuming a property the structure does not give

**What you will see.** A "sorted" array that is no longer sorted, so a search misses items that are there. Or an object whose keys come out in a surprising order:

```js
const byId = {};
byId['b'] = 1;
byId['10'] = 2;
byId['2'] = 3;
// Object.keys(byId) is ['2', '10', 'b']: integer-like keys come first, ascending
```

**Why.** A plain `push` onto a sorted array ignores the order, and objects list integer-like keys before the others.

**Fix.** Insert into a sorted array only at the right position. Use a `Map` when insertion order matters, and say in a comment which property you depend on.

### Mistake 6: Measuring with a stopwatch

**What you will see.** A test "the Map version must finish in under 5 ms" that passes on your laptop and fails on a busy machine.

**Why.** Elapsed time depends on the machine, the load and the engine's warm-up.

**Fix.** Count operations and assert on the counts, for example `assert.ok(stats.lookups < stats.comparisons)`. Timing is fine for a final sanity check, never for a test that must always pass.

## H. Guided exercises

### Guided exercise 1: Pick a structure for each feature

Name the structure (or combination) and the one operation that decided it: (a) the "back" button of a browser; (b) a checkout that looks up a product by barcode among 200,000 products; (c) an emergency room that always treats the most urgent patient next; (d) a "recent searches" box showing the last 5 searches.

<details><summary>Check your answer</summary>

(a) **Stack**: the page you want is always the most recent one. (b) **Hash table** (`Map` from barcode to product): lookup by key, constantly, with no order needed. (c) **Heap**: the only question is "who is most urgent?", answered in O(1) with O(log n) updates. (d) **Array**: with 5 items any structure is fast, so the simplest wins and keeps the display order.

</details>

### Guided exercise 2: Predict the counts

`ScanScheduler` from Example 2 receives `add(5)`, `add(9)`, `add(2)`, `add(7)` and then `takeMax()` twice. What is `work` at the end, and what do the takes return?

<details><summary>Check your answer</summary>

Four adds cost 4. The first `takeMax` examines 4 tasks (cost 4) and returns `9`; the array becomes `[5, 7, 2]` because the last task, `7`, moved into the hole. The second examines 3 tasks (cost 3) and returns `7`. Total `work` is 4 + 4 + 3 = **11**.

</details>

### Guided exercise 3: Write the justification

A spell checker answers "is this word in the dictionary?" about 50,000 times against 100,000 words, and the order of the words never matters. Choose a structure and write the three-line comment.

<details><summary>Check your answer</summary>

```text
// Choice: Set of lowercase words.
// Why: the only operation is "is this word present?", which a Set answers in O(1) average;
//      scanning an array would cost up to 100,000 comparisons per question.
// Cost: O(1) average per check.   Gave up: alphabetical listing and prefix search.
```

A good comment names the operation, its frequency, the cost and what was given up.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They begin with reading cost tables and counting operations, then build small systems (an inventory, tabs, a leaderboard, an autocomplete box, schedulers, rate limiters, caches) and finish with designs that combine two structures.

Suggested pacing: **problems 1-10** after sections C to E; **11-20**, then re-read section G; **21-30** after redoing dry runs 1 and 2 by hand; **31-40** slowly, writing the justification comment before the code; then one of **41-50** per sitting, opening a solution only after your version passes the examples.

## J. Mastery checklist

- [ ] I can list the operations a feature needs and estimate how often each happens.
- [ ] I can name each Phase 5 structure's best operation and its weakest one without looking at the tables.
- [ ] I can pick a structure from "find by key", "newest first", "oldest first", "smallest first", "by position" and "sorted range" in under ten seconds each.
- [ ] I can add a counter to two implementations of one job and use the counts to say which is cheaper for a given mix.
- [ ] I can score candidate structures against an operation mix and explain why the winner changes when the mix changes.
- [ ] I can build a system from two structures and show the invariant that keeps them in sync.
- [ ] I can explain why a sorted array suits prefix and range queries while a hash table does not.
- [ ] I can say when the simple array is the right answer because *n* is small.
- [ ] I can write a three-line justification comment: choice, why, what I gave up.
- [ ] I can choose between an adjacency list and an adjacency matrix from the vertex, edge and query counts.

## K. Revision

### Recap

Choosing a structure means turning a feature into a list of operations with rough frequencies, then picking the structure that makes the frequent operations cheap. Hash tables win lookups by key, arrays win position access, stacks and queues win newest-first and oldest-first, sorted arrays and BSTs win order and ranges, heaps win "the most urgent", and graphs hold relationships. When two needs conflict, combine two structures and keep their invariant true. Count operations instead of timing them, remember that small *n* favours the simple choice, and write down why you chose.

### Rules to remember

- Operations first, structure second; the most frequent operation drives the choice.
- Say what *n* is in every cost claim.
- `Map` for key lookup and insertion order; `Set` for membership; array for position; stack/queue for the ends; heap for the extreme; sorted array for order and ranges.
- A combination needs one method that updates every part, and a test that compares the parts.
- Counts, not stopwatches, in tests. Simplest structure that is fast enough; write the choice, the reason and what you gave up.

### Self-test

1. What is the first thing to do before choosing a structure?

<details><summary>Answer</summary>

Write down the operations the feature needs (add, find by what, remove which one, list in what order) and roughly how often each happens. The structure follows from the operation mix, not from habit.

</details>

2. A program adds 1,000,000 records and looks one up twice. Why is a sorted array a poor choice?

<details><summary>Answer</summary>

Each insert into a sorted array shifts about half of the items, which is enormous for 1,000,000 inserts, while the two fast searches save very little. An unsorted array (O(1) append, O(n) for two searches) or a hash table is cheaper for this mix.

</details>

3. Why can a hash table not answer "which word comes right after `cat` alphabetically?" quickly, and what can?

<details><summary>Answer</summary>

A hash table scatters keys by hash, so neighbours in sorted order are nowhere near each other and the next larger key means checking every key (O(n)). A sorted array (halving search, O(log n)) or a BST keeps neighbours together.

</details>

4. In an LRU cache built from a `Map`, how does the cache know which entry to evict?

<details><summary>Answer</summary>

A `Map` remembers insertion order, and every use deletes the key and sets it again, so the most recently used key is last and the first key is the least recently used. On overflow the cache deletes `map.keys().next().value`.

</details>

5. A class keeps an array and a `Set` of the same ids, and a bug lets them disagree. What two habits prevent that?

<details><summary>Answer</summary>

Put every update in one method that changes both structures, so no caller can change only one, and test the invariant after each operation, for example `array.length === set.size`.

</details>

**Previous:** [Graph Fundamentals](../10-graph-fundamentals/lesson.md) · **Next:** [Phase 5 checkpoint](../../assessments/phase-5-checkpoint.md)
