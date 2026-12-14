# Fast and Slow Pointers

> **Phase 7 · Topic 5 of 16 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Prefix Sums](../../07-problem-solving-patterns/04-prefix-sums/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Imagine two runners on a circular running track. One runs twice as fast as the other. If the track is a circle, the fast runner eventually laps the slow one and they stand side by side. If the track is a straight road that ends at a wall, the fast runner reaches the wall first and the two never meet. So by watching whether the runners meet, you can tell whether a path loops back on itself, without drawing a map of it.

That small idea solves real problems:

- **Detecting endless loops.** A web page that redirects to B, which redirects to C, which redirects back to A will make a browser bounce forever. A playlist whose "next song" arrows form a circle, or a corrupted file whose "next block" links form a loop, has the same flaw. Software that follows links needs a way to notice.
- **Finding the middle in one pass.** A list of unknown length can have its middle found with one walk, with no counting.
- **Finding the last few items.** "Show me the last 10 lines of this log" uses two pointers a fixed distance apart.
- **Repeating states.** Pseudo-random number generators, games and simulations move from state to state by a rule. If a state repeats, everything after it repeats too. Knowing when the loop starts, and how long it is, matters for security and testing. The fast and slow idea is the heart of well-known algorithms such as Floyd's cycle detection and Pollard's rho factoring.
- **Interview classics.** Linked list cycle, middle of a list, palindrome list, reorder list, happy number and "find the duplicate number".

The key advantage is memory. The obvious way to detect a loop is to remember every spot you have visited, which costs **O(n)** extra memory. Fast and slow pointers use **O(1)** extra memory: two variables.

## B. Prerequisites

- Linked lists: the `ListNode` class, `next`, ending at `null`, and walking with a `while` loop: [Linked Lists](../../05-data-structures/03-linked-lists/lesson.md).
- The two-pointer mindset and the habit of justifying every pointer move: [Two Pointers](../02-two-pointers/lesson.md).
- References: comparing two names with `===` asks "are these the same object?": [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- `while` and `do...while` loops: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md).
- Splitting a number into digits with `% 10` and `Math.floor(x / 10)`: [Digit Manipulation](../../02-logic-building/03-digit-manipulation/lesson.md).
- The "seen set" way of detecting repeats, which this lesson compares with pointers: [Hash Map and Hash Set Techniques](../01-hash-map-and-set-techniques/lesson.md).
- Big O for time and space: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).

## C. Explanation from zero

### C.1 The problem: a list that might never end

A linked list is a chain of **nodes**. Each node holds a value and a `next` arrow to the following node. The last node's `next` is `null`, which means "the chain ends here".

Now suppose a bug makes the last node point back at an earlier node. The chain has a **loop** (also called a **cycle**):

```text
10 -> 20 -> 30 -> 40 -> 50 -> 60 -> 70
            ^                       |
            +-----------------------+
```

A walk with one pointer (`current = current.next` until `null`) never reaches `null` here. It runs forever. You need a test that finishes.

The seen-set answer: store every node you visit in a `Set`. If you meet a node already in the set, there is a loop. That works, but it stores up to n nodes.

### C.2 Two runners

Use two pointers, both starting at the head:

- **slow** (the tortoise) moves **1** node per round.
- **fast** (the hare) moves **2** nodes per round.

After every round compare them. Two outcomes are possible:

1. The list has no loop. The hare reaches the end (`null`) first. Answer: no loop.
2. The list has a loop. Both runners end up circling inside it, and the hare closes in on the tortoise. They land on the **same node**. Answer: there is a loop.

The comparison is `slow === fast`. That compares the **nodes** (are they the very same object?), never their values, because two different nodes can hold equal values.

### C.3 Why they must meet

"The hare is faster, so it will catch up" is a feeling, not a proof. Here is the proof.

Once both runners are inside a loop of length **L** nodes, imagine the loop as a clock face with L positions. Let the **gap** be the number of forward steps the hare must walk to land on the tortoise's node. The gap is a number from 0 to L - 1.

In one round the hare moves 2 and the tortoise moves 1, so the hare gains exactly one step. The gap goes from g to g - 1. A number that drops by exactly 1 each round cannot jump over 0. When it reaches 0 the runners stand on the same node. So after at most L - 1 rounds inside the loop, they meet.

