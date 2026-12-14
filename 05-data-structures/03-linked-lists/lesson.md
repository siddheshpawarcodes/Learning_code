# Linked Lists

> **Phase 5 · Topic 3 of 11 · Level 3 · Estimated time: 12 hours**
> **Prerequisites:** [Strings as Data Structures](../02-strings-as-data-structures/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

An array keeps its items in one tidy row, like numbered lockers in a corridor. That is wonderful for "give me item 7" and awkward for "squeeze a new item in at the front", because every other item must shuffle along. A **linked list** makes the opposite deal: its items live in separate little boxes, and each box remembers where the next box is. Squeezing something in means changing one or two of those notes. Finding item 7 now means following seven notes.

You will meet this idea in real programs:

- **Version history.** Each commit in a tool such as Git points to the commit before it, so a project's history is a chain.
- **Music players and carousels.** "Next" and "previous" are two arrows between neighbouring songs (a doubly linked list, built in this topic).
- **Other data structures.** Stacks and queues (the next topics) are often built from a chain of nodes. Hash tables use short chains for items that land in the same slot. Trees and graphs are the same "box with arrows" idea with more than one arrow per box.

Interviewers like linked lists because they test one skill: reasoning carefully about **references** (the arrows). Almost every bug is "I moved an arrow too early" or "I forgot the list could be empty".

## B. Prerequisites

- Objects, properties and `null`: [Objects and Object Properties](../../01-javascript-fundamentals/12-objects-basics/lesson.md).
- References: two names can point at one object, and `===` asks "the very same object?": [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md). This is the most important prerequisite.
- Loops, errors and dry runs: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md), [Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md), [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md), [Edge Cases](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).
- Big O: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).
- Array costs and the class primer (`class`, `constructor`, `this`): [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md).

## C. Explanation from zero

### The problem arrays have

Picture lockers numbered 0 to 3, each holding a note. To add a new note at the very front you move the note in locker 3 to locker 4, then 2 to 3, then 1 to 2, then 0 to 1, and finally use locker 0. A million notes means a million moves. Can we store things so that adding at the front moves nothing?

### The treasure hunt and the train

In a treasure hunt you hold only the **first clue**. It contains a prize and the address of the next clue. The last clue says "this is the end". To reach clue five you must follow clues one to four, because there is no shortcut. To add a new first clue you write one that says "next clue: the old first clue" and start holding the new paper. Nothing else moves.

A train works the same way: each **carriage** carries a passenger and has a coupling to the carriage behind it. To insert a carriage in the middle you must couple the new carriage to the back part **first**, and only then uncouple the front part and hook it to the new carriage. Do it in the wrong order and the back half rolls away. Nearly every pointer bug in this topic is that mistake.

### What the computer is doing

In JavaScript a box is an **object** with two properties: `value` (the data) and `next` (a **reference**: an arrow saying "the next box is over there", not a copy of it). One box is a **node**. A node whose `next` holds `null` ("nothing") is the last one.

```text
head
 |
 v
+----+------+      +----+------+      +----+------+
| 10 |  *---+----> | 20 |  *---+----> | 30 | null |
+----+------+      +----+------+      +----+------+
value  next          value  next         value  next
```

Words to know:

- **Head**: the first node. A list is identified by its head: hold the head and you can reach everything. **Tail**: the last node. An **empty list** has `head === null`.
- **Traversal** (walking): visiting nodes by following `next`. The finger on the clue is a variable, usually `current`.
- **Singly linked**: one arrow per node (`next`). **Doubly linked**: two arrows per node (`next` and `prev`).

Walking uses this pattern, which is safe even for an empty list:

```text
current = head
while current is not null:
    use current.value
    current = current.next
```

**Insert** a new node between A and B: first make `NEW.next` point at B, then make `A.next` point at NEW. **Delete** B (between A and C): make A skip it, `A.next = A.next.next`. Nothing points at B any more, so JavaScript's garbage collector reclaims it later. No values move. The catch: to change A's arrow you must first **get to A**, and that means walking from the head.

### The honest cost story

There are no numbered lockers: `list[3]` does not exist, and reaching index 3 means following three arrows.

