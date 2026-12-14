# Queues and Deques

> **Phase 5 · Topic 5 of 11 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Stacks](../04-stacks/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Think of the line at a ticket window. New people join at the **back**, and the person at the **front** is served first. Nobody pushes in, and nobody leaves from the middle. A **queue** is that line for data: the item added **first** is the item removed **first**.

Stacks promised "the most recent thing first". Queues promise **fairness by arrival order**, and plenty of software needs exactly that:

- **Print jobs, messages and tasks.** Printers, chat apps and web servers handle work in the order it arrived.
- **Buffers.** Keystrokes, network packets and video frames wait in a queue until the program is ready for them.
- **Scheduling.** An operating system gives each program a short turn and sends it to the back of the line (round robin).
- **Recent activity.** "How many requests arrived in the last minute?" keeps recent requests in a queue and drops old ones from the front.
- **Later topics.** Breadth-first search, which explores a maze level by level, runs on a queue.

A **deque** (say "deck", short for **d**ouble-**e**nded **que**ue) lets you add and remove at **both** ends. It can act as a queue, a stack or both.

The skill is **recognising the pattern**: "oldest first", "take turns" and "only the last N things" usually mean "use a queue".

## B. Prerequisites

- Array `push`, `shift` and `length`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md). The cost of sliding items and the class primer: [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md).
- Nodes, `next` references, and a list that keeps a tail pointer or a `prev` link: [Linked Lists](../03-linked-lists/lesson.md).
- The LIFO model, since two of our designs combine queues with stacks: [Stacks](../04-stacks/lesson.md).
- Throwing errors: [Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md). Big O: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).
- Counting with an object: [Objects as Lookup Tables](../../03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md). The remainder operator `%`: [Operators](../../01-javascript-fundamentals/04-operators/lesson.md).

## C. Explanation from zero

### The line at the ticket window

A queue allows two moves: join at the **back**, and leave from the **front**. The person who arrived first leaves first. This rule is called **FIFO**: **F**irst **I**n, **F**irst **O**ut. A stack is LIFO, a queue is FIFO: same family, opposite promise.

### The operations

| Operation | What it does | Ticket window analogy |
|---|---|---|
| `enqueue(x)` | add `x` at the back | a new person joins the line |
| `dequeue()` | remove the front item and give it back | the next person is served and leaves |
| `front()` | look at the front item without removing it | who is next? |
| `isEmpty()` | `true` when nothing is stored | is the line empty? |
| `size()` | how many items are stored | how many people are waiting? |

Some programs also read the **back** item (`back()`), the newest arrival. Taking from an empty queue is **underflow**. Our queues answer `undefined` for `dequeue()` and `front()` on an empty queue, as an empty array's `shift()` does, and `isEmpty()` is the safe way to ask first. Problem 09 shows the version that throws an error.

```text
enqueue A     enqueue B     enqueue C     dequeue -> A    dequeue -> B
front back    front  back   front    back front  back    front back
  [A]          [A B]         [A  B  C]      [B  C]          [C]
```

Read it left to right: items enter on the right (the back) and leave on the left (the front). After `dequeue` returns `A`, the line is `B C` and `B` is next.

### Four ways to store a queue

A queue is an **idea**; the items must live somewhere, and each home has a different price.

**1. An array with `push` and `shift`.** The simplest: `push` adds at the end (the back) and `shift` removes the first slot (the front). The catch: every remaining item then slides one place left. In the textbook model one `dequeue` is O(n), and emptying a queue of `n` items is O(n²). Engines can optimise `shift` for small arrays, but analysis plans for O(n).

**2. An array with a head index.** A number `head` remembers where the front is: `items[head]`. `dequeue` returns it and adds one to `head`. Nothing slides, so `dequeue` is O(1). The price: the slots before `head` are dead but still occupy the array until you rebuild it (Problem 31).

```text
items:  [ A   B   C   D ]        after two dequeues:  [ -   -   C   D ]
          ^head                                                 ^head
```

**3. A linked list with a head and a tail.** The **head** is the front and the **tail** is the back. `enqueue` attaches a node after the tail; `dequeue` moves the head. Both are O(1) **because we keep the tail**: without it, `enqueue` would walk the chain. (Adding at the head and removing at the tail would not work: removing the tail of a singly linked list needs the node before it, which needs a walk.)