The hare is inside the loop first, and the tortoise arrives after `a` steps (the **lead-in**, the part of the list before the loop). So the total number of rounds is at most about `a + L`, never more than n, the number of distinct nodes. The time is **O(n)** and the extra memory is **O(1)**.

Why speeds 1 and 2? Because the gap changes by exactly 1 per round. If the hare moved 3 steps per round the gap would change by 2, and on some loop lengths it could step over 0 again and again. (Problem 43 lets you explore this.)

### C.4 The loop's length

When the runners meet, they are standing on a node inside the loop. Leave `fast` standing there, and walk another pointer forward from it counting steps until it is back on the same node. The count is the loop length L.

### C.5 Where the loop starts (Floyd's second phase)

Name three distances:

- `a`: steps from the head to the first node of the loop (the lead-in).
- `b`: steps from the loop's first node forward to the node where the runners met.
- `L`: the loop length.

When they meet, the tortoise has walked `a + b` steps. The hare walks twice as fast, so it has walked `2(a + b)`. The hare's extra steps are whole laps of the loop: `2(a + b) = (a + b) + k·L` for some whole number k >= 1. Subtract `a + b` from both sides:

```text
a + b = k·L          so          a = k·L - b = (k - 1)·L + (L - b)
```

`L - b` is the distance from the meeting node forward to the loop's first node. So a pointer that starts at the **meeting node** and walks `a` steps goes `L - b` steps to the loop's first node, then `k - 1` complete laps, and is back at the loop's first node. A pointer that starts at the **head** and walks `a` steps also lands on the loop's first node. Both arrive on the same step.

The recipe: after the meeting, put one pointer back at the head, leave the other at the meeting node, and move **both one step at a time**. The node where they meet is the loop's first node.

### C.6 The middle of a list

If the hare moves two nodes for every one that the tortoise moves, then when the hare reaches the end the tortoise has covered half the distance. It is standing at the middle. For an even number of nodes there are two middle nodes, so decide which one you want:

| Loop condition | Even length `[1,2,3,4]` | Odd length `[1,2,3,4,5]` |
|---|---|---|
| `fast !== null && fast.next !== null` | stops on the **second** middle (3) | middle (3) |
| `fast.next !== null && fast.next.next !== null` | stops on the **first** middle (2) | middle (3) |

### C.7 A gap instead of a speed

"Fast and slow" really means "two pointers that do not move in lock step". Another way to differ is a **head start**. To find the node that is n places from the end, first move `ahead` n steps. Then move `ahead` and `behind` one step at a time together. When `ahead` falls off the end (`null`), `behind` is exactly n nodes from the end, because the distance between them has stayed n all along. The "last 10 lines" problem is this.

### C.8 Sequences that are secretly lists

Any process where each state leads to exactly one next state is a list with a `next` rule. If a state repeats, you have a loop.

- **Happy numbers.** Replace a number by the sum of the squares of its digits and repeat. Starting at 19: 19 → 82 → 68 → 100 → 1 → 1 → ... Reaching 1 means the number is *happy*; 1 maps to itself, a loop of length 1. Starting at 2: 2 → 4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4 → ... a different loop. Fast and slow decides which loop you end in, with no set.
- **Arrays used as lists.** Take an array of n + 1 numbers, each between 1 and n. Treat index `i` as a node and `nums[i]` as its `next`. No value is 0, so no arrow points at index 0, and starting from index 0 you walk until you hit a loop. Two different indexes holding the same value are two arrows pointing at one node, and that node is the loop's first node. So **the duplicate value is the loop start**, found with no extra memory.

### C.9 Combining the idea: split, reverse, merge

Several list problems are "find the middle first, then do something to one half":

- **Palindrome list.** Find the middle, reverse the second half, walk both halves together comparing values.
- **Reorder list** (`1,2,3,4,5` becomes `1,5,2,4,3`). Find the middle, reverse the second half, then weave the two halves, taking one node from each in turn.
- **Sort a list.** Cut it at the middle, sort each half, merge.

### C.10 Recognising the pattern, and when not to use it

| Signal in the problem | Likely tool |
|---|---|
| "does the list/sequence repeat or loop?", "where does the loop start?" | slow and fast, then a second phase |
| "middle of the list", "split the list in half" | slow and fast |
| "the nth node from the end", "last k items", in one pass | gap between two pointers |
| "next state follows by a rule", "does it ever settle or repeat?" | slow and fast on the rule |
| "values 1..n in an array of n + 1, find the repeat, without extra memory" | array as a list |
| "has this value appeared before?" for ordinary data | a `Set` |

