# Arrays and Dynamic Arrays

> **Phase 5 · Topic 1 of 11 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Until now an array was a handy list: you call `push`, it grows, you read `scores[3]`, it answers. This topic asks **how an array really works and what each operation costs**. The answers show up everywhere:

- **Playlists, spreadsheet rows, game boards and photo pixels** are rows of items stored side by side, which is why "show item number 7" is instant.
- **Logs and sensor feeds** that keep only the latest 1,000 lines use a **circular buffer**, a fixed array that wraps around (built here).
- **Strings, stacks, queues, heaps and hash tables** are all built on arrays.
- **Interviews** ask "Why is inserting at the front slow?" and "Why is `push` fast even though it sometimes copies everything?"

This is also the first topic where you **build a data structure with a `class`**. A short class primer in section D gives you the syntax. Classes are allowed from here on.

## B. Prerequisites

- Arrays, indexes, `push`, `pop`, `length`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Changing arrays in place and sliding items: [Array Traversal and Mutation](../../03-javascript-for-dsa/01-array-traversal-and-mutation/lesson.md).
- Two names for one array: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Throwing errors: [Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md).
- Counting steps: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Brute Force vs Optimized](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).
- Edge cases: [Test Cases and Edge Cases](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).

## C. Explanation from zero

### The locker corridor

Picture a corridor of identical lockers numbered from 0 with no gaps. If locker 0 is at the door and each locker is 40 cm wide, you can walk straight to locker 5000 by measuring 5000 x 40 cm, without checking the 4,999 before it.

A computer's memory is a very long street of numbered mailboxes, each with an **address**. An **array** asks for a stretch of neighbouring mailboxes of equal size in one unbroken row: a **contiguous** block.

- **Slot**: one mailbox of the block. **Element**: the value stored in a slot.
- **Index**: the slot's number, starting at 0. It means "how many slots away from the start".
- **Size**: how many slots currently hold real items. **Capacity**: how many slots were reserved in total, so capacity is at least the size. Spare slots are reserved but not yet part of the array.

```text
address   1000   1004   1008   1012   1016   1020
         +------+------+------+------+------+------+
slots    |  7   |  3   |  9   |  4   |  ?   |  ?   |
         +------+------+------+------+------+------+
index       0      1      2      3      4      5
         |<------- size = 4 ------->|
         |<----------- capacity = 6 ----------->|
```

Each number occupies 4 bytes, so slot `i` starts at `address = start + i * slotSize`. Slot 3 starts at `1000 + 3 * 4 = 1012`. That is **one multiplication and one addition, whatever the index is**, so reading or writing `a[i]` costs O(1): there is no searching. (JavaScript hides real addresses, but arrays behave as if built this way.)

### What each operation costs

Let `n` be the number of items stored.

| Operation | What happens | Cost |
|---|---|---|
| Read or write slot `i` | compute the address | O(1) |
| Add at the end (room left) | write into slot `size`, add 1 to `size` | O(1) |
| Remove from the end | subtract 1 from `size` | O(1) |
| Insert at index `i` | slide the items at `i` and after one slot right, then write | O(n): `size - i` slides |
| Remove at index `i` | slide the items after `i` one slot left | O(n): `size - 1 - i` slides |
| Find a value | look at each used slot | O(n) |

Insertion must slide **starting from the back**: moving the last item first frees a slot for its neighbour. Starting from the front would overwrite an item before it had moved.

```text
Insert X at index 1 into [A, B, C, _]
start       A  B  C  _
move C      A  B  C  C
move B      A  B  B  C
write X     A  X  B  C
```

Inserting at the front moves every item; inserting at the end moves nothing.

### Static and dynamic arrays

