# Queues and Deques: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Stacks](../04-stacks/lesson.md) and everything before it. Read the [Queues and Deques lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Build a queue from an array (with `shift`, and with a head index), from a linked list with a tail pointer, and from a circular array, and say what each operation costs.
- Use `enqueue`, `dequeue`, `front`, `isEmpty` and `size` correctly, including on an empty queue.
- Build a deque with both-end operations (array, two indexes, doubly linked list, circular array).
- Build a queue from two stacks and a stack from queues, and count the work they do.
- Simulate waiting lines: hot potato, a printer, tickets, round robin, a single teller, students and sandwiches.
- Keep a window of recent items (recent calls, moving average, first unique character) by expiring from the front.
- Spot when a problem wants a queue: oldest first, take turns, or only the recent items.

## The concept in brief

A **queue** holds items so that the one added **first** is the one removed **first** (FIFO). New items join at the **back** and leave from the **front**.

```text
enqueue(x)  add x at the back           dequeue()  remove the front item and return it
front()     look at the front item      isEmpty()  is the queue empty?
size()      how many items              (dequeue and front on an empty queue give undefined)
```

A **deque** (double-ended queue) adds and removes at both ends: `addFront`, `addBack`, `removeFront`, `removeBack`, `peekFront`, `peekBack`. A queue answers one question well: "who has been waiting **longest**?" That is why it appears wherever things are handled in arrival order, take turns, or are measured over a recent window.

## Syntax and important rules

```text
queueOf([1, 2, 3])     a queue built by enqueuing 1, then 2, then 3: so 1 is at the FRONT
queue.toArray()        the items from the FRONT to the back: [1, 2, 3]
deque.toArray()        the items from the front to the back
dequeue() / front()    return undefined when empty, unless a problem says to throw an error
```

1. **Join at the back, leave from the front.** Never the other end, or you have built a stack.
2. **Check `isEmpty()` before you rely on a `dequeue()` or `front()`.**
3. **`shift` slides every item.** It is fine in the first problems, but the later ones ask for O(1) dequeues.
4. **Rotating is `enqueue(dequeue())`.** The size stays the same, so a loop that waits for `isEmpty()` never ends. Count the turns.
5. **Linked queue:** link the old tail to the new node first, and reset `tail` to `null` when the last item leaves.
6. **Circular queue:** keep `count`, wrap indexes with `%`.
7. **Windows:** add the new event, expire the old ones from the front, then read the size.
8. **Forbidden shortcuts.** Where a problem is about building a queue, a deque or a stack from something else, use only what the problem allows (for example, only two stacks), not a ready-made one.

## Worked examples

### Worked Example 1: Reverse a queue

**Restate the task.** Reverse the order of the items in a queue, in place: afterwards the front must be what used to be the back. An empty queue stays empty.

**Solve it by hand first.** A queue gives items back oldest first, which is the order we do **not** want. A stack gives them back newest first. So take every item out of the queue and put it on a stack, then take every item off the stack and put it back into the queue. For `1 2 3 4` (front first): dequeuing gives 1, 2, 3, 4, so the stack holds `1 2 3 4` with `4` on top. Popping gives 4, 3, 2, 1, and enqueuing them in that order rebuilds the queue as `4 3 2 1`. Two transfers reverse the order twice over, which is why this works.

**Pseudocode.**

```text
holder = new empty stack
while queue is not empty: push (dequeue from queue) onto holder
while holder is not empty: enqueue (pop from holder) into queue
```

**Code, with its verified output.**

```js
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  isEmpty() { return this.head === this.items.length; }
  toArray() { return this.items.slice(this.head); }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function reverseQueue(queue) {
  const holder = []; // an array used as a stack: push and pop only
  while (!queue.isEmpty()) {
    holder.push(queue.dequeue());
  }
  while (holder.length > 0) {
    queue.enqueue(holder.pop());
  }
}

const line = queueOf([1, 2, 3, 4]);
reverseQueue(line);
console.log(line.toArray().join(' '));
const empty = queueOf([]);
reverseQueue(empty);
console.log(empty.toArray().length);
```

```output
4 3 2 1
0
```

**Test.** The first line shows the reversed order (`4` is now at the front). The second is the empty queue. **Cost.** Every item is moved twice: O(n) time, and the stack takes O(n) auxiliary space.

### Worked Example 2: Rotate a queue

**Restate the task.** Move the front item to the back, `turns` times, and leave the queue in that new state. This is the basic move of every "take turns" simulation.

**Solve it by hand first.** One rotation takes the front person and sends them to the back: `1 2 3 4 5` becomes `2 3 4 5 1`. Two rotations give `3 4 5 1 2`. After exactly `size` rotations everyone is back where they started, so `7` rotations of a five-item queue equal `7 % 5 = 2` rotations. Doing only `turns % size` rotations saves work, but it needs one care: the size of an empty queue is `0`, and `x % 0` is `NaN`, so the empty queue must be handled first.

**Pseudocode.**

```text
if the queue is empty: return
repeat (turns % size) times: enqueue (dequeue)
```

**Code, with its verified output.**

```js
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  size() { return this.items.length - this.head; }
  toArray() { return this.items.slice(this.head); }
}

function rotateQueue(queue, turns) {
  if (queue.size() === 0) {
    return;
  }
  const effectiveTurns = turns % queue.size();
  for (let turn = 0; turn < effectiveTurns; turn += 1) {
    queue.enqueue(queue.dequeue());
  }
}

const people = new Queue();
for (const name of ['A', 'B', 'C', 'D', 'E']) {
  people.enqueue(name);
}
rotateQueue(people, 2);
console.log(people.toArray().join(' '));
rotateQueue(people, 7);
console.log(people.toArray().join(' '));
rotateQueue(new Queue(), 3);
console.log('empty queue is fine');
```

```output
C D E A B
E A B C D
empty queue is fine
```

**Test.** Two rotations give `C D E A B`. Seven more rotations equal two more (`7 % 5`), which gives `E A B C D`. The empty queue does nothing. **Cost.** At most `size - 1` rotations, each O(1): O(n) time and O(1) auxiliary space.

## How to use this file

1. **Set up once.** Create a practice file and paste the **Queue kit** at the top. Problems that say "uses the Queue kit" call it. Problems about writing a class tell you which class to write. The kit is an array-based queue whose `dequeue` moves a `head` number instead of sliding items, plus `toArray()` for tests and the helper `queueOf`.

   ```js
   const assert = require('node:assert/strict');

   // Array-based queue: the FRONT is items[head], the BACK is the end of the array.
   class Queue {
     constructor() {
       this.items = [];
       this.head = 0; // dequeue moves this number forward instead of sliding the items
     }

     enqueue(value) {
       this.items.push(value);
     }

     dequeue() {
       if (this.head === this.items.length) {
         return undefined; // empty
       }
       const value = this.items[this.head];
       this.head += 1;
       return value;
     }

     front() {
       return this.items[this.head]; // undefined when empty
     }

     isEmpty() {
       return this.head === this.items.length;
     }

     size() {
       return this.items.length - this.head;
     }

     // For tests: the items from the front to the back, the order dequeue would return them.
     toArray() {
       const frontFirst = [];
       for (let index = this.head; index < this.items.length; index += 1) {
         frontFirst.push(this.items[index]);
       }
       return frontFirst;
     }
   }

   // Test helper: enqueues the values left to right, so the FIRST value is at the front.
   function queueOf(values) {
     const queue = new Queue();
     for (const value of values) {
       queue.enqueue(value);
     }
     return queue;
   }
   ```

2. **The Deque kit.** Problems that say "uses the Deque kit" call this simple array-based deque. It is correct but slow at the front (`unshift` and `shift` slide every item); Problems 40 to 42 build faster ones.

   ```js
   // Array-based deque: the FRONT is items[0], the BACK is the end of the array.
   class Deque {
     constructor() {
       this.items = [];
     }

     addFront(value) {
       this.items.unshift(value);
     }

     addBack(value) {
       this.items.push(value);
     }

     removeFront() {
       return this.items.shift(); // undefined when empty
     }

     removeBack() {
       return this.items.pop(); // undefined when empty
     }

     peekFront() {
       return this.items[0];
     }

     peekBack() {
       return this.items[this.items.length - 1];
     }

     isEmpty() {
       return this.items.length === 0;
     }

     size() {
       return this.items.length;
     }

     toArray() {
       return this.items.slice(); // front to back
     }
   }
   ```

3. **Reading the notation.** `queueOf([1, 2, 3])` has `1` at the front, and `toArray()` gives `[1, 2, 3]`. In examples, "queue `[1, 2, 3]`" always means **front first**. When a problem asks for a queue as output, compare `result.toArray()` with the expected array.
4. **Draw it.** Draw the line after every operation of the example. Most bugs show up on paper first.
5. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
6. **Test the edges yourself:** empty queue, one item, a dequeue on an empty queue, a queue that fills up and empties again.
7. **Compare with the solution** only after your version passes. In the solutions the kits are pasted in a compact one-line-per-method layout so that each block runs on its own.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add variations and reasoning). Problems 21-30 are Basic. Problems 31-40 are Intermediate. Problems 41-50 are Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Start an Array Queue | Beginner | `class`, `enqueue`, `size`, `isEmpty` |
| 2 | Look at the Front | Beginner | reading index 0 without removing |
| 3 | Dequeue From the Front | Beginner | `shift`, the empty queue |
| 4 | Replay the Line | Beginner | running enqueue and dequeue commands |
| 5 | Queue Order Versus Stack Order | Beginner | FIFO against LIFO |
| 6 | Start a Linked Queue | Beginner | head, tail and count; the first node |
| 7 | Linked Queue: Front, Back and Dequeue | Beginner | moving the head, emptying the queue |
| 8 | Show the Line Front to Back | Beginner | walking a linked queue without changing it |
| 9 | Throw on an Empty Dequeue | Beginner | underflow as an error |
| 10 | Serve the First K | Beginner | dequeuing in a loop with a guard |
| 11 | Answers to Each Command | Beginner | reading return values of operations |
| 12 | Head-Index Queue | Beginner | dequeue without sliding |
| 13 | Find a Place in Line | Beginner | scanning by rotating exactly `size` times |
| 14 | Fix the Forgotten Back | Beginner | resetting `tail` when the queue empties |
| 15 | Alternate the Lines | Beginner | using the fronts of two queues |
| 16 | Move a Stack Into a Queue | Beginner | which order a transfer produces |
| 17 | Start a Deque | Beginner | adding and removing at both ends |
| 18 | Deque Peeks and Removes | Beginner | looking at both ends, empty answers |
| 19 | Palindrome With a Deque | Beginner | comparing the two ends |
| 20 | Fix the Wrong End | Beginner | choosing the correct end for each move |
| 21 | Circular Queue: Enqueue Until Full | Basic | `count`, `%`, refusing when full |
| 22 | Circular Queue: Dequeue and Wrap | Basic | reusing freed slots after wrap-around |
| 23 | Hot Potato | Basic | rotation and elimination |
| 24 | Printer Queue | Basic | submit, print and cancel commands |
| 25 | Recent Calls Counter | Basic | a time window with expiry from the front |
| 26 | Moving Average of the Last K | Basic | a count window with a running sum |
| 27 | Generate Binary Numbers | Basic | a queue that feeds itself |
| 28 | Merge Two Sorted Queues | Basic | comparing the two fronts |
| 29 | Take Turns | Basic | a queue of queues |
| 30 | Greedy Card Game | Basic | a deque played from both ends |
| 31 | Compact the Head-Index Queue | Intermediate | reclaiming dead slots |
| 32 | Queue From Two Stacks | Intermediate | inbox, outbox and when to refill |
| 33 | Count the Transfers | Intermediate | amortized cost of two stacks |
| 34 | Stack From One Queue | Intermediate | rotating after each push |
| 35 | Stack From Two Queues | Intermediate | a costly pop with a cheap push |
| 36 | Reverse the First K | Intermediate | a stack plus rotation |
| 37 | First Unique Character in a Stream | Intermediate | a queue of candidates with lazy removal |
| 38 | Time Needed to Buy Tickets | Intermediate | a take-turns simulation |
| 39 | Round Robin Scheduler | Intermediate | time slices and finish times |
| 40 | Deque With Two Indexes | Intermediate | O(1) at both ends without a list |
| 41 | Linked Deque | Medium | a doubly linked list with two ends |
| 42 | Circular Deque | Medium | a fixed ring open at both ends |
| 43 | Resizing Circular Queue | Medium | doubling capacity and unrolling the ring |
| 44 | Students and Sandwiches | Medium | a queue against a stack, with a stop rule |
| 45 | Reveal Cards in Increasing Order | Medium | simulating with a queue of positions |
| 46 | Senate Voting | Medium | two queues and a turn counter |
| 47 | Single Teller: Waiting Times | Medium | arrival times and idle gaps |
| 48 | Interleave the Halves of a Queue | Medium | queue-only rearrangement |
| 49 | Bounded Undo History | Medium | a deque that drops from the old end |
| 50 | Design a Music Player Queue | Medium | one deque and one stack as a design |

## Problems

### Problem 01: Start an Array Queue

- **Difficulty:** Beginner
- **Concepts:** `class`, `constructor`, `this.items`, `push`, `size`, `isEmpty`
- **Problem description:** Begin your own queue class. `ArrayQueue` keeps its items in an array called `items`. The **front** of the queue is the **start** of the array (index 0) and the **back** is the **end**. Write the constructor (an empty array), `enqueue(value)` (join at the back), `size()` (how many items) and `isEmpty()` (is nothing stored?).
- **Input:** `enqueue` receives any value. The other methods take nothing.
- **Output:** `enqueue` returns nothing, `size()` returns a whole number, `isEmpty()` returns `true` or `false`.
- **Constraints:** Use an array and only `push` on it. Every `new ArrayQueue()` must have its own `items`.
- **Example:**

  ```text
  const line = new ArrayQueue();
  line.isEmpty()  -> true       line.size() -> 0
  line.enqueue('a');  line.enqueue('b');
  line.size()     -> 2          line.isEmpty() -> false     line.items -> ['a', 'b']
  ```

- **Explanation:** A new queue has nothing in it. After two enqueues it holds two items, and `'a'` (the older) is at index 0, the front.
- **Hints:**
  - **Hint 1:** The constructor must create the storage. What type of value will `this.items` be?
  - **Hint 2:** The array's own `push` adds at the end, and its `length` counts the items.
  - **Hint 3:** `enqueue`: append the value to `items`. `size`: return the length of `items`. `isEmpty`: compare that length with `0`.