Choose a `Set` when memory is plentiful and you need *which items* repeated, not only *whether*. Choose slow and fast when you need O(1) memory, or when the "list" is a rule that produces states one at a time. It does not apply to plain arrays where neighbours are the structure: those are two pointers or sliding window.

## D. Syntax and rules

No new JavaScript is needed. You use `while` loops, node references and `===`. Learn these templates.

### Template 1: is there a loop?

```js
let slow = head;
let fast = head;
while (fast !== null && fast.next !== null) {
  slow = slow.next;
  fast = fast.next.next;
  if (slow === fast) {
    return true; // loop
  }
}
return false; // the hare reached the end
```

- `fast !== null && fast.next !== null` guards `fast.next.next`. JavaScript stops at the first false part of `&&`, so `fast.next` is only read when `fast` is not `null`. Reading `.next` of `null` crashes with a `TypeError`.
- The `slow === fast` test comes **after** both have moved. Both start on the head, so testing before moving would say "meet" at once.

### Template 2: the middle

```js
let slow = head;
let fast = head;
while (fast !== null && fast.next !== null) {
  slow = slow.next;
  fast = fast.next.next;
}
// slow is the middle (the second middle when the length is even)
```

For the **first** middle, use the guard `fast.next !== null && fast.next.next !== null` and return `null` for an empty list first. Both versions are in Example 2.

### Template 3: where the loop starts

```text
phase 1: Template 1, but on a meeting do not return. Go to phase 2.
phase 2: pointerA = head, pointerB = meeting node
         while pointerA !== pointerB: both move ONE step
         the node they share is the loop start
```

### Template 4: a gap between the pointers

```js
let ahead = head;
for (let step = 0; step < n; step += 1) {
  if (ahead === null) {
    return null; // the list has fewer than n nodes
  }
  ahead = ahead.next;
}
let behind = head;
while (ahead !== null) {
  ahead = ahead.next;
  behind = behind.next;
}
// behind is the nth node from the end (n >= 1)
```

### Template 5: a rule instead of a list

```js
let slow = start;
let fast = start;
do {
  slow = nextState(slow);
  fast = nextState(nextState(fast));
} while (slow !== fast);
```

`do...while` runs the body first and then tests, which is exactly the "move, then compare" order.

### Rules, with reasons

1. **Compare nodes, never values.** `slow.value === fast.value` is true for two different nodes holding `4` and `4`.
2. **Guard `fast` and `fast.next`, in that order.** The order protects the second read.
3. **Handle the tiny cases on purpose.** An empty list, one node, one node pointing at itself, two nodes.
4. **Move, then compare.** Unless you start the hare one step ahead.
5. **Phase 2 moves both pointers one step at a time.** The proof in C.5 needs equal speeds.
6. **A loop-free guarantee changes the loop condition.** A list known to end can use `while (current !== null)`. Only lists that may loop need the hare's guard.
7. **Testing needs a loop-making helper.** The examples build a list from an array and point the last node back at a chosen index.
8. **State complexity honestly.** Time O(n) for n nodes (or distinct states), auxiliary space O(1). A `Set` alternative is O(n) auxiliary space.

## E. Code examples

All four examples are also in [examples.js](./examples.js). The helper `buildChain(values, cycleTo)` makes a list from an array and, when `cycleTo` is 0 or more, points the last node back at the node at that index. It exists only so tests can build loops quickly.

### Example 1: Does the list loop back?

**The problem in words.** Given the head of a list (or `null`), return `true` if following `next` arrows never ends because the list loops back on itself, else `false`.

**The plan.**

```text
slow = head, fast = head
while fast and fast.next exist:
    slow moves 1, fast moves 2
    if slow and fast are the same node: return true
return false
```

**The code and its verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function buildChain(values, cycleTo = -1) {
  const nodes = values.map((value) => new ListNode(value));
  for (let index = 0; index + 1 < nodes.length; index += 1) {
    nodes[index].next = nodes[index + 1];
  }
  if (cycleTo >= 0) {
    nodes[nodes.length - 1].next = nodes[cycleTo];
  }
  return nodes.length === 0 ? null : nodes[0];
}

function hasLoop(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      return true;
    }
  }
  return false;
}