| Operation | Array | Singly (head only) | Singly (head + tail) | Doubly (head + tail) |
|---|---|---|---|---|
| Read item at index `i` | O(1) | O(n) | O(n) | O(n) |
| Insert at the front | O(n) | O(1) | O(1) | O(1) |
| Insert at the back | O(1) amortized | O(n) | O(1) | O(1) |
| Remove the first item | O(n) | O(1) | O(1) | O(1) |
| Remove the last item | O(1) | O(n) | O(n) | O(1) |
| Insert after a node you hold | O(n) | O(1) | O(1) | O(1) |
| Remove a node you hold | O(n) | O(n) | O(n) | O(1) |
| Search for a value | O(n) | O(n) | O(n) | O(n) |

- "A node you hold" means you have the node itself in a variable, not only its value.
- Removing the last node of a singly list is O(n) even with a tail, because the node **before** the tail must change and a singly node cannot look backwards. A doubly list solves exactly that.
- Array `shift`/`unshift` are O(n) as an idea (all items slide). Real engines are heavily optimised, and arrays often win for small data because neighbouring items sit together in memory, so measure real code before deciding. Lists also cost extra memory: an object plus an arrow per item.
- Section 7 of [examples.js](./examples.js) counts the moves: 10 front inserts cost an array 45 slides and a list 10 writes, and 100 inserts cost 4950 versus 100.

### Two styles, and the dummy head

**Function style** passes the head in and returns the head of the result, so you must always use the **returned** head. **Class style** wraps `head`, `tail` and `size` in a class such as `SinglyLinkedList`, whose methods keep them correct. You need both.

Deleting at the front is awkward because the head has no node before it. A **dummy head** (also called a **sentinel**) is a throwaway node placed in front of the real head, so every real node has a node before it and one piece of code handles all positions. At the end you return `dummy.next`.

## D. Syntax and rules

> **Class recap.** `class ListNode { ... }` declares a blueprint. Its `constructor(...)` runs once for every `new ListNode(...)`; inside it, `this` is the new object being built. Functions written inside the class are **methods**, called as `object.method()`. A parameter written `next = null` has a **default**: if the caller omits it, it becomes `null`.

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}
```

Piece by piece: `constructor(value, next = null)` receives the data and, optionally, the node that should come next. `this.value = value;` and `this.next = next;` store them on the new object. Thanks to the default, `new ListNode(5)` has `next` equal to `null`, and `new ListNode(5, other)` already points at `other`.

Dots follow arrows: `head.next.next.value` is the third value. If any arrow on the way is `null`, the next dot fails with `TypeError: Cannot read properties of null (reading 'next')`. That error always means "I followed an arrow that leads nowhere".

Four walking loops cover almost everything:

```js
// 1. Visit every node (safe for an empty list)
let current = head;
while (current !== null) {
  // use current.value
  current = current.next;
}

// 2. Stop ON the last node (check head !== null first)
let last = head;
while (last.next !== null) {
  last = last.next;
}

// 3. Stop after exactly `index` steps
let found = head;
for (let step = 0; step < index; step += 1) {
  found = found.next;
}

// 4. Keep one node BEHIND the other (needed for deleting)
let previous = null;
let inspected = head;
while (inspected !== null && inspected.value !== wanted) {
  previous = inspected;
  inspected = inspected.next;
}
```

Rules, each with its reason:

1. **Check for the empty list first**, because `null.next` throws.
2. **Connect forward before connecting backward** when inserting, because the old arrow is the only record of where the rest lives.
3. **Save before you overwrite.** Store `current.next` before changing it.
4. **Update everything that describes the list:** `head`, `tail`, `size`, and both `prev` and `next` of every neighbour. They are separate pieces of information.
5. **Always use the returned head** (`head = deleteFirstMatch(head, 4)`), because the head may be a different node afterwards.
6. **Move the finger.** Every walking loop must reach `current = current.next` (or deliberately stay put because the list just got shorter), or it never ends.
7. **`===` on nodes asks "the same node?"**, not "equal values?". Compare `a.value === b.value` for data.

## E. Code examples

### Example 1: Link three nodes by hand and walk them

**Problem.** Build a list of `bread`, `milk`, `eggs` by connecting nodes yourself, print every item by walking from the head, and prove that `next` is an arrow to the same object, not a copy.

**Plan.** Create three nodes, set `bread.next = milk` and `milk.next = eggs`, start `current` at `bread`, and loop while `current !== null`.

**Code and verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

const bread = new ListNode('bread');
const milk = new ListNode('milk');
const eggs = new ListNode('eggs');

bread.next = milk;
milk.next = eggs;

let current = bread;
while (current !== null) {
  console.log(current.value);
  current = current.next;
}

console.log(bread.next === milk);
console.log(eggs.next);
```