- **Starter code:**

  ```js
  class ArrayQueue {
    constructor() {
      // TODO: create this.items as an empty array (the front is items[0])
    }

    enqueue(value) {
      // TODO: put value at the back of the queue
    }

    size() {
      // TODO: return how many items are stored
    }

    isEmpty() {
      // TODO: return true when nothing is stored
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Look at the Front

- **Difficulty:** Beginner
- **Concepts:** the front is index 0, reading without removing
- **Problem description:** `front()` shows the item that would leave next, **without removing it**, like glancing at the first person in the line. Add it to the queue class. An empty queue has no front, so `front()` returns `undefined` there.
- **Input:** `front()` takes nothing.
- **Output:** The front value, or `undefined` for an empty queue. The queue must be unchanged afterwards.
- **Constraints:** Stored values may be `0`, `''` or `false`. Those are real items and must be returned as they are.
- **Example:**

  ```text
  const line = new ArrayQueue();
  line.enqueue('a'); line.enqueue('b'); line.enqueue('c');
  line.front()                 -> 'a'      (line.size() is still 3)
  new ArrayQueue().front()     -> undefined
  ```

- **Explanation:** `'a'` joined first, so it is at the front. Looking at it removes nothing, so the size stays `3`. A brand-new queue has no front.
- **Hints:**
  - **Hint 1:** In which slot of the array is the person who has waited longest?
  - **Hint 2:** Index 0. An empty array has no index 0, so decide what to answer in that case.
  - **Hint 3:** If the queue is empty, return `undefined`. Otherwise return the item at index 0 and change nothing.
- **Starter code:**

  ```js
  class ArrayQueue {
    constructor() {
      this.items = [];
    }

    enqueue(value) {
      this.items.push(value);
    }

    size() {
      return this.items.length;
    }

    front() {
      // TODO: return the front item without removing it (undefined when empty)
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Dequeue From the Front

- **Difficulty:** Beginner
- **Concepts:** removing and returning the front, `shift`, the empty queue
- **Problem description:** `dequeue()` serves the front person: it removes the front item **and gives it back**. Unlike `front`, the queue gets one item shorter. Dequeuing an empty queue must not crash: it returns `undefined` and changes nothing. Use the array method `shift`, which removes the first item (every other item then slides one place left, which is why later problems look for faster designs).
- **Input:** `dequeue()` takes nothing.
- **Output:** The removed value, or `undefined` for an empty queue.
- **Constraints:** The front is index 0.
- **Example:**

  ```text
  const line = new ArrayQueue();
  line.enqueue(1); line.enqueue(2); line.enqueue(3);
  line.dequeue() -> 1     line.dequeue() -> 2     line.size() -> 1
  line.dequeue() -> 3     line.dequeue() -> undefined
  ```

- **Explanation:** Items leave in the order of arrival: 1, then 2, then 3. The fourth call finds nothing and answers `undefined`.
- **Hints:**
  - **Hint 1:** Which array method removes the first item and hands it back?
  - **Hint 2:** That method already answers `undefined` for an empty array, but write the empty check anyway so the rule is visible.
  - **Hint 3:** If empty, return `undefined`. Otherwise remove the first item of `items` and return it.
- **Starter code:**

  ```js
  class ArrayQueue {
    constructor() {
      this.items = [];
    }

    enqueue(value) {
      this.items.push(value);
    }

    front() {
      return this.items[0];
    }

    size() {
      return this.items.length;
    }

    dequeue() {
      // TODO: remove and return the front item (undefined when empty)
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Replay the Line

- **Difficulty:** Beginner
- **Concepts:** using a queue through its operations, reading a command list
- **Problem description:** A log recorded what someone did to a queue. Each command is an array: `['enqueue', value]` adds `value` at the back, and `['dequeue']` removes the front item. Replay the log on a new queue and return what is left, **from the front to the back**. A `dequeue` on an empty queue does nothing.
- **Input:** `commands`: an array of commands, each `['enqueue', value]` or `['dequeue']`.
- **Output:** An array of the remaining items, front first.
- **Constraints:** `0 <= commands.length <= 1000`. Uses the Queue kit.
- **Example:**

  ```text
  Input:  replayLine([['enqueue', 'a'], ['enqueue', 'b'], ['dequeue'], ['enqueue', 'c']])
  Output: ['b', 'c']
  Input:  replayLine([['dequeue'], ['enqueue', 5]])
  Output: [5]
  ```

- **Explanation:** `a` and `b` join, then `a` (the front) leaves, then `c` joins behind `b`. In the second example the first `dequeue` finds an empty queue and is ignored.
- **Hints:**
  - **Hint 1:** The first item of each command, `command[0]`, names the operation.
  - **Hint 2:** Create one `Queue`, loop over the commands, and call `enqueue` or `dequeue` on it.
  - **Hint 3:** For each command: if it is `'enqueue'`, enqueue `command[1]`; if it is `'dequeue'`, dequeue. At the end return `queue.toArray()`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function replayLine(commands) {
    // TODO: apply every command to a new Queue, then return its items from the front to the back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Queue Order Versus Stack Order

- **Difficulty:** Beginner
- **Concepts:** FIFO against LIFO, draining a structure
- **Problem description:** Put the same values into a queue and into a stack (an array used with `push` and `pop` only), then take everything out of each and record the order. A queue gives items back in the order they went in; a stack gives them back reversed. Return both orders so you can see the difference.
- **Input:** `values`: an array of any values.
- **Output:** An array of two arrays: `[queueOrder, stackOrder]`.
- **Constraints:** `0 <= values.length <= 1000`. Use the Queue kit for the queue. Do not call `reverse`: let the structures do the ordering.
- **Example:**

  ```text
  Input:  drainBoth([1, 2, 3])
  Output: [[1, 2, 3], [3, 2, 1]]
  Input:  drainBoth([])
  Output: [[], []]
  ```

- **Explanation:** The queue serves 1 first because it arrived first. The stack serves 3 first because it arrived last. An empty input gives two empty orders.
- **Hints:**
  - **Hint 1:** You need two structures and two result arrays.
  - **Hint 2:** Load both structures with every value, then drain each one with its own `while` loop.
  - **Hint 3:** `queue = queueOf(values)`; `stack = []` and push each value. Then `while queue not empty: queueOrder gets dequeue()`; `while stack not empty: stackOrder gets pop()`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function drainBoth(values) {
    // TODO: return [queueOrder, stackOrder]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Start a Linked Queue

- **Difficulty:** Beginner
- **Concepts:** nodes, head as the front, tail as the back, `count`, the first node
- **Problem description:** Build a queue out of nodes instead of an array. `LinkedQueue` keeps `head` (the **front** node, `null` when empty), `tail` (the **back** node, `null` when empty) and a `count`. `enqueue(value)` creates a node and attaches it **after the tail**, then makes it the new tail. When the queue is empty, the new node is both head and tail. Also write `size()` and `isEmpty()`.
- **Input:** `enqueue` receives any value.
- **Output:** `enqueue` returns nothing, `size()` a whole number, `isEmpty()` a boolean.
- **Constraints:** No arrays. `ListNode` is given. Update `count` on every enqueue.
- **Example:**

  ```text
  const line = new LinkedQueue();
  line.enqueue('a'); line.enqueue('b'); line.enqueue('c');
  line.head.value             -> 'a'     (the oldest item is the head)
  line.head.next.value        -> 'b'
  line.tail.value             -> 'c'     (the newest item is the tail)
  line.size() -> 3     line.isEmpty() -> false
  ```

- **Explanation:** Each enqueue hangs a new node behind the old tail, so the chain reads oldest to newest: `a -> b -> c -> null`. The head is the front, the tail is the back.
- **Hints:**
  - **Hint 1:** Where in a linked list can you add a node quickly if you remember a pointer to the last node?
  - **Hint 2:** Two cases: an empty queue (`tail` is `null`) and a queue that already has items.
  - **Hint 3:** Create the node. If `tail` is `null`: `head = node`. Otherwise `tail.next = node`. Then `tail = node` and `count = count + 1`.
- **Starter code:**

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
      // TODO: add a node at the back; handle the empty queue separately
    }

    size() {
      // TODO: return how many items are stored
    }

    isEmpty() {
      // TODO: return true when nothing is stored
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Linked Queue: Front, Back and Dequeue

- **Difficulty:** Beginner
- **Concepts:** moving the head, emptying the queue, resetting the tail
- **Problem description:** Finish the linked queue. `front()` returns the head's value and `back()` the tail's value, both `undefined` when empty. `dequeue()` removes the head node and returns its value: move `head` to the second node and lower `count`. When that leaves the queue empty, `tail` must be reset to `null` too. Dequeuing an empty queue returns `undefined`.
- **Input:** None for any of the three methods.
- **Output:** The front value, the back value, or the removed value (`undefined` for an empty queue).
- **Constraints:** No arrays. A queue must work again after being emptied.
- **Example:**

  ```text
  const line = new LinkedQueue();
  line.enqueue(1); line.enqueue(2);
  line.front() -> 1    line.back() -> 2
  line.dequeue() -> 1  line.dequeue() -> 2  line.dequeue() -> undefined
  line.tail -> null    line.size() -> 0
  line.enqueue(9);  line.front() -> 9   line.back() -> 9
  ```

- **Explanation:** After both items leave, the queue is empty, so `head` **and** `tail` are `null`. The next enqueue then starts a fresh chain, and the single node is both the front and the back.
- **Hints:**
  - **Hint 1:** Save the head node before you move the head, so you can still return its value.
  - **Hint 2:** After `head = removed.next`, ask whether `head` is `null`.
  - **Hint 3:** If `head` is `null`: return `undefined`. Otherwise `removed = head`; `head = removed.next`; if `head` is now `null`, set `tail = null`; `count = count - 1`; return `removed.value`.
- **Starter code:**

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

    front() {
      // TODO: return the front value, or undefined when empty
    }

    back() {
      // TODO: return the back value, or undefined when empty
    }

    dequeue() {
      // TODO: remove and return the front value; reset tail when the queue becomes empty
    }

    size() {
      return this.count;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Show the Line Front to Back

- **Difficulty:** Beginner
- **Concepts:** walking a linked queue without changing it, `join`
- **Problem description:** Write `lineToString(queue)` for a linked queue (the one from Problems 6 and 7). It returns the values from the front to the back, separated by `' -> '`, such as `'a -> b -> c'`. An empty queue gives `'(empty)'`. The queue must be unchanged afterwards, so walk the nodes yourself and do not dequeue anything.
- **Input:** `queue`: a `LinkedQueue` with the fields `head`, `tail` and `count`; each node has `value` and `next`.
- **Output:** A string.
- **Constraints:** Values may be numbers or strings. Do not call `dequeue`.
- **Example:**

  ```text
  Input:  line with a, b, c enqueued in that order     Output: 'a -> b -> c'
  Input:  line with only the number 7                  Output: '7'
  Input:  an empty line                                Output: '(empty)'
  ```

- **Explanation:** Start at the head and follow `next` until you reach `null`. Collect each value on the way and join them. The head is the front, so the string starts with the oldest item.
- **Hints:**
  - **Hint 1:** The same loop that walks any linked list works here.
  - **Hint 2:** Keep a `current` node, starting at `queue.head`, and advance it with `current.next`.
  - **Hint 3:** If `head` is `null` return `'(empty)'`. Otherwise `parts = []`; `current = head`; while `current` is not `null`: add `String(current.value)` to `parts`, `current = current.next`. Return `parts.join(' -> ')`.
- **Starter code:**

  ```js
  // A LinkedQueue from Problems 6 and 7 is assumed (fields: head, tail, count; nodes: value, next).
  function lineToString(queue) {
    // TODO: walk from queue.head to the end and return the values joined with ' -> '
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Throw on an Empty Dequeue

- **Difficulty:** Beginner
- **Concepts:** underflow as an error, `throw`, `new Error`
- **Problem description:** Sometimes silently returning `undefined` hides a bug, so a stricter queue **throws** when you ask for something that is not there. Write `StrictQueue`. `dequeue()` and `front()` throw `new Error('queue is empty')` when the queue has no items; otherwise they behave as usual. `isEmpty()` lets callers check first.
- **Input:** None for `dequeue`, `front` and `isEmpty`.
- **Output:** The removed or front value, `true` or `false` for `isEmpty`, or a thrown error.
- **Constraints:** The error message must be exactly `queue is empty`. Use an array and `shift`.
- **Example:**

  ```text
  const line = new StrictQueue();
  line.enqueue('a');
  line.front() -> 'a'      line.dequeue() -> 'a'
  line.dequeue()           -> throws Error: queue is empty
  line.front()             -> throws Error: queue is empty
  ```

- **Explanation:** The first dequeue works because one item is waiting. The queue is then empty, so both later calls throw instead of returning `undefined`.
- **Hints:**
  - **Hint 1:** Where in each method must the emptiness check go?
  - **Hint 2:** It must run **before** you touch the array, and `throw` stops the method at once.
  - **Hint 3:** `dequeue`: `if isEmpty() throw new Error('queue is empty')`, then return the shifted item. `front`: same guard, then return `items[0]`.
- **Starter code:**

  ```js
  class StrictQueue {
    constructor() {
      this.items = [];
    }

    enqueue(value) {
      this.items.push(value);
    }

    isEmpty() {
      return this.items.length === 0;
    }

    dequeue() {
      // TODO: throw new Error('queue is empty') when empty, otherwise remove and return the front item
    }

    front() {
      // TODO: throw new Error('queue is empty') when empty, otherwise return the front item
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Serve the First K

- **Difficulty:** Beginner
- **Concepts:** dequeuing in a loop, a guard on two conditions
- **Problem description:** A clerk will serve at most `k` customers before a break. Write `serveFirst(queue, k)`: dequeue up to `k` customers from the front and return them in the order they were served. If fewer than `k` are waiting, serve everyone and stop. Customers not served stay in the queue.
- **Input:** `queue`: a Queue kit queue; `k`: a whole number.
- **Output:** An array of the served items, in service order.
- **Constraints:** `0 <= k <= 1000`. Uses the Queue kit. Never dequeue from an empty queue.
- **Example:**

  ```text
  Input:  serveFirst(queueOf(['a', 'b', 'c', 'd']), 2)    Output: ['a', 'b']   (the queue now holds c, d)
  Input:  serveFirst(queueOf(['x']), 5)                   Output: ['x']        (the queue is empty)
  Input:  serveFirst(queueOf(['p', 'q']), 0)              Output: []
  ```

- **Explanation:** The first call stops after two customers because that is the limit. The second stops because the queue ran out. With `k = 0` nobody is served.
- **Hints:**
  - **Hint 1:** The loop has two reasons to stop. What are they?
  - **Hint 2:** Count how many you have served so far, and also ask whether the queue is empty.
  - **Hint 3:** `served = []`; while `served.length < k` and the queue is not empty: add `queue.dequeue()` to `served`. Return `served`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function serveFirst(queue, k) {
    // TODO: dequeue up to k items and return them in the order served
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Answers to Each Command

- **Difficulty:** Beginner
- **Concepts:** return values of `dequeue`, `front` and `size`, reading a command list
- **Problem description:** Some queue operations **answer** something and some do not. Replay a list of commands on a new queue and collect the answers of the commands that produce one. `['enqueue', value]` produces no answer. `['dequeue']` answers with the removed item (or `undefined` when the queue is empty). `['front']` answers with the front item without removing it (`undefined` when empty). `['size']` answers with the number of items.
- **Input:** `commands`: an array of commands of the four kinds above.
- **Output:** An array with one answer for every `dequeue`, `front` and `size` command, in order.
- **Constraints:** `0 <= commands.length <= 1000`. Uses the Queue kit.
- **Example:**

  ```text
  Input:  answersFor([['enqueue', 'a'], ['enqueue', 'b'], ['front'], ['dequeue'], ['size'], ['dequeue'], ['dequeue']])
  Output: ['a', 'a', 1, 'b', undefined]
  Input:  answersFor([['dequeue']])
  Output: [undefined]
  ```

- **Explanation:** After two enqueues, `front` answers `'a'` and keeps it. `dequeue` answers `'a'` and removes it, so `size` answers `1`. The next dequeue answers `'b'`. The last finds an empty queue and answers `undefined`.
- **Hints:**
  - **Hint 1:** Only some commands add something to the answer list.
  - **Hint 2:** Keep one queue and one `answers` array. Decide by `command[0]` what to call and whether to record the result.
  - **Hint 3:** `enqueue`: call it and record nothing. `dequeue`, `front`, `size`: call the matching method and push its result onto `answers`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function answersFor(commands) {
    // TODO: run the commands on a new Queue and return the answers in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Head-Index Queue

- **Difficulty:** Beginner
- **Concepts:** dequeue without sliding, a `head` index, dead slots
- **Problem description:** `shift` slides every remaining item, which is slow for big queues. Write `HeadIndexQueue`, which keeps the items in an array but never removes anything from the front. A number `head` is the index of the front item. `dequeue()` returns `items[head]` and adds one to `head`. `front()` returns `items[head]`. `size()` is the array length minus `head`, and `isEmpty()` asks whether `head` has caught up with the array length. Dequeuing an empty queue returns `undefined` and must **not** move `head`.
- **Input:** `enqueue` receives any value; the other methods take nothing.
- **Output:** Values as for any queue; `size()` is a whole number, `isEmpty()` a boolean.
- **Constraints:** No `shift` and no `splice`. The array keeps the dequeued items (a later problem cleans them up).
- **Example:**

  ```text
  const line = new HeadIndexQueue();
  line.enqueue('a'); line.enqueue('b'); line.enqueue('c');
  line.dequeue() -> 'a'     line.dequeue() -> 'b'
  line.front()   -> 'c'     line.size() -> 1
  line.items.length -> 3    line.head -> 2
  ```

- **Explanation:** Two items left the queue, but nothing was removed from the array: `head` simply moved from 0 to 2, so the front is now `items[2]`, which is `'c'`.
- **Hints:**
  - **Hint 1:** The front is no longer index 0. Which variable tells you where it is?
  - **Hint 2:** An empty queue is one where `head` is equal to `items.length`. Never read or move past that.
  - **Hint 3:** `dequeue`: if empty return `undefined`; `value = items[head]`; `head = head + 1`; return `value`. `size = items.length - head`.
- **Starter code:**

  ```js
  class HeadIndexQueue {
    constructor() {
      this.items = [];
      this.head = 0;
    }

    enqueue(value) {
      this.items.push(value);
    }

    dequeue() {
      // TODO: return items[head] and move head forward; undefined (and no move) when empty
    }

    front() {
      // TODO: return the front item without removing it (undefined when empty)
    }

    size() {
      // TODO: items.length minus head
    }

    isEmpty() {
      // TODO: true when head has caught up with items.length
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Find a Place in Line

- **Difficulty:** Beginner
- **Concepts:** looking at every item without losing the queue, rotating exactly `size` times
- **Problem description:** A queue lets you see only its front. To find out where a person stands, take each person from the front, note whether it is the one you want, and put them back at the **back**. Do this exactly once per person: after `size` turns everyone is back in the original order. Write `placeInLine(queue, name)` returning the 1-based position of the first person equal to `name`, or `-1` when absent. The queue must end up unchanged.
- **Input:** `queue`: a Queue kit queue; `name`: a value to look for.
- **Output:** A position from `1` upwards, or `-1`.
- **Constraints:** Use only `dequeue`, `enqueue` and `size` (not `toArray`). Read `size()` once before the loop: re-enqueuing keeps the queue non-empty forever.
- **Example:**

  ```text
  Input:  placeInLine(queueOf(['Ana', 'Ben', 'Cy']), 'Cy')     Output: 3   (the queue is still Ana, Ben, Cy)
  Input:  placeInLine(queueOf(['Ana', 'Ben', 'Cy']), 'Zed')    Output: -1
  Input:  placeInLine(queueOf(['x', 'y', 'x']), 'x')           Output: 1   (the first match counts)
  ```

- **Explanation:** Turn 1 looks at Ana, turn 2 at Ben, turn 3 at Cy. Each is sent to the back after being looked at, so after three turns the order is the original again.
- **Hints:**
  - **Hint 1:** What does "dequeue, look, enqueue" do to the queue's size?
  - **Hint 2:** A normal `for` loop that runs `size` times is safer than a `while` loop on `isEmpty()`.
  - **Hint 3:** `waiting = queue.size()`; `place = -1`. For `turn` from `0` to `waiting - 1`: `person = dequeue()`; if `place` is still `-1` and `person` equals `name`, `place = turn + 1`; `enqueue(person)`. Return `place`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function placeInLine(queue, name) {
    // TODO: rotate the queue size() times, remember the first match, return its 1-based place or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fix the Forgotten Back

- **Difficulty:** Beginner
- **Concepts:** a described bug, resetting `tail` when the queue empties
- **Problem description:** A student wrote the linked queue below and reports: "After I serve everybody, the next person who joins disappears. `toArray()` returns `[]` even though `size()` says 1." Find the bug and fix `dequeue`. Do not change any other method.
- **Input:** None: you repair the class.
- **Output:** A `LinkedQueue` whose `dequeue` keeps `head`, `tail` and `count` consistent in every case.
- **Constraints:** No arrays inside the queue (the test helper `toArray` already exists). Keep `dequeue` returning `undefined` for an empty queue.
- **Example:**

  ```text
  const line = new LinkedQueue();
  line.enqueue('a');   line.dequeue() -> 'a'
  line.enqueue('b');
  line.toArray() -> ['b']     (the buggy version gives [])
  line.back()    -> 'b'       line.size() -> 1
  ```

- **Explanation:** When `'a'` leaves, `head` becomes `null`, but `tail` still points at the node for `'a'`. The next `enqueue` sees a non-null tail, so it attaches `'b'` after the dead node and never sets `head`.
- **Hints:**
  - **Hint 1:** Trace `head`, `tail` and `count` after the first `dequeue` on a one-item queue.
  - **Hint 2:** One of the two pointers still refers to a node that is no longer in the queue.
  - **Hint 3:** After moving `head`, add a check: if `head` is now `null`, set `tail` to `null` too.
- **Starter code:**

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
      // TODO: this version has a bug; find it and fix it
      if (this.head === null) {
        return undefined;
      }
      const removed = this.head;
      this.head = removed.next;
      this.count -= 1;
      return removed.value;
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
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Alternate the Lines

- **Difficulty:** Beginner
- **Concepts:** using the fronts of two queues, unequal lengths
- **Problem description:** Two lines of people merge into one gate. They enter **alternately**: first from the first line, then from the second line, then the first again, and so on. When one line runs out, the rest of the other line follows in order. Write `alternateLines(first, second)` that returns the merged order as an array. Both queues are emptied in the process.
- **Input:** `first`, `second`: Queue kit queues.
- **Output:** An array of all the items in the merged order.
- **Constraints:** Each queue has up to 1000 items. Use `dequeue` only (no `toArray`).
- **Example:**

  ```text
  Input:  alternateLines(queueOf([1, 2, 3]), queueOf(['a', 'b']))    Output: [1, 'a', 2, 'b', 3]
  Input:  alternateLines(queueOf([1]), queueOf(['a', 'b', 'c']))     Output: [1, 'a', 'b', 'c']
  Input:  alternateLines(queueOf([]), queueOf([]))                   Output: []
  ```

- **Explanation:** In the first example the lines alternate 1, a, 2, b, and then the second line is empty, so `3` goes in alone. In the second the first line runs out after one turn.
- **Hints:**
  - **Hint 1:** Each round, each line may or may not have someone left.
  - **Hint 2:** Loop while at least one queue is not empty, and inside the loop check each queue separately before dequeuing.
  - **Hint 3:** `merged = []`; while `first` is not empty or `second` is not empty: if `first` is not empty, push `first.dequeue()`; if `second` is not empty, push `second.dequeue()`. Return `merged`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function alternateLines(first, second) {
    // TODO: take from the first line, then the second, until both are empty
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Move a Stack Into a Queue

- **Difficulty:** Beginner
- **Concepts:** which order a transfer produces, stack against queue
- **Problem description:** A stack is an array used with `push` and `pop` only, so its **top** is the last item. Take every item off the stack, one at a time with `pop`, and enqueue each into a new queue. Return the queue's items from the front to the back. The stack ends up empty. The point: the item that was on top is popped **first**, so it is enqueued first and ends up at the **front**.
- **Input:** `stack`: an array holding the stack from bottom to top.
- **Output:** An array: the queue's items from the front to the back.
- **Constraints:** `0 <= stack.length <= 1000`. Uses the Queue kit. Do not call `reverse`.
- **Example:**

  ```text
  Input:  stackToQueueOrder([1, 2, 3])    Output: [3, 2, 1]
  Input:  stackToQueueOrder([])           Output: []
  ```

- **Explanation:** The stack has `3` on top. Popping gives 3, 2, 1, and the queue serves them in that order, so the queue reads `3, 2, 1` from the front.
- **Hints:**
  - **Hint 1:** Which item does `pop` return first?
  - **Hint 2:** A `while` loop that runs until the stack is empty, with an `enqueue` inside it.
  - **Hint 3:** `queue = new Queue()`; while `stack.length > 0`: `queue.enqueue(stack.pop())`. Return `queue.toArray()`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function stackToQueueOrder(stack) {
    // TODO: pop every item and enqueue it; return the queue from front to back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Start a Deque

- **Difficulty:** Beginner
- **Concepts:** a deque has two open ends, `unshift`, `push`
- **Problem description:** A **deque** (double-ended queue) allows adding at both ends. Write `ArrayDeque`, which keeps its items in an array called `items`: the **front** is index 0 and the **back** is the end. `addBack(value)` puts a value at the back, `addFront(value)` puts a value at the front, `size()` counts the items and `isEmpty()` asks whether there are none.
- **Input:** `addBack` and `addFront` receive any value.
- **Output:** The adds return nothing; `size()` returns a whole number and `isEmpty()` a boolean.
- **Constraints:** Use `push` for the back and `unshift` for the front.
- **Example:**

  ```text
  const deque = new ArrayDeque();
  deque.isEmpty() -> true
  deque.addBack(2); deque.addBack(3); deque.addFront(1);
  deque.items -> [1, 2, 3]       deque.size() -> 3       deque.isEmpty() -> false
  ```

- **Explanation:** `2` and `3` join at the back. `1` joins at the **front**, so it goes before them: the deque reads `1, 2, 3` from the front.
- **Hints:**
  - **Hint 1:** Which array method adds at the end, and which adds at the start?
  - **Hint 2:** `push` adds at the end and `unshift` adds at the start.
  - **Hint 3:** `addBack`: push onto `items`. `addFront`: unshift onto `items`. `size`: the array length. `isEmpty`: length equals 0.
- **Starter code:**

  ```js
  class ArrayDeque {
    constructor() {
      this.items = [];
    }

    addBack(value) {
      // TODO: add value at the back (the end of the array)
    }

    addFront(value) {
      // TODO: add value at the front (the start of the array)
    }

    size() {
      // TODO: return how many items are stored
    }

    isEmpty() {
      // TODO: return true when nothing is stored
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Deque Peeks and Removes

- **Difficulty:** Beginner
- **Concepts:** looking at both ends, removing at both ends, empty answers
- **Problem description:** Add the four reading and removing moves to the deque. `peekFront()` and `peekBack()` return the item at that end **without removing it**. `removeFront()` and `removeBack()` remove the item at that end and return it. On an empty deque all four return `undefined` and change nothing.
- **Input:** None for any of the four methods.
- **Output:** An item, or `undefined` for an empty deque.
- **Constraints:** Falsy values such as `0` are real items. Use `shift` and `pop` for removals.
- **Example:**

  ```text
  const deque = new ArrayDeque();
  deque.addBack('b'); deque.addBack('c'); deque.addFront('a');      (a b c)
  deque.peekFront() -> 'a'      deque.peekBack() -> 'c'      deque.size() -> 3
  deque.removeBack() -> 'c'     deque.removeFront() -> 'a'   deque.size() -> 1
  new ArrayDeque().removeBack() -> undefined
  ```

- **Explanation:** Peeks leave the size at 3. Removing from the back gives the newest item `'c'`, and removing from the front gives `'a'`; only `'b'` is left.
- **Hints:**
  - **Hint 1:** The front is index 0. Where is the back?
  - **Hint 2:** The last index is `length - 1`. An empty array has neither end.
  - **Hint 3:** Each peek: return `undefined` if empty, else `items[0]` or `items[length - 1]`. `removeFront` is `shift` and `removeBack` is `pop`; both already answer `undefined` for an empty array.
- **Starter code:**

  ```js
  class ArrayDeque {
    constructor() {
      this.items = [];
    }

    addBack(value) {
      this.items.push(value);
    }

    addFront(value) {
      this.items.unshift(value);
    }

    size() {
      return this.items.length;
    }

    peekFront() {
      // TODO: the front item without removing it (undefined when empty)
    }

    peekBack() {
      // TODO: the back item without removing it (undefined when empty)
    }

    removeFront() {
      // TODO: remove and return the front item (undefined when empty)
    }

    removeBack() {
      // TODO: remove and return the back item (undefined when empty)
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Palindrome With a Deque

- **Difficulty:** Beginner
- **Concepts:** using both ends together, comparing outside-in
- **Problem description:** A palindrome reads the same forwards and backwards. A deque checks this naturally: put all characters in a deque, then repeatedly take one from the **front** and one from the **back** and compare them. If any pair differs, it is not a palindrome. Stop when fewer than two characters remain (a single middle character always matches itself).
- **Input:** `text`: a string. Compare characters exactly (upper and lower case differ; spaces count).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= text.length <= 1000`. Uses the Deque kit. Do not reverse the string.
- **Example:**

  ```text
  Input:  isPalindromeDeque('level')    Output: true
  Input:  isPalindromeDeque('abca')     Output: false
  Input:  isPalindromeDeque('')         Output: true
  ```

- **Explanation:** In `level` the pairs `l,l` and `e,e` match, and `v` is left alone. In `abca` the first pair `a,a` matches but the second pair `b,c` does not.
- **Hints:**
  - **Hint 1:** Which two characters should be compared first? Which next?
  - **Hint 2:** Each round removes one character from each end, so the deque shrinks by two.
  - **Hint 3:** Add every character with `addBack`. While `size() > 1`: if `removeFront()` is not equal to `removeBack()`, return `false`. When the loop ends return `true`.
- **Starter code:**

  ```js
  // Uses the Deque kit from "How to use this file".
  function isPalindromeDeque(text) {
    // TODO: fill a Deque with the characters, then compare front and back pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Fix the Wrong End

- **Difficulty:** Beginner
- **Concepts:** a described bug, choosing the correct end for each move
- **Problem description:** A student's deque gives surprising answers. "After `addBack(1)`, `addBack(2)`, `addFront(0)`, my `toArray()` is `[1, 2, 0]`, and `removeBack()` returns `1` instead of `2`." The front of this deque is index 0 of `items`, and the back is the end of the array. Find the **two** methods that use the wrong end of the array and fix them.
- **Input:** None: you repair the class.
- **Output:** An `ArrayDeque` in which every method acts on the end its name says.
- **Constraints:** Keep `items` as the storage. Change only the lines that are wrong.
- **Example:**

  ```text
  const deque = new ArrayDeque();
  deque.addBack(1); deque.addBack(2); deque.addFront(0);
  deque.toArray()    -> [0, 1, 2]
  deque.removeBack() -> 2       deque.removeFront() -> 0       deque.peekBack() -> 1
  ```

- **Explanation:** `addFront(0)` must put `0` before the others, so the deque reads `0, 1, 2`. `removeBack` must take the newest item at the back (`2`), and `removeFront` the item at the front (`0`).
- **Hints:**
  - **Hint 1:** For each method, ask: which end of the array does its name mean?
  - **Hint 2:** Test each method alone on a deque with three different values.
  - **Hint 3:** `addFront` and `removeFront` work at index 0 (`unshift` and `shift`). `addBack` and `removeBack` work at the end (`push` and `pop`). Two methods use the opposite tool.
- **Starter code:**

  ```js
  class ArrayDeque {
    constructor() {
      this.items = [];
    }

    // TODO: two of the four methods below use the wrong end of the array
    addBack(value) {
      this.items.push(value);
    }

    addFront(value) {
      this.items.push(value);
    }

    removeFront() {
      return this.items.shift();
    }

    removeBack() {
      return this.items.shift();
    }

    peekBack() {
      return this.items[this.items.length - 1];
    }

    toArray() {
      return this.items.slice();
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Circular Queue: Enqueue Until Full

- **Difficulty:** Basic
- **Concepts:** fixed capacity, `count`, the remainder operator `%`, refusing when full
- **Problem description:** A **circular queue** has a fixed number of slots, allocated once. `head` is the slot of the front item and `count` is how many items are stored. The slot for the next arrival is `(head + count) % capacity`: the remainder wraps a position past the last slot back to slot 0. Write `enqueue(value)`, which stores the value and returns `true`, or returns `false` (changing nothing) when the queue is full. Also write `isFull()`, `isEmpty()` and `size()`. `dequeue` is given.
- **Input:** `capacity` (a whole number, at least 1) goes to the constructor; `enqueue` receives any value.
- **Output:** `enqueue` returns `true` or `false`; `isFull()` and `isEmpty()` return booleans; `size()` a whole number.
- **Constraints:** Do not grow the array. Do not use `push`.
- **Example:**

  ```text
  const ring = new CircularQueue(3);
  ring.enqueue('a') -> true    ring.enqueue('b') -> true    ring.enqueue('c') -> true
  ring.enqueue('d') -> false   ring.isFull() -> true        ring.size() -> 3
  ring.dequeue() -> 'a'        ring.enqueue('d') -> true    ring.slots -> ['d', 'b', 'c']
  ```

- **Explanation:** The fourth enqueue finds all three slots used and refuses. After `'a'` leaves, `head` is 1 and `count` is 2, so the next slot is `(1 + 2) % 3 = 0`: `'d'` lands in the slot `'a'` freed, and the queue now reads `b, c, d` from `head`.
- **Hints:**
  - **Hint 1:** The queue is full exactly when the number of stored items equals the number of slots.
  - **Hint 2:** The first free slot is `count` places after `head`, wrapping around the end.
  - **Hint 3:** `enqueue`: if full return `false`; `slots[(head + count) % capacity] = value`; `count = count + 1`; return `true`.
- **Starter code:**

  ```js
  class CircularQueue {
    constructor(capacity) {
      this.slots = new Array(capacity).fill(undefined);
      this.head = 0;
      this.count = 0;
    }

    enqueue(value) {
      // TODO: store value in slot (head + count) % capacity and return true; return false when full
    }

    isFull() {
      // TODO: true when every slot is used
    }

    isEmpty() {
      // TODO: true when no slot is used
    }

    size() {
      // TODO: how many items are stored
    }

    dequeue() {
      if (this.count === 0) {
        return undefined;
      }
      const value = this.slots[this.head];
      this.slots[this.head] = undefined;
      this.head = (this.head + 1) % this.slots.length;
      this.count -= 1;
      return value;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Circular Queue: Dequeue and Wrap

- **Difficulty:** Basic
- **Concepts:** moving `head` with `%`, clearing a slot, wrap-around reuse
- **Problem description:** Now write the other half of the ring. `dequeue()` returns the item in slot `head`, clears that slot, moves `head` to `(head + 1) % capacity`, and lowers `count`. An empty queue returns `undefined` and changes nothing. `front()` returns the item in slot `head` without removing it (`undefined` when empty). `enqueue` is given.
- **Input:** None for `dequeue` and `front`.
- **Output:** The removed or front item, or `undefined` when empty.
- **Constraints:** Never slide items. After the last slot, `head` must wrap back to 0.
- **Example:**

  ```text
  const ring = new CircularQueue(3);
  ring.enqueue('a'); ring.enqueue('b'); ring.enqueue('c');
  ring.dequeue() -> 'a'     ring.dequeue() -> 'b'      (head is now 2)
  ring.enqueue('d'); ring.enqueue('e');               (slots: d e c)
  ring.front() -> 'c'       ring.dequeue() -> 'c'      (head wraps to 0)
  ring.dequeue() -> 'd'     ring.dequeue() -> 'e'      ring.dequeue() -> undefined
  ```

- **Explanation:** After two dequeues `head` is 2, so `c` is the front. `d` and `e` were written into slots 0 and 1, the freed slots at the start. Dequeuing `c` moves `head` from 2 to `(2 + 1) % 3 = 0`, and the queue continues with `d` and `e` in order.
- **Hints:**
  - **Hint 1:** The front item lives in slot `head`.
  - **Hint 2:** After taking it, `head` moves one slot forward, and the slot after the last one is slot 0.
  - **Hint 3:** If `count` is 0 return `undefined`. Otherwise `value = slots[head]`; `slots[head] = undefined`; `head = (head + 1) % slots.length`; `count = count - 1`; return `value`.
- **Starter code:**

  ```js
  class CircularQueue {
    constructor(capacity) {
      this.slots = new Array(capacity).fill(undefined);
      this.head = 0;
      this.count = 0;
    }

    enqueue(value) {
      if (this.count === this.slots.length) {
        return false;
      }
      this.slots[(this.head + this.count) % this.slots.length] = value;
      this.count += 1;
      return true;
    }

    dequeue() {
      // TODO: remove and return the item at head; wrap head; undefined when empty
    }

    front() {
      // TODO: the item at head without removing it; undefined when empty
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Hot Potato

- **Difficulty:** Basic
- **Concepts:** rotation with `enqueue(dequeue())`, elimination, simulation
- **Problem description:** Children stand in a circle, and the one at the front holds a potato. Each round the potato is passed `passes` times: each pass moves the holder to the back of the line and hands the potato to the next child. After the last pass, whoever holds the potato (the child at the front) is **out**. Rounds repeat until one child is left. Return the names in the order they were eliminated, with the survivor **last**.
- **Input:** `names`: an array of 1 to 100 distinct names; `passes`: a whole number from 0 to 50.
- **Output:** An array of all the names: the eliminated in order, then the winner.
- **Constraints:** Uses the Queue kit. Do not remove from the middle of an array.
- **Example:**

  ```text
  Input:  hotPotato(['Mia', 'Noah', 'Omar', 'Pia', 'Quinn'], 3)
  Output: ['Pia', 'Omar', 'Quinn', 'Noah', 'Mia']
  Input:  hotPotato(['solo'], 4)
  Output: ['solo']
  ```

- **Explanation:** With 3 passes the queue `Mia Noah Omar Pia Quinn` becomes `Pia Quinn Mia Noah Omar`, so `Pia` is out. Then `Omar` is out, then `Quinn`, then `Noah`, and `Mia` is the winner. A single child is already the winner.
- **Hints:**
  - **Hint 1:** What does "pass the potato" do to the front child?
  - **Hint 2:** A pass is a rotation. After `passes` rotations, the front child is out: dequeue them.
  - **Hint 3:** Queue all names. While `size() > 1`: repeat `passes` times `enqueue(dequeue())`, then `out.push(dequeue())`. At the end `out.push(dequeue())` for the survivor.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function hotPotato(names, passes) {
    // TODO: simulate the rounds and return the elimination order, winner last
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Printer Queue

- **Difficulty:** Basic
- **Concepts:** first come first served, a command stream, removing from the middle of a queue
- **Problem description:** A shared printer keeps its waiting jobs in a queue. Commands: `['submit', name, pages]` adds a job at the back; `['print']` prints the **oldest** waiting job (record its name and add its pages to the total; nothing happens if no job is waiting); `['cancel', name]` removes the **first** waiting job with that name, keeping everyone else in order (nothing happens if there is none). Return an object with `printed` (names in print order), `pages` (total pages printed) and `waiting` (names still waiting, front first).
- **Input:** `commands`: an array of the three kinds of command.
- **Output:** `{ printed, pages, waiting }`.
- **Constraints:** At most 1000 commands. Uses the Queue kit. Cancel by rotating the queue `size` times, not by editing an array.
- **Example:**

  ```text
  Input:  runPrinter([['submit', 'report', 3], ['submit', 'photo', 5], ['submit', 'memo', 1],
                      ['print'], ['cancel', 'photo'], ['print'], ['submit', 'slides', 2]])
  Output: { printed: ['report', 'memo'], pages: 4, waiting: ['slides'] }
  Input:  runPrinter([['print'], ['cancel', 'x']])
  Output: { printed: [], pages: 0, waiting: [] }
  ```

- **Explanation:** `report` prints first (3 pages). `photo` is cancelled while waiting, so `memo` prints next (1 page, total 4). `slides` joins afterwards and is still waiting. In the second example there is nothing to print or cancel.
- **Hints:**
  - **Hint 1:** Store each job as a small object with a `name` and `pages`.
  - **Hint 2:** To cancel, look at every job once: dequeue it, and unless it is the one to drop, enqueue it again. Count the turns before you start.
  - **Hint 3:** For `cancel`: `waiting = size()`; `removed = false`; repeat `waiting` times: `job = dequeue()`; if `removed` is false and `job.name` equals the name, set `removed = true`; otherwise `enqueue(job)`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function runPrinter(commands) {
    // TODO: process the commands and return { printed, pages, waiting }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Recent Calls Counter

- **Difficulty:** Basic
- **Concepts:** a time window, expiring from the front, add then expire then count
- **Problem description:** A web service wants to know how many requests arrived in the last 3000 milliseconds. Write `RecentCounter`. Its method `ping(time)` records a request at `time` (milliseconds) and returns how many requests, **including this one**, arrived in the window from `time - 3000` to `time`, both ends included. Calls come in strictly increasing order of `time`, so the oldest request is always at the front of the queue.
- **Input:** `time`: a whole number, larger than the time of every earlier `ping`.
- **Output:** The number of requests in the window, including the new one.
- **Constraints:** Up to 10000 pings. Uses the Queue kit. Each request should be added and removed at most once.
- **Example:**

  ```text
  const counter = new RecentCounter();
  counter.ping(10)    -> 1
  counter.ping(2500)  -> 2
  counter.ping(3010)  -> 3      (10 is exactly 3000 old: still inside)
  counter.ping(3011)  -> 3      (10 is now 3001 old: dropped)
  counter.ping(6600)  -> 1      (everything older than 3600 is dropped)
  ```

- **Explanation:** At 3010 the window starts at 10, so the request at 10 still counts. At 3011 the window starts at 11, so 10 expires. At 6600 the window starts at 3600, so only the new request survives.
- **Hints:**
  - **Hint 1:** Which requests can never count again once a newer request arrives?
  - **Hint 2:** The oldest request is at the front. Drop from the front while it is older than `time - 3000`.
  - **Hint 3:** `enqueue(time)`. While `front()` is less than `time - 3000`: `dequeue()`. Return `size()`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  class RecentCounter {
    constructor() {
      this.pings = new Queue();
    }

    ping(time) {
      // TODO: add the request, expire the old ones from the front, return how many remain
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Moving Average of the Last K

- **Difficulty:** Basic
- **Concepts:** a window of the last `k` items, running sum, dequeue when over the limit
- **Problem description:** A sensor reports readings one by one, and you want the average of the **last `k` readings** (or of all readings so far, while fewer than `k` have arrived). Write `MovingAverage`. `new MovingAverage(k)` sets the window size, and `next(value)` records a reading and returns the current average. Keep the readings in a queue and a running sum, so each call does O(1) work instead of re-adding the whole window.
- **Input:** `k`: a whole number, at least 1. `value`: a number.
- **Output:** `next` returns the average of the readings currently in the window.
- **Constraints:** Uses the Queue kit. Do not loop over the window on every call.
- **Example:**

  ```text
  const average = new MovingAverage(3);
  average.next(1) -> 1       average.next(3) -> 2       average.next(5) -> 3
  average.next(7) -> 5       (the window is 3, 5, 7)    average.next(9) -> 7
  ```

- **Explanation:** After three readings the window is full: `(1 + 3 + 5) / 3 = 3`. The fourth reading pushes `1` out: `(3 + 5 + 7) / 3 = 5`. The fifth pushes `3` out: `(5 + 7 + 9) / 3 = 7`.
- **Hints:**
  - **Hint 1:** What must happen to the oldest reading when the window is already full?
  - **Hint 2:** Keep a `sum`. Adding a reading adds to `sum`; removing one subtracts from it.
  - **Hint 3:** `enqueue(value)`, `sum += value`. If `size() > k`: `sum -= dequeue()`. Return `sum / size()`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  class MovingAverage {
    constructor(k) {
      this.k = k;
      this.window = new Queue();
      this.sum = 0;
    }

    next(value) {
      // TODO: add the reading, drop the oldest if over k, return the average
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Generate Binary Numbers

- **Difficulty:** Basic
- **Concepts:** a queue that feeds itself, building values from earlier ones
- **Problem description:** Return the binary forms of the first `n` positive integers as strings: `'1'`, `'10'`, `'11'`, `'100'`, and so on. Do it without converting numbers: keep a queue of binary strings, starting with `'1'`. Repeatedly take the front string `s`, record it as the next answer, then enqueue `s + '0'` and `s + '1'`. Those two are the next binary numbers that grow out of `s`, and the queue keeps them in the right order.
- **Input:** `n`: a whole number from 0 to 1000.
- **Output:** An array of `n` strings.
- **Constraints:** Uses the Queue kit. Do not use `toString(2)`.
- **Example:**

  ```text
  Input:  binaryNumbers(5)    Output: ['1', '10', '11', '100', '101']
  Input:  binaryNumbers(0)    Output: []
  ```

- **Explanation:** Take `'1'`, then add `'10'` and `'11'` behind it. Take `'10'`, add `'100'` and `'101'`. Take `'11'`, and so on. The queue serves them oldest first, which is the counting order.
- **Hints:**
  - **Hint 1:** Every binary number except `'1'` is an earlier one with a `0` or a `1` added on the right.
  - **Hint 2:** A queue produces them in increasing order because children join the back after all older numbers.
  - **Hint 3:** `queue = queueOf(['1'])`. Repeat `n` times: `s = dequeue()`; add `s` to the result; `enqueue(s + '0')`; `enqueue(s + '1')`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function binaryNumbers(n) {
    // TODO: return the first n binary numbers as strings using a queue
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Merge Two Sorted Queues

- **Difficulty:** Basic
- **Concepts:** comparing the two fronts, merging
- **Problem description:** Two queues each hold numbers in **ascending** order from the front. Merge them into one ascending array by repeatedly taking the smaller of the two front items. When one queue is empty, the rest of the other follows. If the two fronts are equal, take from the first queue. Both queues are emptied.
- **Input:** `first`, `second`: Queue kit queues, each ascending from the front.
- **Output:** An array of all the numbers in ascending order.
- **Constraints:** Each queue has up to 1000 items. Use only `front`, `dequeue` and `isEmpty` (no `toArray`, no sorting).
- **Example:**

  ```text
  Input:  mergeSortedQueues(queueOf([1, 4, 6]), queueOf([2, 3, 9]))    Output: [1, 2, 3, 4, 6, 9]
  Input:  mergeSortedQueues(queueOf([5, 5]), queueOf([5]))             Output: [5, 5, 5]
  Input:  mergeSortedQueues(queueOf([]), queueOf([7, 8]))              Output: [7, 8]
  ```

- **Explanation:** In the first example the fronts are 1 and 2, so 1 goes first; then 4 against 2 gives 2; then 4 against 3 gives 3; and so on, until the second queue's `9` is left after `6`.
- **Hints:**
  - **Hint 1:** Only the fronts can be next. Which one should go?
  - **Hint 2:** While both queues have items, compare `front()` of each. Then handle whatever is left.
  - **Hint 3:** While both are not empty: if `first.front() <= second.front()` take from `first`, else from `second`. Then drain `first`, then drain `second`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function mergeSortedQueues(first, second) {
    // TODO: merge by comparing the fronts; return an ascending array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Take Turns

- **Difficulty:** Basic
- **Concepts:** a queue of queues, round robin, dropping a finished list
- **Problem description:** Several playlists share one speaker. They play **one song at a time in turns**: the first playlist plays a song, then the second, and so on, and then the first again. A playlist with no songs left simply drops out of the rotation. Given the playlists as arrays, return the order in which the songs play. Keep the playlists themselves in a queue: take the front playlist, play its next song, and put the playlist at the back of the line if it still has songs.
- **Input:** `playlists`: an array of arrays of strings (some may be empty).
- **Output:** One array with all the songs in play order.
- **Constraints:** Up to 100 playlists of up to 100 songs. Uses the Queue kit (a queue of queues).
- **Example:**

  ```text
  Input:  takeTurns([['a1', 'a2', 'a3'], ['b1'], ['c1', 'c2']])
  Output: ['a1', 'b1', 'c1', 'a2', 'c2', 'a3']
  Input:  takeTurns([[], ['x']])
  Output: ['x']
  ```

- **Explanation:** The first turn plays `a1`, `b1`, `c1`. Playlist B is now empty and leaves. The second turn plays `a2` and `c2`, then the third plays `a3`.
- **Hints:**
  - **Hint 1:** Two levels: a line of playlists, and each playlist is itself a line of songs.
  - **Hint 2:** Wrap each non-empty playlist in `queueOf`, then enqueue those wrapped playlists into one outer queue.
  - **Hint 3:** While the outer queue is not empty: `list = dequeue()`; add `list.dequeue()` to the result; if `list` is not empty, `enqueue(list)` again.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function takeTurns(playlists) {
    // TODO: use an outer queue of playlist queues to produce the play order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Greedy Card Game

- **Difficulty:** Basic
- **Concepts:** a deque played from both ends, alternating players
- **Problem description:** Cards with values lie in a row. Alice and Bob alternate turns, **Alice first**. On a turn, a player looks at the two end cards and takes the one with the **larger value** (if the two ends are equal, take the front one). Play until no cards remain. Return the final scores as `[aliceScore, bobScore]`. Both players are greedy: they never look ahead.
- **Input:** `cards`: an array of positive whole numbers.
- **Output:** An array of two numbers.
- **Constraints:** `0 <= cards.length <= 1000`. Uses the Deque kit.
- **Example:**

  ```text
  Input:  cardGame([4, 9, 2, 7])    Output: [16, 6]
  Input:  cardGame([5])             Output: [5, 0]
  Input:  cardGame([])              Output: [0, 0]
  ```

- **Explanation:** For `4 9 2 7`, Alice takes `7` (ends 4 and 7). Bob sees ends 4 and 2 and takes `4`. Alice sees ends 9 and 2 and takes `9`. Bob takes the last card, `2`. Alice has 7 + 9 = 16, Bob has 4 + 2 = 6.
- **Hints:**
  - **Hint 1:** The two cards a player can reach are the two ends of a deque.
  - **Hint 2:** Track whose turn it is with a counter or a flag, and add the taken card to the right score.
  - **Hint 3:** While the deque is not empty: if `peekFront() >= peekBack()` take `removeFront()`, else `removeBack()`. Add it to Alice if it is Alice's turn, else to Bob. Flip the turn.
- **Starter code:**

  ```js
  // Uses the Deque kit from "How to use this file".
  function cardGame(cards) {
    // TODO: simulate the greedy game and return [aliceScore, bobScore]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Compact the Head-Index Queue

- **Difficulty:** Intermediate
- **Concepts:** dead slots, rebuilding the array, amortized cost
- **Problem description:** A head-index queue never slides items, but the slots before `head` stay in the array forever, so a queue that runs for days keeps growing even if it never holds more than a few items. Fix it. In `CompactingQueue`, after every successful `dequeue`, if `head * 2 >= items.length` (the dead part is at least half of the array), rebuild: replace `items` with a copy of the live items (from `head` onwards) and reset `head` to 0. `front`, `size` and `enqueue` keep their meaning.
- **Input:** `enqueue` receives any value; the other methods take nothing.
- **Output:** The usual queue answers. The array `items` must contain only live items right after a compaction.
- **Constraints:** Compact **only** inside `dequeue`, and only when the rule says so. Dequeuing an empty queue returns `undefined`.
- **Example:**

  ```text
  const line = new CompactingQueue();
  line.enqueue('a'); line.enqueue('b'); line.enqueue('c'); line.enqueue('d');
  line.dequeue() -> 'a'     line.items.length -> 4    line.head -> 1     (1 * 2 < 4: no compaction)
  line.dequeue() -> 'b'     line.items -> ['c', 'd']  line.head -> 0     (2 * 2 >= 4: compacted)
  line.front()   -> 'c'     line.size() -> 2
  ```

- **Explanation:** After the second dequeue, half of the array is dead (`a` and `b`), so the queue copies `c` and `d` into a fresh array and starts `head` at 0 again. The answers of the queue are unchanged; only the memory is reclaimed.
- **Hints:**
  - **Hint 1:** Compare the dead part (`head`) with the whole array (`items.length`).
  - **Hint 2:** Copying the live part costs `items.length - head` steps. Why can that never be more than the number of dequeues since the last rebuild?
  - **Hint 3:** In `dequeue`: take `items[head]`, add 1 to `head`, then `if head * 2 >= items.length`: `items = items.slice(head)` and `head = 0`. Return the saved value.
- **Starter code:**

  ```js
  class CompactingQueue {
    constructor() {
      this.items = [];
      this.head = 0;
    }

    enqueue(value) {
      this.items.push(value);
    }

    dequeue() {
      // TODO: return the front item; compact when the dead part is at least half of items
    }

    front() {
      return this.items[this.head];
    }

    size() {
      return this.items.length - this.head;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Queue From Two Stacks

- **Difficulty:** Intermediate
- **Concepts:** inbox and outbox, reversal by transfer, refill only when empty
- **Problem description:** Build a queue when the only containers you own are two stacks (arrays used with `push` and `pop` **only**). Call them `inbox` and `outbox`. `enqueue(value)` pushes onto the inbox. For `dequeue()` and `front()`, the oldest item must be on top of the **outbox**: if the outbox is **empty**, pop every item from the inbox and push it onto the outbox (this reverses their order, so the oldest ends up on top). Then serve from the outbox. Also write `size()` and `isEmpty()`.
- **Input:** `enqueue` receives any value.
- **Output:** The usual queue answers (`undefined` for an empty queue).
- **Constraints:** Only `push`, `pop`, `length` and index reads of the **last** element on the two arrays. No `shift`, `unshift`, `reverse` or `splice`. Never refill the outbox while it still has items.
- **Example:**

  ```text
  const line = new TwoStackQueue();
  line.enqueue(1); line.enqueue(2); line.enqueue(3);
  line.dequeue() -> 1          line.enqueue(4)
  line.dequeue() -> 2          line.dequeue() -> 3
  line.dequeue() -> 4          line.dequeue() -> undefined
  ```

- **Explanation:** The first dequeue moves 1, 2, 3 across (outbox top is 1) and returns 1. `4` goes onto the inbox and waits, because 2 and 3 are still in the outbox and must be served first. Only when the outbox is empty does 4 cross.
- **Hints:**
  - **Hint 1:** Which stack holds the newest item at its top, and which should hold the oldest?
  - **Hint 2:** Write a small helper `refill()` and call it at the start of `dequeue` and `front`.
  - **Hint 3:** `refill`: if the outbox is empty, while the inbox is not empty: push the popped inbox item onto the outbox. `dequeue`: `refill()`, then pop the outbox. `size`: sum of both lengths.
- **Starter code:**

  ```js
  class TwoStackQueue {
    constructor() {
      this.inbox = [];
      this.outbox = [];
    }

    enqueue(value) {
      // TODO: push onto the inbox
    }

    refill() {
      // TODO: if the outbox is empty, move every inbox item over (pop from inbox, push onto outbox)
    }

    dequeue() {
      // TODO: refill if needed, then remove and return the top of the outbox (undefined when empty)
    }

    front() {
      // TODO: refill if needed, then return the top of the outbox without removing it
    }

    size() {
      // TODO: items in both stacks
    }

    isEmpty() {
      // TODO: true when both stacks are empty
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Count the Transfers

- **Difficulty:** Intermediate
- **Concepts:** amortized cost, counting work, why each item moves at most once
- **Problem description:** In the two-stack queue of Problem 32, the expensive moment is a refill: every item crosses from the inbox to the outbox. Given a sequence of operations, count how many individual item moves happen in total. The operations are the strings `'enqueue'` and `'dequeue'`. A `dequeue` refills only when the outbox is empty, and a `dequeue` on a completely empty queue moves nothing. You do not need the values themselves: tracking **how many items** each stack holds is enough.
- **Input:** `operations`: an array of `'enqueue'` and `'dequeue'`.
- **Output:** The total number of moves from inbox to outbox.
- **Constraints:** `0 <= operations.length <= 10000`.
- **Example:**

  ```text
  Input:  countTransfers(['enqueue', 'enqueue', 'enqueue', 'dequeue', 'enqueue', 'dequeue', 'dequeue', 'dequeue'])
  Output: 4
  Input:  countTransfers(['dequeue', 'enqueue'])
  Output: 0
  ```

- **Explanation:** The first `dequeue` refills with 3 items (3 moves) and removes one. The next two dequeues find items in the outbox: no moves. The last `dequeue` finds the outbox empty and the inbox holding the item enqueued meanwhile: 1 move. Total 4, which equals the number of items that were ever dequeued. No item ever moves twice.
- **Hints:**
  - **Hint 1:** You only need two numbers: how many items are in the inbox and how many in the outbox.
  - **Hint 2:** `enqueue` adds to the inbox count. `dequeue` first checks whether the outbox count is 0.
  - **Hint 3:** On `dequeue`: if `outbox === 0`, add `inbox` to `moves`, set `outbox = inbox` and `inbox = 0`. Then, if `outbox > 0`, subtract 1 from it.
- **Starter code:**

  ```js
  function countTransfers(operations) {
    // TODO: track the two stack sizes and count the moves made during refills
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Stack From One Queue

- **Difficulty:** Intermediate
- **Concepts:** rotation after each push, the newest item at the front
- **Problem description:** Build a stack using one queue (the Queue kit) and nothing else. A queue serves its oldest item first, but a stack must serve its **newest**. So keep the newest item at the **front** of the queue: `push(value)` enqueues the value and then rotates every **older** item behind it, one rotation being `enqueue(dequeue())`. Then `pop()` is simply `dequeue()` and `top()` is `front()`. Also write `size()` and `isEmpty()`.
- **Input:** `push` receives any value.
- **Output:** The usual stack answers: `pop` and `top` return `undefined` on an empty stack.
- **Constraints:** Use only the queue's methods: no extra array. Count the rotations before the loop.
- **Example:**

  ```text
  const stack = new QueueStack();
  stack.push(1); stack.push(2); stack.push(3);
  stack.top() -> 3     stack.pop() -> 3     stack.pop() -> 2
  stack.push(9);       stack.pop() -> 9     stack.pop() -> 1     stack.pop() -> undefined
  ```

- **Explanation:** After `push(1)` the queue is `1`. `push(2)` makes it `1 2`, then rotates one item: `2 1`. `push(3)` makes `2 1 3`, then rotates two: `3 2 1`. The front is the newest item, so `pop` returns 3, then 2.
- **Hints:**
  - **Hint 1:** After a push, which item must be at the front of the queue?
  - **Hint 2:** The older items are all the ones that were in the queue **before** the push.
  - **Hint 3:** `push`: `older = queue.size()`; `queue.enqueue(value)`; repeat `older` times `queue.enqueue(queue.dequeue())`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  class QueueStack {
    constructor() {
      this.queue = new Queue();
    }

    push(value) {
      // TODO: enqueue the value, then rotate all older items behind it
    }

    pop() {
      // TODO: remove and return the newest item
    }

    top() {
      // TODO: the newest item without removing it
    }

    size() {
      // TODO
    }

    isEmpty() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Stack From Two Queues

- **Difficulty:** Intermediate
- **Concepts:** a cheap push and a costly pop, swapping the roles of two queues
- **Problem description:** Build a stack from **two** queues, with the opposite trade-off to Problem 34: `push` is cheap and `pop` does the work. Keep all items in the queue `main`, with the newest at the **back**. `push(value)` is just `main.enqueue(value)`. For `pop()`, move every item except the last one from `main` into the empty queue `helper`; the one left in `main` is the newest, so dequeue it and return it. Then swap the two queues' roles. `top()` returns the newest item and leaves the stack unchanged. Also write `size()` and `isEmpty()`.
- **Input:** `push` receives any value.
- **Output:** The usual stack answers (`undefined` for an empty stack).
- **Constraints:** Use only the two queues. The helper must be empty between operations.
- **Example:**

  ```text
  const stack = new TwoQueueStack();
  stack.push('a'); stack.push('b'); stack.push('c');
  stack.top() -> 'c'    stack.pop() -> 'c'    stack.pop() -> 'b'
  stack.push('d');      stack.pop() -> 'd'    stack.pop() -> 'a'    stack.pop() -> undefined
  ```

- **Explanation:** With `main = a b c`, a `pop` moves `a` and `b` to the helper and returns `c`. The helper (now holding `a b`) becomes the main queue. `top()` can be written as a `pop` followed by a `push` of the same value.
- **Hints:**
  - **Hint 1:** Which item of `main` is the newest, and where is it in the queue?
  - **Hint 2:** The newest item is the last one, so you must dequeue all the others first.
  - **Hint 3:** `pop`: if empty return `undefined`. While `main.size() > 1`: `helper.enqueue(main.dequeue())`. `value = main.dequeue()`. Swap `main` and `helper`. Return `value`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  class TwoQueueStack {
    constructor() {
      this.main = new Queue();
      this.helper = new Queue();
    }

    push(value) {
      // TODO: enqueue into main
    }

    pop() {
      // TODO: move all but the last item to helper, take the last, swap main and helper
    }

    top() {
      // TODO: the newest item, leaving the stack unchanged
    }

    size() {
      // TODO
    }

    isEmpty() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Reverse the First K

- **Difficulty:** Intermediate
- **Concepts:** a stack plus a queue, rotation to restore the order of the rest
- **Problem description:** Reverse the order of only the **first `k` items** of a queue and leave the other items behind them in their original order. Do it in place on the queue you are given. Plan: move the first `k` items onto a stack (an array used with `push` and `pop`), move them back into the queue (now reversed, at the **back**), and then rotate the remaining `size - k` older items from the front to the back so they come after the reversed group.
- **Input:** `queue`: a Queue kit queue; `k`: a whole number with `0 <= k <= queue.size()`.
- **Output:** Nothing; the queue itself is changed.
- **Constraints:** Use only queue operations and one array used as a stack. Do not use `toArray` inside your function.
- **Example:**

  ```text
  Input:  queue [1, 2, 3, 4, 5], k = 3     Result: queue [3, 2, 1, 4, 5]
  Input:  queue [1, 2, 3], k = 0           Result: queue [1, 2, 3]
  Input:  queue [1, 2, 3], k = 3           Result: queue [3, 2, 1]
  ```

- **Explanation:** The first three items `1 2 3` go to the stack, so `3` is on top. Enqueuing them back as `3 2 1` puts them behind `4 5`: the queue is `4 5 3 2 1`. Rotating the two older items `4 5` to the back gives `3 2 1 4 5`.
- **Hints:**
  - **Hint 1:** What does moving items through a stack do to their order?
  - **Hint 2:** After the group is re-enqueued, it is at the back. The untouched items are still at the front, so rotate **them**, and count how many there are.
  - **Hint 3:** Dequeue `k` items into the array. Pop them all into `enqueue`. Then repeat `queue.size() - k` times: `enqueue(dequeue())`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function reverseFirstK(queue, k) {
    // TODO: reverse the first k items in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: First Unique Character in a Stream

- **Difficulty:** Intermediate
- **Concepts:** a queue of candidates, counts, lazy removal from the front
- **Problem description:** Characters arrive one at a time. After any arrival you may be asked for the **first character that has appeared exactly once so far**. Write `UniqueTracker` with `add(char)` and `firstUnique()`. Keep a `counts` object (how many times each character has arrived) and a queue of **candidates**: a character is enqueued the first time it arrives. When `firstUnique()` is called, remove characters from the front while their count is above 1 (they are no longer unique), then answer with the front, or `null` if the queue is empty.
- **Input:** `add` receives a one-character string.
- **Output:** `firstUnique()` returns a one-character string or `null`.
- **Constraints:** Up to 10000 characters. Uses the Queue kit. Each character is enqueued at most once and dequeued at most once.
- **Example:**

  ```text
  const tracker = new UniqueTracker();
  tracker.add('a'); tracker.add('b'); tracker.add('a');
  tracker.firstUnique() -> 'b'        (a has appeared twice)
  tracker.add('b');
  tracker.firstUnique() -> null       (both repeat)
  tracker.add('c');
  tracker.firstUnique() -> 'c'
  ```

- **Explanation:** After `a b a`, `a` repeats, so the first unique one is `b`. After another `b`, nothing is unique. The newcomer `c` is the only character that appeared once.
- **Hints:**
  - **Hint 1:** The queue should remember the **order of first appearance**.
  - **Hint 2:** A repeated character can stay in the queue for now: only remove it when it reaches the front.
  - **Hint 3:** `add`: `counts[char]` becomes 1 if new (and `enqueue(char)`), otherwise add 1. `firstUnique`: while the queue is not empty and `counts[front()] > 1`: `dequeue()`. Return `front()`, or `null` when empty.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  class UniqueTracker {
    constructor() {
      this.counts = {};
      this.candidates = new Queue();
    }

    add(char) {
      // TODO: count the character; enqueue it the first time it appears
    }

    firstUnique() {
      // TODO: drop repeated characters from the front, then answer with the front or null
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Time Needed to Buy Tickets

- **Difficulty:** Intermediate
- **Concepts:** a take-turns simulation, rotation, stopping at the right person
- **Problem description:** People stand in a line to buy tickets, one ticket per person per turn. `tickets[i]` is how many tickets person `i` wants. Each second, the person at the front buys **one** ticket. If they still want more, they go to the **back** of the line; otherwise they leave. Return how many seconds pass until the person originally at index `k` has bought all their tickets.
- **Input:** `tickets`: an array of whole numbers, each at least 1; `k`: a valid index into `tickets`.
- **Output:** The number of seconds.
- **Constraints:** `1 <= tickets.length <= 100` and `1 <= tickets[i] <= 100`. Uses the Queue kit.
- **Example:**

  ```text
  Input:  timeToBuy([2, 3, 2], 2)       Output: 6
  Input:  timeToBuy([5, 1, 1, 1], 0)    Output: 8
  Input:  timeToBuy([1], 0)             Output: 1
  ```

- **Explanation:** For `[2, 3, 2]` and person 2: second 1: person 0 buys (1 left, goes back). Second 2: person 1 buys. Second 3: person 2 buys (1 left). Second 4: person 0 buys and leaves. Second 5: person 1 buys. Second 6: person 2 buys the last ticket.
- **Hints:**
  - **Hint 1:** Each queue entry needs to remember who the person is and how many tickets they still want.
  - **Hint 2:** Count one second for every purchase. Stop when person `k` reaches 0.
  - **Hint 3:** Enqueue `{ person: i, wants: tickets[i] }` for every person. Loop: `customer = dequeue()`; `seconds += 1`; `wants -= 1`; if `wants` is 0 and `person === k` return `seconds`; if `wants` is still above 0, `enqueue(customer)`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function timeToBuy(tickets, k) {
    // TODO: simulate the line and return the seconds until person k is done
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Round Robin Scheduler

- **Difficulty:** Intermediate
- **Concepts:** time slices, a clock, rotating unfinished jobs
- **Problem description:** An operating system shares one processor between jobs using **round robin**. Jobs wait in a queue. The job at the front runs for at most `quantum` time units: if it needs less, it runs only as long as it needs. Then, if work remains, it goes to the back of the queue; otherwise it finishes. The clock starts at 0 and advances by the time actually run. Return the jobs in the order they finish, each with its finish time.
- **Input:** `jobs`: an array of `[name, burstTime]` pairs with distinct names and `burstTime >= 1`; `quantum`: a whole number, at least 1.
- **Output:** An array of `[name, finishTime]` pairs in the order the jobs finish.
- **Constraints:** At most 100 jobs, burst times up to 1000. Uses the Queue kit.
- **Example:**

  ```text
  Input:  roundRobin([['A', 5], ['B', 2], ['C', 3]], 2)
  Output: [['B', 4], ['C', 9], ['A', 10]]
  Input:  roundRobin([['X', 3]], 5)
  Output: [['X', 3]]
  ```

- **Explanation:** A runs 0 to 2 (3 left, to the back). B runs 2 to 4 and finishes at 4. C runs 4 to 6 (1 left). A runs 6 to 8 (1 left). C runs 8 to 9 and finishes at 9. A runs 9 to 10 and finishes at 10.
- **Hints:**
  - **Hint 1:** Each queue entry needs a name and the time still needed.
  - **Hint 2:** A job runs for `Math.min(quantum, remaining)`. Add that to the clock first, then check whether it is finished.
  - **Hint 3:** Enqueue each job as `{ name, remaining }`. While the queue is not empty: `job = dequeue()`; `slice = Math.min(quantum, job.remaining)`; `clock += slice`; `job.remaining -= slice`; if it is 0 record `[job.name, clock]`, else `enqueue(job)`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function roundRobin(jobs, quantum) {
    // TODO: simulate the scheduler and return [name, finishTime] pairs in finishing order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Deque With Two Indexes

- **Difficulty:** Intermediate
- **Concepts:** O(1) at both ends without a list, negative indexes, an object as storage
- **Problem description:** An array deque slides items on every front operation. Here is a faster design. Store the items in a plain **object** `items` under whole-number keys, and keep two numbers: `first` (the key of the front item) and `after` (the key **one past** the back item). A new deque has `first = 0` and `after = 0`. `addBack(value)` stores at key `after` and adds 1 to `after`. `addFront(value)` subtracts 1 from `first` and stores at key `first` (keys may become negative). Removing reads the item, `delete`s its key, and moves `first` or `after` inward. The size is `after - first`. Write all six moves plus `isEmpty` and `size`. `toArray` is given.
- **Input:** `addFront` and `addBack` receive any value.
- **Output:** Items or `undefined` (empty); `size()` a whole number.
- **Constraints:** No arrays inside the deque, no `shift` or `unshift`. Removal must delete the key, so `Object.keys(items).length` always equals `size()`.
- **Example:**

  ```text
  const deque = new IndexDeque();
  deque.addBack(2); deque.addBack(3); deque.addFront(1);
  deque.toArray() -> [1, 2, 3]      deque.first -> -1     deque.after -> 2     deque.size() -> 3
  deque.removeFront() -> 1          deque.removeBack() -> 3     deque.toArray() -> [2]
  new IndexDeque().removeBack() -> undefined
  ```

- **Explanation:** `2` goes to key 0 and `3` to key 1 (`after` is now 2). `addFront(1)` moves `first` to -1 and stores `1` at key -1. The deque is the keys from `first` (inclusive) to `after` (exclusive): `-1, 0, 1`.
- **Hints:**
  - **Hint 1:** The back item has key `after - 1`, not `after`.
  - **Hint 2:** For `removeBack`, move `after` down first, then read and delete that key. For `removeFront`, read and delete the key `first`, then move `first` up.
  - **Hint 3:** `removeFront`: if empty answer `undefined`; otherwise read the item at key `first`, delete that key, move `first` up by one and return the item. `removeBack` mirrors it, except that `after` moves down **before** the read.
- **Starter code:**

  ```js
  class IndexDeque {
    constructor() {
      this.items = {};
      this.first = 0;
      this.after = 0;
    }

    addFront(value) {
      // TODO: move first down by one and store the value at that key
    }

    addBack(value) {
      // TODO: store the value at key after, then move after up by one
    }

    removeFront() {
      // TODO: read, delete and return the item at key first (undefined when empty)
    }

    removeBack() {
      // TODO: move after down by one, then read, delete and return that item (undefined when empty)
    }

    peekFront() {
      // TODO: the item at key first without removing it (undefined when empty)
    }

    peekBack() {
      // TODO: the item at key after - 1 without removing it (undefined when empty)
    }

    isEmpty() {
      // TODO: true when first and after are equal
    }

    size() {
      // TODO: after minus first
    }

    toArray() {
      const values = [];
      for (let key = this.first; key < this.after; key += 1) {
        values.push(this.items[key]);
      }
      return values;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Linked Deque

- **Difficulty:** Medium
- **Concepts:** a doubly linked list, `prev` and `next`, keeping `head` and `tail` right at both ends
- **Problem description:** Build a deque from a **doubly linked list**: every node knows the node before it (`prev`) and after it (`next`), and the deque keeps `head` (the front), `tail` (the back) and `count`. Write `addFront`, `addBack`, `removeFront`, `removeBack`, `peekFront`, `peekBack` and `size`, all O(1). Every move has two cases (the deque is empty or not), and the removals must also reset the **other** end when the deque becomes empty. To check your `prev` links, write `toArrayReversed()`, which walks from the tail to the head and returns the values (the front-to-back walk `toArray` is given).
- **Input:** The adds receive any value.
- **Output:** Removed or peeked values (`undefined` when empty); `size()` a whole number; `toArrayReversed()` an array.
- **Constraints:** No arrays for storage. Every operation touches only the node at the end it works on and its neighbour.
- **Example:**

  ```text
  const deque = new LinkedDeque();
  deque.addBack(1); deque.addBack(2); deque.addFront(0);
  deque.toArray() -> [0, 1, 2]        deque.toArrayReversed() -> [2, 1, 0]
  deque.removeFront() -> 0            deque.removeBack() -> 2
  deque.peekFront() -> 1              deque.peekBack() -> 1        deque.size() -> 1
  deque.removeBack() -> 1             deque.head -> null           deque.tail -> null
  ```

- **Explanation:** Both walks must agree, which proves that `next` and `prev` are consistent. After two removals one node is left, and it is both the front and the back. Removing it empties the deque, so `head` and `tail` are both `null`.
- **Hints:**
  - **Hint 1:** Draw three nodes with arrows in both directions and decide which pointers change when you add or remove at the left end.
  - **Hint 2:** After removing the front, the new front's `prev` must be `null`, unless the deque is now empty, in which case `tail` must become `null` too.
  - **Hint 3:** `addFront`: new node's `next = head`; if `head` is `null` then `tail = node`, else `head.prev = node`; `head = node`; count up. `removeBack` is the mirror image of `removeFront`.
- **Starter code:**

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
      // TODO
    }

    addBack(value) {
      // TODO
    }

    removeFront() {
      // TODO: undefined when empty; reset tail when the deque becomes empty
    }

    removeBack() {
      // TODO: undefined when empty; reset head when the deque becomes empty
    }

    peekFront() {
      // TODO
    }

    peekBack() {
      // TODO
    }

    size() {
      // TODO
    }

    toArray() {
      const values = [];
      for (let node = this.head; node !== null; node = node.next) {
        values.push(node.value);
      }
      return values;
    }

    toArrayReversed() {
      // TODO: walk from the tail to the head using prev
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Circular Deque

- **Difficulty:** Medium
- **Concepts:** a fixed ring open at both ends, wrapping backwards, `count`
- **Problem description:** Build a deque in a fixed number of slots. The ring keeps `head` (the slot of the front) and `count`. `addBack(value)` writes at `(head + count) % capacity`. `addFront(value)` must move `head` **one slot backwards**, wrapping from slot 0 to the last slot, and write there. Both return `true`, or `false` if the deque is full. `removeFront()` clears and returns the item at `head` and moves `head` forward. `removeBack()` clears and returns the item at `(head + count - 1) % capacity`. Both removals return `undefined` when empty. Write `peekFront` and `peekBack` too. `isEmpty`, `isFull`, `size` and `toArray` are given.
- **Input:** `capacity` (at least 1) goes to the constructor; the adds receive any value.
- **Output:** `true` or `false` for the adds; items or `undefined` otherwise.
- **Constraints:** Allocate the slots once and never slide an item. Moving `head` backwards must never produce a negative index.
- **Example:**

  ```text
  const deque = new CircularDeque(3);
  deque.addBack(1) -> true     deque.addBack(2) -> true     deque.addFront(0) -> true
  deque.addBack(9) -> false    deque.slots -> [1, 2, 0]     deque.head -> 2
  deque.toArray()  -> [0, 1, 2]
  deque.removeBack() -> 2      deque.removeFront() -> 0     deque.head -> 0     deque.toArray() -> [1]
  ```

- **Explanation:** `1` and `2` fill slots 0 and 1. `addFront(0)` moves `head` back from 0 to slot 2 (wrapping), so the deque reads `0, 1, 2` starting at slot 2. Removing the back reads slot `(2 + 3 - 1) % 3 = 1`. Removing the front reads slot 2 and moves `head` forward to `(2 + 1) % 3 = 0`.
- **Hints:**
  - **Hint 1:** Going forward is `(index + 1) % capacity`. How do you go backward without a negative number?
  - **Hint 2:** Add the capacity before taking the remainder: `(index - 1 + capacity) % capacity`.
  - **Hint 3:** `addFront`: if full return `false`; `head = (head - 1 + capacity) % capacity`; `slots[head] = value`; `count + 1`. `removeBack`: `slot = (head + count - 1) % capacity`; clear it; `count - 1`.
- **Starter code:**

  ```js
  class CircularDeque {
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

    size() {
      return this.count;
    }

    addBack(value) {
      // TODO: false when full, otherwise write at (head + count) % capacity
    }

    addFront(value) {
      // TODO: false when full, otherwise move head one slot back (wrapping) and write there
    }

    removeFront() {
      // TODO: clear and return the item at head; move head forward; undefined when empty
    }

    removeBack() {
      // TODO: clear and return the item at (head + count - 1) % capacity; undefined when empty
    }

    peekFront() {
      // TODO
    }

    peekBack() {
      // TODO
    }

    toArray() {
      const values = [];
      for (let offset = 0; offset < this.count; offset += 1) {
        values.push(this.slots[(this.head + offset) % this.slots.length]);
      }
      return values;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Resizing Circular Queue

- **Difficulty:** Medium
- **Concepts:** doubling the capacity, unrolling a wrapped ring, amortized O(1)
- **Problem description:** A fixed ring refuses items when it is full. A **resizing** ring grows instead. `ResizingQueue` starts with 2 slots. When `enqueue` finds the ring full, it first calls `grow()`: allocate a new array with **double** the slots, copy the items **in queue order** into slots `0, 1, 2, ...` (so the front lands in slot 0, even if it was in the middle of the old ring), set `head` to 0, and use the new array. Then the new item is stored as usual at `(head + count) % capacity`. `dequeue`, `front`, `size` and `toArray` are given.
- **Input:** `enqueue` receives any value.
- **Output:** Nothing from `enqueue`. The ring never refuses.
- **Constraints:** Copy by reading `slots[(head + offset) % oldCapacity]` for offset 0 up to `count - 1`. Do not use `toArray`, `concat` or `slice` for the copy.
- **Example:**

  ```text
  const queue = new ResizingQueue();
  queue.enqueue('a'); queue.enqueue('b');     queue.slots.length -> 2
  queue.dequeue() -> 'a'                      queue.head -> 1
  queue.enqueue('c');                         queue.slots -> ['c', 'b']     (wrapped into slot 0)
  queue.enqueue('d');                         queue.slots.length -> 4
  queue.slots -> ['b', 'c', 'd', undefined]   queue.head -> 0     queue.toArray() -> ['b', 'c', 'd']
  ```

- **Explanation:** The ring `['c', 'b']` is full with `head = 1`, so the queue order is `b, c`. Growing copies `b` into slot 0 and `c` into slot 1 (**unrolling** the wrap), and `d` goes into slot 2.
- **Hints:**
  - **Hint 1:** Why can you not just copy the old array as it is into the first half of the new one?
  - **Hint 2:** The new array has a different capacity, so the old wrap-around no longer makes sense. Copy in queue order, starting at the old `head`.
  - **Hint 3:** `grow`: `bigger = new Array(old length * 2).fill(undefined)`. For `offset` from 0 to `count - 1`: `bigger[offset] = slots[(head + offset) % old length]`. Then `slots = bigger`, `head = 0`.
- **Starter code:**

  ```js
  class ResizingQueue {
    constructor() {
      this.slots = new Array(2).fill(undefined);
      this.head = 0;
      this.count = 0;
    }

    grow() {
      // TODO: double the capacity, copying the items in queue order to slots 0, 1, 2, ...
    }

    enqueue(value) {
      // TODO: grow first when full, then store at (head + count) % capacity
    }

    dequeue() {
      if (this.count === 0) {
        return undefined;
      }
      const value = this.slots[this.head];
      this.slots[this.head] = undefined;
      this.head = (this.head + 1) % this.slots.length;
      this.count -= 1;
      return value;
    }

    front() {
      return this.count === 0 ? undefined : this.slots[this.head];
    }

    size() {
      return this.count;
    }

    toArray() {
      const values = [];
      for (let offset = 0; offset < this.count; offset += 1) {
        values.push(this.slots[(this.head + offset) % this.slots.length]);
      }
      return values;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Students and Sandwiches

- **Difficulty:** Medium
- **Concepts:** a queue against a stack, a stop rule for a rotation
- **Problem description:** A cafeteria has a stack of sandwiches, each type `0` (round) or `1` (square), and a queue of students, each preferring type `0` or `1`. Repeat: look at the student at the **front** and at the sandwich on **top**. If the student prefers it, they take it and both leave. Otherwise the student goes to the **back** of the queue. Stop when every student still waiting refuses the top sandwich. Return how many students could not eat. The sandwiches are given in an array with the **top sandwich first**.
- **Input:** `students`: an array of 0 and 1 (front first); `sandwiches`: an array of 0 and 1 (top first), the same length.
- **Output:** The number of students left unfed.
- **Constraints:** At most 100 students. Uses the Queue kit. Use a counter of consecutive refusals to know when to stop; do not loop forever.
- **Example:**

  ```text
  Input:  unableToEat([1, 1, 0, 0], [0, 1, 0, 1])          Output: 0
  Input:  unableToEat([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1])   Output: 3
  Input:  unableToEat([1, 1], [0, 0])                       Output: 2
  ```

- **Explanation:** In the second example the first student (a `1`) takes the top sandwich (a `1`). The top is now a `0`, and the line is `1 1 0 0 1`: the two `1`s step back, the two `0`s eat the next two sandwiches, and then the top is a `0` again while only three `1`s remain. All three refuse, so three students stay hungry. In the third example nobody wants a round sandwich.
- **Hints:**
  - **Hint 1:** The sandwich stack never changes except when someone eats: keep an index to the top sandwich.
  - **Hint 2:** Count refusals in a row. If the count reaches the number of students waiting, everybody refused the top sandwich, so nobody will ever take it.
  - **Hint 3:** `misses = 0`. While the queue is not empty and `misses < size()`: `student = dequeue()`; if `student === sandwiches[top]`, `top + 1` and `misses = 0`; otherwise `enqueue(student)` and `misses + 1`. Return `size()`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function unableToEat(students, sandwiches) {
    // TODO: simulate the line and return how many students stay hungry
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Reveal Cards in Increasing Order

- **Difficulty:** Medium
- **Concepts:** simulating a process on positions, not values
- **Problem description:** A deck of distinct numbers is dealt face down in some order you choose. The dealer repeats this: **reveal the top card** (remove it from the deck), and then, if cards remain, **move the new top card to the bottom** of the deck. You want the revealed cards to come out in **increasing** order. Return an arrangement of the deck (top first) that makes this happen.
- **Input:** `deck`: an array of 0 to 1000 distinct whole numbers.
- **Output:** An array: the deck arranged top first.
- **Constraints:** Uses the Queue kit. You may sort a copy of the deck, but do not change the input array.
- **Example:**

  ```text
  Input:  revealOrder([17, 13, 11, 2, 3, 5, 7])    Output: [2, 13, 3, 11, 5, 17, 7]
  Input:  revealOrder([3, 1, 2])                   Output: [1, 3, 2]
  Input:  revealOrder([5])                         Output: [5]
  ```

- **Explanation:** For `[3, 1, 2]`: position 0 is revealed first, so it gets `1`. Then the card at position 1 moves to the bottom, and position 2 is revealed second, so it gets `2`. Position 1 is revealed last and gets `3`. The deck is `[1, 3, 2]`.
- **Hints:**
  - **Hint 1:** Run the dealer's process once on **positions** `0, 1, ..., n - 1` and write down the order in which positions are revealed.
  - **Hint 2:** The first revealed position must receive the smallest card, the second the next smallest, and so on.
  - **Hint 3:** Sort a copy ascending. `positions = queueOf([0 .. n - 1])`. For each card in sorted order: `slot = dequeue()`; `result[slot] = card`; if the queue is not empty, `enqueue(dequeue())`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function revealOrder(deck) {
    // TODO: simulate the reveal process on positions and return the arranged deck
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Senate Voting

- **Difficulty:** Medium
- **Concepts:** two queues of positions, comparing fronts, re-entering a later round
- **Problem description:** A senate has senators from two parties, `'R'` (Radiant) and `'D'` (Dire). They vote in rounds, in the order of the string, and the order repeats round after round. On their turn a senator **bans the next opposing senator who still has a vote** (looking forward in the voting order, wrapping into the next round). A banned senator never votes again. If a senator's turn comes and no opposing senator is left, their party wins. Return `'Radiant'` or `'Dire'`. Hint: keep one queue of **positions** per party. The senator with the smaller position acts first, so they ban the other one, and they return to their queue as `position + n` (their turn in the next round) where `n` is the total number of senators.
- **Input:** `senate`: a string of `'R'` and `'D'`, at least one character.
- **Output:** `'Radiant'` or `'Dire'`.
- **Constraints:** `1 <= senate.length <= 10000`. Uses the Queue kit.
- **Example:**

  ```text
  Input:  winningParty('RD')       Output: 'Radiant'
  Input:  winningParty('RDD')      Output: 'Dire'
  Input:  winningParty('DDRRR')    Output: 'Dire'
  ```

- **Explanation:** In `RD`, the `R` at position 0 acts first and bans the `D`. In `RDD`, `R` bans `D` (position 1) and returns as position 3; then the other `D` (position 2) acts before it and bans it. In `DDRRR`, the two `D`s each ban an `R`; the last `R` bans one `D`; and the last `D` then bans it, even though `D` started in the minority.
- **Hints:**
  - **Hint 1:** Who acts next? Compare the two earliest positions: the smaller one comes first in the voting order.
  - **Hint 2:** The one who acts bans the other, so the banned position is removed. The actor must vote again in the next round.
  - **Hint 3:** Build `radiant` and `dire` queues of positions. While both are not empty: take both fronts `r` and `d`; if `r < d`, put `r + n` back on the radiant queue; otherwise put `d + n` on the dire queue. The party whose queue is non-empty wins.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function winningParty(senate) {
    // TODO: simulate with one queue of positions per party
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Single Teller: Waiting Times

- **Difficulty:** Medium
- **Concepts:** an event simulation with arrival times, a clock that can jump over idle time
- **Problem description:** One bank teller serves customers first come, first served. Each customer is `[arrivalTime, serviceTime]`, and the list is sorted by arrival time. The teller starts a customer as soon as both the teller is free and the customer has arrived. A customer's **waiting time** is the time between their arrival and the moment their service starts. Return the waiting time of every customer in the original order. Keep a clock, a queue of customers who have arrived and are waiting, and an index to the next customer who has not yet arrived. When the queue is empty, the clock jumps forward to the next arrival.
- **Input:** `customers`: an array of `[arrivalTime, serviceTime]` pairs, sorted by arrival time; `serviceTime >= 1`.
- **Output:** An array of waiting times.
- **Constraints:** At most 1000 customers. Uses the Queue kit.
- **Example:**

  ```text
  Input:  waitingTimes([[0, 3], [1, 2], [2, 1], [10, 2]])    Output: [0, 2, 3, 0]
  Input:  waitingTimes([[5, 1]])                             Output: [0]
  Input:  waitingTimes([])                                   Output: []
  ```

- **Explanation:** The first customer starts at time 0 (wait 0) and finishes at 3. Customers 2 and 3 have arrived (at 1 and 2). Customer 2 starts at 3 (wait 2) and finishes at 5. Customer 3 starts at 5 (wait 3) and finishes at 6. The teller is idle until the last customer arrives at 10, who waits 0.
- **Hints:**
  - **Hint 1:** At any moment, who is in the line? Everyone who has arrived by `clock` and has not started.
  - **Hint 2:** Before serving, enqueue every customer whose arrival time is at most `clock`. If the line is still empty, move the clock forward to the next arrival first.
  - **Hint 3:** While customers remain (not yet arrived, or in the line): if the line is empty, `clock = max(clock, arrival of the next)`. Enqueue all who arrived. Serve the front: its wait is `clock - arrival`; then `clock += serviceTime`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function waitingTimes(customers) {
    // TODO: simulate the teller and return each customer's waiting time in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Interleave the Halves of a Queue

- **Difficulty:** Medium
- **Concepts:** rearranging with queue operations only, a helper queue, rotation
- **Problem description:** A queue holds an **even** number `2n` of items: the first half `a1 ... an` and the second half `b1 ... bn`. Rearrange it **in place** so that it reads `a1, b1, a2, b2, ..., an, bn` from the front. You may use only queue operations and **one** extra queue. Plan: move the first half into the helper queue; then, `n` times, enqueue the helper's front into the main queue (a new `a`) and rotate the main queue's front to its back (the matching `b`).
- **Input:** `queue`: a Queue kit queue with an even number of items (possibly zero).
- **Output:** Nothing; the queue itself is changed.
- **Constraints:** No arrays, no `toArray` inside your function. Uses the Queue kit.
- **Example:**

  ```text
  Input:  queue [1, 2, 3, 4, 5, 6]    Result: queue [1, 4, 2, 5, 3, 6]
  Input:  queue [1, 2, 3, 4]          Result: queue [1, 3, 2, 4]
  Input:  queue []                    Result: queue []
  ```

- **Explanation:** For `1 2 3 4 5 6`: the helper takes `1 2 3`, the main queue is `4 5 6`. Round 1: enqueue `1` (main: `4 5 6 1`), rotate `4` (main: `5 6 1 4`). Round 2: enqueue `2`, rotate `5`: `6 1 4 2 5`. Round 3: enqueue `3`, rotate `6`: `1 4 2 5 3 6`.
- **Hints:**
  - **Hint 1:** Each round must add one item from the first half and one from the second half, in that order, to the back.
  - **Hint 2:** After the first half has been moved out, the second half is at the front of the main queue, waiting to be rotated.
  - **Hint 3:** `half = size() / 2`. Move `half` items from the main queue into `helper`. Then `half` times: `queue.enqueue(helper.dequeue())`; `queue.enqueue(queue.dequeue())`.
- **Starter code:**

  ```js
  // Uses the Queue kit from "How to use this file".
  function interleaveHalves(queue) {
    // TODO: interleave the two halves in place using one helper queue
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Bounded Undo History

- **Difficulty:** Medium
- **Concepts:** a deque that drops from the old end, undo from the new end
- **Problem description:** An editor remembers only the last `limit` actions, to save memory. Write `UndoHistory`. `record(action)` adds an action at the **back** (the newest end); if the history now holds more than `limit` actions, the **oldest** one (at the front) is forgotten. `undo()` removes and returns the **newest** action (the back), or `undefined` when the history is empty. `size()` is the number of remembered actions, and `history()` returns them oldest first (given). A stack could undo, but only a deque can also forget from the other end.
- **Input:** `limit`: a whole number, at least 1. `action`: any value.
- **Output:** `undo` returns an action or `undefined`; `size` a whole number.
- **Constraints:** Uses the Deque kit. Each operation should do O(1) deque work.
- **Example:**

  ```text
  const history = new UndoHistory(3);
  history.record('a'); history.record('b'); history.record('c'); history.record('d');
  history.history() -> ['b', 'c', 'd']       (a was forgotten)
  history.undo() -> 'd'     history.undo() -> 'c'
  history.record('e');      history.history() -> ['b', 'e']    history.size() -> 2
  history.undo() -> 'e'     history.undo() -> 'b'     history.undo() -> undefined
  ```

- **Explanation:** The fourth action pushes the history over the limit of 3, so `a`, the oldest, is dropped from the front. Undo takes from the back, so it returns `d`, then `c`. The next record is added behind `b`.
- **Hints:**
  - **Hint 1:** Which end holds the newest action, and which the oldest?
  - **Hint 2:** Adding and undoing use the same end. Forgetting uses the opposite end.
  - **Hint 3:** `record`: `addBack(action)`; if `size() > limit`: `removeFront()`. `undo`: `removeBack()`.
- **Starter code:**

  ```js
  // Uses the Deque kit from "How to use this file".
  class UndoHistory {
    constructor(limit) {
      this.limit = limit;
      this.actions = new Deque();
    }

    record(action) {
      // TODO: add as the newest action; forget the oldest when over the limit
    }

    undo() {
      // TODO: remove and return the newest action (undefined when empty)
    }

    size() {
      // TODO: how many actions are remembered
    }

    history() {
      return this.actions.toArray(); // oldest first
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a Music Player Queue

- **Difficulty:** Medium
- **Concepts:** one deque and one stack working together
- **Problem description:** Design the queue behind a music player. It keeps a **deque** of songs waiting (`upNext`), a **stack** of songs already played (`history`, an array with `push` and `pop`) and the `current` song (`null` at the start). Operations: `addToQueue(song)` adds at the **back** of `upNext`. `playNext(song)` adds at the **front** of `upNext` (it plays right after the current one). `next()` moves the current song onto `history` (if there is one), removes the front of `upNext` and makes it current, returning its name; if `upNext` is empty it returns `null` and changes nothing. `previous()` returns to the last played song: the current song goes back to the **front** of `upNext`, the top of `history` becomes current and is returned; if `history` is empty it returns `null` and changes nothing. `current()` returns the current song (or `null`), and `upcoming()` returns `upNext` front first as an array.
- **Input:** `song`: a string.
- **Output:** Song names or `null`; arrays for `upcoming()`.
- **Constraints:** Uses the Deque kit and an array stack. Every operation is O(1) apart from `upcoming()`.
- **Example:**

  ```text
  const player = new MusicPlayer();
  player.addToQueue('A'); player.addToQueue('B'); player.playNext('X');
  player.upcoming() -> ['X', 'A', 'B']
  player.next() -> 'X'        player.next() -> 'A'        player.current() -> 'A'
  player.previous() -> 'X'    player.upcoming() -> ['A', 'B']
  player.next() -> 'A'        player.next() -> 'B'        player.next() -> null
  player.current() -> 'B'
  ```

- **Explanation:** `X` was put at the front, so it plays first. After `X` and `A` have played, `previous()` goes back to `X` and puts `A` back at the front of the queue, so the following `next()` replays `A`, then `B`. A further `next()` finds nothing waiting and answers `null`; `B` stays current.
- **Hints:**
  - **Hint 1:** Which songs can still be reached from the front, and which from the history?
  - **Hint 2:** `next` and `previous` are mirror images: one moves a song from `upNext` to `current` (pushing the old current to the history), the other undoes that.
  - **Hint 3:** `next`: if `upNext` is empty return `null`; if `current` is not `null`, push it onto `history`; `current = removeFront()`. `previous`: if `history` is empty return `null`; if `current` is not `null`, `addFront(current)`; `current = history.pop()`.
- **Starter code:**

  ```js
  // Uses the Deque kit from "How to use this file".
  class MusicPlayer {
    constructor() {
      this.upNext = new Deque();
      this.history = []; // a stack: push and pop only
      this.currentSong = null;
    }

    addToQueue(song) {
      // TODO: add at the back of upNext
    }

    playNext(song) {
      // TODO: add at the front of upNext
    }

    next() {
      // TODO: play the front of upNext, remembering the current song in history
    }

    previous() {
      // TODO: go back to the last played song, returning the current one to the front of upNext
    }

    current() {
      return this.currentSong;
    }

    upcoming() {
      return this.upNext.toArray();
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

- [ ] I solved Problems 1-10 and can write an array-based queue and a linked queue (with head and tail) from memory.
- [ ] I can say, for any operation, what happens on an empty queue.
- [ ] I can explain why `shift` is slow and how a head index (12, 31), a linked list (6, 7, 14) and a ring (21, 22, 43) avoid it.
- [ ] I can write deque operations at both ends (17-19, 40-42) and say what each storage choice costs.
- [ ] I can build a queue from two stacks (32, 33) and a stack from queues (34, 35), and explain the amortized cost.
- [ ] I can simulate waiting lines with a queue (23, 24, 38, 39, 44, 46, 47).
- [ ] I can keep a window of recent items by expiring from the front (25, 26, 37, 49).
- [ ] I can combine a queue with a stack or a deque in a small design (36, 49, 50).
- [ ] For each problem I solved, I can state its time and space cost and what `n` is.

## Solutions and Explanations

### Solution 01: Start an Array Queue

```js
const assert = require('node:assert/strict');

class ArrayQueue {
  constructor() {
    this.items = []; // the front is items[0]; the back is the last item
  }

  enqueue(value) {
    this.items.push(value);
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }
}

const line = new ArrayQueue();
assert.equal(line.isEmpty(), true);
assert.equal(line.size(), 0);
line.enqueue('a');
line.enqueue('b');
assert.equal(line.size(), 2);
assert.equal(line.isEmpty(), false);
assert.deepEqual(line.items, ['a', 'b']); // the older value is at index 0: the front

const other = new ArrayQueue(); // additional test: two queues do not share storage
other.enqueue(1);
assert.equal(line.size(), 2);
assert.equal(other.size(), 1);
console.log('Solution 01: all tests passed');
```

**Approach:** The constructor runs once per `new ArrayQueue()`, so writing `this.items = []` there gives every queue its own array. `enqueue` appends at the end, which is the back. `size` is the array's length, and `isEmpty` asks whether that length is `0`.

**Dry run:**

| Step | Call | `items` | Result |
|---|---|---|---|
| 1 | `new ArrayQueue()` | `[]` | |
| 2 | `isEmpty()` | `[]` | `true` |
| 3 | `enqueue('a')` | `['a']` | |
| 4 | `enqueue('b')` | `['a', 'b']` | |
| 5 | `size()` | `['a', 'b']` | `2` |

**Time complexity:** O(1) per call (`enqueue` is O(1) amortized: the array occasionally grows).

**Space complexity:** O(n) for the n stored items; each call uses O(1) auxiliary space.

**Edge cases:** A new queue is empty (`size()` is `0`); two queues never share items because each constructor call creates a new array.

**Additional test:** A second queue has its own size (asserted above).

### Solution 02: Look at the Front

```js
const assert = require('node:assert/strict');

class ArrayQueue {
  constructor() {
    this.items = [];
  }

  enqueue(value) {
    this.items.push(value);
  }

  size() {
    return this.items.length;
  }

  front() {
    if (this.items.length === 0) {
      return undefined; // nobody is waiting
    }
    return this.items[0];
  }
}

const line = new ArrayQueue();
assert.equal(new ArrayQueue().front(), undefined);
line.enqueue('a');
line.enqueue('b');
line.enqueue('c');
assert.equal(line.front(), 'a');
assert.equal(line.size(), 3); // looking removed nothing
assert.equal(line.front(), 'a'); // and can be repeated

const falsy = new ArrayQueue(); // additional test: falsy values are real items
falsy.enqueue(0);
assert.equal(falsy.front(), 0);
falsy.enqueue('');
assert.equal(falsy.front(), 0);
console.log('Solution 02: all tests passed');
```

**Approach:** The person who has waited longest is at index 0, so `front` reads that slot and changes nothing. The empty check comes first so the rule "an empty queue answers `undefined`" is written in the code rather than left to an accident of indexing. We test the length, not the value, so `0` and `''` are returned correctly.

**Dry run (queue with `a`, `b`, `c`):**

| Call | `items` | Returned |
|---|---|---|
| `front()` | `['a', 'b', 'c']` | `'a'` |
| `front()` again | `['a', 'b', 'c']` | `'a'` (nothing changed) |
| `front()` on an empty queue | `[]` | `undefined` (guard) |

**Time complexity:** O(1). One index read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty queue gives `undefined`; falsy items such as `0` and `''` are returned correctly.

**Additional test:** After enqueuing `0` and then `''`, the front is still `0` (asserted above).

### Solution 03: Dequeue From the Front

```js
const assert = require('node:assert/strict');

class ArrayQueue {
  constructor() {
    this.items = [];
  }

  enqueue(value) {
    this.items.push(value);
  }

  front() {
    return this.items[0];
  }

  size() {
    return this.items.length;
  }

  dequeue() {
    if (this.items.length === 0) {
      return undefined; // underflow: nothing to remove, nothing changes
    }
    return this.items.shift();
  }
}

const line = new ArrayQueue();
line.enqueue(1);
line.enqueue(2);
line.enqueue(3);
assert.equal(line.dequeue(), 1);
assert.equal(line.dequeue(), 2);
assert.equal(line.size(), 1);
assert.equal(line.dequeue(), 3);
assert.equal(line.dequeue(), undefined);
assert.equal(line.size(), 0);

line.enqueue('again'); // additional test: usable after being emptied
assert.equal(line.front(), 'again');
assert.equal(line.dequeue(), 'again');
console.log('Solution 03: all tests passed');
```

**Approach:** The array's `shift` removes the first item and returns it, which is exactly what a queue's `dequeue` must do. The guard for the empty queue makes "returns `undefined`, changes nothing" explicit. The difference from `front`: the size drops by one.

**Dry run:**

| Call | `items` before | Returned | `items` after |
|---|---|---|---|
| `dequeue()` | `[1, 2, 3]` | `1` | `[2, 3]` |
| `dequeue()` | `[2, 3]` | `2` | `[3]` |
| `dequeue()` | `[3]` | `3` | `[]` |
| `dequeue()` | `[]` | `undefined` | `[]` |

**Time complexity:** O(n) per call in the textbook model, where n is the number of items in the queue: `shift` slides the n - 1 remaining items one place left. (Engines can optimise `shift` for small arrays, but the analysis plans for O(n).)

**Space complexity:** O(1) auxiliary.

**Edge cases:** Dequeuing an empty queue returns `undefined` and leaves it empty; a queue can be reused after it was emptied.

**Additional test:** Enqueue `'again'` after emptying, then look at it and dequeue it (asserted above).

### Solution 04: Replay the Line

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function replayLine(commands) {
  const queue = new Queue();
  for (const command of commands) {
    if (command[0] === 'enqueue') {
      queue.enqueue(command[1]);
    } else if (command[0] === 'dequeue') {
      queue.dequeue(); // dequeuing an empty queue returns undefined and changes nothing
    }
  }
  return queue.toArray();
}

assert.deepEqual(replayLine([['enqueue', 'a'], ['enqueue', 'b'], ['dequeue'], ['enqueue', 'c']]), ['b', 'c']);
assert.deepEqual(replayLine([['dequeue'], ['enqueue', 5]]), [5]);
assert.deepEqual(replayLine([]), []);
assert.deepEqual(replayLine([['enqueue', 'x'], ['dequeue'], ['dequeue']]), []); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** The queue does the remembering; we only translate each command into one call. Looking at `command[0]` chooses between `enqueue` and `dequeue`. Because our queue answers `undefined` when dequeuing an empty queue, the "do nothing" rule needs no extra code. `toArray()` lists the survivors from the front to the back.

**Dry run (first example):**

| Command | Queue after, front first |
|---|---|
| `['enqueue', 'a']` | `[a]` |
| `['enqueue', 'b']` | `[a, b]` |
| `['dequeue']` | `[b]` |
| `['enqueue', 'c']` | `[b, c]` |

**Time complexity:** O(c + n) for c commands and n items left: each command is O(1), and `toArray` visits the n survivors.

**Space complexity:** O(n) for the queue and the returned array; O(1) auxiliary besides them.

**Edge cases:** No commands gives `[]`; dequeues on an empty queue are ignored.

**Additional test:** `[['enqueue', 'x'], ['dequeue'], ['dequeue']]` returns `[]` (asserted above).

### Solution 05: Queue Order Versus Stack Order

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function drainBoth(values) {
  const queue = queueOf(values);
  const stack = []; // an array used as a stack: push and pop only
  for (const value of values) {
    stack.push(value);
  }

  const queueOrder = [];
  while (!queue.isEmpty()) {
    queueOrder.push(queue.dequeue());
  }
  const stackOrder = [];
  while (stack.length > 0) {
    stackOrder.push(stack.pop());
  }
  return [queueOrder, stackOrder];
}

assert.deepEqual(drainBoth([1, 2, 3]), [[1, 2, 3], [3, 2, 1]]);
assert.deepEqual(drainBoth([]), [[], []]);
assert.deepEqual(drainBoth(['x']), [['x'], ['x']]);
assert.deepEqual(drainBoth(['a', 'b']), [['a', 'b'], ['b', 'a']]); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** Both structures receive the values in the same order. The queue hands back the **oldest** first (FIFO), so its order matches the input. The stack hands back the **newest** first (LIFO), so its order is reversed. Each `while` loop drains one structure completely.

**Dry run (`drainBoth([1, 2, 3])`):**

| Step | Queue (front first) | Stack (top first) | Output so far |
|---|---|---|---|
| after loading | `[1, 2, 3]` | `[3, 2, 1]` | |
| dequeue and pop | `[2, 3]` | `[2, 1]` | queueOrder `[1]`, stackOrder `[3]` |
| dequeue and pop | `[3]` | `[1]` | queueOrder `[1, 2]`, stackOrder `[3, 2]` |
| dequeue and pop | `[]` | `[]` | queueOrder `[1, 2, 3]`, stackOrder `[3, 2, 1]` |

**Time complexity:** O(n) for n values: each is enqueued, pushed, dequeued and popped once.

**Space complexity:** O(n) auxiliary for the queue and the stack, plus the O(n) result.

**Edge cases:** An empty input gives two empty orders; one value gives the same order twice.

**Additional test:** `['a', 'b']` gives `[['a', 'b'], ['b', 'a']]` (asserted above).

### Solution 06: Start a Linked Queue

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

class LinkedQueue {
  constructor() {
    this.head = null; // the front
    this.tail = null; // the back
    this.count = 0;
  }

  enqueue(value) {
    const node = new ListNode(value);
    if (this.tail === null) {
      this.head = node; // the first node is both front and back
    } else {
      this.tail.next = node; // hang the newcomer behind the old back
    }
    this.tail = node;
    this.count += 1;
  }

  size() {
    return this.count;
  }

  isEmpty() {
    return this.head === null;
  }
}

const line = new LinkedQueue();
assert.equal(line.isEmpty(), true);
line.enqueue('a');
line.enqueue('b');
line.enqueue('c');
assert.equal(line.head.value, 'a');
assert.equal(line.head.next.value, 'b');
assert.equal(line.tail.value, 'c');
assert.equal(line.tail.next, null);
assert.equal(line.size(), 3);
assert.equal(line.isEmpty(), false);

const single = new LinkedQueue(); // additional test: one node is head and tail at once
single.enqueue(7);
assert.equal(single.head, single.tail);
console.log('Solution 06: all tests passed');
```

**Approach:** Remembering the tail makes joining the line O(1): we never walk the chain. There are two cases. In an empty queue the new node becomes the head **and** the tail. Otherwise the old tail's `next` is pointed at the new node, and only then does `tail` move to it. `count` goes up in both cases.

**Dry run:**

| Step | Call | Chain, front to back | `head` | `tail` | `count` |
|---|---|---|---|---|---|
| 0 | start | (empty) | null | null | 0 |
| 1 | `enqueue('a')` | a | a | a | 1 |
| 2 | `enqueue('b')` | a, b | a | b | 2 |
| 3 | `enqueue('c')` | a, b, c | a | c | 3 |

**Time complexity:** O(1) for each call. No loop, no walk.

**Space complexity:** O(n) for the n nodes; O(1) auxiliary per call.

**Edge cases:** The first enqueue sets both `head` and `tail`; the last node's `next` stays `null`.

**Additional test:** After one enqueue, `head` and `tail` are the same node (asserted above).

### Solution 07: Linked Queue: Front, Back and Dequeue

```js
const assert = require('node:assert/strict');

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

  front() {
    return this.head === null ? undefined : this.head.value;
  }

  back() {
    return this.tail === null ? undefined : this.tail.value;
  }

  dequeue() {
    if (this.head === null) {
      return undefined;
    }
    const removed = this.head; // remember it before the head moves
    this.head = removed.next;
    if (this.head === null) {
      this.tail = null; // the queue is empty: forget the back as well
    }
    this.count -= 1;
    return removed.value;
  }

  size() {
    return this.count;
  }
}

const line = new LinkedQueue();
assert.equal(line.front(), undefined);
assert.equal(line.back(), undefined);
line.enqueue(1);
line.enqueue(2);
assert.equal(line.front(), 1);
assert.equal(line.back(), 2);
assert.equal(line.dequeue(), 1);
assert.equal(line.dequeue(), 2);
assert.equal(line.dequeue(), undefined);
assert.equal(line.tail, null);
assert.equal(line.size(), 0);

line.enqueue(9); // additional test: the queue works again after being emptied
assert.equal(line.front(), 9);
assert.equal(line.back(), 9);
assert.equal(line.size(), 1);
console.log('Solution 07: all tests passed');
```

**Approach:** `dequeue` saves the head node in `removed`, moves `head` to the second node, and returns the saved value. The one extra step is tempting to skip: if the new `head` is `null`, the queue just became empty, so `tail` must be set to `null` too. Otherwise the next `enqueue` would see a non-null tail and attach to a node that has already left. `front` and `back` only read.

**Dry run:**

| Step | Call | `head` | `tail` | `count` | Returned |
|---|---|---|---|---|---|
| 1 | `enqueue(1)` | 1 | 1 | 1 | |
| 2 | `enqueue(2)` | 1 | 2 | 2 | |
| 3 | `dequeue()` | 2 | 2 | 1 | `1` |
| 4 | `dequeue()` | null | **null** | 0 | `2` |
| 5 | `dequeue()` | null | null | 0 | `undefined` |
| 6 | `enqueue(9)` | 9 | 9 | 1 | |

**Time complexity:** O(1) for every method.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty queue answers `undefined` for all three; dequeuing the last item resets `tail`; a one-item queue has the same front and back.

**Additional test:** Enqueue after emptying, then check front, back and size (asserted above).

### Solution 08: Show the Line Front to Back

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) { this.value = value; this.next = next; }
}

// A linked queue: head is the FRONT, tail is the BACK.
class LinkedQueue {
  constructor() { this.head = null; this.tail = null; this.count = 0; }
  enqueue(value) {
    const node = new ListNode(value);
    if (this.tail === null) this.head = node;
    else this.tail.next = node;
    this.tail = node;
    this.count += 1;
  }
  dequeue() {
    if (this.head === null) return undefined;
    const removed = this.head;
    this.head = removed.next;
    if (this.head === null) this.tail = null;
    this.count -= 1;
    return removed.value;
  }
  front() { return this.head === null ? undefined : this.head.value; }
  back() { return this.tail === null ? undefined : this.tail.value; }
  isEmpty() { return this.head === null; }
  size() { return this.count; }
  toArray() {
    const values = [];
    for (let node = this.head; node !== null; node = node.next) values.push(node.value);
    return values;
  }
}

function lineToString(queue) {
  if (queue.head === null) {
    return '(empty)';
  }
  const parts = [];
  let current = queue.head; // start at the front
  while (current !== null) {
    parts.push(String(current.value));
    current = current.next;
  }
  return parts.join(' -> ');
}

const line = new LinkedQueue();
assert.equal(lineToString(line), '(empty)');
line.enqueue('a');
line.enqueue('b');
line.enqueue('c');
assert.equal(lineToString(line), 'a -> b -> c');
assert.equal(line.size(), 3); // walking changed nothing
assert.equal(line.front(), 'a');

const single = new LinkedQueue(); // additional test: one number
single.enqueue(7);
assert.equal(lineToString(single), '7');
console.log('Solution 08: all tests passed');
```

**Approach:** This is the ordinary linked-list walk: begin at `head` (the front) and follow `next` until `null`. Because we only read, the queue is left alone. `String(...)` turns numbers into text so that `join` gives a uniform result, and the empty queue is answered before the loop.

**Dry run (queue with a, b, c):**

| Step | `current` | `parts` after |
|---|---|---|
| start | a | `[]` |
| push `'a'`, move on | b | `['a']` |
| push `'b'`, move on | c | `['a', 'b']` |
| push `'c'`, move on | null | `['a', 'b', 'c']` |

The loop ends; `join(' -> ')` gives `'a -> b -> c'`.

**Time complexity:** O(n) for n items: one visit per node.

**Space complexity:** O(n) auxiliary for `parts` and the result string.

**Edge cases:** An empty queue gives `'(empty)'`; a one-item queue has no arrow.

**Additional test:** A queue holding only the number `7` gives `'7'` (asserted above).

### Solution 09: Throw on an Empty Dequeue

```js
const assert = require('node:assert/strict');

class StrictQueue {
  constructor() {
    this.items = [];
  }

  enqueue(value) {
    this.items.push(value);
  }

  isEmpty() {
    return this.items.length === 0;
  }

  dequeue() {
    if (this.isEmpty()) {
      throw new Error('queue is empty');
    }
    return this.items.shift();
  }

  front() {
    if (this.isEmpty()) {
      throw new Error('queue is empty');
    }
    return this.items[0];
  }
}

const line = new StrictQueue();
line.enqueue('a');
assert.equal(line.front(), 'a');
assert.equal(line.dequeue(), 'a');
assert.throws(() => line.dequeue(), { message: 'queue is empty' });
assert.throws(() => line.front(), { message: 'queue is empty' });

assert.throws(() => new StrictQueue().dequeue(), Error); // additional test: a fresh queue throws too
console.log('Solution 09: all tests passed');
```

**Approach:** Each method starts with the same guard. `throw` leaves the method immediately, so the array is never touched when the queue is empty. Callers who want to avoid the error ask `isEmpty()` first. Which style is better (returning `undefined` or throwing) depends on whether "empty" is a normal event or a bug.

**Dry run:**

| Call | `items` | Result |
|---|---|---|
| `enqueue('a')` | `['a']` | |
| `front()` | `['a']` | `'a'` |
| `dequeue()` | `[]` | `'a'` |
| `dequeue()` | `[]` | throws `Error: queue is empty` |
| `front()` | `[]` | throws `Error: queue is empty` |

**Time complexity:** O(1) for the guard and `front`; `dequeue` is O(n) in the textbook model because of `shift`, where n is the queue length.

**Space complexity:** O(1) auxiliary (the error object aside).

**Edge cases:** A queue that was never filled and a queue that was emptied both throw.

**Additional test:** A brand-new queue throws on `dequeue` (asserted above).

### Solution 10: Serve the First K

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function serveFirst(queue, k) {
  const served = [];
  while (served.length < k && !queue.isEmpty()) {
    served.push(queue.dequeue());
  }
  return served;
}

const line = queueOf(['a', 'b', 'c', 'd']);
assert.deepEqual(serveFirst(line, 2), ['a', 'b']);
assert.deepEqual(line.toArray(), ['c', 'd']); // the rest keep waiting
const short = queueOf(['x']);
assert.deepEqual(serveFirst(short, 5), ['x']);
assert.equal(short.isEmpty(), true);
assert.deepEqual(serveFirst(queueOf(['p', 'q']), 0), []);
assert.deepEqual(serveFirst(new Queue(), 3), []); // additional test: nobody waiting
console.log('Solution 10: all tests passed');
```

**Approach:** There are two reasons to stop: the limit `k` has been reached, or nobody is left. The loop condition checks both, and `&&` makes the `dequeue` safe because it only runs when the queue is not empty. Each served customer is added to `served` in the order of service.

**Dry run (serve 2 from the queue a, b, c, d):**

| Check | `served.length < 2` | `queue.isEmpty()` | Action | `served` | Queue |
|---|---|---|---|---|---|
| 1 | true | false | dequeue `a` | `['a']` | `[b, c, d]` |
| 2 | true | false | dequeue `b` | `['a', 'b']` | `[c, d]` |
| 3 | false | | stop | `['a', 'b']` | `[c, d]` |

**Time complexity:** O(min(k, n)) for a queue of n items: one O(1) dequeue per customer served.

**Space complexity:** O(min(k, n)) for the result; O(1) auxiliary.

**Edge cases:** `k = 0` serves nobody; `k` larger than the queue serves everyone; an empty queue returns `[]`.

**Additional test:** Serving from an empty queue returns `[]` (asserted above).

### Solution 11: Answers to Each Command

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function answersFor(commands) {
  const queue = new Queue();
  const answers = [];
  for (const command of commands) {
    const name = command[0];
    if (name === 'enqueue') {
      queue.enqueue(command[1]); // no answer for this one
    } else if (name === 'dequeue') {
      answers.push(queue.dequeue());
    } else if (name === 'front') {
      answers.push(queue.front());
    } else if (name === 'size') {
      answers.push(queue.size());
    }
  }
  return answers;
}

assert.deepEqual(
  answersFor([['enqueue', 'a'], ['enqueue', 'b'], ['front'], ['dequeue'], ['size'], ['dequeue'], ['dequeue']]),
  ['a', 'a', 1, 'b', undefined],
);
assert.deepEqual(answersFor([['dequeue']]), [undefined]);
assert.deepEqual(answersFor([]), []);
assert.deepEqual(answersFor([['enqueue', 1], ['size'], ['size']]), [1, 1]); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** The queue stays in the loop; only the commands that return something add to `answers`. `enqueue` changes the queue but has nothing to report. `front` and `size` do not change the queue, while `dequeue` does, and the answer it records is the removed item. An empty queue answers `undefined`, and that `undefined` is recorded like any other answer.

**Dry run (first example):**

| Command | Queue after, front first | Recorded answer |
|---|---|---|
| `['enqueue', 'a']` | `[a]` | |
| `['enqueue', 'b']` | `[a, b]` | |
| `['front']` | `[a, b]` | `'a'` |
| `['dequeue']` | `[b]` | `'a'` |
| `['size']` | `[b]` | `1` |
| `['dequeue']` | `[]` | `'b'` |
| `['dequeue']` | `[]` | `undefined` |

**Time complexity:** O(c) for c commands, O(1) each.

**Space complexity:** O(c) for the queue and the answers.

**Edge cases:** No commands gives `[]`; a dequeue on an empty queue records `undefined`.

**Additional test:** `size` twice in a row answers `1` both times (asserted above).

### Solution 12: Head-Index Queue

```js
const assert = require('node:assert/strict');

class HeadIndexQueue {
  constructor() {
    this.items = [];
    this.head = 0; // index of the front item
  }

  enqueue(value) {
    this.items.push(value);
  }

  dequeue() {
    if (this.isEmpty()) {
      return undefined; // do not move head past the end
    }
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }

  front() {
    if (this.isEmpty()) {
      return undefined;
    }
    return this.items[this.head];
  }

  size() {
    return this.items.length - this.head;
  }

  isEmpty() {
    return this.head === this.items.length;
  }
}

const line = new HeadIndexQueue();
line.enqueue('a');
line.enqueue('b');
line.enqueue('c');
assert.equal(line.dequeue(), 'a');
assert.equal(line.dequeue(), 'b');
assert.equal(line.front(), 'c');
assert.equal(line.size(), 1);
assert.equal(line.items.length, 3); // nothing was removed from the array
assert.equal(line.head, 2);

assert.equal(line.dequeue(), 'c'); // additional test: empty, then reused
assert.equal(line.dequeue(), undefined);
assert.equal(line.head, 3); // the failed dequeue did not move head
line.enqueue('d');
assert.equal(line.front(), 'd');
assert.equal(line.size(), 1);
console.log('Solution 12: all tests passed');
```

**Approach:** Instead of sliding the items, we move a pointer. The front item is `items[head]`, and `dequeue` advances `head` by one. The number of waiting people is the array length minus `head`. An empty queue is exactly the moment `head` has caught up with `items.length`, and we must not advance past it, or the next `enqueue` would land in a slot the queue considers dead.

**Dry run:**

| Step | Call | `items` | `head` | `size()` | Returned |
|---|---|---|---|---|---|
| 1-3 | enqueue a, b, c | `[a, b, c]` | 0 | 3 | |
| 4 | `dequeue()` | `[a, b, c]` | 1 | 2 | `'a'` |
| 5 | `dequeue()` | `[a, b, c]` | 2 | 1 | `'b'` |
| 6 | `front()` | `[a, b, c]` | 2 | 1 | `'c'` |

**Time complexity:** O(1) for every method (`enqueue` is O(1) amortized). Compare with `shift`, which is O(n) in the textbook model.

**Space complexity:** O(n) in the number of items ever enqueued, because dequeued slots are never reclaimed (Problem 31 fixes that). O(1) auxiliary per call.

**Edge cases:** Dequeuing an empty queue returns `undefined` without moving `head`; a queue works again after being emptied.

**Additional test:** Empty it, dequeue once more, enqueue `'d'`, and its front is `'d'` (asserted above).

### Solution 13: Find a Place in Line

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function placeInLine(queue, name) {
  const waiting = queue.size(); // read once: re-enqueuing keeps the size constant
  let place = -1;
  for (let turn = 0; turn < waiting; turn += 1) {
    const person = queue.dequeue();
    if (place === -1 && person === name) {
      place = turn + 1; // the 1-based position of the first match
    }
    queue.enqueue(person); // back of the line, so every turn sees someone new
  }
  return place;
}

const line = queueOf(['Ana', 'Ben', 'Cy']);
assert.equal(placeInLine(line, 'Cy'), 3);
assert.deepEqual(line.toArray(), ['Ana', 'Ben', 'Cy']); // order restored
assert.equal(placeInLine(line, 'Zed'), -1);
assert.equal(placeInLine(queueOf(['x', 'y', 'x']), 'x'), 1);
assert.equal(placeInLine(new Queue(), 'x'), -1); // additional test: an empty queue
console.log('Solution 13: all tests passed');
```

**Approach:** Taking the front person and sending them to the back is a rotation. Doing it exactly `size` times shows every person once and restores the original order. The size is read before the loop; a `while (!queue.isEmpty())` loop would never end because each dequeue is undone by an enqueue. `place` records only the first match, so duplicates report the earliest position.

**Dry run (look for Cy in the line Ana, Ben, Cy):**

| `turn` | `person` | `place` after | Queue after the re-enqueue |
|---|---|---|---|
| 0 | Ana | -1 | `[Ben, Cy, Ana]` |
| 1 | Ben | -1 | `[Cy, Ana, Ben]` |
| 2 | Cy | 3 | `[Ana, Ben, Cy]` |

**Time complexity:** O(n) for a queue of n people: n dequeues and n enqueues.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An absent name gives `-1`; an empty queue loops zero times; the queue is restored in every case.

**Additional test:** An empty queue returns `-1` (asserted above).

### Solution 14: Fix the Forgotten Back

```js
const assert = require('node:assert/strict');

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
      this.tail = null; // the fix: an empty queue has no back either
    }
    this.count -= 1;
    return removed.value;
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

const line = new LinkedQueue();
line.enqueue('a');
assert.equal(line.dequeue(), 'a');
line.enqueue('b');
assert.deepEqual(line.toArray(), ['b']);
assert.equal(line.back(), 'b');
assert.equal(line.size(), 1);

line.dequeue(); // additional test: empty it again, then fill it with several items
line.enqueue(1);
line.enqueue(2);
assert.deepEqual(line.toArray(), [1, 2]);
assert.equal(line.dequeue(), 1);
assert.equal(line.back(), 2);
console.log('Solution 14: all tests passed');
```

**Approach:** `enqueue` decides "is the queue empty?" by asking whether `tail` is `null`. So `tail` must be `null` exactly when the queue is empty. The buggy `dequeue` set `head` to `null` when the last item left but left `tail` pointing at the removed node. The next `enqueue` then hung the new node behind that dead node and never set `head`, so the queue looked empty to `toArray` but not to `size`. The fix is one check after moving the head.

**Dry run (the buggy version, then the fix):**

| Step | Buggy `head` | Buggy `tail` | Fixed `head` | Fixed `tail` |
|---|---|---|---|---|
| `enqueue('a')` | a | a | a | a |
| `dequeue()` | null | **a** (dead node) | null | **null** |
| `enqueue('b')` | null (the new node was hung behind `a`) | b | b | b |

**Time complexity:** O(1) for `dequeue`, `enqueue` and `back`; `toArray` is O(n) for n items.

**Space complexity:** O(1) auxiliary for the queue methods.

**Edge cases:** Dequeuing the only item, dequeuing an empty queue, and enqueuing after emptying all keep the three fields consistent.

**Additional test:** Empty the queue again, fill it with two items, and check order, back and a dequeue (asserted above).

### Solution 15: Alternate the Lines

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function alternateLines(first, second) {
  const merged = [];
  while (!first.isEmpty() || !second.isEmpty()) {
    if (!first.isEmpty()) {
      merged.push(first.dequeue());
    }
    if (!second.isEmpty()) {
      merged.push(second.dequeue());
    }
  }
  return merged;
}

assert.deepEqual(alternateLines(queueOf([1, 2, 3]), queueOf(['a', 'b'])), [1, 'a', 2, 'b', 3]);
assert.deepEqual(alternateLines(queueOf([1]), queueOf(['a', 'b', 'c'])), [1, 'a', 'b', 'c']);
assert.deepEqual(alternateLines(queueOf([]), queueOf([])), []);
assert.deepEqual(alternateLines(queueOf([]), queueOf([9, 8])), [9, 8]); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** Each pass of the loop is one round at the gate: one person from the first line, then one from the second. Because the lines can have different lengths, each dequeue is protected by its own emptiness check, and the loop continues while **either** line still has someone. When one line is empty, the other simply supplies one person per round, in order.

**Dry run (lines 1, 2, 3 and a, b):**

| Round | From first | From second | `merged` |
|---|---|---|---|
| 1 | 1 | a | `[1, a]` |
| 2 | 2 | b | `[1, a, 2, b]` |
| 3 | 3 | (empty, skipped) | `[1, a, 2, b, 3]` |

**Time complexity:** O(n + m) for lines of n and m items: each item is dequeued once.

**Space complexity:** O(n + m) for the result; O(1) auxiliary.

**Edge cases:** Both empty gives `[]`; one empty line gives the other line unchanged.

**Additional test:** An empty first line with `[9, 8]` gives `[9, 8]` (asserted above).

### Solution 16: Move a Stack Into a Queue

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function stackToQueueOrder(stack) {
  const queue = new Queue();
  while (stack.length > 0) {
    queue.enqueue(stack.pop()); // the top comes off first, so it joins the queue first
  }
  return queue.toArray();
}

const stack = [1, 2, 3]; // 3 is on top
assert.deepEqual(stackToQueueOrder(stack), [3, 2, 1]);
assert.equal(stack.length, 0); // the stack was emptied
assert.deepEqual(stackToQueueOrder([]), []);
assert.deepEqual(stackToQueueOrder(['a']), ['a']);
assert.deepEqual(stackToQueueOrder(['x', 'y']), ['y', 'x']); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** A stack releases its newest item first (`pop`), and a queue serves its oldest item first. Moving items from one to the other therefore hands the queue the old top as its front: the order is reversed relative to the array. No `reverse` call is needed. The loop empties the stack, so after it the array has length 0.

**Dry run (`[1, 2, 3]`, 3 on top):**

| Step | `pop()` gives | Queue after, front first | Stack after |
|---|---|---|---|
| 1 | 3 | `[3]` | `[1, 2]` |
| 2 | 2 | `[3, 2]` | `[1]` |
| 3 | 1 | `[3, 2, 1]` | `[]` |

**Time complexity:** O(n) for n items: each is popped and enqueued once.

**Space complexity:** O(n) for the queue and the result.

**Edge cases:** An empty stack gives `[]`; one item gives itself.

**Additional test:** `['x', 'y']` gives `['y', 'x']` (asserted above).

### Solution 17: Start a Deque

```js
const assert = require('node:assert/strict');

class ArrayDeque {
  constructor() {
    this.items = []; // the front is items[0]; the back is the last item
  }

  addBack(value) {
    this.items.push(value);
  }

  addFront(value) {
    this.items.unshift(value); // slides every existing item one place right
  }

  size() {
    return this.items.length;
  }

  isEmpty() {
    return this.items.length === 0;
  }
}

const deque = new ArrayDeque();
assert.equal(deque.isEmpty(), true);
deque.addBack(2);
deque.addBack(3);
deque.addFront(1);
assert.deepEqual(deque.items, [1, 2, 3]);
assert.equal(deque.size(), 3);
assert.equal(deque.isEmpty(), false);

const other = new ArrayDeque(); // additional test: only front adds reverse the order of arrival
other.addFront('a');
other.addFront('b');
assert.deepEqual(other.items, ['b', 'a']);
console.log('Solution 17: all tests passed');
```

**Approach:** The two ends of an array are the two ends of the deque. `push` adds at the end (the back) and `unshift` adds at the start (the front). Using only `addBack` gives a queue's arrival order; using only `addFront` stacks the newest item in front. `size` and `isEmpty` are read from the array's length.

**Dry run:**

| Step | Call | `items` |
|---|---|---|
| 1 | `addBack(2)` | `[2]` |
| 2 | `addBack(3)` | `[2, 3]` |
| 3 | `addFront(1)` | `[1, 2, 3]` |

**Time complexity:** `addBack` is O(1) amortized. `addFront` is O(n) in the textbook model, where n is the number of stored items, because `unshift` slides every item. `size` and `isEmpty` are O(1).

**Space complexity:** O(n) for the items; O(1) auxiliary per call.

**Edge cases:** Either add works on an empty deque; the order of two front adds is reversed.

**Additional test:** Two `addFront` calls give `['b', 'a']` (asserted above).

### Solution 18: Deque Peeks and Removes

```js
const assert = require('node:assert/strict');

class ArrayDeque {
  constructor() {
    this.items = [];
  }

  addBack(value) {
    this.items.push(value);
  }

  addFront(value) {
    this.items.unshift(value);
  }

  size() {
    return this.items.length;
  }

  peekFront() {
    if (this.items.length === 0) {
      return undefined;
    }
    return this.items[0];
  }

  peekBack() {
    if (this.items.length === 0) {
      return undefined;
    }
    return this.items[this.items.length - 1];
  }

  removeFront() {
    return this.items.shift(); // undefined for an empty array
  }

  removeBack() {
    return this.items.pop(); // undefined for an empty array
  }
}

const deque = new ArrayDeque();
deque.addBack('b');
deque.addBack('c');
deque.addFront('a');
assert.equal(deque.peekFront(), 'a');
assert.equal(deque.peekBack(), 'c');
assert.equal(deque.size(), 3); // peeking removed nothing
assert.equal(deque.removeBack(), 'c');
assert.equal(deque.removeFront(), 'a');
assert.equal(deque.size(), 1);
assert.equal(new ArrayDeque().removeBack(), undefined);
assert.equal(new ArrayDeque().peekFront(), undefined);

const zero = new ArrayDeque(); // additional test: a falsy item is still an item
zero.addBack(0);
assert.equal(zero.peekBack(), 0);
assert.equal(zero.removeFront(), 0);
assert.equal(zero.removeFront(), undefined);
console.log('Solution 18: all tests passed');
```

**Approach:** Index 0 is the front and `length - 1` is the back. Peeks read those slots without changing the array, guarded for the empty deque. The removals use the two array tools that act on those ends: `shift` takes from the front and `pop` from the back. Both return `undefined` on an empty array, which is exactly the rule we want.

**Dry run (deque a, b, c):**

| Call | `items` after | Returned |
|---|---|---|
| `peekFront()` | `[a, b, c]` | `'a'` |
| `peekBack()` | `[a, b, c]` | `'c'` |
| `removeBack()` | `[a, b]` | `'c'` |
| `removeFront()` | `[b]` | `'a'` |

**Time complexity:** O(1) for the peeks and `removeBack`; `removeFront` is O(n) in the textbook model because `shift` slides the remaining items.

**Space complexity:** O(1) auxiliary.

**Edge cases:** All four return `undefined` on an empty deque; a stored `0` is returned as `0`.

**Additional test:** A deque holding `0` peeks, removes it, then answers `undefined` (asserted above).

### Solution 19: Palindrome With a Deque

```js
const assert = require('node:assert/strict');

// The Deque kit from "How to use this file" (array-based; the front is items[0]).
class Deque {
  constructor() { this.items = []; }
  addFront(value) { this.items.unshift(value); }
  addBack(value) { this.items.push(value); }
  removeFront() { return this.items.shift(); }
  removeBack() { return this.items.pop(); }
  peekFront() { return this.items[0]; }
  peekBack() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { return this.items.slice(); }
}

function isPalindromeDeque(text) {
  const deque = new Deque();
  for (const char of text) {
    deque.addBack(char);
  }
  while (deque.size() > 1) {
    if (deque.removeFront() !== deque.removeBack()) {
      return false; // the outer pair differs
    }
  }
  return true; // zero or one character left: nothing more to compare
}

assert.equal(isPalindromeDeque('level'), true);
assert.equal(isPalindromeDeque('abca'), false);
assert.equal(isPalindromeDeque(''), true);
assert.equal(isPalindromeDeque('ab'), false);
assert.equal(isPalindromeDeque('noon'), true); // additional test: even length
assert.equal(isPalindromeDeque('Aa'), false); // case counts
console.log('Solution 19: all tests passed');
```

**Approach:** The two ends of a deque are exactly the two characters we must compare: the first and the last. Taking one from each end and comparing them works inward from the outside. The loop stops when fewer than two characters remain: zero left (even length) or one left (the middle of an odd length) cannot disagree with anything.

**Dry run (`level`):**

| Round | `removeFront()` | `removeBack()` | Equal? | Deque after |
|---|---|---|---|---|
| 1 | l | l | yes | `[e, v, e]` |
| 2 | e | e | yes | `[v]` |
| end | | | `size() > 1` is false | return `true` |

**Time complexity:** O(n²) in the textbook model with the array-based kit, where n is the text length: about n/2 rounds, and each `removeFront` slides the remaining characters. With a deque that is O(1) at both ends (Problems 40 to 42) it is O(n).

**Space complexity:** O(n) auxiliary for the deque.

**Edge cases:** The empty string and a single character are palindromes; letter case and spaces count.

**Additional test:** `'noon'` is a palindrome and `'Aa'` is not (asserted above).

### Solution 20: Fix the Wrong End

```js
const assert = require('node:assert/strict');

class ArrayDeque {
  constructor() {
    this.items = [];
  }

  addBack(value) {
    this.items.push(value);
  }

  addFront(value) {
    this.items.unshift(value); // fixed: the front is index 0
  }

  removeFront() {
    return this.items.shift();
  }

  removeBack() {
    return this.items.pop(); // fixed: the back is the end of the array
  }

  peekBack() {
    return this.items[this.items.length - 1];
  }

  toArray() {
    return this.items.slice();
  }
}

const deque = new ArrayDeque();
deque.addBack(1);
deque.addBack(2);
deque.addFront(0);
assert.deepEqual(deque.toArray(), [0, 1, 2]);
assert.equal(deque.peekBack(), 2);
assert.equal(deque.removeBack(), 2);
assert.equal(deque.removeFront(), 0);
assert.equal(deque.peekBack(), 1);

const second = new ArrayDeque(); // additional test: front and back adds mixed
second.addFront('b');
second.addFront('a');
second.addBack('c');
assert.deepEqual(second.toArray(), ['a', 'b', 'c']);
assert.equal(second.removeBack(), 'c');
console.log('Solution 20: all tests passed');
```

**Approach:** Check each method against its name. `addBack` (`push`), `removeFront` (`shift`) and `peekBack` (last index) were right. `addFront` used `push`, which adds at the **back**, and `removeBack` used `shift`, which removes from the **front**. Swapping them for `unshift` and `pop` makes every method act on the end it names. A good habit when a structure misbehaves: test each operation alone with three different values.

**Dry run (`addBack(1)`, `addBack(2)`, `addFront(0)`):**

| Step | Buggy `items` | Fixed `items` |
|---|---|---|
| `addBack(1)` | `[1]` | `[1]` |
| `addBack(2)` | `[1, 2]` | `[1, 2]` |
| `addFront(0)` | `[1, 2, 0]` (pushed at the back) | `[0, 1, 2]` |
| `removeBack()` | removes 1 (shift), returns `1` | removes 2 (pop), returns `2` |

**Time complexity:** O(1) for `addBack`, `removeBack` and `peekBack`; O(n) for `addFront` and `removeFront` in the textbook model.

**Space complexity:** O(1) auxiliary.

**Edge cases:** On an empty deque `pop` and `shift` both answer `undefined`, so the fixes keep that behaviour.

**Additional test:** Two `addFront` calls and an `addBack` give `['a', 'b', 'c']` (asserted above).

### Solution 21: Circular Queue: Enqueue Until Full

```js
const assert = require('node:assert/strict');

class CircularQueue {
  constructor(capacity) {
    this.slots = new Array(capacity).fill(undefined);
    this.head = 0; // slot of the front item
    this.count = 0; // how many items are stored
  }

  enqueue(value) {
    if (this.isFull()) {
      return false;
    }
    const tailSlot = (this.head + this.count) % this.slots.length; // wraps past the last slot
    this.slots[tailSlot] = value;
    this.count += 1;
    return true;
  }

  isFull() {
    return this.count === this.slots.length;
  }

  isEmpty() {
    return this.count === 0;
  }

  size() {
    return this.count;
  }

  dequeue() {
    if (this.count === 0) {
      return undefined;
    }
    const value = this.slots[this.head];
    this.slots[this.head] = undefined;
    this.head = (this.head + 1) % this.slots.length;
    this.count -= 1;
    return value;
  }
}

const ring = new CircularQueue(3);
assert.equal(ring.isEmpty(), true);
assert.equal(ring.enqueue('a'), true);
assert.equal(ring.enqueue('b'), true);
assert.equal(ring.enqueue('c'), true);
assert.equal(ring.enqueue('d'), false); // full: refused
assert.equal(ring.isFull(), true);
assert.equal(ring.size(), 3);
assert.equal(ring.dequeue(), 'a');
assert.equal(ring.enqueue('d'), true); // the freed slot 0 is reused
assert.deepEqual(ring.slots, ['d', 'b', 'c']);

const tiny = new CircularQueue(1); // additional test: capacity one
assert.equal(tiny.enqueue('x'), true);
assert.equal(tiny.enqueue('y'), false);
assert.equal(tiny.dequeue(), 'x');
assert.equal(tiny.enqueue('y'), true);
console.log('Solution 21: all tests passed');
```

**Approach:** The ring never grows, so "full" simply means `count` equals the number of slots. The next free slot is `count` places after the front, and `% capacity` brings an index that runs past the last slot back to slot 0. We keep `count` (not a second index) so that a full ring and an empty ring cannot be confused.

**Dry run (capacity 3):**

| Step | Call | Slot written | `head` | `count` | `slots` | Returned |
|---|---|---|---|---|---|---|
| 1 | `enqueue('a')` | `(0+0)%3 = 0` | 0 | 1 | `a - -` | `true` |
| 2 | `enqueue('b')` | `(0+1)%3 = 1` | 0 | 2 | `a b -` | `true` |
| 3 | `enqueue('c')` | `(0+2)%3 = 2` | 0 | 3 | `a b c` | `true` |
| 4 | `enqueue('d')` | full | 0 | 3 | `a b c` | `false` |
| 5 | `dequeue()` | | 1 | 2 | `- b c` | `'a'` |
| 6 | `enqueue('d')` | `(1+2)%3 = 0` | 1 | 3 | `d b c` | `true` |

**Time complexity:** O(1) for every method.

**Space complexity:** O(c) for a capacity of c slots, allocated once; O(1) auxiliary per call.

**Edge cases:** Capacity 1 alternates between full and empty; a refused enqueue changes nothing.

**Additional test:** A one-slot ring accepts, refuses, releases and accepts again (asserted above).

### Solution 22: Circular Queue: Dequeue and Wrap

```js
const assert = require('node:assert/strict');

class CircularQueue {
  constructor(capacity) {
    this.slots = new Array(capacity).fill(undefined);
    this.head = 0;
    this.count = 0;
  }

  enqueue(value) {
    if (this.count === this.slots.length) {
      return false;
    }
    this.slots[(this.head + this.count) % this.slots.length] = value;
    this.count += 1;
    return true;
  }

  dequeue() {
    if (this.count === 0) {
      return undefined;
    }
    const value = this.slots[this.head];
    this.slots[this.head] = undefined; // clear the freed slot
    this.head = (this.head + 1) % this.slots.length; // wrap after the last slot
    this.count -= 1;
    return value;
  }

  front() {
    if (this.count === 0) {
      return undefined;
    }
    return this.slots[this.head];
  }
}

const ring = new CircularQueue(3);
ring.enqueue('a');
ring.enqueue('b');
ring.enqueue('c');
assert.equal(ring.dequeue(), 'a');
assert.equal(ring.dequeue(), 'b');
assert.equal(ring.head, 2);
ring.enqueue('d');
ring.enqueue('e');
assert.deepEqual(ring.slots, ['d', 'e', 'c']);
assert.equal(ring.front(), 'c');
assert.equal(ring.dequeue(), 'c');
assert.equal(ring.head, 0); // wrapped
assert.equal(ring.dequeue(), 'd');
assert.equal(ring.dequeue(), 'e');
assert.equal(ring.dequeue(), undefined);
assert.equal(ring.front(), undefined);

const second = new CircularQueue(2); // additional test: many laps around a small ring
for (let lap = 0; lap < 5; lap += 1) {
  second.enqueue(lap);
  assert.equal(second.dequeue(), lap);
}
assert.equal(second.count, 0);
console.log('Solution 22: all tests passed');
```

**Approach:** The front item is always in slot `head`. Dequeuing reads it, clears the slot so nothing stale is left behind, and moves `head` one slot forward with `% capacity`, which sends the slot after the last one back to slot 0. The queue "travels around" the ring: items can sit in the last slots while newer ones fill the first slots, and `head` tells us where the line starts.

**Dry run (capacity 3 after a, b, c have been added):**

| Step | Call | Slot used | `head` after | `count` | `slots` | Returned |
|---|---|---|---|---|---|---|
| 1 | `dequeue()` | 0 | 1 | 2 | `- b c` | `'a'` |
| 2 | `dequeue()` | 1 | 2 | 1 | `- - c` | `'b'` |
| 3 | `enqueue('d')` | `(2+1)%3 = 0` | 2 | 2 | `d - c` | `true` |
| 4 | `enqueue('e')` | `(2+2)%3 = 1` | 2 | 3 | `d e c` | `true` |
| 5 | `dequeue()` | 2 | `(2+1)%3 = 0` | 2 | `d e -` | `'c'` |

**Time complexity:** O(1) for every method.

**Space complexity:** O(c) for c slots; O(1) auxiliary.

**Edge cases:** Dequeue and front on an empty ring answer `undefined` and do not move `head`; `head` wraps after the last slot.

**Additional test:** Five enqueue-dequeue laps around a two-slot ring all work (asserted above).

### Solution 23: Hot Potato

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function hotPotato(names, passes) {
  const circle = queueOf(names);
  const order = [];
  while (circle.size() > 1) {
    for (let pass = 0; pass < passes; pass += 1) {
      circle.enqueue(circle.dequeue()); // pass the potato: the holder goes to the back
    }
    order.push(circle.dequeue()); // the holder is out
  }
  order.push(circle.dequeue()); // the winner
  return order;
}

assert.deepEqual(hotPotato(['Mia', 'Noah', 'Omar', 'Pia', 'Quinn'], 3), ['Pia', 'Omar', 'Quinn', 'Noah', 'Mia']);
assert.deepEqual(hotPotato(['solo'], 4), ['solo']);
assert.deepEqual(hotPotato(['Zoe', 'Yan'], 0), ['Zoe', 'Yan']); // no passes: the first holder is out
assert.deepEqual(hotPotato(['A', 'B', 'C', 'D', 'E', 'F'], 1), ['B', 'D', 'F', 'C', 'A', 'E']); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** The queue is the circle, and the front child holds the potato. A pass moves the holder to the back, which is `enqueue(dequeue())`. After `passes` passes the child at the front is out, so one more `dequeue` removes them. Nobody is ever removed from the middle: rotating brings the right child to the front. The last child left is the winner.

**Dry run (five names, 3 passes):**

| Round | Queue before | After 3 passes | Out | Queue after |
|---|---|---|---|---|
| 1 | Mia Noah Omar Pia Quinn | Pia Quinn Mia Noah Omar | Pia | Quinn Mia Noah Omar |
| 2 | Quinn Mia Noah Omar | Omar Quinn Mia Noah | Omar | Quinn Mia Noah |
| 3 | Quinn Mia Noah | Quinn Mia Noah | Quinn | Mia Noah |
| 4 | Mia Noah | Noah Mia | Noah | Mia |

Mia is the only one left and goes last.

**Time complexity:** O(n * passes) for n names: n - 1 rounds of `passes` rotations each.

**Space complexity:** O(n) for the queue and the result.

**Edge cases:** One name returns just that name; zero passes eliminates people in the original order.

**Additional test:** Six names with one pass give `['B', 'D', 'F', 'C', 'A', 'E']` (asserted above).

### Solution 24: Printer Queue

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function runPrinter(commands) {
  const jobs = new Queue();
  const printed = [];
  let pages = 0;

  for (const command of commands) {
    if (command[0] === 'submit') {
      jobs.enqueue({ name: command[1], pages: command[2] });
    } else if (command[0] === 'print') {
      if (!jobs.isEmpty()) {
        const job = jobs.dequeue();
        printed.push(job.name);
        pages += job.pages;
      }
    } else if (command[0] === 'cancel') {
      const waitingNow = jobs.size(); // read once, before rotating
      let removed = false;
      for (let turn = 0; turn < waitingNow; turn += 1) {
        const job = jobs.dequeue();
        if (!removed && job.name === command[1]) {
          removed = true; // drop this job: do not put it back
        } else {
          jobs.enqueue(job);
        }
      }
    }
  }

  const waiting = [];
  for (const job of jobs.toArray()) {
    waiting.push(job.name);
  }
  return { printed, pages, waiting };
}

assert.deepEqual(
  runPrinter([['submit', 'report', 3], ['submit', 'photo', 5], ['submit', 'memo', 1],
    ['print'], ['cancel', 'photo'], ['print'], ['submit', 'slides', 2]]),
  { printed: ['report', 'memo'], pages: 4, waiting: ['slides'] },
);
assert.deepEqual(runPrinter([['print'], ['cancel', 'x']]), { printed: [], pages: 0, waiting: [] });
assert.deepEqual(runPrinter([]), { printed: [], pages: 0, waiting: [] });
assert.deepEqual( // additional test: only the first of two same-name jobs is cancelled
  runPrinter([['submit', 'a', 1], ['submit', 'b', 2], ['submit', 'a', 3], ['cancel', 'a']]),
  { printed: [], pages: 0, waiting: ['b', 'a'] },
);
console.log('Solution 24: all tests passed');
```

**Approach:** A printer serves jobs first come, first served, so a queue is the natural home. `print` is a dequeue guarded by `isEmpty`. `cancel` needs to remove a job from the middle, which a queue cannot do directly. So we look at every waiting job exactly once, dropping the first match and sending everyone else back to the back: after `size` turns the survivors are in their original order. The count is read before the loop because re-enqueuing keeps the size constant.

**Dry run (the first example):**

| Command | Queue after, front first | `printed` | `pages` |
|---|---|---|---|
| three submits | report, photo, memo | | 0 |
| `['print']` | photo, memo | report | 3 |
| `['cancel', 'photo']` | memo | report | 3 |
| `['print']` | (empty) | report, memo | 4 |
| `['submit', 'slides', 2]` | slides | report, memo | 4 |

**Time complexity:** O(c * n) in the worst case for c commands and a queue of up to n jobs, because each `cancel` visits every waiting job; `submit` and `print` are O(1).

**Space complexity:** O(n) for the queue and the result.

**Edge cases:** `print` on an empty queue and `cancel` of an absent name do nothing; duplicate names lose only the first match.

**Additional test:** Cancelling `'a'` with two jobs named `'a'` keeps the second (asserted above).

### Solution 25: Recent Calls Counter

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

class RecentCounter {
  constructor() {
    this.pings = new Queue();
  }

  ping(time) {
    this.pings.enqueue(time);
    while (this.pings.front() < time - 3000) {
      this.pings.dequeue(); // too old: it can never count again
    }
    return this.pings.size();
  }
}

const counter = new RecentCounter();
assert.equal(counter.ping(10), 1);
assert.equal(counter.ping(2500), 2);
assert.equal(counter.ping(3010), 3); // 10 is exactly 3000 old: still inside
assert.equal(counter.ping(3011), 3); // 10 is 3001 old: dropped
assert.equal(counter.ping(6600), 1);

const other = new RecentCounter(); // additional test: a long quiet gap empties the window
other.ping(1);
other.ping(2);
assert.equal(other.ping(100000), 1);
console.log('Solution 25: all tests passed');
```

**Approach:** Requests arrive in time order, so the oldest is always at the front. A request older than `time - 3000` will never be in any later window either (later windows start even later), so removing it from the front is permanent. The order of steps matters: add the new request, then expire old ones, then read the size. We stop dropping at the first front item that is recent enough, because everything behind it is newer.

**Dry run:**

| `time` | Window starts at | Dropped | Queue after | Returned |
|---|---|---|---|---|
| 10 | -2990 | nothing | 10 | 1 |
| 2500 | -500 | nothing | 10, 2500 | 2 |
| 3010 | 10 | nothing (10 is not below 10) | 10, 2500, 3010 | 3 |
| 3011 | 11 | 10 | 2500, 3010, 3011 | 3 |
| 6600 | 3600 | 2500, 3010, 3011 | 6600 | 1 |

**Time complexity:** O(1) amortized per `ping`: each request is enqueued once and dequeued at most once, so p pings cost O(p) in total.

**Space complexity:** O(w) for the queue, where w is the largest number of requests inside one window.

**Edge cases:** The boundary is inclusive (`time - 3000` itself is kept); the new request always counts, so the answer is at least 1.

**Additional test:** After a long gap only the newest ping remains (asserted above).

### Solution 26: Moving Average of the Last K

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

class MovingAverage {
  constructor(k) {
    this.k = k;
    this.window = new Queue();
    this.sum = 0;
  }

  next(value) {
    this.window.enqueue(value);
    this.sum += value;
    if (this.window.size() > this.k) {
      this.sum -= this.window.dequeue(); // the oldest reading leaves the window
    }
    return this.sum / this.window.size();
  }
}

const average = new MovingAverage(3);
assert.equal(average.next(1), 1);
assert.equal(average.next(3), 2);
assert.equal(average.next(5), 3);
assert.equal(average.next(7), 5);
assert.equal(average.next(9), 7);

const one = new MovingAverage(1); // additional test: a window of one is the latest value
assert.equal(one.next(4), 4);
assert.equal(one.next(10), 10);
const pair = new MovingAverage(2);
assert.equal(pair.next(4), 4);
assert.equal(pair.next(5), 4.5);
console.log('Solution 26: all tests passed');
```

**Approach:** The queue holds exactly the readings that count. A running `sum` is kept in step: add the new value, and when the window grows past `k`, subtract the reading that leaves. The average is the sum divided by how many readings are in the window, which is fewer than `k` at the start. Re-adding the whole window each time would cost O(k) per call; this costs O(1).

**Dry run (k = 3):**

| Call | Window after (front first) | `sum` | Returned |
|---|---|---|---|
| `next(1)` | 1 | 1 | 1 / 1 = `1` |
| `next(3)` | 1, 3 | 4 | 4 / 2 = `2` |
| `next(5)` | 1, 3, 5 | 9 | 9 / 3 = `3` |
| `next(7)` | 3, 5, 7 (1 left) | 15 | 15 / 3 = `5` |
| `next(9)` | 5, 7, 9 (3 left) | 21 | 21 / 3 = `7` |

**Time complexity:** O(1) per `next`.

**Space complexity:** O(k) for the window.

**Edge cases:** Before `k` readings have arrived the average uses fewer; `k = 1` returns the latest reading. (Floating-point sums may show tiny rounding differences for readings such as 0.1.)

**Additional test:** `k = 1` and `k = 2` cases (asserted above).

### Solution 27: Generate Binary Numbers

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function binaryNumbers(n) {
  const result = [];
  const queue = queueOf(['1']);
  for (let count = 0; count < n; count += 1) {
    const current = queue.dequeue();
    result.push(current);
    queue.enqueue(current + '0'); // the two numbers that grow out of current
    queue.enqueue(current + '1');
  }
  return result;
}

assert.deepEqual(binaryNumbers(5), ['1', '10', '11', '100', '101']);
assert.deepEqual(binaryNumbers(0), []);
assert.deepEqual(binaryNumbers(1), ['1']);
assert.deepEqual(binaryNumbers(8), ['1', '10', '11', '100', '101', '110', '111', '1000']); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** Every binary number except `'1'` is an earlier one with a digit added on the right. If we keep a queue of numbers that are "ready to be extended", then taking the front, recording it and adding its two extensions at the **back** produces every number exactly when its turn comes. The queue keeps all numbers of one length ahead of all numbers of the next length, and within a length it keeps them in increasing order, which is counting order.

**Dry run (`n = 5`):**

| Step | `current` | Queue after the two enqueues (front first) | `result` |
|---|---|---|---|
| 1 | 1 | 10, 11 | `[1]` |
| 2 | 10 | 11, 100, 101 | `[1, 10]` |
| 3 | 11 | 100, 101, 110, 111 | `[1, 10, 11]` |
| 4 | 100 | 101, 110, 111, 1000, 1001 | `[1, 10, 11, 100]` |
| 5 | 101 | 110, 111, 1000, 1001, 1010, 1011 | `[1, 10, 11, 100, 101]` |

**Time complexity:** O(n * L) for n numbers whose strings have length at most L (about log base 2 of n), because each step builds two strings of length up to L + 1.

**Space complexity:** O(n * L) for the queue (it holds about n strings) and the result.

**Edge cases:** `n = 0` returns `[]` without touching the queue; `n = 1` returns `['1']`.

**Additional test:** `n = 8` reaches `'1000'` (asserted above).

### Solution 28: Merge Two Sorted Queues

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function mergeSortedQueues(first, second) {
  const merged = [];
  while (!first.isEmpty() && !second.isEmpty()) {
    if (first.front() <= second.front()) { // equal fronts: take from the first queue
      merged.push(first.dequeue());
    } else {
      merged.push(second.dequeue());
    }
  }
  while (!first.isEmpty()) {
    merged.push(first.dequeue()); // whatever is left is already in order
  }
  while (!second.isEmpty()) {
    merged.push(second.dequeue());
  }
  return merged;
}

assert.deepEqual(mergeSortedQueues(queueOf([1, 4, 6]), queueOf([2, 3, 9])), [1, 2, 3, 4, 6, 9]);
assert.deepEqual(mergeSortedQueues(queueOf([5, 5]), queueOf([5])), [5, 5, 5]);
assert.deepEqual(mergeSortedQueues(queueOf([]), queueOf([7, 8])), [7, 8]);
assert.deepEqual(mergeSortedQueues(queueOf([1, 2]), queueOf([3, 4])), [1, 2, 3, 4]); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** Each queue is sorted from the front, so the smallest unused number overall must be one of the two fronts. Comparing them and dequeuing the smaller builds the answer in ascending order. When one queue runs dry, every number left in the other is at least as large as everything already taken, and it is already in order, so we drain it. Using `<=` takes the first queue's item on a tie, which keeps the merge stable.

**Dry run (`1, 4, 6` with `2, 3, 9`):**

| Step | Fronts | Taken | `merged` |
|---|---|---|---|
| 1 | 1 and 2 | 1 (first) | `[1]` |
| 2 | 4 and 2 | 2 (second) | `[1, 2]` |
| 3 | 4 and 3 | 3 (second) | `[1, 2, 3]` |
| 4 | 4 and 9 | 4 (first) | `[1, 2, 3, 4]` |
| 5 | 6 and 9 | 6 (first) | `[1, 2, 3, 4, 6]` |
| 6 | first is empty: drain second | 9 | `[1, 2, 3, 4, 6, 9]` |

**Time complexity:** O(n + m) for queues of n and m items: each item is dequeued once.

**Space complexity:** O(n + m) for the result; O(1) auxiliary.

**Edge cases:** An empty queue on either side; equal fronts; all of one queue smaller than all of the other.

**Additional test:** Two queues that do not interleave, `1, 2` and `3, 4` (asserted above).

### Solution 29: Take Turns

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function takeTurns(playlists) {
  const turns = new Queue(); // a queue of playlists, each itself a queue of songs
  for (const songs of playlists) {
    if (songs.length > 0) {
      turns.enqueue(queueOf(songs));
    }
  }

  const order = [];
  while (!turns.isEmpty()) {
    const playlist = turns.dequeue();
    order.push(playlist.dequeue()); // play its next song
    if (!playlist.isEmpty()) {
      turns.enqueue(playlist); // back of the line for another turn
    }
  }
  return order;
}

assert.deepEqual(takeTurns([['a1', 'a2', 'a3'], ['b1'], ['c1', 'c2']]), ['a1', 'b1', 'c1', 'a2', 'c2', 'a3']);
assert.deepEqual(takeTurns([[], ['x']]), ['x']);
assert.deepEqual(takeTurns([]), []);
assert.deepEqual(takeTurns([[1, 2], [3, 4]]), [1, 3, 2, 4]); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** The outer queue decides whose turn it is; each playlist is itself a queue that decides which of its songs is next. A turn takes the front playlist, plays one song, and sends the playlist to the back of the line **only if** it still has songs. Finished playlists disappear without any special removal code. Empty playlists are never added.

**Dry run (A: a1 a2 a3, B: b1, C: c1 c2):**

| Turn | Outer queue before | Song played | Outer queue after |
|---|---|---|---|
| 1 | A, B, C | a1 | B, C, A |
| 2 | B, C, A | b1 (B is now empty: not re-added) | C, A |
| 3 | C, A | c1 | A, C |
| 4 | A, C | a2 | C, A |
| 5 | C, A | c2 (C is now empty) | A |
| 6 | A | a3 | (empty) |

**Time complexity:** O(s) for s songs in total: each song is dequeued once, and each turn does O(1) queue work.

**Space complexity:** O(s) for the wrapped playlists and the result.

**Edge cases:** Empty playlists are skipped; no playlists gives `[]`; one playlist plays in order.

**Additional test:** `[[1, 2], [3, 4]]` gives `[1, 3, 2, 4]` (asserted above).

### Solution 30: Greedy Card Game

```js
const assert = require('node:assert/strict');

// The Deque kit from "How to use this file" (array-based; the front is items[0]).
class Deque {
  constructor() { this.items = []; }
  addFront(value) { this.items.unshift(value); }
  addBack(value) { this.items.push(value); }
  removeFront() { return this.items.shift(); }
  removeBack() { return this.items.pop(); }
  peekFront() { return this.items[0]; }
  peekBack() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { return this.items.slice(); }
}

function cardGame(cards) {
  const row = new Deque();
  for (const card of cards) {
    row.addBack(card);
  }

  let aliceScore = 0;
  let bobScore = 0;
  let aliceTurn = true;
  while (!row.isEmpty()) {
    let taken;
    if (row.peekFront() >= row.peekBack()) {
      taken = row.removeFront(); // a tie also takes the front
    } else {
      taken = row.removeBack();
    }
    if (aliceTurn) {
      aliceScore += taken;
    } else {
      bobScore += taken;
    }
    aliceTurn = !aliceTurn;
  }
  return [aliceScore, bobScore];
}

assert.deepEqual(cardGame([4, 9, 2, 7]), [16, 6]);
assert.deepEqual(cardGame([5]), [5, 0]);
assert.deepEqual(cardGame([]), [0, 0]);
assert.deepEqual(cardGame([3, 3]), [3, 3]); // additional test: a tie takes the front
console.log('Solution 30: all tests passed');
```

**Approach:** A player can only reach the two ends of the row, and a deque is a row with exactly those two ends exposed. Each turn compares `peekFront` and `peekBack`, removes the larger from the matching end, and adds it to the current player's score. A boolean flips after every turn. With one card left both peeks look at the same card, so the front is taken.

**Dry run (`4, 9, 2, 7`):**

| Turn | Player | Ends | Takes | Row after | Scores (Alice, Bob) |
|---|---|---|---|---|---|
| 1 | Alice | 4 and 7 | 7 (back) | 4 9 2 | 7, 0 |
| 2 | Bob | 4 and 2 | 4 (front) | 9 2 | 7, 4 |
| 3 | Alice | 9 and 2 | 9 (front) | 2 | 16, 4 |
| 4 | Bob | 2 and 2 | 2 (front) | (empty) | 16, 6 |

**Time complexity:** O(n) turns for n cards, each O(1) with a deque that is O(1) at both ends. With the array-based kit each front removal slides the remaining cards in the textbook model, making it O(n²).

**Space complexity:** O(n) for the deque.

**Edge cases:** An empty row gives `[0, 0]`; one card goes to Alice; ties take the front.

**Additional test:** `[3, 3]` gives `[3, 3]` (asserted above).

### Solution 31: Compact the Head-Index Queue

```js
const assert = require('node:assert/strict');

class CompactingQueue {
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
    if (this.head * 2 >= this.items.length) {
      this.items = this.items.slice(this.head); // keep only the live items
      this.head = 0;
    }
    return value;
  }

  front() {
    return this.items[this.head];
  }

  size() {
    return this.items.length - this.head;
  }
}

const line = new CompactingQueue();
for (const letter of ['a', 'b', 'c', 'd']) {
  line.enqueue(letter);
}
assert.equal(line.dequeue(), 'a');
assert.equal(line.items.length, 4); // 1 * 2 < 4: no compaction yet
assert.equal(line.head, 1);
assert.equal(line.dequeue(), 'b');
assert.deepEqual(line.items, ['c', 'd']); // 2 * 2 >= 4: compacted
assert.equal(line.head, 0);
assert.equal(line.front(), 'c');
assert.equal(line.size(), 2);

const busy = new CompactingQueue(); // additional test: a long run with only one item waiting
busy.enqueue(0);
for (let value = 1; value <= 10000; value += 1) {
  busy.enqueue(value);
  assert.equal(busy.dequeue(), value - 1);
  assert.ok(busy.items.length <= 4); // memory stays small
}
assert.equal(busy.size(), 1);
console.log('Solution 31: all tests passed');
```

**Approach:** Dead slots are the slots before `head`. When they make up at least half of the array, copying the live part costs `items.length - head`, which is at most `head`, and `head` counts the dequeues since the last rebuild. So every copied item is "paid for" by one earlier dequeue, and the extra work averages to O(1) per dequeue. The array can never hold more than about twice the live items plus a little, no matter how long the queue runs.

**Dry run (enqueue a, b, c, d, then two dequeues):**

| Step | `items` | `head` | Check `head * 2 >= items.length` | Result |
|---|---|---|---|---|
| after 4 enqueues | `[a, b, c, d]` | 0 | | |
| `dequeue()` gives `a` | `[a, b, c, d]` | 1 | 2 >= 4 is false | no rebuild |
| `dequeue()` gives `b` | `[a, b, c, d]` | 2 | 4 >= 4 is true | `items = [c, d]`, `head = 0` |

**Time complexity:** O(1) amortized per `dequeue`; a single `dequeue` that rebuilds costs O(n) for n live items, but that cost is spread over the earlier dequeues. `enqueue`, `front` and `size` are O(1).

**Space complexity:** O(n) for n live items: the array is at most about twice the live part, instead of growing with every enqueue ever made.

**Edge cases:** Dequeuing an empty queue returns `undefined`; emptying the queue leaves `items` as `[]` and `head` as 0.

**Additional test:** Ten thousand enqueue-dequeue pairs keep `items.length` at 4 or less (asserted above).

### Solution 32: Queue From Two Stacks

```js
const assert = require('node:assert/strict');

class TwoStackQueue {
  constructor() {
    this.inbox = []; // newest item on top
    this.outbox = []; // oldest item on top (when filled)
  }

  enqueue(value) {
    this.inbox.push(value);
  }

  refill() {
    if (this.outbox.length === 0) { // only when empty, or newer items would jump ahead
      while (this.inbox.length > 0) {
        this.outbox.push(this.inbox.pop());
      }
    }
  }

  dequeue() {
    this.refill();
    return this.outbox.pop(); // undefined when both stacks are empty
  }

  front() {
    this.refill();
    return this.outbox[this.outbox.length - 1];
  }

  size() {
    return this.inbox.length + this.outbox.length;
  }

  isEmpty() {
    return this.size() === 0;
  }
}

const line = new TwoStackQueue();
line.enqueue(1);
line.enqueue(2);
line.enqueue(3);
assert.equal(line.dequeue(), 1);
line.enqueue(4);
assert.equal(line.dequeue(), 2);
assert.equal(line.dequeue(), 3);
assert.equal(line.dequeue(), 4);
assert.equal(line.dequeue(), undefined);

const second = new TwoStackQueue(); // additional test: front does not remove, size counts both stacks
second.enqueue('a');
second.enqueue('b');
assert.equal(second.front(), 'a');
assert.equal(second.size(), 2);
second.enqueue('c');
assert.equal(second.size(), 3);
assert.equal(second.dequeue(), 'a');
assert.equal(second.front(), 'b');
assert.equal(second.isEmpty(), false);
console.log('Solution 32: all tests passed');
```

**Approach:** Moving items from one stack to another reverses their order. The inbox has the newest item on top, so popping it all into the outbox puts the **oldest** on top, ready to serve. The outbox must be emptied before it is refilled: if items still sit in it, they are older than everything in the inbox, and pouring the inbox on top would put newer items first. Each item crosses at most once.

**Dry run:**

| Step | Call | `inbox` (bottom to top) | `outbox` (bottom to top) | Returned |
|---|---|---|---|---|
| 1-3 | enqueue 1, 2, 3 | 1 2 3 | | |
| 4 | `dequeue()`: outbox empty, refill | | 3 2 1 | |
| | then pop the outbox | | 3 2 | `1` |
| 5 | `enqueue(4)` | 4 | 3 2 | |
| 6 | `dequeue()`: outbox not empty | 4 | 3 | `2` |
| 7 | `dequeue()` | 4 | | `3` |
| 8 | `dequeue()`: outbox empty, refill moves 4, then pop it | | | `4` |

**Time complexity:** O(1) amortized per operation: over n operations each item is pushed and popped at most twice on each stack, so the total is O(n). A single `dequeue` that refills costs O(k) for k items moved.

**Space complexity:** O(n) for the n stored items; O(1) auxiliary per call.

**Edge cases:** Dequeue or front on an empty queue answers `undefined`; interleaved enqueues and dequeues keep FIFO order.

**Additional test:** `front` leaves the queue unchanged and `size` counts both stacks (asserted above).

### Solution 33: Count the Transfers

```js
const assert = require('node:assert/strict');

function countTransfers(operations) {
  let inbox = 0; // how many items are in the inbox
  let outbox = 0; // how many items are in the outbox
  let moves = 0;
  for (const operation of operations) {
    if (operation === 'enqueue') {
      inbox += 1;
    } else if (operation === 'dequeue') {
      if (outbox === 0) {
        moves += inbox; // a refill moves every inbox item once
        outbox = inbox;
        inbox = 0;
      }
      if (outbox > 0) {
        outbox -= 1; // serve one item
      }
    }
  }
  return moves;
}

assert.equal(countTransfers(['enqueue', 'enqueue', 'enqueue', 'dequeue', 'enqueue', 'dequeue', 'dequeue', 'dequeue']), 4);
assert.equal(countTransfers(['dequeue', 'enqueue']), 0);
assert.equal(countTransfers([]), 0);
assert.equal(countTransfers(['enqueue', 'enqueue', 'dequeue', 'dequeue', 'enqueue', 'dequeue']), 3); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** The values do not matter for counting the work, only how many items each stack holds. `enqueue` adds one to the inbox. `dequeue` first refills when the outbox is empty (every inbox item moves, so `moves` grows by the inbox count), then serves one item if there is one. Since an item leaves the inbox only by moving, and never returns, every item is counted **at most once**: the total never exceeds the number of enqueues. That is the amortized argument in numbers.

**Dry run (first example):**

| Operation | `inbox` | `outbox` | `moves` |
|---|---|---|---|
| enqueue x3 | 3 | 0 | 0 |
| dequeue: outbox empty, move 3, serve 1 | 0 | 2 | 3 |
| enqueue | 1 | 2 | 3 |
| dequeue: serve 1 | 1 | 1 | 3 |
| dequeue: serve 1 | 1 | 0 | 3 |
| dequeue: outbox empty, move 1, serve 1 | 0 | 0 | 4 |

**Time complexity:** O(n) for n operations: each is O(1) because we only update counters.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A dequeue on a completely empty queue moves nothing and changes nothing; no operations gives 0.

**Additional test:** `['enqueue', 'enqueue', 'dequeue', 'dequeue', 'enqueue', 'dequeue']` gives 3 (asserted above): two moves for the first refill, one for the last.

### Solution 34: Stack From One Queue

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

class QueueStack {
  constructor() {
    this.queue = new Queue(); // the newest item is always at the front
  }

  push(value) {
    const older = this.queue.size(); // read before enqueuing
    this.queue.enqueue(value);
    for (let turn = 0; turn < older; turn += 1) {
      this.queue.enqueue(this.queue.dequeue()); // send each older item behind the newcomer
    }
  }

  pop() {
    return this.queue.dequeue();
  }

  top() {
    return this.queue.front();
  }

  size() {
    return this.queue.size();
  }

  isEmpty() {
    return this.queue.isEmpty();
  }
}

const stack = new QueueStack();
stack.push(1);
stack.push(2);
stack.push(3);
assert.equal(stack.top(), 3);
assert.equal(stack.pop(), 3);
assert.equal(stack.pop(), 2);
stack.push(9);
assert.equal(stack.pop(), 9);
assert.equal(stack.pop(), 1);
assert.equal(stack.pop(), undefined);
assert.equal(stack.isEmpty(), true);

const second = new QueueStack(); // additional test: order inside the queue after pushes
second.push('x');
second.push('y');
assert.deepEqual(second.queue.toArray(), ['y', 'x']);
assert.equal(second.size(), 2);
console.log('Solution 34: all tests passed');
```

**Approach:** If the newest item is always at the front of the queue, then the queue's `dequeue` is exactly a stack's `pop`. A `push` keeps that promise by enqueuing the new item at the back and then rotating every **older** item (all those that were there before) from the front to the back, so the newcomer ends up in front. The number of older items is read **before** the enqueue, so the newcomer is never rotated.

**Dry run (push 1, 2, 3):**

| Call | `older` | Queue after the enqueue | After the rotations (front first) |
|---|---|---|---|
| `push(1)` | 0 | 1 | 1 |
| `push(2)` | 1 | 1 2 | 2 1 |
| `push(3)` | 2 | 2 1 3 | 1 3 2, then 3 2 1 |

**Time complexity:** `push` is O(n) for n items already stored (n rotations); `pop`, `top`, `size` and `isEmpty` are O(1).

**Space complexity:** O(n) for the items; O(1) auxiliary.

**Edge cases:** Pushing onto an empty stack rotates nothing; `pop` and `top` on an empty stack return `undefined`.

**Additional test:** After pushing `'x'` then `'y'` the queue reads `['y', 'x']` (asserted above).

### Solution 35: Stack From Two Queues

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

class TwoQueueStack {
  constructor() {
    this.main = new Queue(); // holds every item; the newest is at the back
    this.helper = new Queue(); // empty between operations
  }

  push(value) {
    this.main.enqueue(value);
  }

  pop() {
    if (this.main.isEmpty()) {
      return undefined;
    }
    while (this.main.size() > 1) {
      this.helper.enqueue(this.main.dequeue()); // move all but the newest
    }
    const newest = this.main.dequeue();
    const swap = this.main; // the helper now holds the rest: it becomes the main queue
    this.main = this.helper;
    this.helper = swap;
    return newest;
  }

  top() {
    const value = this.pop();
    if (value !== undefined) {
      this.push(value); // put it back
    }
    return value;
  }

  size() {
    return this.main.size();
  }

  isEmpty() {
    return this.main.isEmpty();
  }
}

const stack = new TwoQueueStack();
stack.push('a');
stack.push('b');
stack.push('c');
assert.equal(stack.top(), 'c');
assert.equal(stack.pop(), 'c');
assert.equal(stack.pop(), 'b');
stack.push('d');
assert.equal(stack.pop(), 'd');
assert.equal(stack.pop(), 'a');
assert.equal(stack.pop(), undefined);
assert.equal(stack.top(), undefined);

const second = new TwoQueueStack(); // additional test: the helper is empty after every operation
second.push(1);
second.push(2);
second.pop();
assert.equal(second.helper.isEmpty(), true);
assert.equal(second.size(), 1);
console.log('Solution 35: all tests passed');
```

**Approach:** `push` is one enqueue. The newest item sits at the **back** of `main`, but a queue can only release the front, so `pop` moves every other item into the empty `helper`, then dequeues the lone item left in `main`. The helper now holds the rest in their original order, so the two queues swap roles and the empty one becomes the next helper. Compared with Problem 34, the cost has moved from `push` to `pop`.

**Dry run (`main` holds a, b, c):**

| Step | `main` | `helper` | Returned |
|---|---|---|---|
| start | a b c | | |
| move a | b c | a | |
| move b | c | a b | |
| dequeue the newest from `main` | (empty) | a b | `'c'` |
| swap roles | a b | (empty) | |

**Time complexity:** `push`, `size` and `isEmpty` are O(1). `pop` is O(n) for n stored items, and so is `top` (a pop plus a push).

**Space complexity:** O(n) for the items, split between the two queues; O(1) auxiliary.

**Edge cases:** `pop` and `top` on an empty stack return `undefined`; the helper is empty after every operation.

**Additional test:** After a `pop`, the helper queue is empty (asserted above).

### Solution 36: Reverse the First K

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function reverseFirstK(queue, k) {
  const holder = []; // an array used as a stack: push and pop only
  for (let taken = 0; taken < k; taken += 1) {
    holder.push(queue.dequeue());
  }
  while (holder.length > 0) {
    queue.enqueue(holder.pop()); // the group comes back reversed, at the back
  }
  const untouched = queue.size() - k; // the items that were never moved are still at the front
  for (let turn = 0; turn < untouched; turn += 1) {
    queue.enqueue(queue.dequeue()); // rotate them behind the reversed group
  }
}

const line = queueOf([1, 2, 3, 4, 5]);
reverseFirstK(line, 3);
assert.deepEqual(line.toArray(), [3, 2, 1, 4, 5]);
const none = queueOf([1, 2, 3]);
reverseFirstK(none, 0);
assert.deepEqual(none.toArray(), [1, 2, 3]);
const all = queueOf([1, 2, 3]);
reverseFirstK(all, 3);
assert.deepEqual(all.toArray(), [3, 2, 1]);
const one = queueOf(['a', 'b', 'c']); // additional test: k = 1 changes nothing
reverseFirstK(one, 1);
assert.deepEqual(one.toArray(), ['a', 'b', 'c']);
console.log('Solution 36: all tests passed');
```

**Approach:** Passing items through a stack reverses them, but re-enqueued items land at the **back**, behind the items we did not touch. Those untouched items still sit at the front, so we rotate exactly that many items (the queue size minus `k`) to the back. The reversed group ends up first, and the untouched items follow in their original order.

**Dry run (queue 1 2 3 4 5, k = 3):**

| Step | Queue (front first) | Stack (top first) |
|---|---|---|
| start | 1 2 3 4 5 | |
| dequeue 3 items onto the stack | 4 5 | 3 2 1 |
| pop all back with enqueue | 4 5 3 2 1 | |
| rotate 2 (= 5 - 3): 4 to the back | 5 3 2 1 4 | |
| rotate: 5 to the back | 3 2 1 4 5 | |

**Time complexity:** O(n) for a queue of n items: at most k + k + (n - k) moves.

**Space complexity:** O(k) auxiliary for the stack.

**Edge cases:** `k = 0` rotates all n items once around and leaves the order unchanged; `k = size` reverses everything and rotates nothing; `k = 1` changes nothing.

**Additional test:** `k = 1` leaves `['a', 'b', 'c']` unchanged (asserted above).

### Solution 37: First Unique Character in a Stream

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

class UniqueTracker {
  constructor() {
    this.counts = {};
    this.candidates = new Queue(); // characters in order of first appearance
  }

  add(char) {
    if (this.counts[char] === undefined) {
      this.counts[char] = 1;
      this.candidates.enqueue(char); // enqueued only on the first appearance
    } else {
      this.counts[char] += 1;
    }
  }

  firstUnique() {
    while (!this.candidates.isEmpty() && this.counts[this.candidates.front()] > 1) {
      this.candidates.dequeue(); // it repeats: it can never be unique again
    }
    return this.candidates.isEmpty() ? null : this.candidates.front();
  }
}

const tracker = new UniqueTracker();
assert.equal(tracker.firstUnique(), null);
tracker.add('a');
tracker.add('b');
tracker.add('a');
assert.equal(tracker.firstUnique(), 'b');
tracker.add('b');
assert.equal(tracker.firstUnique(), null);
tracker.add('c');
assert.equal(tracker.firstUnique(), 'c');

const second = new UniqueTracker(); // additional test: asking twice, and a unique character behind a repeat
second.add('x');
second.add('x');
second.add('y');
assert.equal(second.firstUnique(), 'y');
assert.equal(second.firstUnique(), 'y');
console.log('Solution 37: all tests passed');
```

**Approach:** The queue holds the characters in the order they first appeared. A character that later repeats cannot become unique again, but we do not search for it inside the queue. We remove it **lazily**: only when it reaches the front during a `firstUnique` call. Characters behind a repeated front are still waiting, in their original order, so the first one that survives is the answer. Each character is enqueued once and dequeued at most once.

**Dry run (a, b, a, then asks):**

| Step | `counts` | Queue (front first) | Answer |
|---|---|---|---|
| `add('a')` | a:1 | a | |
| `add('b')` | a:1, b:1 | a, b | |
| `add('a')` | a:2, b:1 | a, b | |
| `firstUnique()`: front a has count 2, drop it | a:2, b:1 | b | `'b'` |
| `add('b')` | a:2, b:2 | b | |
| `firstUnique()`: front b has count 2, drop it | a:2, b:2 | (empty) | `null` |

**Time complexity:** O(1) amortized per call: over c calls, each distinct character is dequeued at most once, so the total is O(c).

**Space complexity:** O(d) for d distinct characters (the counts object and the queue).

**Edge cases:** Before any character arrives the answer is `null`; calling `firstUnique` twice in a row gives the same answer.

**Additional test:** `x x y` answers `'y'` twice (asserted above).

### Solution 38: Time Needed to Buy Tickets

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function timeToBuy(tickets, k) {
  const line = new Queue();
  for (let person = 0; person < tickets.length; person += 1) {
    line.enqueue({ person, wants: tickets[person] });
  }

  let seconds = 0;
  while (!line.isEmpty()) {
    const customer = line.dequeue();
    seconds += 1; // one ticket takes one second
    customer.wants -= 1;
    if (customer.wants === 0) {
      if (customer.person === k) {
        return seconds; // the person we follow is done
      }
    } else {
      line.enqueue(customer); // still wants more: back of the line
    }
  }
  return seconds; // not reached when k is a valid index
}

assert.equal(timeToBuy([2, 3, 2], 2), 6);
assert.equal(timeToBuy([5, 1, 1, 1], 0), 8);
assert.equal(timeToBuy([1], 0), 1);
assert.equal(timeToBuy([3, 1, 2], 1), 2); // additional test: person 1 needs one ticket
console.log('Solution 38: all tests passed');
```

**Approach:** The line is a queue of small records (who, and how many tickets still wanted). Each second the front person buys one ticket. If they want more they rejoin at the back, which is exactly the rotation pattern. We count seconds and stop the moment person `k` buys their last ticket. Nothing is removed from the middle.

**Dry run (tickets 2, 3, 2 and k = 2):**

| Second | Front buys | Wants left | Queue after (person:wants) |
|---|---|---|---|
| 1 | person 0 | 1 | 1:3, 2:2, 0:1 |
| 2 | person 1 | 2 | 2:2, 0:1, 1:2 |
| 3 | person 2 | 1 | 0:1, 1:2, 2:1 |
| 4 | person 0 | 0 (leaves) | 1:2, 2:1 |
| 5 | person 1 | 1 | 2:1, 1:1 |
| 6 | person 2 | 0, and `person === k`: return `6` | |

**Time complexity:** O(T) where T is the total number of tickets in `tickets`, because each second does one purchase with O(1) queue work.

**Space complexity:** O(n) for the n people in the queue.

**Edge cases:** A single person needs exactly `tickets[0]` seconds; a person with one ticket finishes on their first turn.

**Additional test:** `[3, 1, 2]` with `k = 1` finishes at second 2 (asserted above).

#### Improved approach: count each person's contribution

```js
const assert = require('node:assert/strict');

function timeToBuyFast(tickets, k) {
  let seconds = 0;
  for (let person = 0; person < tickets.length; person += 1) {
    if (person <= k) {
      seconds += Math.min(tickets[person], tickets[k]); // buys on every round until k is done
    } else {
      seconds += Math.min(tickets[person], tickets[k] - 1); // people behind k miss k's last round
    }
  }
  return seconds;
}

assert.equal(timeToBuyFast([2, 3, 2], 2), 6);
assert.equal(timeToBuyFast([5, 1, 1, 1], 0), 8);
assert.equal(timeToBuyFast([1], 0), 1);
assert.equal(timeToBuyFast([3, 1, 2], 1), 2);
console.log('Solution 38 (improved): all tests passed');
```

**Trade-offs:** Each round, everyone still in line buys one ticket, and person `k` needs `tickets[k]` rounds. A person at or before `k` takes part in all of those rounds, but never buys more than they want: `min(tickets[i], tickets[k])`. A person behind `k` misses the last round (person `k` finishes before they are served again), so they contribute `min(tickets[i], tickets[k] - 1)`. This is O(n) time and O(1) space, without a queue. The simulation is longer but follows the story, which makes it the safer first version and a good way to check the formula.

### Solution 39: Round Robin Scheduler

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function roundRobin(jobs, quantum) {
  const ready = new Queue();
  for (const job of jobs) {
    ready.enqueue({ name: job[0], remaining: job[1] });
  }

  const finished = [];
  let clock = 0;
  while (!ready.isEmpty()) {
    const job = ready.dequeue();
    const slice = Math.min(quantum, job.remaining); // a short job uses only what it needs
    clock += slice;
    job.remaining -= slice;
    if (job.remaining === 0) {
      finished.push([job.name, clock]);
    } else {
      ready.enqueue(job); // unfinished: back of the line
    }
  }
  return finished;
}

assert.deepEqual(roundRobin([['A', 5], ['B', 2], ['C', 3]], 2), [['B', 4], ['C', 9], ['A', 10]]);
assert.deepEqual(roundRobin([['X', 3]], 5), [['X', 3]]);
assert.deepEqual(roundRobin([], 2), []);
assert.deepEqual(roundRobin([['P', 2], ['Q', 2]], 1), [['P', 3], ['Q', 4]]); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** Every job is a record with the time it still needs. The front job runs for `quantum` or less (the `Math.min` stops a short job from running longer than it needs), the clock moves forward by that slice, and the job either finishes (we record its name and the clock) or goes to the back with less work left. The queue guarantees fairness: nobody runs twice before everyone else has run once.

**Dry run (A needs 5, B needs 2, C needs 3, quantum 2):**

| Step | Job runs | `slice` | `clock` | Remaining | Result |
|---|---|---|---|---|---|
| 1 | A | 2 | 2 | 3 | back of the queue |
| 2 | B | 2 | 4 | 0 | finished: `['B', 4]` |
| 3 | C | 2 | 6 | 1 | back |
| 4 | A | 2 | 8 | 1 | back |
| 5 | C | 1 | 9 | 0 | finished: `['C', 9]` |
| 6 | A | 1 | 10 | 0 | finished: `['A', 10]` |

**Time complexity:** O(T / quantum + n) for total burst time T and n jobs: each queue turn runs a full quantum except the final turn of each job, so there are at most T / quantum + n turns.

**Space complexity:** O(n) for the queue and the result.

**Edge cases:** A quantum larger than every burst runs jobs one after another in order; no jobs gives `[]`.

**Additional test:** Two jobs of 2 with quantum 1 finish at 3 and 4 (asserted above).

### Solution 40: Deque With Two Indexes

```js
const assert = require('node:assert/strict');

class IndexDeque {
  constructor() {
    this.items = {};
    this.first = 0; // key of the front item
    this.after = 0; // key one past the back item
  }

  addFront(value) {
    this.first -= 1; // keys may become negative
    this.items[this.first] = value;
  }

  addBack(value) {
    this.items[this.after] = value;
    this.after += 1;
  }

  removeFront() {
    if (this.isEmpty()) {
      return undefined;
    }
    const value = this.items[this.first];
    delete this.items[this.first];
    this.first += 1;
    return value;
  }

  removeBack() {
    if (this.isEmpty()) {
      return undefined;
    }
    this.after -= 1; // the back item is at after - 1
    const value = this.items[this.after];
    delete this.items[this.after];
    return value;
  }

  peekFront() {
    return this.isEmpty() ? undefined : this.items[this.first];
  }

  peekBack() {
    return this.isEmpty() ? undefined : this.items[this.after - 1];
  }

  isEmpty() {
    return this.first === this.after;
  }

  size() {
    return this.after - this.first;
  }

  toArray() {
    const values = [];
    for (let key = this.first; key < this.after; key += 1) {
      values.push(this.items[key]);
    }
    return values;
  }
}

const deque = new IndexDeque();
deque.addBack(2);
deque.addBack(3);
deque.addFront(1);
assert.deepEqual(deque.toArray(), [1, 2, 3]);
assert.equal(deque.first, -1);
assert.equal(deque.after, 2);
assert.equal(deque.size(), 3);
assert.equal(deque.removeFront(), 1);
assert.equal(deque.removeBack(), 3);
assert.deepEqual(deque.toArray(), [2]);
assert.equal(new IndexDeque().removeBack(), undefined);

const busy = new IndexDeque(); // additional test: many moves, and no leftover keys
for (let value = 0; value < 1000; value += 1) {
  busy.addFront(value);
  busy.addBack(value);
}
assert.equal(busy.size(), 2000);
assert.equal(busy.peekFront(), 999);
assert.equal(busy.peekBack(), 999);
while (!busy.isEmpty()) {
  busy.removeFront();
}
assert.equal(Object.keys(busy.items).length, 0);
assert.equal(busy.removeFront(), undefined);
console.log('Solution 40: all tests passed');
```

**Approach:** Two numbers mark the live range of keys: `first` is the key of the front item and `after` is one past the key of the back item. Adding at the back stores at `after` and moves it up; adding at the front moves `first` down (it can go negative; an object does not mind) and stores there. Removing reads the item, deletes its key so nothing stale remains, and moves the matching number inward. No item ever moves, so every operation is O(1), at both ends.

**Dry run:**

| Step | Call | `items` | `first` | `after` | Returned |
|---|---|---|---|---|---|
| 1 | `addBack(2)` | `{0: 2}` | 0 | 1 | |
| 2 | `addBack(3)` | `{0: 2, 1: 3}` | 0 | 2 | |
| 3 | `addFront(1)` | `{-1: 1, 0: 2, 1: 3}` | -1 | 2 | |
| 4 | `removeFront()` | `{0: 2, 1: 3}` | 0 | 2 | `1` |
| 5 | `removeBack()` | `{0: 2}` | 0 | 1 | `3` |

**Time complexity:** O(1) per operation (the engine's object handling may differ in practice, but the number of steps does not grow with the deque's size); `toArray` is O(n).

**Space complexity:** O(n) for n stored items; deleted keys leave no stale entries.

**Edge cases:** An empty deque answers `undefined` for all four reads and removes; keys can be negative; mixing both ends works.

**Additional test:** A thousand adds at each end, then draining from the front, leaves no keys behind (asserted above).

### Solution 41: Linked Deque

```js
const assert = require('node:assert/strict');

class DequeNode {
  constructor(value) {
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

class LinkedDeque {
  constructor() {
    this.head = null; // the front
    this.tail = null; // the back
    this.count = 0;
  }

  addFront(value) {
    const node = new DequeNode(value);
    node.next = this.head; // point at the old front first
    if (this.head === null) {
      this.tail = node; // first node: also the back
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
      this.tail = null; // emptied: the back goes too
    } else {
      this.head.prev = null; // the new front has nothing before it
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
      this.head = null; // emptied: the front goes too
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

  toArray() {
    const values = [];
    for (let node = this.head; node !== null; node = node.next) {
      values.push(node.value);
    }
    return values;
  }

  toArrayReversed() {
    const values = [];
    for (let node = this.tail; node !== null; node = node.prev) {
      values.push(node.value);
    }
    return values;
  }
}

const deque = new LinkedDeque();
deque.addBack(1);
deque.addBack(2);
deque.addFront(0);
assert.deepEqual(deque.toArray(), [0, 1, 2]);
assert.deepEqual(deque.toArrayReversed(), [2, 1, 0]); // the prev links agree with the next links
assert.equal(deque.removeFront(), 0);
assert.equal(deque.removeBack(), 2);
assert.equal(deque.peekFront(), 1);
assert.equal(deque.peekBack(), 1);
assert.equal(deque.size(), 1);
assert.equal(deque.removeBack(), 1);
assert.equal(deque.head, null);
assert.equal(deque.tail, null);
assert.equal(deque.removeFront(), undefined);

deque.addFront('x'); // additional test: reusable after being emptied, and from either side
deque.addFront('y');
assert.deepEqual(deque.toArray(), ['y', 'x']);
assert.deepEqual(deque.toArrayReversed(), ['x', 'y']);
assert.equal(deque.removeFront(), 'y');
assert.equal(deque.removeFront(), 'x');
assert.equal(deque.tail, null);
console.log('Solution 41: all tests passed');
```

**Approach:** A doubly linked list makes both ends cheap, because every node knows its neighbour on each side. Each move has an "empty" case: the first node is both `head` and `tail`, and removing the last node must clear both. The other case adjusts exactly one neighbour: adding at the front links `head.prev` to the newcomer, removing at the front cuts the new head's `prev`. Walking forward and backward and getting the same values is a strong check that all four pointers agree.

**Dry run:**

| Step | Call | Chain (front to back) | `head` | `tail` | `count` | Returned |
|---|---|---|---|---|---|---|
| 1 | `addBack(1)` | 1 | 1 | 1 | 1 | |
| 2 | `addBack(2)` | 1, 2 | 1 | 2 | 2 | |
| 3 | `addFront(0)` | 0, 1, 2 | 0 | 2 | 3 | |
| 4 | `removeFront()` | 1, 2 | 1 | 2 | 2 | `0` |
| 5 | `removeBack()` | 1 | 1 | 1 | 1 | `2` |
| 6 | `removeBack()` | (empty) | null | null | 0 | `1` |

**Time complexity:** O(1) for every move and peek; the two `toArray` walks are O(n).

**Space complexity:** O(n) for the n nodes; O(1) auxiliary per move.

**Edge cases:** First add and last removal each set or clear both ends; an empty deque answers `undefined`; a one-node deque has the same front and back.

**Additional test:** After emptying, two `addFront` calls give `['y', 'x']` and the reverse walk gives `['x', 'y']` (asserted above).

### Solution 42: Circular Deque

```js
const assert = require('node:assert/strict');

class CircularDeque {
  constructor(capacity) {
    this.slots = new Array(capacity).fill(undefined);
    this.head = 0; // slot of the front item
    this.count = 0;
  }

  isFull() {
    return this.count === this.slots.length;
  }

  isEmpty() {
    return this.count === 0;
  }

  size() {
    return this.count;
  }

  addBack(value) {
    if (this.isFull()) {
      return false;
    }
    this.slots[(this.head + this.count) % this.slots.length] = value;
    this.count += 1;
    return true;
  }

  addFront(value) {
    if (this.isFull()) {
      return false;
    }
    this.head = (this.head - 1 + this.slots.length) % this.slots.length; // one slot back, never negative
    this.slots[this.head] = value;
    this.count += 1;
    return true;
  }

  removeFront() {
    if (this.isEmpty()) {
      return undefined;
    }
    const value = this.slots[this.head];
    this.slots[this.head] = undefined;
    this.head = (this.head + 1) % this.slots.length;
    this.count -= 1;
    return value;
  }

  removeBack() {
    if (this.isEmpty()) {
      return undefined;
    }
    const backSlot = (this.head + this.count - 1) % this.slots.length;
    const value = this.slots[backSlot];
    this.slots[backSlot] = undefined;
    this.count -= 1;
    return value;
  }

  peekFront() {
    return this.isEmpty() ? undefined : this.slots[this.head];
  }

  peekBack() {
    return this.isEmpty() ? undefined : this.slots[(this.head + this.count - 1) % this.slots.length];
  }

  toArray() {
    const values = [];
    for (let offset = 0; offset < this.count; offset += 1) {
      values.push(this.slots[(this.head + offset) % this.slots.length]);
    }
    return values;
  }
}

const deque = new CircularDeque(3);
assert.equal(deque.addBack(1), true);
assert.equal(deque.addBack(2), true);
assert.equal(deque.addFront(0), true);
assert.equal(deque.addBack(9), false); // full
assert.deepEqual(deque.slots, [1, 2, 0]);
assert.equal(deque.head, 2);
assert.deepEqual(deque.toArray(), [0, 1, 2]);
assert.equal(deque.removeBack(), 2);
assert.equal(deque.removeFront(), 0);
assert.equal(deque.head, 0);
assert.deepEqual(deque.toArray(), [1]);
assert.equal(deque.peekFront(), 1);
assert.equal(deque.peekBack(), 1);

const small = new CircularDeque(2); // additional test: front adds only, then drain from the back
small.addFront('a');
small.addFront('b');
assert.equal(small.addFront('c'), false);
assert.deepEqual(small.toArray(), ['b', 'a']);
assert.equal(small.removeBack(), 'a');
assert.equal(small.removeBack(), 'b');
assert.equal(small.removeBack(), undefined);
console.log('Solution 42: all tests passed');
```

**Approach:** A ring has no real ends, only a starting slot (`head`) and a length (`count`), so both ends can be found by arithmetic. The back is `count - 1` slots after `head`. Adding at the front moves `head` one slot backwards: `(head - 1) % capacity` could be negative in JavaScript, so we add `capacity` first. Removing at the back needs no pointer change except `count`, because the back is computed from `head` and `count`.

**Dry run (capacity 3):**

| Step | Call | Slot used | `head` | `count` | `slots` | Returned |
|---|---|---|---|---|---|---|
| 1 | `addBack(1)` | `(0+0)%3 = 0` | 0 | 1 | `1 - -` | `true` |
| 2 | `addBack(2)` | `(0+1)%3 = 1` | 0 | 2 | `1 2 -` | `true` |
| 3 | `addFront(0)` | `(0-1+3)%3 = 2` | 2 | 3 | `1 2 0` | `true` |
| 4 | `addBack(9)` | full | 2 | 3 | `1 2 0` | `false` |
| 5 | `removeBack()` | `(2+3-1)%3 = 1` | 2 | 2 | `1 - 0` | `2` |
| 6 | `removeFront()` | 2, head to `(2+1)%3 = 0` | 0 | 1 | `1 - -` | `0` |

**Time complexity:** O(1) per operation.

**Space complexity:** O(c) for c slots, allocated once.

**Edge cases:** A full deque refuses both adds; an empty deque answers `undefined`; backward wrap from slot 0 goes to the last slot.

**Additional test:** Capacity 2 filled with front adds, refused a third, and drained from the back (asserted above).

### Solution 43: Resizing Circular Queue

```js
const assert = require('node:assert/strict');

class ResizingQueue {
  constructor() {
    this.slots = new Array(2).fill(undefined);
    this.head = 0;
    this.count = 0;
  }

  grow() {
    const oldCapacity = this.slots.length;
    const bigger = new Array(oldCapacity * 2).fill(undefined);
    for (let offset = 0; offset < this.count; offset += 1) {
      bigger[offset] = this.slots[(this.head + offset) % oldCapacity]; // queue order, unrolled
    }
    this.slots = bigger;
    this.head = 0;
  }

  enqueue(value) {
    if (this.count === this.slots.length) {
      this.grow();
    }
    this.slots[(this.head + this.count) % this.slots.length] = value;
    this.count += 1;
  }

  dequeue() {
    if (this.count === 0) {
      return undefined;
    }
    const value = this.slots[this.head];
    this.slots[this.head] = undefined;
    this.head = (this.head + 1) % this.slots.length;
    this.count -= 1;
    return value;
  }

  front() {
    return this.count === 0 ? undefined : this.slots[this.head];
  }

  size() {
    return this.count;
  }

  toArray() {
    const values = [];
    for (let offset = 0; offset < this.count; offset += 1) {
      values.push(this.slots[(this.head + offset) % this.slots.length]);
    }
    return values;
  }
}

const queue = new ResizingQueue();
queue.enqueue('a');
queue.enqueue('b');
assert.equal(queue.slots.length, 2);
assert.equal(queue.dequeue(), 'a');
assert.equal(queue.head, 1);
queue.enqueue('c');
assert.deepEqual(queue.slots, ['c', 'b']); // wrapped into slot 0
queue.enqueue('d'); // full: grow, unroll, then store
assert.equal(queue.slots.length, 4);
assert.deepEqual(queue.slots, ['b', 'c', 'd', undefined]);
assert.equal(queue.head, 0);
assert.deepEqual(queue.toArray(), ['b', 'c', 'd']);

const many = new ResizingQueue(); // additional test: 100 items keep their order across several doublings
for (let value = 0; value < 100; value += 1) {
  many.enqueue(value);
}
assert.equal(many.slots.length, 128);
assert.equal(many.size(), 100);
for (let value = 0; value < 100; value += 1) {
  assert.equal(many.dequeue(), value);
}
console.log('Solution 43: all tests passed');
```

**Approach:** When the ring is full, a bigger array is allocated and the items are copied **in queue order**: offset 0 is the front, which may sit anywhere in the old ring, so the copy reads `(head + offset) % oldCapacity`. Writing them to slots `0, 1, 2, ...` **unrolls** the wrap-around and lets us reset `head` to 0. Copying the old array as it was would keep the old wrap, which would break once the capacity changes.

**Dry run:**

| Step | Call | `slots` | `head` | `count` |
|---|---|---|---|---|
| 1 | `enqueue('a')` | `a -` | 0 | 1 |
| 2 | `enqueue('b')` | `a b` | 0 | 2 |
| 3 | `dequeue()` gives `a` | `- b` | 1 | 1 |
| 4 | `enqueue('c')` | slot `(1+1)%2 = 0`: `c b` | 1 | 2 |
| 5 | `enqueue('d')`: full, `grow()` copies b (offset 0, slot 1) then c (offset 1, slot 0) | `b c - -` | 0 | 2 |
| | then store at `(0+2)%4 = 2` | `b c d -` | 0 | 3 |

**Time complexity:** O(1) amortized per `enqueue`. A grow costs O(n) for n stored items, but each grow doubles the capacity, so the total copying over m enqueues is O(m). `dequeue`, `front` and `size` are O(1).

**Space complexity:** O(n) for n items; the capacity is at most about twice the largest size reached.

**Edge cases:** Growing when `head` is not 0 (shown above); growing when the ring is full and `head` is 0; an empty queue answers `undefined`.

**Additional test:** One hundred items grow the ring to 128 slots and still come out in order (asserted above).

### Solution 44: Students and Sandwiches

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function unableToEat(students, sandwiches) {
  const line = queueOf(students);
  let top = 0; // index of the sandwich on top of the stack
  let misses = 0; // students in a row who refused the top sandwich
  while (!line.isEmpty() && misses < line.size()) {
    const student = line.dequeue();
    if (student === sandwiches[top]) {
      top += 1; // eats: both leave
      misses = 0;
    } else {
      line.enqueue(student); // refuses: back of the line
      misses += 1;
    }
  }
  return line.size();
}

assert.equal(unableToEat([1, 1, 0, 0], [0, 1, 0, 1]), 0);
assert.equal(unableToEat([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1]), 3);
assert.equal(unableToEat([1, 1], [0, 0]), 2);
assert.equal(unableToEat([], []), 0);
assert.equal(unableToEat([0], [0]), 0); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** The line rotates until someone takes the top sandwich. If every student currently waiting refuses it in a row, nobody ever will (the sandwich on top never changes, and neither do the students' tastes), so the process is stuck: stop. `misses` counts consecutive refusals and resets after each meal. Since a refusal puts the student back, the queue size is the same as before the dequeue, so `misses < line.size()` means "not everyone has refused yet".

**Dry run (`students` = 1 1 0 0, `sandwiches` = 0 1 0 1):**

| Step | Front student | Top sandwich | Action | Queue after | `misses` |
|---|---|---|---|---|---|
| 1 | 1 | 0 | refuses, back | 1 0 0 1 | 1 |
| 2 | 1 | 0 | refuses, back | 0 0 1 1 | 2 |
| 3 | 0 | 0 | eats | 0 1 1 | 0 |
| 4 | 0 | 1 | refuses | 1 1 0 | 1 |
| 5 | 1 | 1 | eats | 1 0 | 0 |
| 6 | 1 | 0 | refuses | 0 1 | 1 |
| 7 | 0 | 0 | eats | 1 | 0 |
| 8 | 1 | 1 | eats | (empty) | 0 |

**Time complexity:** O(n²) for n students in the worst case: each meal can follow up to n refusals.

**Space complexity:** O(n) for the queue.

**Edge cases:** No students gives 0; nobody wanting the top sandwich leaves everyone hungry; a stuck line stops through the `misses` rule instead of looping forever.

**Additional test:** One student with a matching sandwich eats (asserted above).

### Solution 45: Reveal Cards in Increasing Order

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function revealOrder(deck) {
  const sorted = deck.slice().sort((a, b) => a - b); // smallest card is revealed first
  const positions = new Queue();
  for (let position = 0; position < deck.length; position += 1) {
    positions.enqueue(position);
  }

  const arranged = new Array(deck.length);
  for (const card of sorted) {
    const slot = positions.dequeue(); // this position is revealed now
    arranged[slot] = card;
    if (!positions.isEmpty()) {
      positions.enqueue(positions.dequeue()); // the next top card moves to the bottom
    }
  }
  return arranged;
}

assert.deepEqual(revealOrder([17, 13, 11, 2, 3, 5, 7]), [2, 13, 3, 11, 5, 17, 7]);
assert.deepEqual(revealOrder([3, 1, 2]), [1, 3, 2]);
assert.deepEqual(revealOrder([5]), [5]);
assert.deepEqual(revealOrder([]), []);
const original = [3, 1, 2]; // additional test: the input is not changed
revealOrder(original);
assert.deepEqual(original, [3, 1, 2]);
console.log('Solution 45: all tests passed');
```

**Approach:** Instead of moving cards, simulate the dealer on **positions** `0 ... n - 1`: the position revealed first, second, and so on, is the order in which the deck slots are used. The first revealed position must hold the smallest card, the second the next smallest, and so on. Running the process on a queue of positions tells us each slot. Revealing is a `dequeue`; "move the next top card to the bottom" is `enqueue(dequeue())`, skipped when nothing is left. Sorting a copy leaves the input untouched.

**Dry run (deck of 3 cards: sorted 1, 2, 3):**

| Step | Card | `slot = dequeue()` | Positions queue after the dequeue and rotation | `arranged` |
|---|---|---|---|---|
| start | | | 0 1 2 | `[ , , ]` |
| 1 | 1 | 0 | 1 2, rotate: 2 1 | `[1, , ]` |
| 2 | 2 | 2 | 1 (rotating a single item changes nothing) | `[1, , 2]` |
| 3 | 3 | 1 | (empty) | `[1, 3, 2]` |

**Time complexity:** O(n log n) for n cards, dominated by the sort; the simulation is O(n) because each position is dequeued once and rotated at most once per reveal.

**Space complexity:** O(n) for the sorted copy, the queue and the result.

**Edge cases:** An empty deck gives `[]`; one card gives itself; two cards stay in sorted order.

**Additional test:** The input array is unchanged afterwards (asserted above).

### Solution 46: Senate Voting

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function winningParty(senate) {
  const total = senate.length;
  const radiant = new Queue(); // positions of the Radiant senators who can still vote
  const dire = new Queue();
  for (let position = 0; position < total; position += 1) {
    if (senate[position] === 'R') {
      radiant.enqueue(position);
    } else {
      dire.enqueue(position);
    }
  }

  while (!radiant.isEmpty() && !dire.isEmpty()) {
    const radiantPosition = radiant.dequeue();
    const direPosition = dire.dequeue();
    if (radiantPosition < direPosition) {
      radiant.enqueue(radiantPosition + total); // acted first: bans the other and votes again next round
    } else {
      dire.enqueue(direPosition + total);
    }
  }
  return radiant.isEmpty() ? 'Dire' : 'Radiant';
}

assert.equal(winningParty('RD'), 'Radiant');
assert.equal(winningParty('RDD'), 'Dire');
assert.equal(winningParty('DDRRR'), 'Dire');
assert.equal(winningParty('R'), 'Radiant');
assert.equal(winningParty('RRDD'), 'Radiant'); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** Only the order of votes matters, so each senator is just a position. Two queues of positions hold the senators who still have a vote, each in voting order. Comparing the two fronts shows who acts first: the smaller position. That senator bans the other (their position is simply not put back) and will vote again in the **next** round, which is the same turn shifted by `total`, so we enqueue `position + total`. When one queue is empty, the other party has no opponent left and wins.

**Dry run (senate DDRRR, total 5):**

| Step | `radiant` front | `dire` front | Who acts first | `radiant` after | `dire` after |
|---|---|---|---|---|---|
| start | | | | 2, 3, 4 | 0, 1 |
| 1 | 2 | 0 | D at 0 bans R at 2 | 3, 4 | 1, 5 |
| 2 | 3 | 1 | D at 1 bans R at 3 | 4 | 5, 6 |
| 3 | 4 | 5 | R at 4 bans D at 5 (R returns as 4 + 5 = 9) | 9 | 6 |
| 4 | 9 | 6 | D at 6 acts first and bans R (D returns as 11) | (empty) | 11 |

Radiant's queue is empty, so Dire wins.

**Time complexity:** O(n) for n senators: each step bans exactly one senator, so there are at most n - 1 steps, each O(1).

**Space complexity:** O(n) for the two queues.

**Edge cases:** A single senator wins; a minority party can win through order (`DDRRR`).

**Additional test:** `'RRDD'` is won by Radiant (asserted above).

### Solution 47: Single Teller: Waiting Times

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function waitingTimes(customers) {
  const line = new Queue();
  const waits = [];
  let clock = 0;
  let next = 0; // index of the next customer who has not yet arrived in our simulation
  while (next < customers.length || !line.isEmpty()) {
    if (line.isEmpty()) {
      clock = Math.max(clock, customers[next][0]); // idle teller: jump to the next arrival
    }
    while (next < customers.length && customers[next][0] <= clock) {
      line.enqueue(customers[next]); // everyone who has arrived by now joins the line
      next += 1;
    }
    const customer = line.dequeue();
    waits.push(clock - customer[0]);
    clock += customer[1]; // the teller is busy until the service ends
  }
  return waits;
}

assert.deepEqual(waitingTimes([[0, 3], [1, 2], [2, 1], [10, 2]]), [0, 2, 3, 0]);
assert.deepEqual(waitingTimes([[5, 1]]), [0]);
assert.deepEqual(waitingTimes([]), []);
assert.deepEqual(waitingTimes([[0, 2], [0, 2]]), [0, 2]); // additional test: arrivals at the same time
console.log('Solution 47: all tests passed');
```

**Approach:** The line is a queue of customers who have already arrived. Before each service, everyone whose arrival time is at most the clock joins the back, in arrival order. If nobody is waiting, the teller idles and the clock jumps straight to the next arrival, so no loop runs over empty minutes. Serving the front customer fixes their waiting time (`clock - arrival`), and the clock advances by their service time.

**Dry run (the first example):**

| Step | `clock` before | Line after arrivals joined | Served | Wait | `clock` after |
|---|---|---|---|---|---|
| 1 | 0 | c0 | c0 | 0 | 3 |
| 2 | 3 | c1, c2 | c1 | 2 | 5 |
| 3 | 5 | c2 | c2 | 3 | 6 |
| 4 | jumps from 6 to 10 | c3 | c3 | 0 | 12 |

**Time complexity:** O(n) for n customers: each is enqueued and dequeued once.

**Space complexity:** O(n) for the line and the result.

**Edge cases:** An idle teller (the clock jumps); customers arriving at the same time are served in list order; no customers gives `[]`.

**Additional test:** Two customers arriving at time 0 wait `[0, 2]` (asserted above).

### Solution 48: Interleave the Halves of a Queue

```js
const assert = require('node:assert/strict');

// The Queue kit from "How to use this file" (array-based; the front is items[head]).
class Queue {
  constructor() { this.items = []; this.head = 0; }
  enqueue(value) { this.items.push(value); }
  dequeue() {
    if (this.head === this.items.length) return undefined;
    const value = this.items[this.head];
    this.head += 1;
    return value;
  }
  front() { return this.items[this.head]; }
  isEmpty() { return this.head === this.items.length; }
  size() { return this.items.length - this.head; }
  toArray() { // items from the front to the back: the order dequeue would return them
    const frontFirst = [];
    for (let index = this.head; index < this.items.length; index += 1) {
      frontFirst.push(this.items[index]);
    }
    return frontFirst;
  }
}

function queueOf(values) {
  const queue = new Queue();
  for (const value of values) {
    queue.enqueue(value);
  }
  return queue;
}

function interleaveHalves(queue) {
  const half = queue.size() / 2;
  const firstHalf = new Queue(); // the helper queue
  for (let moved = 0; moved < half; moved += 1) {
    firstHalf.enqueue(queue.dequeue()); // the second half is now at the front of the main queue
  }
  for (let round = 0; round < half; round += 1) {
    queue.enqueue(firstHalf.dequeue()); // an item of the first half joins the back
    queue.enqueue(queue.dequeue()); // the matching item of the second half rotates behind it
  }
}

const six = queueOf([1, 2, 3, 4, 5, 6]);
interleaveHalves(six);
assert.deepEqual(six.toArray(), [1, 4, 2, 5, 3, 6]);
const four = queueOf([1, 2, 3, 4]);
interleaveHalves(four);
assert.deepEqual(four.toArray(), [1, 3, 2, 4]);
const empty = queueOf([]);
interleaveHalves(empty);
assert.deepEqual(empty.toArray(), []);
const two = queueOf(['a', 'b']); // additional test: one pair
interleaveHalves(two);
assert.deepEqual(two.toArray(), ['a', 'b']);
console.log('Solution 48: all tests passed');
```

**Approach:** After the first half has moved to the helper, the main queue starts with the whole second half. Each round puts one first-half item behind it, then rotates the front of the main queue (the next second-half item) to the back. That adds `a_i` and then `b_i` at the back, and because the second half is consumed from the front in order, the pairs come out in the right order. After `half` rounds, the main queue holds only the interleaved pairs.

**Dry run (queue 1 2 3 4 5 6):**

| Step | Main queue (front first) | Helper |
|---|---|---|
| after moving the first half | 4 5 6 | 1 2 3 |
| round 1: enqueue 1 | 4 5 6 1 | 2 3 |
| round 1: rotate 4 | 5 6 1 4 | 2 3 |
| round 2: enqueue 2, rotate 5 | 6 1 4 2 5 | 3 |
| round 3: enqueue 3, rotate 6 | 1 4 2 5 3 6 | |

**Time complexity:** O(n) for a queue of n items: n/2 moves into the helper plus n/2 rounds of two operations each.

**Space complexity:** O(n) auxiliary for the helper queue (it holds n/2 items).

**Edge cases:** An empty queue does nothing; a two-item queue is unchanged.

**Additional test:** `['a', 'b']` stays `['a', 'b']` (asserted above).

### Solution 49: Bounded Undo History

```js
const assert = require('node:assert/strict');

// The Deque kit from "How to use this file" (array-based; the front is items[0]).
class Deque {
  constructor() { this.items = []; }
  addFront(value) { this.items.unshift(value); }
  addBack(value) { this.items.push(value); }
  removeFront() { return this.items.shift(); }
  removeBack() { return this.items.pop(); }
  peekFront() { return this.items[0]; }
  peekBack() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { return this.items.slice(); }
}

class UndoHistory {
  constructor(limit) {
    this.limit = limit;
    this.actions = new Deque(); // oldest at the front, newest at the back
  }

  record(action) {
    this.actions.addBack(action);
    if (this.actions.size() > this.limit) {
      this.actions.removeFront(); // forget the oldest
    }
  }

  undo() {
    return this.actions.removeBack(); // the newest, or undefined when empty
  }

  size() {
    return this.actions.size();
  }

  history() {
    return this.actions.toArray(); // oldest first
  }
}

const history = new UndoHistory(3);
for (const action of ['a', 'b', 'c', 'd']) {
  history.record(action);
}
assert.deepEqual(history.history(), ['b', 'c', 'd']);
assert.equal(history.undo(), 'd');
assert.equal(history.undo(), 'c');
history.record('e');
assert.deepEqual(history.history(), ['b', 'e']);
assert.equal(history.size(), 2);
assert.equal(history.undo(), 'e');
assert.equal(history.undo(), 'b');
assert.equal(history.undo(), undefined);

const one = new UndoHistory(1); // additional test: a limit of one remembers only the latest
one.record('x');
one.record('y');
assert.deepEqual(one.history(), ['y']);
console.log('Solution 49: all tests passed');
```

**Approach:** Recording and undoing both work at the **newest** end (the back), exactly like a stack. Memory is bounded by forgetting at the **oldest** end (the front), which a stack cannot do without digging to its bottom. A deque has both ends open, so one structure handles all three moves. The size check after each record keeps the history at or below `limit`.

**Dry run (limit 3):**

| Call | Deque after (oldest to newest) | Returned |
|---|---|---|
| `record('a')`, `record('b')`, `record('c')` | a b c | |
| `record('d')`: size 4 > 3, forget `a` | b c d | |
| `undo()` | b c | `'d'` |
| `undo()` | b | `'c'` |
| `record('e')` | b e | |

**Time complexity:** O(1) deque work per call with a deque that is O(1) at both ends; the array-based kit slides items on `removeFront` (O(limit) in the textbook model).

**Space complexity:** O(limit) for the remembered actions.

**Edge cases:** Undo on an empty history returns `undefined`; a limit of 1 keeps only the newest action.

**Additional test:** With `limit = 1`, recording `'x'` then `'y'` leaves `['y']` (asserted above).

### Solution 50: Design a Music Player Queue

```js
const assert = require('node:assert/strict');

// The Deque kit from "How to use this file" (array-based; the front is items[0]).
class Deque {
  constructor() { this.items = []; }
  addFront(value) { this.items.unshift(value); }
  addBack(value) { this.items.push(value); }
  removeFront() { return this.items.shift(); }
  removeBack() { return this.items.pop(); }
  peekFront() { return this.items[0]; }
  peekBack() { return this.items[this.items.length - 1]; }
  isEmpty() { return this.items.length === 0; }
  size() { return this.items.length; }
  toArray() { return this.items.slice(); }
}

class MusicPlayer {
  constructor() {
    this.upNext = new Deque();
    this.history = []; // a stack of songs already played: push and pop only
    this.currentSong = null;
  }

  addToQueue(song) {
    this.upNext.addBack(song);
  }

  playNext(song) {
    this.upNext.addFront(song);
  }

  next() {
    if (this.upNext.isEmpty()) {
      return null; // nothing is waiting: nothing changes
    }
    if (this.currentSong !== null) {
      this.history.push(this.currentSong);
    }
    this.currentSong = this.upNext.removeFront();
    return this.currentSong;
  }

  previous() {
    if (this.history.length === 0) {
      return null;
    }
    if (this.currentSong !== null) {
      this.upNext.addFront(this.currentSong); // it will be replayed by the next call to next()
    }
    this.currentSong = this.history.pop();
    return this.currentSong;
  }

  current() {
    return this.currentSong;
  }

  upcoming() {
    return this.upNext.toArray();
  }
}

const player = new MusicPlayer();
assert.equal(player.next(), null);
player.addToQueue('A');
player.addToQueue('B');
player.playNext('X');
assert.deepEqual(player.upcoming(), ['X', 'A', 'B']);
assert.equal(player.next(), 'X');
assert.equal(player.next(), 'A');
assert.equal(player.current(), 'A');
assert.equal(player.previous(), 'X');
assert.deepEqual(player.upcoming(), ['A', 'B']);
assert.equal(player.next(), 'A');
assert.equal(player.next(), 'B');
assert.equal(player.next(), null);
assert.equal(player.current(), 'B');

const second = new MusicPlayer(); // additional test: previous with an empty history changes nothing
second.addToQueue('only');
assert.equal(second.previous(), null);
assert.equal(second.next(), 'only');
assert.equal(second.previous(), null);
assert.equal(second.current(), 'only');
console.log('Solution 50: all tests passed');
```

**Approach:** Each structure does what it is shaped for. The up-next list is a deque: "add to queue" joins the back, "play next" jumps to the front, and playing takes from the front. The songs already played form a stack, because "previous" must return the most recently played song first. `next` moves the current song onto the stack and takes the front of the deque. `previous` reverses that: the current song goes back to the **front** of the deque (so it plays again next), and the stack's top becomes current. Both do nothing and answer `null` when they have nothing to move.

**Dry run (the example):**

| Call | `upNext` (front first) | `history` (bottom to top) | `currentSong` | Returned |
|---|---|---|---|---|
| `addToQueue` A, B; `playNext` X | X A B | | null | |
| `next()` | A B | | X | `'X'` |
| `next()`: push X | B | X | A | `'A'` |
| `previous()`: A back to the front, pop X | A B | | X | `'X'` |
| `next()` | B | X | A | `'A'` |
| `next()`: push A | | X A | B | `'B'` |
| `next()`: nothing waiting | | X A | B | `null` |

**Time complexity:** O(1) per operation with a deque that is O(1) at both ends (with the array-based kit, front moves slide items in the textbook model); `upcoming()` is O(n).

**Space complexity:** O(n) for the songs held by the deque, the history and the current slot.

**Edge cases:** `next` with an empty queue and `previous` with an empty history return `null` and change nothing; the first `next` pushes nothing onto the history because no song was playing.

**Additional test:** Calling `previous` on a fresh player returns `null` both before and after the first song (asserted above).