console.log('no loop:', hasLoop(buildChain([1, 2, 3, 4, 5])));
console.log('last node points back to index 2:', hasLoop(buildChain([1, 2, 3, 4, 5], 2)));
console.log('one node pointing at itself:', hasLoop(buildChain([7], 0)));
console.log('empty list:', hasLoop(null));
console.log('equal values, no loop:', hasLoop(buildChain([4, 4, 4, 4])));
```

```output
no loop: false
last node points back to index 2: true
one node pointing at itself: true
empty list: false
equal values, no loop: false
```

**Line by line.**

1. `class ListNode { constructor(value, next = null) ... }` is the node from the linked-lists lesson: a value and a `next` arrow that defaults to `null`.
2. `function buildChain(values, cycleTo = -1)` is the test helper. `values.map(...)` creates one node per value.
3. The `for` loop links each node to the one after it, and the `if (cycleTo >= 0)` block points the last node at `nodes[cycleTo]`, which makes the loop.
4. `let slow = head; let fast = head;` start both runners on the first node.
5. `while (fast !== null && fast.next !== null)` continues while the hare can safely take two steps. If it cannot, it has reached the end.
6. `slow = slow.next;` the tortoise takes one step.
7. `fast = fast.next.next;` the hare takes two steps.
8. `if (slow === fast) { return true; }` the runners stand on the same node, so the list loops.
9. `return false;` the hare fell off the end, so the list is finite.
10. The last `console.log` shows four equal values that are four different nodes: no loop, so values must never be compared.

### Example 2: The middle of a list

**The problem in words.** Return the middle node of a list. If the length is even there are two middles; produce the second one, then change the code to produce the first.

**The plan.**

```text
slow = head, fast = head
while the hare can take two more steps: slow moves 1, fast moves 2
slow is the middle
```

**The code and its verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function buildChain(values) {
  let head = null;
  for (let index = values.length - 1; index >= 0; index -= 1) {
    head = new ListNode(values[index], head);
  }
  return head;
}

function middleNode(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  return slow;
}

function firstMiddleNode(head) {
  if (head === null) {
    return null;
  }
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  return slow;
}

for (const values of [[1, 2, 3, 4, 5], [1, 2, 3, 4], [9], []]) {
  const head = buildChain(values);
  const second = middleNode(head);
  const first = firstMiddleNode(head);
  console.log(`[${values.join(', ')}] -> second: ${second === null ? null : second.value}, first: ${first === null ? null : first.value}`);
}
```

```output
[1, 2, 3, 4, 5] -> second: 3, first: 3
[1, 2, 3, 4] -> second: 3, first: 2
[9] -> second: 9, first: 9
[] -> second: null, first: null
```

**Line by line.**

1. `buildChain` here builds a list from the back: each new node points at the head built so far.
2. `middleNode` uses the guard from Template 1. Each pass moves `slow` once and `fast` twice, so when `fast` can no longer move two steps, `slow` is half way.
3. For `[1, 2, 3, 4]` the hare reaches `null` after two rounds, with `slow` on 3, the second middle.
4. `firstMiddleNode` starts with `if (head === null) { return null; }` because its guard reads `fast.next` before anything else, and an empty list has no `fast`.
5. Its guard `fast.next !== null && fast.next.next !== null` asks "can the hare take **two** more steps?". It stops one round earlier, leaving `slow` on 2.
6. The loop at the bottom prints both answers, using `second === null ? null : second.value` to avoid reading `.value` of `null`.

### Example 3: Where does the loop start, and how long is it?

**The problem in words.** For a list that may loop, return the node where the loop begins, the lead-in (nodes before the loop) and the loop length. Return `null` if there is no loop.

**The plan.**

```text
phase 1: run slow/fast until they meet; if the hare falls off, return null
length:  from the meeting node walk once around, counting
phase 2: pointer A at the head, pointer B at the meeting node, both move 1 step
         until they are the same node; count the steps (the lead-in)
```

**The code and its verified output.**

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function buildChain(values, cycleTo = -1) {
  const nodes = values.map((value) => new ListNode(value));
  for (let index = 0; index + 1 < nodes.length; index += 1) {
    nodes[index].next = nodes[index + 1];
  }
  if (cycleTo >= 0) {
    nodes[nodes.length - 1].next = nodes[cycleTo];
  }
  return nodes.length === 0 ? null : nodes[0];
}

