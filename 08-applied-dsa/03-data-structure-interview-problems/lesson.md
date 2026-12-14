# Mixed Data Structure Interview Problems

> **Phase 8 · Topic 3 of 5 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Mixed Array and String Interview Problems](../02-array-and-string-interview-problems/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

In Phase 5 you met each data structure on its own: a stack here, a heap there. Real questions arrive differently. An interviewer says "build a cache that forgets the item nobody has touched for longest" and waits to see what you reach for. Nobody says "please use a hash map and a linked list".

Data structure interview questions come in four shapes:

- **Use** a structure to solve a task: reverse a linked list, find the lowest common ancestor of two tree nodes, count islands in a grid.
- **Design** a class with an API and promised costs: a stack that reports its minimum in O(1), a cache with O(1) `get` and `put`.
- **Combine** two structures because neither alone is fast enough. This is the most common shape in interviews and the heart of this topic.
- **Model** a story as a graph: courses and prerequisites, accounts sharing an email, cities and flights.

In every shape the interviewer is listening for **justification**: "I use a hash map because I need to find an entry by key in O(1), and a doubly linked list because I need to move an entry to the front in O(1)." A correct answer with no reasons scores lower than a slightly clumsy one that explains itself.

## B. Prerequisites

- Linked lists and references: [Linked Lists](../../05-data-structures/03-linked-lists/lesson.md), [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Stacks, queues and deques: [Stacks](../../05-data-structures/04-stacks/lesson.md), [Queues and Deques](../../05-data-structures/05-queues-and-deques/lesson.md).
- Hash tables, `Map` and `Set`: [Hashing, Hash Tables and Sets](../../05-data-structures/06-hash-tables-and-sets/lesson.md), [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- Trees, BSTs, heaps and graphs: [Trees and Binary Trees](../../05-data-structures/07-trees-and-binary-trees/lesson.md), [Binary Search Trees](../../05-data-structures/08-binary-search-trees/lesson.md), [Heaps and Priority Queues](../../05-data-structures/09-heaps-and-priority-queues/lesson.md), [Graph Fundamentals](../../05-data-structures/10-graph-fundamentals/lesson.md).
- Choosing structures and traversals: [Choosing the Right Data Structure](../../05-data-structures/11-choosing-data-structures/lesson.md), [Breadth-First Search](../../07-problem-solving-patterns/10-breadth-first-search/lesson.md), [Depth-First Search](../../07-problem-solving-patterns/11-depth-first-search/lesson.md).
- Big O and the interview habit of comparing brute force with optimized: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md), [Mixed Array and String Interview Problems](../02-array-and-string-interview-problems/lesson.md).

## C. Explanation from zero

### Structures are tools with a price list

Think of a kitchen. A knife slices, a pot boils, a sieve drains. A recipe is rarely one tool; it is a chain of them, and a cook picks each tool for what it does cheaply. Data structures are the same: each one does one or two operations cheaply and pays for it elsewhere.

| Structure | Cheap (usually) | Expensive |
|---|---|---|
| Array | read by index O(1), push/pop at the end O(1) | insert or remove in the middle or front O(n), search O(n) |
| Linked list (with a node in hand) | insert or remove after/before a held node O(1) | find the k-th node O(k), search O(n) |
| Stack / queue | one end (stack) or both ends (queue) O(1) | anything in the middle |
| Hash map / set | find, add, remove by key O(1) on average | ordered traversal, "smallest key", range questions |
| Heap | peek the best O(1), add/remove the best O(log n) | search for an arbitrary value O(n), sorted order |
| BST (balanced) | find, add, remove, in-order O(log n) | not O(1) for anything |
| Graph (adjacency list) | list the neighbours of a vertex | "is there an edge between a and b" costs the degree |
| Trie | everything prefix-related, in the length of the word | memory for many short branches |

Here `n` is the number of stored items. "On average" for hash maps means that a good hash function spreads keys out; the worst case is O(n) but you can ignore it in interviews unless asked.

### Four steps to choose and justify

1. **List the operations** the problem needs, and how often each runs. "Many lookups, few removals" is a different problem from "many removals".
2. **Write each operation's required cost.** If the statement says O(1), one structure is rarely enough.
3. **Match each operation to the structure whose cheap column holds it.** If two operations need two different structures, plan to keep both.
4. **Say the trade-off aloud:** what you spend (extra memory, extra code, keeping two things in sync) to buy what you get (speed).

### The classic combination: two structures keeping each other honest

The LRU cache (least recently used) is the standard example. A cache is a small shelf of recent answers. When the shelf is full and a new answer arrives, you throw away the answer nobody has asked for the longest. The operations are:

- `get(key)`: find the entry, and mark it as the newest.
- `put(key, value)`: add or update an entry, mark it newest, and evict the oldest if over capacity.

Finding by key says "hash map". Marking as newest and evicting the oldest says "an ordered line where I can pull out any item and move it to the front in O(1)". An array cannot, since removing from the middle moves everything. A **doubly linked list** can, but only if you already hold the node. The hash map supplies exactly that: key to node. Map finds, list orders. This pairing (a map from key to a node of some other structure) shows up again and again: LFU caches, all-O(1) counters, browser history.

A second common pairing is **an array plus a map** (random pick in O(1): the array gives random access, the map remembers each value's position so removal can swap with the last item). A third is **a heap plus a map** (a leaderboard where scores change: the heap holds candidates, the map holds the true current score, and stale heap entries are skipped when they surface; this is called **lazy deletion**).

### Parallel structures: spending memory for time

A **min stack** must answer `min()` in O(1) while `push` and `pop` stay O(1). Scanning for the smallest would be O(n). The fix is a second stack that stores, for every depth, the smallest value at or below that depth. When you pop one stack you pop the other, so the minimum "rewinds" correctly. You paid O(n) extra memory for O(1) time. Interviewers love hearing that sentence.

### Modelling with graphs

When a problem talks about things and relationships, ask: **what are the vertices and what are the edges?**

- Course schedule: vertices are courses, a directed edge "a to b" means a must come first. Can everything finish? That is "does the directed graph have a cycle", answered by repeatedly taking vertices with no waiting prerequisites (**topological order**, the method of Example 4).
- Number of islands: each land cell is a vertex, neighbouring land cells share an edge, and the answer is the number of connected groups.
- Clone a graph: copy every vertex once. A map from old vertex to its copy prevents infinite loops and doubles as the "visited" record.
- "Are these two in the same group?" with many merge operations: **union-find** (below) is built for it.

### Two small tools worth knowing

**Union-find** (also called disjoint set) keeps items in groups and supports two operations: `union(a, b)` merges two groups, and `find(a)` names the group's representative, so `find(a) === find(b)` asks "same group?". Each item stores a `parent`; roots are their own parent. Two tricks keep chains short: when asked for `find`, point every visited item straight at the root (**path compression**), and attach the shorter tree under the taller (**union by size**). With them, each operation is almost O(1). You will use it as a ready-made tool, as the problems here do.

```js
class UnionFind {
  constructor(count) {
    this.parent = Array.from({ length: count }, (_, i) => i);
    this.size = new Array(count).fill(1);
  }
  find(item) {
    while (this.parent[item] !== item) {
      this.parent[item] = this.parent[this.parent[item]]; // shortcut: skip one level
      item = this.parent[item];
    }
    return item;
  }
  union(a, b) {
    let rootA = this.find(a);
    let rootB = this.find(b);
    if (rootA === rootB) return false; // already together: this edge closes a cycle
    if (this.size[rootA] < this.size[rootB]) [rootA, rootB] = [rootB, rootA];
    this.parent[rootB] = rootA;
    this.size[rootA] += this.size[rootB];
    return true;
  }
}
```

A **trie** (say "try", from re-trie-val; a prefix tree) stores words letter by letter, so words that start the same share a path, like a book index that opens by first letter, then second letter. Each node has a map from a letter to a child node and a flag "a word ends here". To find every word with prefix `ca`, walk `c`, then `a`, then collect everything below. Cost: O(length of the prefix) to arrive, instead of scanning every word.

```js
class TrieNode {
  constructor() {
    this.children = new Map(); // letter -> TrieNode
    this.isWord = false;
  }
}
function insertWord(root, word) {
  let node = root;
  for (const letter of word) {
    if (!node.children.has(letter)) node.children.set(letter, new TrieNode());
    node = node.children.get(letter);
  }
  node.isWord = true;
}
```

## D. Syntax and rules

There is almost no new syntax here, only habits that the problems rely on.

- **Classes for designs.** A design question gives you method names (`push`, `get`, `put`) and you write `class Name { constructor(...) {...} method() {...} }`. State lives on `this`. Keep the **public API** (the methods a user may call) separate from helper methods; name helpers clearly (`unlink`, `addFront`).
- **Sentinel nodes.** A sentinel (dummy) head and tail node in a doubly linked list mean you never write "if there is no previous node" branches, because every real node always has a neighbour on both sides.
- **`Map` remembers insertion order.** `for (const [key, value] of map)` visits entries oldest first, and deleting then re-inserting a key moves it to the end. That makes a short LRU possible with `Map` alone. Interviewers often ask for the list-plus-map version because it shows you can build the ordering yourself; know both.
- **Comparator-driven heap.** JavaScript has no built-in heap, so interviews either let you assume one or ask you to write it. Pass a function `isBefore(a, b)` that says which of two items belongs nearer the top. A min-heap of size `k` keeps the `k` largest items seen: when the heap grows to `k + 1`, remove the smallest.
- **Complexities carry a name.** Always say what `n` is: "O(n) where n is the number of nodes", "O(1) per operation, O(capacity) space". For designs, say the cost per operation and the total space.
- **Treat `null` and the empty structure as inputs.** Empty list, empty tree, empty graph, `k` bigger than the data: say aloud what you return.
- **Make recursion depth a conscious choice.** A tree with 100,000 nodes in a straight line can overflow the call stack; mention an iterative version with an explicit stack when depth matters.

## E. Code examples

### Example 1: MinStack, a parallel stack

**Problem:** support `push`, `pop` and `min()`, all in O(1).

**Plan:**

```text
items:    the real stack
minimums: minimums[i] = smallest value among items[0..i]
push v:   smallest = min(v, top of minimums, or v if empty); push to both
pop:      pop both, return the item
min:      top of minimums
```

```js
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
```

```output
Example 1: 3 3
```

**Line by line:**

1. `this.items` and `this.minimums` are two stacks that always have the same length.
2. In `push`, `top` is the index of the newest minimum (`-1` when empty). `smallest` is the new value itself when the stack is empty, otherwise the smaller of the new value and the previous minimum.
3. `pop` removes from both stacks together; this keeps them aligned so the minimum "rewinds".
4. `min` only reads the top of `minimums`, so it costs O(1).
5. After pushing `5, 3, 7, 3, 9` the minimum is `3`. Popping `9, 3, 7` leaves `5, 3`, whose minimum is still `3`: the first `3` is still there, and `minimums` knew it.

Cost: every operation is O(1); extra space is O(n) for the second stack.

### Example 2: LRU cache, a map plus a doubly linked list

**Problem:** `get(key)` returns the value or `-1`; `put(key, value)` stores it; both are O(1); when more than `capacity` entries exist, the least recently used one leaves.

**Plan:**

```text
list: head <-> newest ... oldest <-> tail   (head and tail are sentinels)
map:  key -> node
get:  not in map -> -1; else unlink node, add at front, return value
put:  key exists -> update value, move to front
      else if full -> unlink tail.prev (the oldest), delete its key from the map
      then create node, put it in the map and at the front
```

```js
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
```

```output
Example 2: -1 1 3
```

**Line by line:**

1. `CacheNode` stores the `key` as well as the value. The key is needed so that evicting the oldest node can also delete its map entry.
2. The constructor builds two sentinels and joins them, so the empty list is `head <-> tail`.
3. `unlink` rewires the two neighbours around a node, with four reads and two writes: no loops, O(1).
4. `addFront` places a node right after `head`. It sets the new node's two arrows first, then the neighbours' arrows, so no arrow is overwritten before it is read.
5. `get` returns `-1` for a missing key, otherwise moves the node to the front (most recent) and returns its value.
6. `put` handles an existing key (update and move), or evicts `tail.prev` when `nodes.size === capacity`, then inserts.
7. The demo: after `put a, put b, get a`, the order is `a` newest and `b` oldest, so `put c` evicts `b`.

Cost: O(1) per operation; O(capacity) space.

### Example 3: Top k frequent words, a map plus a small heap

**Problem:** return the `k` most frequent words, most frequent first; ties go to the alphabetically smaller word.

**Plan:**

```text
count every word in a Map                     O(n)
keep a min-heap of at most k (word, count) pairs, weakest on top
for each pair: push; if size > k, pop the weakest   O(log k) each
pop everything into a list and reverse it
```

```js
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
```

```output
Example 3: tea cake
```

**Line by line:**

1. `MinHeap` stores items in an array where the parent of index `c` is `Math.floor((c - 1) / 2)`. `push` appends and bubbles up while the item belongs before its parent; `pop` moves the last item to the top and sinks it. The comparator decides what "top" means.
2. The comparator `isBefore(a, b)` says `a` is weaker: a smaller count, or the same count and the alphabetically larger word. The weakest pair therefore sits on top, ready to be evicted.
3. After each push the heap holds at most `k` pairs. Dropping the weakest of `k + 1` can never drop a true top-`k` word.
4. Popping returns weakest first, so `reverse()` makes the strongest first.

Cost: O(n + m log k) time, where `n` is the number of words and `m` the number of distinct words; O(m) space for the counts and O(k) for the heap. Sorting all `m` pairs would cost O(m log m), so the heap wins when `k` is much smaller than `m`.

### Example 4: Course schedule, modelling with a graph

**Problem:** `prerequisites` lists pairs `[course, before]`, meaning `before` must be taken first. Can all courses be finished?

**Plan:**

```text
vertices = courses; edge before -> course
waitingFor[c] = how many prerequisites c still has
queue every course with waitingFor 0
take one, count it, lower waitingFor of every course it unlocks; queue those that reach 0
all courses counted? yes -> finishable; no -> a cycle blocks the rest
```

```js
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
```

```output
Example 4: true false
```

**Line by line:**

1. `leadsTo[before]` lists the courses that `before` unlocks; `waitingFor[course]` counts that course's prerequisites. This is the adjacency list with in-degree counts.
2. `ready` starts with every course nobody is waiting for. It doubles as the queue: the `for` loop uses an index `i` and may see the array grow while it runs.
3. Handling a course increments `finished`, then reduces the count of each course it unlocks, queuing those that reach zero.
4. If a cycle exists (`0` needs `1` and `1` needs `0`), neither course ever reaches zero, so `finished` stays below `courseCount`.

Cost: O(V + E) time and space, where V is the number of courses and E the number of prerequisite pairs.

## F. Manual dry runs

### Dry run 1: LRU with capacity 2

Operations: `put(a,1)`, `put(b,2)`, `get(a)`, `put(c,3)`, `get(b)`. The list is written newest first.

| Step | Operation | List (newest to oldest) | Map keys | Result |
|---|---|---|---|---|
| 1 | `put(a,1)` | a | a | |
| 2 | `put(b,2)` | b, a | a, b | |
| 3 | `get(a)` | a, b | a, b | 1 |
| 4 | `put(c,3)` (full, evict `b`) | c, a | a, c | |
| 5 | `get(b)` | c, a | a, c | -1 |

### Dry run 2: Min stack through a pop

| Step | Operation | items | minimums | `min()` |
|---|---|---|---|---|
| 1 | `push(5)` | 5 | 5 | 5 |
| 2 | `push(3)` | 5, 3 | 5, 3 | 3 |
| 3 | `push(7)` | 5, 3, 7 | 5, 3, 3 | 3 |
| 4 | `pop()` | 5, 3 | 5, 3 | 3 |
| 5 | `pop()` | 5 | 5 | 5 |

### Dry run 3: Course schedule with a cycle

`courseCount = 3`, `prerequisites = [[1,0],[2,1],[1,2]]`. Start: `waitingFor = [0,2,1]`, `leadsTo = [[1],[2],[1]]`.

| Step | ready | Handling | waitingFor | finished |
|---|---|---|---|---|
| start | 0 | | 0, 2, 1 | 0 |
| handle 0 | 0 | course 1 drops to 1 | 0, 1, 1 | 1 |
| end of queue | 0 | nothing reached 0 | 0, 1, 1 | 1 |

`finished` (1) is smaller than 3, so the answer is `false`: courses 1 and 2 wait for each other.

## G. Common mistakes

### Mistake 1: Two structures that drift out of sync

You will see: a cache returns a value that was evicted, or `size` is wrong. Cause: you updated the map but not the list (or the other way round). Fix: write each change once, in one helper such as `evict()`, and make every public method call the helpers. After every operation, ask "do both structures hold the same set of keys?".

### Mistake 2: Evicting a node but forgetting its map entry

You will see: the cache grows forever, or `get` returns a deleted node. Cause: the node does not know its key. Fix: store the key inside the node, and delete `map.delete(oldest.key)` when unlinking.

### Mistake 3: Overwriting an arrow before reading it

You will see: nodes vanish from the list, or an infinite loop. Cause: for example `head.next = node` before `node.next = head.next`. Fix: set the new node's arrows from the old neighbours first, then update the neighbours.

### Mistake 4: Validating a BST with only parent-child comparisons

You will see: a tree passes although a deep node is on the wrong side of the root. Cause: checking `left.value < node.value < right.value` ignores older ancestors. Fix: pass a `low` and `high` bound down the recursion and narrow it at each step.

### Mistake 5: Forgetting the cycle, the empty case, or the disconnected piece

You will see: infinite recursion, or an answer for only one part of a graph. Cause: a graph may be disconnected, contain cycles, or be empty. Fix: loop over every vertex as a start, keep a `visited` set, and test the empty input first.

## H. Guided exercises

### Guided exercise 1: Pick the structures

Requirements: a **browser history** with `visit(url)`, `back()`, `forward()` all in O(1), where visiting a page throws away the forward pages. Which structure(s), and why?

<details><summary>Check your answer</summary>

Two stacks, or one array with a cursor. The back stack holds earlier pages and the forward stack holds pages you backed over; `visit` pushes the current page to back and clears forward; `back` and `forward` move the current page between the stacks. All are O(1) push and pop, and no lookup by key is needed, so a hash map would add nothing.

</details>

### Guided exercise 2: Which cost is hiding?

A teammate writes `get(key)` for an LRU cache using an array of keys: `keys.splice(keys.indexOf(key), 1); keys.push(key);`. What is the time per `get`, and what replaces it?

<details><summary>Check your answer</summary>

`indexOf` is O(n) and `splice` is O(n), so each `get` is O(n) where `n` is the number of cached entries. A map from key to a doubly linked list node makes both finding and reordering O(1).

</details>

### Guided exercise 3: Model it

"Friends can be introduced only if they share a friend." Which graph model, and which structure answers "are Asha and Raj connected through friends?" after thousands of new friendships?

<details><summary>Check your answer</summary>

Vertices are people, an undirected edge is a friendship. For repeated "connected?" queries while edges keep arriving, union-find is ideal: each `union` joins two people, and `find(a) === find(b)` answers the question in almost O(1). BFS would re-walk the graph for every query.

</details>

## I. Practice problems

Open [problems.md](./problems.md). Suggested pacing: attempt problems 1 to 20 over two sittings, then re-read section G; do 21 to 40 slowly, writing the justification sentence (operations, structure, trade-off) before any code; finish with 41 to 50, which are designs and combinations, and check each against the stated costs. Whenever a solution is slower than the statement allows, name the operation that costs too much.

## J. Mastery checklist

- [ ] I can list the operations a problem needs and match each to a structure with its cost.
- [ ] I can build a min stack and explain the O(n) memory it spends for O(1) time.
- [ ] I can write an LRU cache with a map and a doubly linked list and state why neither alone is enough.
- [ ] I can find the top `k` items with a counting map and a heap of size `k`, and compare it with sorting.
- [ ] I can reverse, merge and de-duplicate a linked list without losing the tail of the list.
- [ ] I can validate a BST using bounds and find a lowest common ancestor.
- [ ] I can model a story as a graph (vertices, edges, direction) and choose BFS, DFS, topological order or union-find.
- [ ] I can state time and space for a design as "per operation" and "total", naming every variable.

## K. Revision

### Recap

Interview data-structure problems rarely name the structure. You list the operations and their required costs, then pick the structure whose cheap column contains each one. When one structure is not enough, you combine two: a map plus a doubly linked list for LRU, a stack plus a parallel stack for a min stack, a map plus a heap for top `k`. Graph problems begin with "what are the vertices and edges?". You always finish by saying what you spent and what you bought.

### Rules to remember

- List the operations and their required costs before choosing anything.
- One structure finds, another orders: a map from key to node links them.
- Spending O(n) memory to turn an O(n) query into O(1) is a standard, honest trade.
- A heap of size `k` keeps the `k` best; pop the weakest when it reaches `k + 1`.
- Sentinel nodes remove empty-list special cases in linked lists.
- A BST check needs bounds from every ancestor, not only the parent.
- Name the variables in every complexity statement.

### Self-test

1. Why does an LRU cache need both a hash map and a linked list?

<details><summary>Answer</summary>

The map finds an entry by key in O(1) but has no useful recency order. The doubly linked list keeps recency order and can unlink and re-insert a held node in O(1) but cannot find a key quickly. The map stores key to node, so together every operation is O(1).

</details>

2. How does a min stack answer `min()` in O(1) after pops?

<details><summary>Answer</summary>

A parallel stack stores the minimum at every depth and is popped together with the main stack, so its top is always the minimum of what remains.

</details>

3. For top `k` frequent items, when is a heap of size `k` better than sorting all distinct items?

<details><summary>Answer</summary>

When `k` is much smaller than the number of distinct items `m`: O(m log k) beats O(m log m). If `k` is close to `m`, plain sorting is just as good and simpler.

</details>

4. What are the vertices and edges in a "can all courses be finished" problem, and what does failure mean?

<details><summary>Answer</summary>

Vertices are courses and a directed edge goes from a prerequisite to the course that needs it. Failure means the graph has a cycle, so some courses wait on each other forever.

</details>

5. Why is checking only `left < node < right` not enough to validate a BST?

<details><summary>Answer</summary>

Every node in the left subtree must be smaller than the node, not just the left child. A deep node can be on the wrong side of an older ancestor, so you must carry `low` and `high` bounds down the tree.

</details>

**Previous:** [Mixed Array and String Interview Problems](../02-array-and-string-interview-problems/lesson.md) · **Next:** [Mixed Algorithm and Pattern Interview Problems](../04-algorithm-and-pattern-interview-problems/lesson.md)