```output
bread
milk
eggs
true
null
```

**Line-by-line explanation.**

1. `new ListNode('bread')` makes a node whose `next` is `null` (the default). The three nodes start out separate.
2. `bread.next = milk;` copies the **reference** to the milk node into `bread.next`. After `milk.next = eggs;` the chain is `bread -> milk -> eggs -> null`.
3. `let current = bread;` puts the finger on the first node. We use `let` because `current` is reassigned.
4. `while (current !== null)` continues while the finger is on a real node, `console.log(current.value)` prints it, and `current = current.next;` moves along the arrow. After `eggs`, `current` becomes `null` and the loop ends.
5. `bread.next === milk` prints `true`: two names for one object, which shows `next` stores a reference. `eggs.next` prints `null`, the end sign.

### Example 2: A `SinglyLinkedList` class with head, tail and size

**Problem.** Wrap the nodes in a class that remembers `head`, `tail` and `size`, with `prepend`, `append` (one step, no walking), `contains` and `toArray`.

**Plan.** `prepend`: the new node points at the old head, becomes head, and also becomes tail if the list was empty. `append`: if empty, the node is both head and tail; otherwise `tail.next = node` and `tail = node`. Both add one to `size`.

**Code and verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

class SinglyLinkedList {
  constructor() {
    this.head = null;
    this.tail = null;
    this.size = 0;
  }

  prepend(value) {
    const node = new ListNode(value, this.head);
    this.head = node;
    if (this.tail === null) {
      this.tail = node;
    }
    this.size += 1;
  }

  append(value) {
    const node = new ListNode(value);
    if (this.tail === null) {
      this.head = node;
      this.tail = node;
    } else {
      this.tail.next = node;
      this.tail = node;
    }
    this.size += 1;
  }