```text
head (front)                          tail (back)
   |                                     |
   v                                     v
 +---+---+     +---+---+     +---+------+
 | A | *-+---> | B | *-+---> | C | null |
 +---+---+     +---+---+     +---+------+
```

**4. A circular array (a ring).** Sometimes you must promise a **fixed capacity**, such as a keyboard buffer with 64 slots. Allocate the slots once and remember the slot of the front (`head`) and the number of items (`count`). The next free slot is `(head + count) % capacity`: the remainder operator **wraps** a position past the last slot back to slot 0. When the front leaves, `head` moves to `(head + 1) % capacity` and the freed slot is reused later. When `count` equals the capacity the queue is **full** and `enqueue` must refuse.

```text
capacity 4, head = 2, count = 3. The queue, front to back, is A B C.

slot:    0     1     2     3
       +-----+-----+-----+-----+
       |  C  |  -  |  A  |  B  |      C wrapped around to slot 0
       +-----+-----+-----+-----+
                      ^head
```

Why `count` and not a second index for the back? With a `tail` index, a full ring and an empty ring would both have `head === tail`.

| Operation | Array + `shift` | Array + head index | Linked (head and tail) | Circular array |
|---|---|---|---|---|
| `enqueue` | O(1) amortized | O(1) amortized | O(1) | O(1), refuses when full |
| `dequeue` | O(n) in the model | O(1) | O(1) | O(1) |
| `front`, `isEmpty`, `size` | O(1) | O(1) | O(1) (we keep a counter) | O(1) |
| Memory | one slot per item | dead slots until rebuilt | one node object per item | fixed number of slots |

"Amortized" means averaged over many calls, as in the Stacks lesson. Real engines differ from these idealised counts.

### The deque: both ends open