function findLoop(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      let length = 1;
      for (let walker = slow.next; walker !== slow; walker = walker.next) {
        length += 1;
      }
      let fromHead = head;
      let fromMeeting = slow;
      let leadIn = 0;
      while (fromHead !== fromMeeting) {
        fromHead = fromHead.next;
        fromMeeting = fromMeeting.next;
        leadIn += 1;
      }
      return { start: fromHead, leadIn, length };
    }
  }
  return null;
}

const found = findLoop(buildChain([10, 20, 30, 40, 50, 60, 70], 2));
console.log(`loop starts at ${found.start.value}, lead-in ${found.leadIn}, loop length ${found.length}`);
console.log('no loop:', findLoop(buildChain([1, 2, 3])));
console.log('whole list is a ring, starts at', findLoop(buildChain([1, 2, 3], 0)).start.value);
```

```output
loop starts at 30, lead-in 2, loop length 5
no loop: null
whole list is a ring, starts at 1
```

**Line by line.**

1. The first part is Example 1's detector: when `slow === fast` they have met inside the loop.
2. `let length = 1;` counts the meeting node itself.
3. `for (let walker = slow.next; walker !== slow; walker = walker.next)` walks one lap from the meeting node and counts one for every further node until it returns. That total is the loop length.
4. `let fromHead = head; let fromMeeting = slow;` sets up phase 2: one pointer back at the start, one at the meeting node.
5. The `while (fromHead !== fromMeeting)` loop moves **both** one step and counts. By C.5 they meet on the loop's first node, after `a` steps, so `leadIn` is `a`.
6. `return { start: fromHead, leadIn, length };` returns the node itself and two numbers.
7. The tests show a loop starting at 30, no loop at all, and a ring whose lead-in is 0.

### Example 4: A number sequence is a list too

**The problem in words.** A number is **happy** if repeatedly replacing it by the sum of the squares of its digits eventually reaches 1. Decide for a positive whole number, with no `Set`.

**The plan.**

```text
next(x) = sum of the squares of the digits of x
slow = n, fast = n
repeat: slow = next(slow), fast = next(next(fast)), until slow equals fast
happy if they met at 1
```

**The code and its verified output.**

```js
function digitSquareSum(number) {
  let total = 0;
  let rest = number;
  while (rest > 0) {
    const digit = rest % 10;
    total += digit * digit;
    rest = Math.floor(rest / 10);
  }
  return total;
}

function isHappy(number) {
  let slow = number;
  let fast = number;
  do {
    slow = digitSquareSum(slow);
    fast = digitSquareSum(digitSquareSum(fast));
  } while (slow !== fast);
  return slow === 1;
}