  contains(target) {
    let current = this.head;
    while (current !== null) {
      if (current.value === target) {
        return true;
      }
      current = current.next;
    }
    return false;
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

const shopping = new SinglyLinkedList();
shopping.append('milk');
shopping.append('eggs');
shopping.prepend('bread');

console.log(shopping.toArray());
console.log(shopping.size);
console.log(shopping.contains('eggs'), shopping.contains('rice'));
console.log(shopping.head.value, shopping.tail.value);
```

```output
[ 'bread', 'milk', 'eggs' ]
3
true false
bread eggs
```

**Line-by-line explanation.**

1. The constructor describes the empty list: `head` and `tail` are `null`, `size` is `0`.
2. In `prepend`, `new ListNode(value, this.head)` builds the node **already pointing at the old first node**, so the rest of the list is safe ("couple the back first"). `this.head = node;` then makes it first.
3. `if (this.tail === null) { this.tail = node; }` handles the empty list: the only node is also the last one.
4. `append` special-cases the empty list the same way. Otherwise `this.tail.next = node;` links the old last node to the new one and `this.tail = node;` moves the label. No walking is needed, so `append` is O(1).
5. `contains` is walking loop 1 with an early `return true`; `false` is returned only after every node was checked. `toArray` walks and pushes each `current.value`.

### Example 3: The complete class: insert at an index and the removals

**Problem.** Add `insertAt`, `removeFirst`, `removeLast` and `removeValue`, keeping `head`, `tail` and `size` correct for the empty list, a one-node list and a missing value.

**Plan.** `insertAt`: reject bad indexes, reuse `prepend`/`append` for the two ends, otherwise walk to the node **before** the gap. `removeFirst`: move `head` forward and reset `tail` if the list became empty. `removeLast`: one node means `removeFirst`; otherwise walk to the node before the tail, cut it off and move `tail` back. `removeValue`: keep a `before` node, bypass the match, repair `tail` if needed.

**Code and verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

class SinglyLinkedList {
  constructor() {
    this.head = null;
    this.tail = null;
    this.size = 0;
  }

  prepend(value) {
    const node = new ListNode(value, this.head);
    this.head = node;
    if (this.tail === null) {
      this.tail = node;
    }
    this.size += 1;
  }

  append(value) {
    const node = new ListNode(value);
    if (this.tail === null) {
      this.head = node;
      this.tail = node;
    } else {
      this.tail.next = node;
      this.tail = node;
    }
    this.size += 1;
  }

  insertAt(index, value) {
    if (index < 0 || index > this.size) {
      throw new RangeError('index ' + index + ' is outside 0..' + this.size);
    }
    if (index === 0) {
      this.prepend(value);
      return;
    }
    if (index === this.size) {
      this.append(value);
      return;
    }
    let before = this.head;
    for (let step = 0; step < index - 1; step += 1) {
      before = before.next;
    }
    before.next = new ListNode(value, before.next);
    this.size += 1;
  }

  removeFirst() {
    if (this.head === null) {
      return undefined;
    }
    const removed = this.head;
    this.head = removed.next;
    if (this.head === null) {
      this.tail = null;
    }
    this.size -= 1;
    return removed.value;
  }

  removeLast() {
    if (this.head === null) {
      return undefined;
    }
    if (this.head === this.tail) {
      return this.removeFirst();
    }
    let beforeLast = this.head;
    while (beforeLast.next !== this.tail) {
      beforeLast = beforeLast.next;
    }
    const removedValue = this.tail.value;
    beforeLast.next = null;
    this.tail = beforeLast;
    this.size -= 1;
    return removedValue;
  }

  removeValue(target) {
    if (this.head === null) {
      return false;
    }
    if (this.head.value === target) {
      this.removeFirst();
      return true;
    }
    let before = this.head;
    while (before.next !== null && before.next.value !== target) {
      before = before.next;
    }
    if (before.next === null) {
      return false;
    }
    const removed = before.next;
    before.next = removed.next;
    if (removed === this.tail) {
      this.tail = before;
    }
    this.size -= 1;
    return true;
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

const trip = new SinglyLinkedList();
trip.append('B');
trip.append('C');
trip.prepend('A');
trip.append('E');
trip.insertAt(3, 'D');
console.log(trip.toArray().join(' -> '), '| size', trip.size);

console.log(trip.removeFirst(), trip.removeLast());
console.log(trip.removeValue('C'), trip.removeValue('Z'));
console.log(trip.toArray().join(' -> '), '| tail', trip.tail.value, '| size', trip.size);

const lonely = new SinglyLinkedList();
console.log(lonely.removeFirst(), lonely.removeLast(), lonely.removeValue(1));
lonely.append(99);
console.log(lonely.removeLast(), lonely.head, lonely.tail);
```

```output
A -> B -> C -> D -> E | size 5
A E
true false
B -> D | tail D | size 2
undefined undefined false
99 null null
```

**Line-by-line explanation.**

1. `insertAt` starts with a **guard**: valid positions run from `0` to `size` inclusive, and anything else throws a `RangeError`. The ends reuse `prepend` and `append`, which already maintain `head` and `tail`.
2. The `for` loop walks `index - 1` steps so `before` stops on the node just before the gap. Then `before.next = new ListNode(value, before.next);` does both arrow changes in the right order in one line.
3. `removeFirst` saves the old head in `removed`, moves `head` forward and, if the list is now empty, also sets `tail = null`. Skip that and `tail` would point at a node that is no longer in the list.
4. `removeLast` walks until `beforeLast.next` is the tail, then `beforeLast.next = null;` and `this.tail = beforeLast;`. The walk is why it costs O(n) in a singly list.
5. In `removeValue` the head is checked separately because nothing is before it. The loop condition tests `before.next !== null` **first**, so `before.next.value` is never read from `null` (`&&` stops at the first false part).
6. `before.next = removed.next;` is the bypass; `if (removed === this.tail) { this.tail = before; }` repairs the tail. The last lines test the empty list and the one-node list.

### Example 4: Function style: reverse a list, and a dummy head

**Problem.** Reverse `1 -> 2 -> 3 -> 4` by turning every arrow around (no new nodes). Then remove **every** node holding a value, using a dummy head so the first node needs no special case.

**Plan.** Reverse: `previous = null`; loop: save `nextNode = current.next`, set `current.next = previous`, advance both fingers; return `previous`. Remove all: `dummy` points at `head`; `previous = dummy`; if `previous.next` matches, bypass it and stay put, otherwise move on; return `dummy.next`.

**Code and verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function arrayToList(values) {
  let head = null;
  let tail = null;
  for (const value of values) {
    const node = new ListNode(value);
    if (head === null) {
      head = node;
    } else {
      tail.next = node;
    }
    tail = node;
  }
  return head;
}

function listToString(head) {
  const parts = [];
  let current = head;
  while (current !== null) {
    parts.push(String(current.value));
    current = current.next;
  }
  parts.push('null');
  return parts.join(' -> ');
}

function reverseList(head) {
  let previous = null;
  let current = head;
  while (current !== null) {
    const nextNode = current.next;
    current.next = previous;
    previous = current;
    current = nextNode;
  }
  return previous;
}

function removeAllMatches(head, target) {
  const dummy = new ListNode(null, head);
  let previous = dummy;
  while (previous.next !== null) {
    if (previous.next.value === target) {
      previous.next = previous.next.next;
    } else {
      previous = previous.next;
    }
  }
  return dummy.next;
}

const original = arrayToList([1, 2, 3, 4]);
console.log(listToString(reverseList(original)));
console.log(listToString(original));
console.log(listToString(removeAllMatches(arrayToList([2, 2, 5, 2, 8, 2]), 2)));
console.log(listToString(removeAllMatches(arrayToList([2, 2]), 2)));
```

```output
4 -> 3 -> 2 -> 1 -> null
1 -> null
5 -> 8 -> null
null
```

**Line-by-line explanation.**

1. `arrayToList` and `listToString` are test helpers: one builds a list from an array using a `head` and a `tail`, the other joins the values with arrows and ends with `null`.
2. In `reverseList`, `previous` starts as `null` because the new last node must point at nothing. `const nextNode = current.next;` **saves the rest first**, because the next line overwrites that arrow. `current.next = previous;` turns it around, and the last two lines advance both fingers.
3. `return previous;` returns the old last node, now first. The second printed line shows that the old head, `1`, is now alone at the end: the nodes were rearranged, not copied.
4. `new ListNode(null, head)` is the dummy: no real data, pointing at the real head. Now the first real node has a node before it, so one loop covers every position.
5. After a bypass we **do not** move `previous`, because the node that slid into place may also match. The `[2, 2]` list shows the payoff: `dummy.next` ends up as `null`, which is the empty list.

### Example 5: A doubly linked list

**Problem.** Give every node a second arrow, `prev`, so you can walk backwards and remove a node you already hold without searching.

**Plan.** `append`: `node.prev = tail`, `tail.next = node`, `tail = node` (empty list: head and tail are the node). `prepend` mirrors it. `removeNode(node)`: let the node's neighbours point at each other, fix `head` or `tail` if an end is removed, and clear the node's own arrows.

**Code and verified output.**

```js
class DoublyNode {
  constructor(value) {
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

class DoublyLinkedList {
  constructor() {
    this.head = null;
    this.tail = null;
    this.size = 0;
  }

  append(value) {
    const node = new DoublyNode(value);
    if (this.tail === null) {
      this.head = node;
      this.tail = node;
    } else {
      node.prev = this.tail;
      this.tail.next = node;
      this.tail = node;
    }
    this.size += 1;
    return node;
  }

  prepend(value) {
    const node = new DoublyNode(value);
    if (this.head === null) {
      this.head = node;
      this.tail = node;
    } else {
      node.next = this.head;
      this.head.prev = node;
      this.head = node;
    }
    this.size += 1;
    return node;
  }

  removeNode(node) {
    if (node.prev === null) {
      this.head = node.next;
    } else {
      node.prev.next = node.next;
    }
    if (node.next === null) {
      this.tail = node.prev;
    } else {
      node.next.prev = node.prev;
    }
    node.prev = null;
    node.next = null;
    this.size -= 1;
  }

  toArray() {
    const values = [];
    for (let current = this.head; current !== null; current = current.next) {
      values.push(current.value);
    }
    return values;
  }

  toArrayBackwards() {
    const values = [];
    for (let current = this.tail; current !== null; current = current.prev) {
      values.push(current.value);
    }
    return values;
  }
}

const songs = new DoublyLinkedList();
songs.append('song 2');
const middle = songs.append('song 3');
songs.append('song 4');
songs.prepend('song 1');
console.log(songs.toArray());
console.log(songs.toArrayBackwards());

songs.removeNode(middle);
console.log(songs.toArray());
console.log(songs.toArrayBackwards());
console.log(songs.size);
```

```output
[ 'song 1', 'song 2', 'song 3', 'song 4' ]
[ 'song 4', 'song 3', 'song 2', 'song 1' ]
[ 'song 1', 'song 2', 'song 4' ]
[ 'song 4', 'song 2', 'song 1' ]
3
```

**Line-by-line explanation.**

1. `DoublyNode` is the singly node plus `prev`. Both arrows start as `null`.
2. In `append`, **both** directions must be set: `node.prev = this.tail;` points back, `this.tail.next = node;` points forward, then `this.tail = node;` moves the label. `prepend` is its mirror image.
3. `append` and `prepend` return the node they created, so the caller can keep a specific node (like `middle`) for later.
4. In `removeNode`, `node.prev === null` means we are removing the head, so `head` moves forward. Otherwise the earlier neighbour skips over the node: `node.prev.next = node.next;`. The second `if` is the mirror image for the tail side. Clearing the node's own `prev` and `next` leaves no stale arrows.
5. `removeNode` never walks, because the node knows both neighbours: O(1). A singly list cannot do this, since it cannot reach the node before the doomed one.

## F. Manual dry runs

### Dry run 1: Searching for 30 in 10 -> 20 -> 30 -> 40

```js
function indexOfValue(head, target) {
  let current = head;
  let index = 0;
  while (current !== null) {
    if (current.value === target) {
      return index;
    }
    current = current.next;
    index += 1;
  }
  return -1;
}
```

Call `indexOfValue(head, 30)`:

| Step | `current` | `current.value === 30` | `index` | Action |
|---|---|---|---|---|
| setup | node 10 | | 0 | |
| 1 | node 10 | false | 0 | move on, index becomes 1 |
| 2 | node 20 | false | 1 | move on, index becomes 2 |
| 3 | node 30 | **true** | 2 | `return 2` before `index` changes |

If the target were `99`, `current` would reach `null`, the loop would end, and the function would return `-1`.

### Dry run 2: Reversing 1 -> 2 -> 3

Using `reverseList` from Example 4:

| Step | `previous` | `current` | `nextNode` | Arrow turned | The chain now |
|---|---|---|---|---|---|
| setup | null | node 1 | | | `1 -> 2 -> 3 -> null` |
| 1 | node 1 | node 2 | node 2 | `1.next = null` | `1 -> null`, rest `2 -> 3` waiting |
| 2 | node 2 | node 3 | node 3 | `2.next = 1` | `2 -> 1 -> null`, rest `3` waiting |
| 3 | node 3 | null | null | `3.next = 2` | `3 -> 2 -> 1 -> null` |

`current` is `null`, so the loop stops and the function returns `previous`, node 3.

### Dry run 3: Removing the middle node of a doubly list

List `A <-> B <-> C`, calling `removeNode(B)` from Example 5:

1. `B.prev` is `A` (not `null`), so `A.next = B.next` points A at C.
2. `B.next` is `C` (not `null`), so `C.prev = B.prev` points C back at A.
3. `B.prev` and `B.next` are cleared. `head` stays A and `tail` stays C.

| | `A.next` | `B.prev` | `B.next` | `C.prev` |
|---|---|---|---|---|
| before | B | A | C | B |
| after | C | null | null | A |

Forwards: `A -> C`. Backwards: `C -> A`. Both directions agree, which is how you check that a doubly list is healthy.

## G. Common mistakes

### Mistake 1: Overwriting `next` before saving the rest

**What you will see.** Nodes vanish: inserting after the head makes the whole old list disappear.

```js
// WRONG: the arrow to the old second node is destroyed
function insertAfterHeadWrong(head, value) {
  const node = new ListNode(value);
  head.next = node;
  return head;
}
```

**Why.** `head.next` was the only record of where the rest lives. Overwritten, nothing points at it: the carriage rolled away.

**Fix.** Connect forward first: `const node = new ListNode(value, head.next); head.next = node;`.

### Mistake 2: Following an arrow that is `null`

**What you will see.**

```text
TypeError: Cannot read properties of null (reading 'next')
```

**Why.** The list is empty and you wrote `head.next` anyway, or a loop lets `current` become `null` and then reads `current.next`. Another classic is `while (current.next.next !== null)` on a list with fewer than two nodes.

**Fix.** Before each `.next` ask "can this be `null` here?". Guard the empty list at the top, and put the null test first in `&&` conditions.

### Mistake 3: Forgetting `tail`, `size` or the final `null`

**What you will see.** After removing the only node, `head` is `null` but `tail` still points at the removed node, so the next `append` attaches to a node that is not in the list and the value vanishes. Or `toArray()` still shows a removed value, or `size` disagrees with the list.

**Why.** `head`, `tail` and `size` are separate variables, and walking follows `next` arrows, not the `tail` label. If the new last node still has an old `next`, the walk reaches the removed node.

**Fix.** In every method that adds or removes a node, update all of them together: reset `tail` when the list empties, move `tail` back when the last node goes, set the new last node's `next` to `null`, and change `size` beside the arrow change. After any operation `list.size` should equal `list.toArray().length`.

### Mistake 4: Not using the returned head

**What you will see.** You delete the first node but the list "looks unchanged". (`deleteFirstMatch` is Problem 22; `examples.js` has a finished version.)

```js
let head = arrayToList([4, 7, 9]);
deleteFirstMatch(head, 4); // WRONG: the returned head is thrown away
console.log(listToArray(head)); // prints [4, 7, 9]: the old head still points at its old chain
```

**Why.** Deleting the head changes **which node is first**, and only the return value says so.

**Fix.** Reassign: `head = deleteFirstMatch(head, 4);`.

### Mistake 5: Comparing a node with a value

**What you will see.** A search never finds anything.

```js
// WRONG: current is a node and target is a number, so this is never true
if (current === target) {
  return true;
}
```

**Why.** `current` is an object, `target` is plain data, and they can never be strictly equal.

**Fix.** Compare `current.value === target`. Use `===` between two nodes only to ask "is this the very same node?".

### Mistake 6: Believing `const copy = list` copies the list

**What you will see.** Changing "the copy" changes the original.

**Why.** Assignment copies the **arrow**, not the nodes, so both names point at the same first node (as in the references lesson).

**Fix.** Create new nodes while walking the old list (Problem 17 practises this). Treat any plain assignment of a list as "two names for one list".

## H. Guided exercises

### Guided exercise 1: Read the arrows

Predict what this program prints, drawing the arrows after every assignment.

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

const a = new ListNode('a');
const b = new ListNode('b');
const c = new ListNode('c');
a.next = b;
b.next = c;
c.next = a.next;
a.next = c;

console.log(a.next.value);
console.log(b.next.value);
console.log(c.next.value);
console.log(a.next === c);
```

<details><summary>Check your answer</summary>

After `a.next = b; b.next = c;` the chain is `a -> b -> c`. `c.next = a.next;` copies the arrow currently stored in `a.next`, which points at `b`, so `c` now points back at `b`. `a.next = c;` points `a` at `c`. The output is `c`, `c`, `b`, `true`.

Assigning one `next` to another copies an arrow. Notice that `b` and `c` now point at each other, so walking from them with `while (current !== null)` would never stop. Never make a node point at an earlier node by accident.

</details>

### Guided exercise 2: Walk to the second-to-last node

Write `secondToLastValue(head)`: return the value of the node just before the last node, or `null` if the list has fewer than two nodes. Which walking loop fits, and which guards do you need?

<details><summary>Check your answer</summary>

```js
function secondToLastValue(head) {
  if (head === null || head.next === null) {
    return null;
  }
  let current = head;
  while (current.next.next !== null) {
    current = current.next;
  }
  return current.value;
}
```

The guard comes first: without it, `head.next.next` on an empty or one-node list throws. After the guard we know `current.next` exists, so the loop can look two arrows ahead, and it stops when `current.next` is the last node. For `4 -> 8 -> 6 -> null` it returns `8`.

</details>

### Guided exercise 3: Choose the structure

For each case pick an array, a singly linked list (with tail) or a doubly linked list, and say why: (1) a to-do list where users append tasks and often read task number 5; (2) a playlist with "next" and "previous" where the playing song can be removed; (3) a log where you only add at the front and remove from the front.

<details><summary>Check your answer</summary>

1. **Array.** Appending is cheap and reading by position is O(1); a list would follow five arrows every time.
2. **Doubly linked list.** "Next" and "previous" are the two arrows, and removing the song you hold is O(1) because it knows both neighbours.
3. **Singly linked list.** Both front operations are O(1) and need only `next`; an array would slide every item. This shape of use is a stack, the next topic.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They begin with creating and walking nodes, then cover inserting, deleting, reversing, merging, doubly linked lists and small designs of your own.

Suggested pacing: **problems 1-10** after sections C to E (draw boxes and arrows on paper first); **11-20**, then re-read section G; **21-30** after redoing dry runs 1 and 2 by hand; **31-40** slowly, testing the empty and one-node lists every time; then one of **41-50** per sitting, opening a solution only after your version passes the examples.

## J. Mastery checklist

- [ ] I can draw a five-node list with `head`, the `next` arrows and the final `null`.
- [ ] I can write `ListNode` from memory and say what `next` stores.
- [ ] I can walk a list with `while (current !== null)` and explain why it is safe for an empty list.
- [ ] I can insert a node after a given node with the two arrow changes in the correct order.
- [ ] I can delete a node by value, including when it is the head, the tail or missing.
- [ ] I can reverse a list in place and say what `previous`, `current` and `nextNode` hold at each step.
- [ ] I can use a dummy head to remove the special case for the first node.
- [ ] I can explain why `removeLast` is O(n) in a singly list and O(1) in a doubly list.
- [ ] I can keep `head`, `tail` and `size` correct in a class, including when the list becomes empty.
- [ ] I can name three operations where a list beats an array and two where an array wins.

## K. Revision

### Recap

A linked list is a chain of nodes, each holding a value and a reference to the next node; the head identifies the list. Changing the list next to a node you hold moves no data, but reaching index *i* costs *i* steps. A tail pointer makes appending O(1), a doubly list makes removing a held node or the last node O(1), and a dummy head removes the first-node special case. Most bugs are an arrow moved before its old target was saved, or a forgotten empty list, one-node list or tail.

### Rules to remember

- A list is its head. Empty means `head === null`.
- Walk with `while (current !== null)` and guard against `null` before every `.next`.
- Insert: connect the new node forward first. Delete: make the node **before** skip the doomed node.
- Save where an arrow points before you overwrite it.
- Keep `head`, `tail`, `size`, `prev` and `next` consistent, and test empty, one node, head, tail and missing value.
- Use the returned head in function style. The new last node's `next` must be `null`.
- No random access: index `i` costs `i` steps, while front and held-node operations are O(1).

### Self-test

1. What does a node hold, and what is `next` for the last node?

<details><summary>Answer</summary>

A `value` and a `next` reference to the following node. For the last node `next` is `null`.

</details>

2. Why is inserting at the front O(1) for a linked list but O(n) for an array?

<details><summary>Answer</summary>

The list only creates one node pointing at the old head and moves the head label. An array has numbered slots, so a new item at index 0 slides all `n` items one slot right.

</details>

3. To delete the node holding `20` in `10 -> 20 -> 30`, which node's arrow changes, and to what?

<details><summary>Answer</summary>

The arrow of the node before it (the `10` node): `10.next = 10.next.next`, which points it at the `30` node. That is why deleting needs a `previous` node or a dummy head.

</details>

4. Why does `removeLast` cost O(n) in a singly list even with a tail pointer?

<details><summary>Answer</summary>

The node before the tail must become the new tail and get `next = null`, but a singly node has no arrow backwards, so you must walk from the head (n - 1 steps) to find it. A doubly list finds it with `tail.prev`.

</details>

5. What does a dummy head give you, and what must you do at the end?

<details><summary>Answer</summary>

Every real node, including the head, gets a node before it, so insertion and deletion use the same code at every position. At the end return `dummy.next`, the real head, which may be a different node or `null`.

</details>

**Previous:** [Strings as Data Structures](../02-strings-as-data-structures/lesson.md) · **Next:** [Stacks](../04-stacks/lesson.md)