A **static array** has a capacity fixed when it is created (as in C and Java, and JavaScript's typed arrays). Why can't a full block simply grow? The mailboxes after it may belong to something else, like a parking lot where you rented bays 10 to 13 and a car sits in bay 14. The way out is to move house:

```text
full block, capacity 4        A  B  C  D  [other data]
1. reserve a new block        capacity 8, somewhere with room
2. copy the 4 items           A  B  C  D  _  _  _  _
3. release the old block, and use the new one from now on
```

A **dynamic array** is a static array plus `size` and `capacity` plus the rule "when full, move house to a bigger block". The move is a **resize**; it copies every item, so one resize costs O(size).

### How much bigger? Doubling and amortized cost

If every resize added one slot, nearly every push would copy everything stored. After 1,000 pushes that is 1 + 2 + ... + 999 = **499,500 copies**, which grows like n squared. Adding a fixed 10 slots only divides that by 10. If every resize **doubles** the capacity, full blocks become rare. Starting from capacity 1:

| Push number | Size before | Capacity before | Copies | Cost (1 write + copies) | Capacity after |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 0 | 1 | 1 |
| 2 | 1 | 1 | 1 | 2 | 2 |
| 3 | 2 | 2 | 2 | 3 | 4 |
| 4 | 3 | 4 | 0 | 1 | 4 |
| 5 | 4 | 4 | 4 | 5 | 8 |
| 6, 7, 8 | 5, 6, 7 | 8 | 0 | 1 each | 8 |
| 9 | 8 | 8 | 8 | 9 | 16 |

Nine pushes cost 24 steps, under 3 per push. The copies are 1 + 2 + 4 + 8 = 15, and 1,000 pushes need only 1 + 2 + ... + 512 = **1,023** copies.

Why it always works: the **piggy bank**. Charge every push 3 coins: one pays for the write, two go into a piggy bank. When the block is full at capacity `c`, a resize must copy `c` items. Since the previous resize the block was half full, so `c / 2` pushes filled the other half, each banking 2 coins: `c` coins, exactly the price of the copy. The bank never runs out, so **every push costs at most 3 coins, whatever n is**.

That is **amortized O(1)**: the cost per operation averaged over a long run, guaranteed for every possible sequence of pushes (not an average over lucky inputs). It does not say every push is cheap: the push that triggers a resize still costs O(n), which matters under a strict time limit. Any fixed **multiplier** works (2, or 1.5); a fixed **addition** does not.

**Shrinking.** Halving the capacity as soon as the array is half full is a trap: a push at a full block doubles it, the next pop halves it, and every operation resizes. Halving when the size drops to **a quarter** leaves the array half full, so many operations pass before the next resize either way. Problem 46 measures this.

### JavaScript's own arrays

- A normal JavaScript array **is** a dynamic array. Engines keep spare slots so `push` is amortized O(1); the exact growth rule is the engine's business and changes between versions.
- `shift`, `unshift` and `splice` in the middle slide items, so they are O(n) as an idea. Engines optimise some cases, so measure before deciding.
- `new Array(5)` and writing far past the end create **holes** (empty slots, not even `undefined`), which can push an engine onto a slower layout.
- **Typed arrays** (`Int8Array`, `Int32Array`, `Float64Array`) are true static arrays: fixed length, one number type, no growing, used for images, audio and large numeric data. Writing outside the length is ignored, and a number too big for the slot wraps around.
- Big O describes growth, not stopwatch time: neighbouring items are quick to read, so plain arrays often beat cleverer structures at moderate sizes.

```js
const bytes = new Int8Array(3);
bytes[1] = 128;
bytes[5] = 9;
console.log(bytes.length, bytes[1], bytes[5]);
```

```output
3 -128 undefined
```

One signed byte holds -128 to 127, so 128 wrapped to -128, and slot 5 does not exist, so the write vanished.

**The pretend rule.** Our `DynamicArray` keeps its items in a normal JavaScript array called `storage`, used **only** as `storage[i]` with `i` below the capacity. We never call `push`, `pop`, `splice` or change `length` on it, because that would hide the work we want to study.

### Why a class?

A dynamic array is a bundle: `storage`, `size` and `capacity` must always agree, plus the operations that keep them agreeing. A **class** is a blueprint for such bundles, like the plan of a house: each `new` builds a separate house with its own rooms (data), and the plan lists what a house can do (**methods**).

## D. Syntax and rules

### Class primer: constructor, `this` and methods

```js
class Counter {
  constructor(start) {
    this.count = start;
  }

  increment() {
    this.count += 1;
  }

  reset() {
    this.count = 0;
  }
}

const clicks = new Counter(0);
const laps = new Counter(10);
clicks.increment();
clicks.increment();
laps.increment();
console.log(clicks.count, laps.count);
clicks.reset();
console.log(clicks.count, laps.count);
```

```output
2 11
0 11
```

Piece by piece:

- `class Counter {` starts a blueprint: `class` is the keyword, `Counter` the name (capital first letter by convention), and everything up to the matching `}` belongs to it.
- `constructor(start) {` is a special method with exactly this name. It runs **once, automatically**, whenever someone writes `new Counter(...)`. Its parameters work like function parameters and can have defaults, such as `constructor(capacity = 4)`.
- `this.count = start;` stores a value in the object being built. **`this` means "the object I am working on right now"**, and `this.count` is a **property** (a variable stored on that object). Without `this.`, the name `count` refers to nothing.
- `increment() {` defines a **method**: a function that lives in the class, written without the `function` keyword and **without commas** between methods. Inside it, `this` is the object before the dot: in `clicks.increment()` it is `clicks`.
- `new Counter(0)` creates an empty object, runs the constructor with `this` pointing at it, and hands the object back. Every `new` builds a separate object, which is why `laps.count` stayed 11 when `clicks` was reset.

Rules of classes, with their reasons:

1. **Declare the class before you use it.** It is not available above its declaration.
2. **Always write `new`** to create an object; without it JavaScript throws a `TypeError`.
3. **Reach properties and other methods through `this.`**: a bare `size` is a different (usually missing) variable, and one method calls another with `this.checkIndex(...)`.
4. **Call a method with its object**: `clicks.increment()`. Copying it out (`const f = clicks.increment; f();`) loses the `this`.
5. **Reject bad input loudly.** An invalid index throws a `RangeError` instead of quietly returning `undefined`.

### The `DynamicArray` rules

1. **Invariant:** `0 <= size <= capacity`, always.
2. **Slots `0` to `size - 1` hold the array; the rest are spare**, and reading a spare slot must be an error. Valid indexes for `get`, `set` and `removeAt` are `0` to `size - 1`; for `insertAt` they are `0` to `size`, where `size` means "append".
3. **Grow before you write.** If `size === capacity`, resize first, to `capacity * 2`, except that capacity `0` becomes `1` because `0 * 2` is still `0`.
4. **Slide in the safe order.** `insertAt` moves items from the back, `removeAt` from the front. Then adjust `size` and clear the vacated last slot.
5. **A resize changes two things together:** `this.storage` and `this.capacity`.
6. **Follow the pretend rule** for `storage`.

| Method | Time | Note |
|---|---|---|
| `get`, `set` | O(1) | index arithmetic |
| `push` | amortized O(1) | one push costs O(n) when it triggers a resize |
| `pop` | O(1) | just lower `size` |
| `insertAt`, `removeAt` | O(n) | `size - index` slides; cheap near the end |
| `resize` | O(n) | copies `size` items |

Total space is O(capacity), at most about twice the size after growth by doubling.

## E. Code examples

### Example 1: A fixed array class

**Problem.** Build a static array of seats: a fixed capacity, `get`, `set` and a `push` that refuses to add when full. Reject bad indexes.

**Plan.** Store `capacity`, `size` and a `storage` block. A helper `checkIndex` throws `RangeError` unless the index is a whole number from 0 to `size - 1`. `push` writes into slot `size` only if there is room.

**Code and verified output.**

```js
class FixedArray {
  constructor(capacity) {
    this.capacity = capacity;
    this.size = 0;
    this.storage = new Array(capacity).fill(undefined);
  }

  checkIndex(index) {
    if (!Number.isInteger(index) || index < 0 || index >= this.size) {
      throw new RangeError('index ' + index + ' is outside 0..' + (this.size - 1));
    }
  }

  get(index) {
    this.checkIndex(index);
    return this.storage[index];
  }

  set(index, value) {
    this.checkIndex(index);
    this.storage[index] = value;
  }

  push(value) {
    if (this.size === this.capacity) {
      return false;
    }
    this.storage[this.size] = value;
    this.size += 1;
    return true;
  }

  toArray() {
    const items = [];
    for (let index = 0; index < this.size; index += 1) {
      items.push(this.storage[index]);
    }
    return items;
  }
}

const seats = new FixedArray(3);
console.log(seats.push('Ana'), seats.push('Ben'), seats.push('Cy'));
console.log(seats.push('Di'));
console.log(seats.toArray(), seats.size, seats.capacity);
seats.set(1, 'Bo');
console.log(seats.get(1));
try {
  seats.get(3);
} catch (error) {
  console.log(error.name + ': ' + error.message);
}
```

```output
true true true
false
[ 'Ana', 'Ben', 'Cy' ] 3 3
Bo
RangeError: index 3 is outside 0..2
```

**Line-by-line explanation.**

1. The constructor creates three properties; `new Array(capacity).fill(undefined)` makes a block of empty slots.
2. `checkIndex` holds the bounds rule in one place. `Number.isInteger(index)` rejects `1.5` and `'a'`, and `index >= this.size` rejects spare slots.
3. `push` returns `false` when `this.size === this.capacity`, because a static array cannot grow. Otherwise it writes into the first spare slot, `this.storage[this.size]`, and increases `size`.
4. `toArray` loops to `this.size`, so spare slots stay invisible. The prints show the fourth `push` refused, the error for index 3, and `set` replacing `'Ben'` with `'Bo'`.

### Example 2: Why double? Count the copies

**Problem.** Count the items copied while pushing 10, 100 and 1,000 items, when each resize adds one slot and when it doubles.

**Plan.** Simulate only the bookkeeping: `size`, `capacity` and a `copies` counter. If `size === capacity` before a push, add `size` to `copies` and let the growth rule pick the new capacity.

**Code and verified output.**

```js
function totalCopies(pushes, grow) {
  let capacity = 1;
  let size = 0;
  let copies = 0;
  for (let push = 1; push <= pushes; push += 1) {
    if (size === capacity) {
      copies += size;
      capacity = grow(capacity);
    }
    size += 1;
  }
  return copies;
}

const plusOne = (capacity) => capacity + 1;
const doubling = (capacity) => capacity * 2;

for (const pushes of [10, 100, 1000]) {
  console.log(pushes + ' pushes: +1 copies ' + totalCopies(pushes, plusOne) + ', doubling copies ' + totalCopies(pushes, doubling));
}
```

```output
10 pushes: +1 copies 45, doubling copies 15
100 pushes: +1 copies 4950, doubling copies 127
1000 pushes: +1 copies 499500, doubling copies 1023
```

**Line-by-line explanation.**

1. `grow` is a function passed in as a parameter: the growth policy. Different functions compare different policies with the same simulation.
2. Each loop trip is one push. If the block is full, a resize copies every stored item (`copies += size`) and then `capacity = grow(capacity)`. `size += 1` stands for writing the new item.
3. With `+1`, copies grow like n squared: multiplying n by 10 multiplies them by about 100 (45, 4,950, 499,500). With doubling they stay below twice the number of pushes (15, 127 and 1,023 for 10, 100 and 1,000 pushes), so the cost per push stays constant.

### Example 3: The complete `DynamicArray`

**Problem.** Build the dynamic array: `get`, `set`, `push`, `pop`, `insertAt`, `removeAt`, `resize` and `toArray`. Show the capacity growing and the sliding.

**Plan.** `resize` allocates a new block, copies `size` items and swaps it in. `push` and `insertAt` first grow a full array. `insertAt` slides from the back, `removeAt` from the front, and `pop` and `removeAt` clear the vacated slot.

**Code and verified output.**

```js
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
      this.resize(this.capacity === 0 ? 1 : this.capacity * 2);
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
    this.storage[this.size - 1] = undefined;
    this.size -= 1;
    return last;
  }

  insertAt(index, value) {
    this.checkIndex(index, this.size + 1);
    this.growIfFull();
    for (let slot = this.size; slot > index; slot -= 1) {
      this.storage[slot] = this.storage[slot - 1];
    }
    this.storage[index] = value;
    this.size += 1;
  }

  removeAt(index) {
    this.checkIndex(index, this.size);
    const removed = this.storage[index];
    for (let slot = index; slot < this.size - 1; slot += 1) {
      this.storage[slot] = this.storage[slot + 1];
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
console.log('capacity after each push:', capacities.join(' '));
console.log(list.toArray().join(' '), '| size', list.size, '| capacity', list.capacity);

list.insertAt(0, 5);
list.insertAt(3, 25);
console.log(list.toArray().join(' '));
console.log(list.removeAt(0), list.removeAt(2), list.pop());
console.log(list.toArray().join(' '), '| size', list.size, '| capacity', list.capacity);
list.set(0, 11);
console.log(list.get(0), list.get(list.size - 1));
```

```output
capacity after each push: 1 2 4 4 8 8 8 8 16
10 20 30 40 50 60 70 80 90 | size 9 | capacity 16
5 10 20 25 30 40 50 60 70 80 90
5 25 90
10 20 30 40 50 60 70 80 | size 8 | capacity 16
11 80
```

**Line-by-line explanation.**

1. `checkIndex(index, limit)` takes the limit as a parameter because the valid range differs: `size` for reading, `size + 1` for inserting.
2. `resize` first refuses a capacity below `size`, because items would be lost. Then it builds `newStorage`, copies the first `size` items, and replaces **both** `this.storage` and `this.capacity`.
3. `growIfFull` doubles, with the special case `0 -> 1`. `push` and `insertAt` call it **before** writing.
4. `pop` saves the last item, clears its slot so a stale value cannot be seen later, lowers `size` and returns the item (`undefined` when empty).
5. In `insertAt` the loop starts at `slot = this.size` and copies `slot - 1` into `slot` while moving down, so no item is overwritten before it moved. `removeAt` mirrors it, moving up from `index`.
6. The capacities 1, 2, 4, 4, 8, 8, 8, 8, 16 show that a resize happens only when a push finds the block full. Capacity stays 16 after the removals, because this class never shrinks.

### Example 4: A circular buffer

**Problem.** Keep only the latest 3 readings: when a fourth arrives, the oldest disappears, with no sliding.

**Plan.** Keep a fixed block and `start`, the index of the oldest item. The item at logical position `offset` (0 is the oldest) lives at slot `(start + offset) % capacity`. When full, a new value overwrites the oldest slot and `start` moves one step forward, wrapping to 0 after the last slot.

**Code and verified output.**

```js
class RingBuffer {
  constructor(capacity) {
    this.capacity = capacity;
    this.storage = new Array(capacity).fill(undefined);
    this.start = 0;
    this.size = 0;
  }

  add(value) {
    if (this.size < this.capacity) {
      this.storage[(this.start + this.size) % this.capacity] = value;
      this.size += 1;
    } else {
      this.storage[this.start] = value;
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
  const cells = recent.storage.map((cell) => (cell === undefined ? '_' : cell));
  console.log('after ' + reading + ': storage [' + cells.join(' ') + '], start ' + recent.start + ', oldest first: ' + recent.toArray().join(' '));
}
```

```output
after 1: storage [1 _ _], start 0, oldest first: 1
after 2: storage [1 2 _], start 0, oldest first: 1 2
after 3: storage [1 2 3], start 0, oldest first: 1 2 3
after 4: storage [4 2 3], start 1, oldest first: 2 3 4
after 5: storage [4 5 3], start 2, oldest first: 3 4 5
```

**Line-by-line explanation.**

1. While there is room, the next free slot is `(start + size) % capacity`: the `%` brings an index past the end back to the beginning.
2. When full, `this.storage[this.start] = value;` replaces the oldest item, and `this.start = (this.start + 1) % this.capacity;` makes the next-oldest item the new oldest. Nothing slides, so adding is O(1).
3. After reading 4, the physical order is `4 2 3` but the logical order (oldest first) is `2 3 4`. `toArray` walks from `start` and wraps with `%`.
4. `map` only makes spare slots print as `_`.

## F. Manual dry runs

### Dry run 1: Five pushes into `new DynamicArray(1)`

Using `push` and `resize` from Example 3 (`_` is a spare slot):

| Push | `size` before | `capacity` before | Resize? | Items copied | `storage` after | `size` after |
|---|---|---|---|---|---|---|
| 10 | 0 | 1 | no | 0 | `[10]` | 1 |
| 20 | 1 | 1 | yes, to 2 | 1 | `[10, 20]` | 2 |
| 30 | 2 | 2 | yes, to 4 | 2 | `[10, 20, 30, _]` | 3 |
| 40 | 3 | 4 | no | 0 | `[10, 20, 30, 40]` | 4 |
| 50 | 4 | 4 | yes, to 8 | 4 | `[10, 20, 30, 40, 50, _, _, _]` | 5 |

Five pushes caused 1 + 2 + 4 = 7 copies. The fullness check happens **before** the write, so every write finds a free slot.

### Dry run 2: `insertAt(1, 'X')` and then `removeAt(1)`

Start: `size = 3`, `capacity = 4`, `storage = [A, B, C, _]`. First `insertAt(1, 'X')`:

| Step | `slot` | Action | `storage` |
|---|---|---|---|
| check | | `1` is valid (0 to `size`); the block is not full | `[A, B, C, _]` |
| trip 1 | 3 | `storage[3] = storage[2]` | `[A, B, C, C]` |
| trip 2 | 2 | `storage[2] = storage[1]` | `[A, B, B, C]` |
| end | 1 | `slot > index` is false, so the loop stops | |
| write | | `storage[1] = 'X'`, `size` becomes 4 | `[A, X, B, C]` |

Calling `removeAt(1)` on `[A, X, B, C]` is the mirror image: `slot` runs 1, then 2, copying `storage[slot + 1]` into `storage[slot]`, giving `[A, B, C, C]`; then the last slot is cleared and `size` becomes 3. Each loop made 2 trips: `size - index` for the insert (3 - 1) and `size - 1 - index` for the removal (4 - 1 - 1).

### Dry run 3: A ring of capacity 3 wraps around

Using `RingBuffer` from Example 4. Adding 1, 2, 3, 4, 5 in turn:

| Add | `size` before | Slot written | `storage` after | `start` after | Oldest first |
|---|---|---|---|---|---|
| 1 | 0 | `(0 + 0) % 3 = 0` | `[1, _, _]` | 0 | 1 |
| 2 | 1 | `(0 + 1) % 3 = 1` | `[1, 2, _]` | 0 | 1 2 |
| 3 | 2 | `(0 + 2) % 3 = 2` | `[1, 2, 3]` | 0 | 1 2 3 |
| 4 | 3 (full) | `start`, slot 0 | `[4, 2, 3]` | 1 | 2 3 4 |
| 5 | 3 (full) | `start`, slot 1 | `[4, 5, 3]` | 2 | 3 4 5 |

Reading oldest first after the fifth add (`start = 2`): offsets 0, 1, 2 are slots 2, 0, 1 (values 3, 4, 5).

## G. Common mistakes

### Mistake 1: Using `capacity` where `size` belongs

**What you will see.** `get(3)` on a 3-item array returns `undefined` instead of an error, or `toArray()` ends with unwanted `undefined` values, or `indexOf(undefined)` "finds" a spare slot.

```js
class DynamicArray {
  // ...constructor and the other methods as in Example 3...

  // WRONG: spare slots are treated as part of the array
  get(index) {
    if (index < 0 || index >= this.capacity) {
      throw new RangeError('bad index');
    }
    return this.storage[index];
  }
}
```

**Why.** Capacity counts reserved slots; only the first `size` are items.

**Fix.** Use `this.size` in every check and loop. Use `this.capacity` only to decide whether to grow.

### Mistake 2: Forgetting `this.` or `new`

**What you will see.**

```text
ReferenceError: size is not defined
TypeError: Class constructor DynamicArray cannot be invoked without 'new'
```

**Why.** Inside a method, `size += 1` names a variable that does not exist; the property is `this.size`. The second error comes from `DynamicArray()` without `new`. Calling `const f = list.pop; f();` fails with `TypeError: Cannot read properties of undefined`, because the call has no object and `this` is lost.

**Fix.** Write `this.` for properties and methods, `new` for objects, and call methods as `list.pop()`.

### Mistake 3: Sliding in the wrong order

**What you will see.** After `insertAt(1, 'X')` on `[A, B, C]` the result is `[A, X, A, A]` or `[A, X, B, B]`.

```js
// WRONG: moving forwards copies the same item over and over
for (let slot = index; slot < this.size; slot += 1) {
  this.storage[slot + 1] = this.storage[slot];
}
```

**Why.** Each trip overwrites the next slot before its old value has moved, so later trips copy the overwritten value.

**Fix.** Insert by sliding from the **back** towards the index; remove by sliding from the removed index towards the back.

### Mistake 4: Doubling zero, or not swapping the block

**What you will see.** A `DynamicArray(0)` never grows, or after a `resize` the old items disappear or the capacity never changes.

**Why.** `0 * 2` is `0`, so doubling does nothing. And if `resize` builds `newStorage` but forgets `this.storage = newStorage;`, the class keeps using the old block.

**Fix.** Use `capacity === 0 ? 1 : capacity * 2`, and in `resize` copy `size` items, then assign **both** `this.storage` and `this.capacity`.

### Mistake 5: Believing amortized O(1) means every push is O(1)

**What you will see.** The claim "push never takes long", then a push into a full array of a million items copies a million items and a real-time program stutters.

**Why.** Amortized cost is an average over a **sequence**. The rare resize pays for itself, but that one push is O(n).

**Fix.** Say "amortized O(1), worst case O(n) for one push", and reserve capacity in advance when the final size is known (Problem 24).

### Mistake 6: Letting `size` drift

**What you will see.** After `pop` the array still shows the removed item, or `size` becomes `-1` after popping an empty array.

**Why.** `size`, `storage` and `capacity` are separate pieces of information, and changing one alone breaks `0 <= size <= capacity`.

**Fix.** For every method ask: which items moved, what is `size` now? Guard the empty case first.

## H. Guided exercises

### Guided exercise 1: Predict the capacities

A dynamic array starts with capacity 3 and doubles when full. Without running anything, write the capacity after each of 8 pushes, which pushes trigger a resize, and how many items are copied in total.

<details><summary>Check your answer</summary>

Capacity after each push: `3 3 3 6 6 6 12 12`. The fourth push finds `size = 3 = capacity` and doubles to 6 (copying 3 items); the seventh finds `size = 6 = capacity` and doubles to 12 (copying 6). Total copies: 3 + 6 = 9.

</details>

### Guided exercise 2: Write `lastIndexOf`

Add a method `lastIndexOf(value)` to `DynamicArray` that returns the highest index holding `value`, or `-1`. It must not look at spare slots. Which direction should the loop run, and where should it start?

<details><summary>Check your answer</summary>

```js
class DynamicArray {
  // ...constructor and the other methods as in Example 3...

  lastIndexOf(value) {
    for (let index = this.size - 1; index >= 0; index -= 1) {
      if (this.storage[index] === value) {
        return index;
      }
    }
    return -1;
  }
}
```

Walking from the back means the first match found is the last one, so `return` can stop at once. Starting at `this.size - 1` (not `this.capacity - 1`) keeps spare slots out of the search, and an empty array skips the loop and returns `-1`.

</details>

### Guided exercise 3: Choose the cost

A program stores 1,000,000 items. (a) It pushes 1,000,000 items one at a time, doubling from capacity 1. About how many items do the resizes copy? (b) It instead inserts each item at index 0. About how many slides happen in total?

<details><summary>Check your answer</summary>

(a) Resizes copy 1 + 2 + 4 + ... + 524,288 = **1,048,575** items: about one copy per push.

(b) The `k`-th insert at index 0 slides `k - 1` items, so the total is 0 + 1 + ... + 999,999 = 999,999 x 1,000,000 / 2 = **499,999,500,000** slides: O(n squared) work instead of O(n).

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They begin with index arithmetic and costs, move to classes (a fixed array, then a `DynamicArray` built piece by piece), then to in-place work, circular buffers and small designs of your own.

Suggested pacing: **problems 1-10** after sections C and D (arithmetic on paper first); **11-20**, then re-read section G; **21-30** after redoing dry runs 1 and 2 by hand; **31-40** slowly, testing the empty and the full array every time; then one of **41-50** per sitting.

## J. Mastery checklist

- [ ] I can compute the address of slot `i` from the start address and slot size, and say why reading by index is O(1).
- [ ] I can explain `size` versus `capacity` and which one each loop and bounds check uses.
- [ ] I can count how many items slide when inserting or removing at a given index.
- [ ] I can explain why a full static array cannot grow in place, and what a resize does.
- [ ] I can show with numbers why doubling copies far less than growing by one slot.
- [ ] I can explain amortized O(1) with the piggy bank, and why one push can still cost O(n).
- [ ] I can write a class with a `constructor`, properties through `this`, and methods, and create objects with `new`.
- [ ] I can write `push`, `pop`, `insertAt`, `removeAt` and `resize` for a `DynamicArray` without looking.
- [ ] I can use `%` to wrap an index around and explain how a circular buffer overwrites the oldest item.

## K. Revision

### Recap

An array is a contiguous row of equal-sized slots, so reading or writing by index is O(1) through `start + index * slotSize`, while inserting or removing in the middle slides items and costs O(n). A dynamic array keeps a `size` and a `capacity`, and when full it moves to a block twice as large. Doubling makes `push` amortized O(1), because the copies add up to less than twice the number of pushes, although one push can still cost O(n). A circular buffer reuses slots with `%` instead of sliding. A class bundles data with the operations that keep it consistent.

### Rules to remember

- `0 <= size <= capacity` always. Loops and bounds checks use `size`; valid indexes are `0` to `size - 1` (and `size` for `insertAt`).
- Grow **before** writing. Double the capacity (with `0` becoming `1`); never add a fixed amount. A resize replaces both `storage` and `capacity`.
- Insert by sliding from the back, remove by sliding from the front, then fix `size` and clear the vacated slot.
- Amortized O(1) is an average over a whole sequence; one push can still cost O(n).
- In a class, use `new`, reach everything through `this.`, and call methods through their object.
- Shrink at a quarter full, not at half full.

### Self-test

1. Slot 5 of an array starts at address 2000 and every slot is 8 bytes wide. Where does slot 9 start, and how many steps does the computer take?

<details><summary>Answer</summary>

Slot 9 is 4 slots after slot 5: `2000 + 4 * 8 = 2032`. It takes one multiplication and one addition, however large the index is.

</details>

2. An array holds 10 items. How many items slide when you insert at index 3, and how many when you remove the item at index 3?

<details><summary>Answer</summary>

Inserting slides the items at indexes 3 to 9: `10 - 3 = 7`. Removing slides the items at indexes 4 to 9: `10 - 1 - 3 = 6`.

</details>

3. Why does growing the capacity by one slot each time make 1,000 pushes cost about 500,000 copies, while doubling needs about 1,000?

<details><summary>Answer</summary>

With `+1`, nearly every push finds a full block and copies everything stored: 1 + 2 + ... + 999. With doubling, the sizes copied are 1, 2, 4, ..., 512, which sum to 1,023.

</details>

4. What does "amortized O(1)" promise, and what does it not promise?

<details><summary>Answer</summary>

It promises that any sequence of `n` pushes does O(n) work in total, so the average per push is constant. It does not promise that every push is cheap: the push that triggers a resize still copies everything, O(n).

</details>

5. In `new RingBuffer(4)` the oldest item is at physical slot 3 and the buffer holds 4 items. At which physical slots are the items at logical offsets 0, 1, 2 and 3?

<details><summary>Answer</summary>

Slot `(3 + offset) % 4`: offset 0 is slot 3, offset 1 is slot 0, offset 2 is slot 1, offset 3 is slot 2. The `%` wraps back to the start of the block.

</details>

**Previous:** [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md) · **Next:** [Strings as Data Structures](../02-strings-as-data-structures/lesson.md)