A **deque** has six moves: `addFront`, `addBack`, `removeFront`, `removeBack`, `peekFront`, `peekBack`. Use only `addBack` and `removeFront` and it is a queue; only `addBack` and `removeBack`, and it is a stack. To make every add and remove O(1) you need a home that is cheap at both ends: a **doubly linked list** (every node has `prev` and `next`, so the tail's `prev` is the new tail) or a **circular array**. An array with `unshift` and `shift` at the front is quick to write, but each front move slides every item, O(n).

### A queue built from two stacks

Suppose you only own stacks: an `inbox` and an `outbox`. New items are pushed onto the inbox. The item to serve is the **oldest**, which is at the **bottom** of the inbox. Pop everything from the inbox and push it onto the outbox: moving items between stacks **reverses** them, so the oldest is now on **top** of the outbox.

```text
inbox (top at right)      transfer             outbox (top at right)
   1 2 3                  pop 3, push 3         3 2 1   <- 1 is on top
                          pop 2, push 2
                          pop 1, push 1
```

Refill the outbox **only when it is empty**, because pouring new items on top of old ones would serve the newer items first. Each item crosses from inbox to outbox **at most once**, so `n` operations cost O(n) in total: `dequeue` is O(1) amortized.

### A stack built from queues

The trick works in reverse. A queue serves its oldest item, but a stack must serve its newest. With **one queue**, make `push(x)` do `enqueue(x)` and then rotate every **older** item behind `x`. Rotating once is `enqueue(dequeue())`. Now `x` is at the front and `pop` is just `dequeue`. Here `push` costs O(n) and `pop` costs O(1).

### Three patterns that call for a queue

1. **Serve in order of arrival.** Print jobs, support tickets, one clerk: dequeue the front, handle it, repeat.
2. **Take turns (rotate).** `enqueue(dequeue())` sends the front person to the back. Hot potato (Dry run 3) and round-robin scheduling use it.
3. **A window of recent items.** New events join at the back. Before answering, drop the events at the front that are too old. Events arrive in time order, so the oldest is always at the front, and what remains is the recent window.

## D. Syntax and rules

An array already works as a queue if you use three tools and respect the ends:

```js
const queue = [];
queue.push('Ana'); // enqueue: join at the BACK
queue.push('Ben');
const next = queue[0]; // front: the first item, 'Ana'; the array is unchanged
const served = queue.shift(); // dequeue: remove and return the FIRST item, 'Ana'
const isEmpty = queue.length === 0; // false, 'Ben' is still waiting
```

`push` appends and `shift` removes **and returns** the first item, so everything else moves one place left. The front is at index `0`, and `[].shift()` is `undefined`, not an error. We wrap these tools in a **class** so the program talks in queue words and cannot reach into the middle. The linked version keeps `head`, `tail` and `count`. Its two key moves, in pseudocode:

```text
enqueue(value):                       dequeue():
    node = new node(value)                if head is null: return undefined
    if tail is null: head = node          removed = head
    else: tail.next = node                head = removed.next
    tail = node                           if head is null: tail = null
    count = count + 1                     count = count - 1
                                          return removed.value
```

And the two formulas of the circular queue:

```text
slot for the next enqueue  =  (head + count) % capacity
head after a dequeue       =  (head + 1) % capacity
```

Rules, each with its reason:

1. **Join at the back, leave from the front.** That is FIFO. Adding at the front turns the queue into a stack.
2. **Ask before you dequeue or read the front.** An empty queue gives `undefined`, and using that as a real item fails later, far from the cause.
3. **On an array, `shift` is the slow end.** For a queue that must stay fast, use a head index, a linked list or a ring.
4. **In the linked version, when the last item leaves, reset `tail` to `null` as well as `head`.** A forgotten tail points at a node that is no longer in the queue.
5. **A circular queue needs `count` (or a spare slot) to tell full from empty,** and every index that moves forward is wrapped with `%`.
6. **To rotate, dequeue and then enqueue the same value.** The size does not change.
7. **To visit every item without losing the queue, rotate exactly `size()` times.** Read `size()` once **before** the loop.
8. **In a window, expire first, then count.**
9. **Do not store `undefined`** in a queue whose `dequeue` answers `undefined` for "empty".
10. **A deque needs a home that is cheap at both ends.** An array slides on every front move; a doubly linked list or a ring does not.

## E. Code examples

### Example 1: Array queues, with and without `shift`

**Problem.** Build a queue in an array two ways, and see what the second way saves.

**Plan.** Version 1 uses `push` and `shift`. Version 2 keeps a `head` index and moves it forward on `dequeue`, so nothing slides.

**Code and verified output.**

```js
class ShiftQueue {
  constructor() {
    this.items = [];
  }

  enqueue(value) {
    this.items.push(value);
  }

  dequeue() {
    return this.items.shift();
  }

  front() {
    return this.items[0];
  }

  size() {
    return this.items.length;
  }
}

class HeadQueue {
  constructor() {
    this.items = [];
    this.head = 0;
  }

  enqueue(value) {
    this.items.push(value);
  }

  dequeue() {
    if (this.head === this.items.length) {
      return undefined;
    }
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }

  front() {
    return this.items[this.head];
  }

  size() {
    return this.items.length - this.head;
  }
}

const line = new ShiftQueue();
line.enqueue('Ana');
line.enqueue('Ben');
line.enqueue('Cy');
console.log(line.front(), line.size());
console.log(line.dequeue(), line.dequeue(), line.size());
console.log(line.dequeue(), line.dequeue());

const headLine = new HeadQueue();
headLine.enqueue('Ana');
headLine.enqueue('Ben');
headLine.enqueue('Cy');
headLine.dequeue();
headLine.dequeue();
console.log('size', headLine.size(), 'slots used', headLine.items.length, 'head', headLine.head);
console.log(headLine.front());
```

```output
Ana 3
Ana Ben 1
Cy undefined
size 1 slots used 3 head 2
Cy
```

**Line-by-line explanation.**

1. `enqueue` is `push` in both classes: the back is the end of the array.
2. `ShiftQueue.dequeue` is `shift`: it returns the first item and slides the rest left. On an empty array it gives `undefined`, as the last value on the third output line shows.
3. `HeadQueue.dequeue` returns `items[head]` and moves the number `head`; no item slides. `front` reads `items[head]` and removes nothing, so the first line still shows size 3.
4. After three enqueues and two dequeues, `size` is `3 - 2 = 1`, but the array still has three slots: the two dead slots in front of `head` are the memory price.

### Example 2: A linked queue with a tail pointer

**Problem.** Build `LinkedQueue` with `enqueue`, `dequeue`, `front`, `back`, `size` and `toArray` (front to back), using nodes.

**Plan.** Keep `head`, `tail` and a `count`. `enqueue` attaches a node after the tail, or makes it both head and tail when the queue is empty. `dequeue` moves the head forward and resets the tail when the queue becomes empty.

**Code and verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

class LinkedQueue {
  constructor() {
    this.head = null;
    this.tail = null;
    this.count = 0;
  }

  enqueue(value) {
    const node = new ListNode(value);
    if (this.tail === null) {
      this.head = node;
    } else {
      this.tail.next = node;
    }
    this.tail = node;
    this.count += 1;
  }

  dequeue() {
    if (this.head === null) {
      return undefined;
    }
    const removed = this.head;
    this.head = removed.next;
    if (this.head === null) {
      this.tail = null;
    }
    this.count -= 1;
    return removed.value;
  }

  front() {
    return this.head === null ? undefined : this.head.value;
  }

  back() {
    return this.tail === null ? undefined : this.tail.value;
  }

  size() {
    return this.count;
  }

  toArray() {
    const values = [];
    let current = this.head;
    while (current !== null) {
      values.push(current.value);
      current = current.next;
    }
    return values;
  }
}

const jobs = new LinkedQueue();
jobs.enqueue('report');
jobs.enqueue('photo');
jobs.enqueue('invoice');
console.log(jobs.toArray().join(' < '));
console.log(jobs.front(), jobs.back(), jobs.size());
console.log(jobs.dequeue(), jobs.dequeue(), jobs.dequeue(), jobs.dequeue());
console.log(jobs.tail, jobs.size());
jobs.enqueue('again');
console.log(jobs.toArray().join(' < '), jobs.back());
```

```output
report < photo < invoice
report invoice 3
report photo invoice undefined
null 0
again again
```

**Line-by-line explanation.**

1. In `enqueue`, an empty queue has `tail === null`, so the new node becomes head and tail. Otherwise the old tail's `next` is pointed at the node **first**, and then the tail moves.
2. In `dequeue`, `removed` remembers the old head and `this.head = removed.next` exposes the second node. If that is `null` the queue just became empty, so `tail` is reset too (Mistake 2).
3. The fourth `dequeue` on the third output line finds an empty queue and returns `undefined`. The next line shows `tail` back to `null` and `size` back to `0`.
4. Because the tail was reset, `enqueue('again')` makes a node that is both head and tail.

### Example 3: A circular queue with a fixed capacity

**Problem.** A queue with room for exactly three items. `enqueue` returns `true` when it stores the value and `false` when the queue is full. Show that a freed slot is reused.

**Plan.** Allocate `slots` once. `enqueue` writes to `(head + count) % capacity`; `dequeue` reads `head` and moves it to `(head + 1) % capacity`.

**Code and verified output.**

```js
class CircularQueue {
  constructor(capacity) {
    this.slots = new Array(capacity).fill(undefined);
    this.head = 0;
    this.count = 0;
  }

  isFull() {
    return this.count === this.slots.length;
  }

  isEmpty() {
    return this.count === 0;
  }

  enqueue(value) {
    if (this.isFull()) {
      return false;
    }
    const tailSlot = (this.head + this.count) % this.slots.length;
    this.slots[tailSlot] = value;
    this.count += 1;
    return true;
  }

  dequeue() {
    if (this.isEmpty()) {
      return undefined;
    }
    const value = this.slots[this.head];
    this.slots[this.head] = undefined;
    this.head = (this.head + 1) % this.slots.length;
    this.count -= 1;
    return value;
  }

  front() {
    return this.isEmpty() ? undefined : this.slots[this.head];
  }
}

const ring = new CircularQueue(3);
console.log(ring.enqueue('a'), ring.enqueue('b'), ring.enqueue('c'));
console.log(ring.enqueue('d'));
console.log(ring.dequeue());
console.log(ring.enqueue('d'));
console.log('slots:', ring.slots.join(','), '| head:', ring.head, '| front:', ring.front());
```

```output
true true true
false
a
true
slots: d,b,c | head: 1 | front: b
```

**Line-by-line explanation.**

1. `new Array(capacity).fill(undefined)` makes three empty slots, once. The queue never grows. `isFull` and `isEmpty` use `count`.
2. The fourth `enqueue` finds `count === 3` and returns `false`; nothing changes.
3. `dequeue` returns `a` from slot 0, clears it, and moves `head` to `(0 + 1) % 3 = 1`.
4. The next `enqueue('d')` goes to slot `(1 + 2) % 3 = 0`: the position after the last slot **wrapped** to the start and reused the freed slot. Read from `head` (slot 1), the queue is `b, c, d`, so the front is `b`, although `d` sits in slot 0.

### Example 4: A deque from a doubly linked list

**Problem.** Build `LinkedDeque` with `addFront`, `addBack`, `removeFront`, `removeBack`, `peekFront`, `peekBack` and `size`, and use it first as a queue and then as a stack.

**Plan.** Each node has `prev` and `next`. Every move has two cases (the deque is empty or not) and both `head` and `tail` must stay right. Adding links the new node first, then moves `head` or `tail`. Removing moves it inward and cuts the outgoing link.

**Code and verified output.**

```js
class DequeNode {
  constructor(value) {
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

class LinkedDeque {
  constructor() {
    this.head = null;
    this.tail = null;
    this.count = 0;
  }

  addFront(value) {
    const node = new DequeNode(value);
    node.next = this.head;
    if (this.head === null) {
      this.tail = node;
    } else {
      this.head.prev = node;
    }
    this.head = node;
    this.count += 1;
  }

  addBack(value) {
    const node = new DequeNode(value);
    node.prev = this.tail;
    if (this.tail === null) {
      this.head = node;
    } else {
      this.tail.next = node;
    }
    this.tail = node;
    this.count += 1;
  }

  removeFront() {
    if (this.head === null) {
      return undefined;
    }
    const removed = this.head;
    this.head = removed.next;
    if (this.head === null) {
      this.tail = null;
    } else {
      this.head.prev = null;
    }
    this.count -= 1;
    return removed.value;
  }

  removeBack() {
    if (this.tail === null) {
      return undefined;
    }
    const removed = this.tail;
    this.tail = removed.prev;
    if (this.tail === null) {
      this.head = null;
    } else {
      this.tail.next = null;
    }
    this.count -= 1;
    return removed.value;
  }

  peekFront() {
    return this.head === null ? undefined : this.head.value;
  }

  peekBack() {
    return this.tail === null ? undefined : this.tail.value;
  }

  size() {
    return this.count;
  }
}

const deque = new LinkedDeque();
deque.addBack('B');
deque.addBack('C');
deque.addFront('A');
deque.addBack('D');
console.log(deque.peekFront(), deque.peekBack(), deque.size());
console.log(deque.removeFront());
console.log(deque.removeBack(), deque.removeBack(), deque.removeBack());
console.log(deque.removeBack(), deque.size());
```

```output
A D 4
A
D C B
undefined 0
```

**Line-by-line explanation.**

1. The four adds build `A B C D`.
2. `addFront` points the new node's `next` at the old head, then either sets the tail (empty deque) or points the old head's `prev` back at the new node. `addBack` is the mirror image.
3. `removeFront` works like a queue's `dequeue` (`A`). Three `removeBack` calls work like a stack's `pop` (`D`, `C`, `B`).
4. When a remove empties the deque, **both** ends must be reset: `removeFront` sets `tail = null` and `removeBack` sets `head = null`. The fifth removal gives `undefined`.

### Example 5: A queue from two stacks

**Problem.** Build a queue using only two array stacks (`push` and `pop` only), and count the moves between them.

**Plan.** `enqueue` pushes onto `inbox`. `dequeue` first refills the `outbox` **if it is empty** by popping every item from the inbox and pushing it onto the outbox, then pops the outbox.

**Code and verified output.**

```js
class TwoStackQueue {
  constructor() {
    this.inbox = [];
    this.outbox = [];
    this.moves = 0;
  }

  enqueue(value) {
    this.inbox.push(value);
  }

  refill() {
    if (this.outbox.length === 0) {
      while (this.inbox.length > 0) {
        this.outbox.push(this.inbox.pop());
        this.moves += 1;
      }
    }
  }

  dequeue() {
    this.refill();
    return this.outbox.pop();
  }

  front() {
    this.refill();
    return this.outbox[this.outbox.length - 1];
  }
}

const queue = new TwoStackQueue();
queue.enqueue(1);
queue.enqueue(2);
queue.enqueue(3);
console.log(queue.dequeue(), queue.dequeue());
queue.enqueue(4);
console.log(queue.dequeue(), queue.dequeue(), 'moves:', queue.moves);
console.log(queue.dequeue());
```

```output
1 2
3 4 moves: 4
undefined
```

**Line-by-line explanation.**

1. Three enqueues leave `inbox = [1, 2, 3]`. The first `dequeue` finds the outbox empty, so `refill` moves 3, 2, 1 across (three moves): `outbox = [3, 2, 1]`, with `1` on top. It pops `1`. The second `dequeue` pops `2` with no refill.
2. `enqueue(4)` goes onto the inbox, **not** the outbox, so it cannot jump ahead of `3`.
3. The next `dequeue` finds `3` in the outbox: no refill. The one after that finds the outbox empty and moves `4`.
4. Four items, four moves: each item crossed once. The final `dequeue` returns `undefined`.

## F. Manual dry runs

### Dry run 1: A linked queue, including the reset of the tail

The columns show the chain from front to back, then `head`, `tail` and `count` after each call.

| Step | Call | Chain, front to back | `head` | `tail` | `count` | Returned |
|---|---|---|---|---|---|---|
| 0 | start | (empty) | null | null | 0 | |
| 1 | `enqueue('A')` | A | A | A | 1 | |
| 2 | `enqueue('B')` | A, B | A | B | 2 | |
| 3 | `dequeue()` | B | B | B | 1 | `'A'` |
| 4 | `enqueue('C')` | B, C | B | C | 2 | |
| 5 | `dequeue()` | C | C | C | 1 | `'B'` |
| 6 | `dequeue()` | (empty) | null | **null** | 0 | `'C'` |
| 7 | `dequeue()` | (empty) | null | null | 0 | `undefined` |

At step 1 the single node is both head and tail. At step 6 `head` becomes `null`, which is the signal to reset `tail` as well.

### Dry run 2: A circular queue of capacity 3

`slots` shows the three slots from slot 0 to slot 2 (`-` is empty).

| Step | Call | Slot written or read | `head` | `count` | `slots` | Returned |
|---|---|---|---|---|---|---|
| 0 | start | | 0 | 0 | `- - -` | |
| 1 | `enqueue('a')` | `(0+0)%3 = 0` | 0 | 1 | `a - -` | `true` |
| 2 | `enqueue('b')` | `(0+1)%3 = 1` | 0 | 2 | `a b -` | `true` |
| 3 | `enqueue('c')` | `(0+2)%3 = 2` | 0 | 3 | `a b c` | `true` |
| 4 | `enqueue('d')` | full | 0 | 3 | `a b c` | `false` |
| 5 | `dequeue()` | slot 0, head becomes 1 | 1 | 2 | `- b c` | `'a'` |
| 6 | `dequeue()` | slot 1, head becomes 2 | 2 | 1 | `- - c` | `'b'` |
| 7 | `enqueue('d')` | `(2+1)%3 = 0` (wrapped) | 2 | 2 | `d - c` | `true` |
| 8 | `enqueue('e')` | `(2+2)%3 = 1` (wrapped) | 2 | 3 | `d e c` | `true` |

Reading from `head` (slot 2) for `count` items, wrapping, gives `c, d, e`: the true order of the queue.

### Dry run 3: Hot potato

In hot potato, children in a circle pass a potato, and after a fixed number of passes whoever holds it is out. The queue is the circle: the front holds the potato, and a pass is a rotation (`enqueue(dequeue())`).

```js
class SimpleQueue {
  constructor() {
    this.items = [];
    this.head = 0;
  }

  enqueue(value) {
    this.items.push(value);
  }

  dequeue() {
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }

  size() {
    return this.items.length - this.head;
  }
}

function hotPotato(names, passes) {
  const circle = new SimpleQueue();
  for (const name of names) {
    circle.enqueue(name);
  }
  while (circle.size() > 1) {
    for (let pass = 0; pass < passes; pass += 1) {
      circle.enqueue(circle.dequeue());
    }
    circle.dequeue();
  }
  return circle.dequeue();
}

console.log(hotPotato(['Ana', 'Ben', 'Cy', 'Di'], 2));
```

```output
Ana
```

Trace for `['Ana', 'Ben', 'Cy', 'Di']` and 2 passes. The queue is written front to back.

| Step | Action | Queue |
|---|---|---|
| 0 | start | Ana Ben Cy Di |
| 1 | pass 1: Ana to the back | Ben Cy Di Ana |
| 2 | pass 2: Ben to the back | Cy Di Ana Ben |
| 3 | `Cy` holds the potato: out | Di Ana Ben |
| 4 | two passes | Ben Di Ana |
| 5 | `Ben` is out | Di Ana |
| 6 | two passes (Di, then Ana, go to the back) | Di Ana |
| 7 | `Di` is out | Ana |

One person is left, so `Ana` wins. Only the front and the back of the queue were ever touched.

## G. Common mistakes

### Mistake 1: Relying on `shift` for a big, busy queue

**What you will see.** A queue of a few hundred items feels fine, but one fed hundreds of thousands of items turns slow.

**Why.** In the textbook model, `shift` slides every remaining item, so draining `n` items costs about `n²/2` moves.

**Fix.** Keep a `head` index, or use a linked list or a ring. All three give O(1) `dequeue`.

### Mistake 2: Forgetting to reset `tail` when the queue empties

**What you will see.** After the last item is dequeued, later `enqueue` calls seem to vanish: `toArray()` is empty even though `size()` says 1.

```js
// WRONG: head becomes null, but tail still points at the removed node
class BrokenLinkedQueue {
  dequeue() {
    if (this.head === null) {
      return undefined;
    }
    const removed = this.head;
    this.head = removed.next;
    this.count -= 1;
    return removed.value;
  }
}
```

**Why.** After the last removal `tail` is not `null`, so the next `enqueue` attaches the new node after the old, dead tail, while `head` stays `null`.

**Fix.** After moving `head`, add `if (this.head === null) { this.tail = null; }`.

### Mistake 3: A rotation loop that never ends

**What you will see.** The program hangs while looking through a queue.

```js
// WRONG: every dequeue is followed by an enqueue, so the queue is never empty
while (!queue.isEmpty()) {
  const person = queue.dequeue();
  queue.enqueue(person);
}
```

**Why.** Rotating keeps the size the same, so `isEmpty()` never becomes `true`.

**Fix.** Read `const waiting = queue.size();` **before** the loop, then loop `waiting` times.

### Mistake 4: Confusing full with empty, or forgetting `% capacity`

**What you will see.** A ring that reports `isEmpty()` right after it filled up, or one that works until the first wrap-around and then writes beyond the end or reads `undefined` for an item just added.

**Why.** With only `head` and `tail` indexes, a full ring and an empty ring both have `head === tail`. And `head + 1` or `head + count` can reach the capacity, where no slot exists.

**Fix.** Keep a `count` and test `count === 0` and `count === capacity`. Wrap every forward move: `(head + 1) % capacity` and `(head + count) % capacity`.

### Mistake 5: Refilling the outbox while it still has items

**What you will see.** A two-stack queue that returns items in the wrong order once enqueues and dequeues are mixed.

**Why.** If every `dequeue` pours the inbox onto the outbox, newer items land **on top of** older ones and are served first.

**Fix.** Refill only when `outbox.length === 0`, in `dequeue` and in `front`.

### Mistake 6: Counting before expiring

**What you will see.** A recent-calls counter that counts calls older than the window.

**Why.** The size was read before the old events were removed from the front.

**Fix.** Add the new event at the back, drop everything too old from the front, then return the size. Check the boundary: is an event exactly 3000 ms old still inside? The problem statement decides.

## H. Guided exercises

### Guided exercise 1: Predict the line

Draw the queue after every line, front on the left, then say what the last line prints.

```js
const queue = [];
queue.push('a');
queue.push('b');
queue.push('c');
queue.push(queue.shift());
queue.push('d');
const first = queue.shift();
console.log(queue.join(''), first);
```

<details><summary>Check your answer</summary>

After the three pushes the queue is `a b c`. In `queue.push(queue.shift())` the inner call runs first: `shift` removes `a`, leaving `b c`, and then `a` goes on the back: `b c a`. That is one **rotation**. `push('d')` gives `b c a d`. `first` is `b` and the queue is `c a d`. It prints `cad b`.

</details>

### Guided exercise 2: A window of recent events

A counter keeps the calls that arrived in the last 3000 time units: a call at time `t` is inside the window when `t >= now - 3000`. Calls arrive at times 1, 100, 3001 and 3002. Write the queue after each arrival, and the number the counter answers.

<details><summary>Check your answer</summary>

| Arrival | Oldest allowed (`now - 3000`) | Drop from the front | Queue after | Answer |
|---|---|---|---|---|
| 1 | -2999 | nothing | 1 | 1 |
| 100 | -2900 | nothing | 1, 100 | 2 |
| 3001 | 1 | nothing (1 is allowed) | 1, 100, 3001 | 3 |
| 3002 | 2 | drop 1 (1 < 2) | 100, 3001, 3002 | 3 |

Events arrive in time order, so we stop dropping as soon as the front is recent enough: everything behind it is newer still.

</details>

### Guided exercise 3: Queue, stack or deque?

Name the structure for each: (1) people waiting at a bank counter; (2) the browser's Back button; (3) a chat app that keeps only the 50 newest messages; (4) a playlist where "play next" goes to the front and "add to queue" to the back.

<details><summary>Check your answer</summary>

1. **Queue.** First come, first served.
2. **Stack.** The page left most recently is the first one returned to.
3. **Queue.** New messages join at the back; the oldest leaves from the front.
4. **Deque.** "Play next" adds at the front, "add to queue" adds at the back, and playback removes from the front.

</details>

## I. Practice problems

Time to build and use queues yourself: [open the 50 problems](./problems.md). They move from array and linked queues through circular queues, deques, queues built from stacks and stacks built from queues, to simulations such as hot potato, a printer queue, round robin and a recent-calls counter.

Suggested pacing: **problems 1-10** after sections C to E (draw the line on paper after every operation); **11-20**, then re-read section G; **21-30** after redoing dry runs 2 and 3 by hand; **31-40** slowly, always testing the empty queue and a one-item queue; then one of **41-50** per sitting, opening a solution only when your version passes the examples.

## J. Mastery checklist

- [ ] I can state the FIFO rule and name the five queue operations and what each returns.
- [ ] I can draw a queue after a sequence of enqueues and dequeues, including dequeuing an empty queue.
- [ ] I can explain why `shift` makes an array queue slow and write a queue that uses a head index instead.
- [ ] I can write a linked queue with a head and a tail, and say which line resets the tail.
- [ ] I can write a circular queue using `count` and `%`, and say what `isFull` and `isEmpty` test.
- [ ] I can write a deque with both-end operations and say which structures make every move O(1).
- [ ] I can build a queue from two stacks, and a stack from queues, and say which operations cost O(n).
- [ ] I can recognise the three patterns (serve in order, take turns, window of recent items) and simulate a waiting line such as hot potato.

## K. Revision

### Recap

A queue stores items so that the first one added is the first one removed (FIFO). Its operations can all be O(1): an array with `shift` slides every item on `dequeue`, but a head index, a linked list with a tail pointer, or a circular array avoid that. A deque opens both ends and suits a doubly linked list or a ring. Two stacks make a queue, one queue makes a stack, and queues model waiting lines, turns and windows of recent events.

### Rules to remember

- FIFO: join at the back, leave from the front. Check `isEmpty()` before you dequeue.
- `shift` slides everything: use a head index, a linked list with a tail, or a ring.
- Linked queue: when the queue empties, reset `tail` too. Circular queue: keep `count` and wrap with `%`.
- Rotation is `enqueue(dequeue())`; to visit everyone, rotate `size()` times, with `size()` read first.
- Two-stack queue: refill the outbox only when it is empty.
- Window of recent items: add at the back, expire from the front, then read the size.

### Self-test

1. What does FIFO stand for, and what does it mean for `dequeue`?

<details><summary>Answer</summary>

**F**irst **I**n, **F**irst **O**ut. `dequeue` returns the item that has waited longest.

</details>

2. Why is `array.shift()` a poor way to dequeue from a very large queue, and what are two ways around it?

<details><summary>Answer</summary>

In the textbook model it slides every remaining item one place left, so each dequeue is O(n). Keep a `head` index so nothing slides, or store the queue in a linked list with a head and a tail (or in a circular array).

</details>

3. In a linked queue, which pointer must you update when the last item is dequeued, besides `head`?

<details><summary>Answer</summary>

`tail`. When `head` becomes `null` the queue is empty, so `tail` must become `null` too. Otherwise the next `enqueue` attaches to a node that is no longer in the queue.

</details>

4. In a circular queue of capacity 5 with `head` 3 and `count` 4, which slot gets the next `enqueue`, and what is `head` after the next `dequeue`?

<details><summary>Answer</summary>

The next enqueue slot is `(3 + 4) % 5 = 2`. After a dequeue the head is `(3 + 1) % 5 = 4`.

</details>

5. Why does the two-stack queue refill its outbox only when it is empty?

<details><summary>Answer</summary>

The outbox holds the oldest items with the oldest on top. Pouring the inbox on top of them would put newer items above older ones and break FIFO.

</details>

**Previous:** [Stacks](../04-stacks/lesson.md) · **Next:** [Hashing, Hash Tables and Sets](../06-hash-tables-and-sets/lesson.md)