for (const number of [19, 2, 7, 1, 4]) {
  console.log(`${number} is happy: ${isHappy(number)}`);
}
```

```output
19 is happy: true
2 is happy: false
7 is happy: true
1 is happy: true
4 is happy: false
```

**Line by line.**

1. `digitSquareSum` peels off the last digit with `% 10`, adds its square, and drops it with `Math.floor(rest / 10)`.
2. `isHappy` plays the role of Template 5: `slow` applies the rule once, `fast` twice, per round.
3. `do { ... } while (slow !== fast);` repeats until they are equal. A repeating sequence always ends this way, because every number reached stays small (the next value has at most about 81 times the digit count).
4. `return slow === 1;` the meeting value tells which loop they were in. 1 maps to itself, so the meeting value is 1 exactly for happy numbers. Every other number ends in the 8-number loop 4, 16, 37, 58, 89, 145, 42, 20.

## F. Manual dry runs

### Dry run 1: Tortoise and hare with a loop

List `1 → 2 → 3 → 4 → 5`, where 5 points back at 3. The code is `hasLoop`. The columns hold node values.

| Step | slow | fast | `slow === fast`? |
|---|---|---|---|
| start | 1 | 1 | not tested yet |
| round 1 | 2 | 3 | no |
| round 2 | 3 | 5 | no |
| round 3 | 4 | 4 | **yes**, return `true` |

In round 3 the hare went 5 → 3 → 4, wrapping around the loop. The gap went 2 → 1 → 0, one less per round, as C.3 promises.

### Dry run 2: The middle of an even list

List `1 → 2 → 3 → 4`, using `middleNode` (second middle).

| Step | slow | fast | guard `fast !== null && fast.next !== null` |
|---|---|---|---|
| start | 1 | 1 | true (1 has a next) |
| after round 1 | 2 | 3 | true (3 has a next, 4) |
| after round 2 | 3 | `null` | false: stop |

Return `slow`, which is 3. With the other guard (`firstMiddleNode`) the loop stops after round 1: at that point `fast` is on 3, `fast.next` is 4 but `fast.next.next` is `null`, so the guard is false and `slow` stays on 2.

### Dry run 3: Finding the loop start

List `10, 20, 30, 40, 50, 60, 70`, where 70 points back at 30. So `a = 2`, `L = 5`.

| Step | slow | fast | note |
|---|---|---|---|
| start | 10 | 10 | |
| round 1 | 20 | 30 | |
| round 2 | 30 | 50 | |
| round 3 | 40 | 70 | |
| round 4 | 50 | 40 | hare wrapped around |
| round 5 | 60 | 60 | **meet** |

Phase 2: `fromHead` = 10, `fromMeeting` = 60.

| Step | fromHead | fromMeeting |
|---|---|---|
| start | 10 | 60 |
| after step 1 | 20 | 70 |
| after step 2 | 30 | 30 |

They agree on 30 after 2 steps. So the loop starts at 30, the lead-in is 2, and the earlier lap count gives length 5.

## G. Common mistakes

### Mistake 1: Reading `fast.next.next` without checking

**What you see:** `TypeError: Cannot read properties of null (reading 'next')`.
**Why:** on an odd-length list, `fast` lands on the last node, whose `next` is `null`, and `fast.next.next` reads `.next` of `null`. Or on an even-length list `fast` itself becomes `null`.
**Fix:** guard with `fast !== null && fast.next !== null`, in that order.

### Mistake 2: Comparing values instead of nodes

**What you see:** `hasLoop` returns `true` for `4 → 4 → 4 → 4` with no loop.
**Why:** `slow.value === fast.value` asks whether two nodes carry the same data. A loop is about being the **same node**.
**Fix:** compare `slow === fast`.

### Mistake 3: Comparing before moving

**What you see:** the function says "loop" for every non-empty list, or the loop body never runs.
**Why:** both pointers start on the head, so `slow === fast` is true at the start.
**Fix:** move first, then compare, or use `do...while`.

### Mistake 4: Moving the hare in phase two

**What you see:** the "loop start" is a wrong node, or phase 2 never ends.
**Why:** the proof in C.5 needs the two pointers to walk at the **same** speed. If one keeps taking two steps, `a` steps no longer line up.
**Fix:** in phase 2 both pointers use `pointer = pointer.next`. Also check that one pointer really restarted at the head.

### Mistake 5: Gap off by one when removing the nth from the end

**What you see:** the node before the one you meant is deleted, or the head cannot be deleted.
**Why:** to delete a node you need the node **before** it. If `behind` stops on the target, it is too late.
**Fix:** put a dummy node in front of the head and start `behind` there, or move `ahead` one extra step (a gap of n + 1).

### Mistake 6: Choosing the wrong middle

**What you see:** a palindrome check or a split is wrong for even-length lists only.
**Why:** the two guards in C.6 stop on different nodes when the length is even. The first half then has a different size.
**Fix:** decide first which middle you need, test with `[1, 2, 3, 4]` and `[1, 2, 3]`, and write that choice in a comment.

## H. Guided exercises

### Guided exercise 1: Predict the meeting

For the list `5 → 6 → 7 → 8 → 9 → 6` (9 points back at 6), write the (slow, fast) values after each round until they meet.

<details><summary>Check your answer</summary>

Start (5, 5). Round 1: (6, 7). Round 2: (7, 9). Round 3: (8, 7), because the hare goes 9 → 6 → 7. Round 4: (9, 9), because the tortoise moves 8 → 9 and the hare 7 → 8 → 9. They meet on 9 after 4 rounds.

</details>

### Guided exercise 2: Repair the guard

This function crashes on a list with two nodes. What is wrong, and how do you fix it?

```js
function brokenMiddle(head) {
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  return slow;
}
```

<details><summary>Check your answer</summary>

The two conditions are in the wrong order. For a list of two nodes, round 1 moves `fast` to `null`. The loop test then reads `fast.next` before checking `fast`, and reading `.next` of `null` throws a `TypeError`. Odd-length lists happen to work, which hides the bug. Write `fast !== null && fast.next !== null`: when `fast` is `null` the first part is false and JavaScript never evaluates the second part.

</details>

### Guided exercise 3: Which tool?

For each task, say whether to use slow and fast, a gap, a `Set`, or ordinary two pointers: (a) is an unsorted array's value repeated? (b) the third node from the end of a list in one pass, (c) does a "next page" chain ever repeat, using constant memory? (d) the pair in a sorted array that adds up to 20.

<details><summary>Check your answer</summary>

(a) a `Set` (ordinary data, no "next" rule). (b) a gap of 3 between two pointers. (c) slow and fast. (d) ordinary two pointers from both ends of the sorted array.

</details>

## I. Practice problems

The 50 problems in [problems.md](./problems.md) begin with detecting loops and finding the middle, move through the gap pointers, the second phase, array and number-sequence loops, palindrome and reorder lists, and end with larger designs. Suggested pacing: attempt problems 1 to 10, then re-read section G. Do problems 11 to 20 before opening any solution. Come back to problems 21 to 30 the next day, and treat 41 to 50 as stretch problems.

## J. Mastery checklist

- [ ] I can write the loop-detection loop from memory, with the guard in the right order and the comparison after the move.
- [ ] I can explain, using the "gap shrinks by one" argument, why the runners must meet inside a loop.
- [ ] I can find the middle of a list and choose the first or second middle on purpose.
- [ ] I can find the node where a loop starts, and its length, and explain the `a = (k - 1)·L + (L - b)` argument.
- [ ] I can find the nth node from the end in one pass using a gap.
- [ ] I can detect a repeating state in a number sequence defined by a rule, without a `Set`.
- [ ] I can treat an array of indexes as a list and find the duplicate number from it.
- [ ] I can check a list for a palindrome by finding the middle, reversing the second half and comparing.
- [ ] I can say when a `Set` is the better tool and give the memory cost of each approach.

## K. Revision

### Recap

Fast and slow pointers walk one structure at two different speeds, or with a head start. If the structure loops, the hare laps the tortoise and they meet on the same node. If it ends, the hare reaches the end first. A second phase from the head finds where the loop starts. The same walk finds the middle, because the slow pointer has covered half the distance, and a fixed gap finds the nth node from the end. Number sequences and arrays whose entries are indexes are lists in disguise, so the same ideas find repeats with only a few variables of memory.

### Rules to remember

- Compare nodes with `===`, never values.
- Guard the hare with `fast !== null && fast.next !== null`, in that order.
- Move first, then compare (or use `do...while`).
- The runners meet because the gap shrinks by exactly 1 per round.
- Phase 2: one pointer at the head, one at the meeting node, both one step at a time.
- Choose the first or second middle deliberately for even lengths.
- For the nth from the end, move `ahead` n steps first, then move both together.
- Time is O(n), auxiliary space is O(1). A `Set` costs O(n) space.

### Self-test

1. Why does the hare moving 2 steps per round, and the tortoise 1, guarantee a meeting inside a loop?

<details><summary>Answer</summary>

Inside the loop the distance (gap) from the hare forward to the tortoise drops by exactly one each round. A number that drops by exactly one at a time must pass through 0, and gap 0 means the same node.

</details>

2. What happens if you write `while (fast.next !== null && fast !== null)`?

<details><summary>Answer</summary>

`fast.next` is read before `fast` is checked, so when `fast` is `null` JavaScript throws a `TypeError`. The checks must be in the order `fast !== null && fast.next !== null`.

</details>

3. In `[1, 2, 3, 4, 5, 6]`, which node is the slow pointer on when the hare stops, using `fast !== null && fast.next !== null`?

<details><summary>Answer</summary>

On 4, the second middle. The pointers go (1, 1), (2, 3), (3, 5), (4, `null`).

</details>

4. After the runners meet, how do you find the loop's first node?

<details><summary>Answer</summary>

Put one pointer at the head and leave the other at the meeting node. Move both one step at a time. The node where they meet is the first node of the loop.

</details>

5. How do you find the 2nd node from the end in one pass, and what does it cost?

<details><summary>Answer</summary>

Move `ahead` 2 nodes from the head, then move `ahead` and `behind` together until `ahead` is `null`. `behind` is the answer. It takes one pass, O(n) time and O(1) extra space.

</details>

**Previous:** [Prefix Sums](../04-prefix-sums/lesson.md) · **Next:** [Binary Search on the Answer Space](../06-binary-search-on-answer-space/lesson.md)
