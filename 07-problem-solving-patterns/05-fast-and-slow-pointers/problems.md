# Fast and Slow Pointers: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Prefix Sums](../04-prefix-sums/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Detect a loop in a linked list, a number sequence or an array of indexes using two pointers and O(1) extra memory.
- Explain why the runners must meet, and find the loop's length and its first node with the two-phase method.
- Find the middle of a list in one pass, choosing the first or second middle on purpose.
- Use a head start (a gap) to reach the nth node from the end in one pass.
- Combine "find the middle" with reversing, merging and weaving to solve palindrome, reorder and sort problems on lists.
- Treat rules, such as "sum of the squares of the digits", as lists, and detect when they repeat.
- Decide when a `Set` is the better tool, and state time and auxiliary space honestly.

## The concept in brief

Two pointers walk the same structure at different speeds (the **tortoise** moves 1 step, the **hare** moves 2) or with a head start (a **gap**). Their relative position tells you something that one pointer cannot:

| Situation | What it tells you |
|---|---|
| The hare reaches the end (`null`) | the list does not loop |
| The hare lands on the tortoise's node | the list loops; the gap shrank by 1 per round |
| The hare reaches the end | the tortoise is at the middle |
| `ahead` falls off the end with a gap of n | `behind` is the nth node from the end |
| After meeting, head and meeting node walk at equal speed | they meet at the loop's first node |

## Syntax and important rules

```text
loop test:    slow = head, fast = head
              while (fast !== null && fast.next !== null)
                  slow = slow.next ; fast = fast.next.next
                  if (slow === fast) -> loop
middle:       same loop, then slow is the (second) middle
gap:          move ahead n steps, then move ahead and behind together until ahead is null
```

1. **Compare nodes with `===`, never values.**
2. **Guard `fast !== null && fast.next !== null`, in that order.**
3. **Move first, then compare**, because both pointers start on the head.
4. **In phase two both pointers move one step at a time.**
5. Test the tiny cases: empty list, one node, one node pointing at itself, two nodes.
6. A **lead-in** is the part of the list before the loop. `a` is the lead-in length, `L` the loop length.
7. State complexity: time O(n), auxiliary space O(1), and say what n is.

## Worked examples

### Worked Example 1: The Second-to-Last Value

**Restate the task.** Return the value of the second-to-last node of a list, or `null` if the list has fewer than two nodes.

**Inputs and outputs.** Input: `head` (first node or `null`). Output: a value or `null`.

**Example by hand.** `10 → 20 → 30 → 40` gives `30`. `5 → 6` gives `5`. `5` alone gives `null`.

**Thinking about the pointers.** Give `ahead` a head start of 2 nodes. Then move `ahead` and `behind` together. When `ahead` is `null`, `behind` is 2 nodes from the end, which is the second-to-last node. If `ahead` becomes `null` while taking the first 2 steps, the list is too short.

**Pseudocode.**

```text
ahead = head
repeat 2 times: if ahead is null return null; ahead = ahead.next
behind = head
while ahead is not null: both move one step
return behind.value
```

**Code, with a test and its verified output.**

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

function secondToLastValue(head) {
  let ahead = head;
  for (let step = 0; step < 2; step += 1) {
    if (ahead === null) {
      return null;
    }
    ahead = ahead.next;
  }
  let behind = head;
  while (ahead !== null) {
    ahead = ahead.next;
    behind = behind.next;
  }
  return behind.value;
}

console.log(secondToLastValue(buildChain([10, 20, 30, 40])));
console.log(secondToLastValue(buildChain([5, 6])));
console.log(secondToLastValue(buildChain([5])));
console.log(secondToLastValue(null));
```

```output
30
5
null
null
```

**Why it works, by trace.** For `10, 20, 30, 40`: after the two head-start steps `ahead` is on 30 and `behind` on 10. Moving together gives (`ahead` 40, `behind` 20), then (`ahead` `null`, `behind` 30). `behind` is on 30, the second-to-last value. Time O(n), auxiliary space O(1).

### Worked Example 2: Bring the Middle to the Front

**Restate the task.** Move the middle node (the second middle when the length is even) to the front of the list and return the new head. All other nodes keep their order.

**Inputs and outputs.** Input: `head`. Output: the new head. Empty list and one node are returned unchanged.

**Example by hand.** `1 → 2 → 3 → 4 → 5` becomes `3 → 1 → 2 → 4 → 5`. `1 → 2 → 3 → 4` becomes `3 → 1 → 2 → 4`.

**Thinking about the pointers.** Deleting a node needs the node before it. Run the slow and fast loop, but remember in `beforeMiddle` the node the slow pointer just left. Then unlink the middle (`beforeMiddle.next = slow.next`), point it at the old head (`slow.next = head`), and return it.

**Pseudocode.**

```text
if the list has fewer than 2 nodes: return head
beforeMiddle = null, slow = head, fast = head
while fast and fast.next exist:
    beforeMiddle = slow ; slow = slow.next ; fast = fast.next.next
beforeMiddle.next = slow.next
slow.next = head
return slow
```

**Code, with a test and its verified output.**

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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function middleToFront(head) {
  if (head === null || head.next === null) {
    return head;
  }
  let beforeMiddle = null;
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    beforeMiddle = slow;
    slow = slow.next;
    fast = fast.next.next;
  }
  beforeMiddle.next = slow.next;
  slow.next = head;
  return slow;
}

console.log(toArray(middleToFront(buildChain([1, 2, 3, 4, 5]))).join(' '));
console.log(toArray(middleToFront(buildChain([1, 2, 3, 4]))).join(' '));
console.log(toArray(middleToFront(buildChain([1, 2]))).join(' '));
console.log(toArray(middleToFront(buildChain([7]))).join(' '));
```

```output
3 1 2 4 5
3 1 2 4
2 1
7
```

**Why it works, by trace.** For `1, 2, 3, 4, 5`: (before, slow, fast) goes (null, 1, 1) → (1, 2, 3) → (2, 3, 5). `fast.next` is `null`, so stop. Unlink 3 (`2.next = 4`), point it at 1, return it. Time O(n), auxiliary space O(1).

## How to use this file

1. **Pick the next problem in order.** Each one adds a small idea.
2. **Read the statement twice**, then check the `Example` block.
3. **Try before you peek.** Open Hint 1, then 2, then 3 (the idea, never the finished code).
4. **Dry run on paper**, a table with a column for `slow` and `fast`, one row per round.
5. **Write the code in your own file.** List problems need the three helpers below. Paste them at the top of your file. `toArray` only works on lists that end, so do not call it on a looping list.
6. **Only then read the solution.** Each solution file is a complete program, with its own copy of the helpers.

```js
class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

// cycleTo: index the LAST node points back to; -1 (the default) means the list ends.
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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}
```

Difficulty bands: 1 to 20 Beginner, 21 to 30 Basic, 31 to 40 Intermediate, 41 to 50 Medium. In examples, `[1, 2, 3, 4]` means a list built with `buildChain`, and "loop to index 2" means `buildChain(values, 2)`. A problem's list is "acyclic" when it ends in `null`.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Does the Chain Loop Back | Beginner | Tortoise and hare loop test |
| 2 | Find the Middle Station | Beginner | Slow pointer lands on the second middle |
| 3 | Take the First Middle | Beginner | A guard that stops one round earlier |
| 4 | Rounds Until the Runners Meet | Beginner | Counting the rounds of the chase |
| 5 | Count the Loop Passes | Beginner | Counting passes of the middle loop |
| 6 | Lap the Tortoise | Beginner | The gap shrinking by one per round |
| 7 | Length of the Loop | Beginner | Walking one lap from the meeting node |
| 8 | Nth From the End With a Gap | Beginner | A head start of n steps |
| 9 | Sum Before the Middle | Beginner | Accumulating while the slow pointer moves |
| 10 | Split the Chain in Two | Beginner | Finding the cut point and breaking a link |
| 11 | Fix the Crashing Detector | Beginner | Debugging the order of the guard |
| 12 | Fix the Value Trap | Beginner | Debugging a value comparison |
| 13 | Does the Jump Array Loop | Beginner | An array of next-indexes as a list |
| 14 | Balanced Halves | Beginner | Comparing the sums of the two halves |
| 15 | Take the Middle Pair | Beginner | One middle for odd lengths, two for even |
| 16 | Delete the Middle Node | Beginner | A slow pointer with a previous node |
| 17 | Digit Square Step | Beginner | The next-state rule of a number sequence |
| 18 | Happy Number Check | Beginner | Slow and fast on a rule, no Set |
| 19 | Trace the Chase | Beginner | Recording each round of the pointers |
| 20 | Where the Runners Meet | Beginner | The meeting node is not the loop start |
| 21 | Ring, Lasso or Rope | Basic | Telling three shapes apart |
| 22 | Where the Loop Begins | Basic | Floyd's second phase |
| 23 | Cut the Nth From the Back | Basic | A gap of n with a dummy head |
| 24 | Palindromic Playlist | Basic | Middle, reverse the back half, compare |
| 25 | Lead-in Before the Loop | Basic | Lead-in length and loop length together |
| 26 | Cut the Loop | Basic | Finding the node that closes the loop |
| 27 | Median of a Sorted Chain | Basic | Both middles for the median |
| 28 | Set Against Pointers | Basic | Comparing the memory of two detectors |
| 29 | Stations Visited Before Repeating | Basic | Lead-in plus loop length in a jump table |
| 30 | Where the Jump Loop Begins | Basic | Phase two on an array of indexes |
| 31 | Duplicate Without Extra Memory | Intermediate | The duplicate is the loop's first node |
| 32 | Palindrome Chain Restored | Intermediate | Reversing the back half and putting it back |
| 33 | Maximum Twin Sum | Intermediate | Pairing the halves of a list |
| 34 | Reorder From Both Ends | Intermediate | Split, reverse, weave |
| 35 | Swap the Kth From Each End | Intermediate | A gap plus a forward walk |
| 36 | Where Two Chains Join | Intermediate | Equalising path lengths by switching heads |
| 37 | Cycle in Any Rule | Intermediate | A rule function as the next step |
| 38 | Digit-Square Loop Length | Intermediate | Discovering a fact with the generic detector |
| 39 | Split a Ring in Two | Intermediate | Slow and fast on a circular list |
| 40 | Merge the Two Sorted Halves | Intermediate | Middle split, then merge |
| 41 | Sort the Chain by Halving | Medium | Merge sort on a linked list |
| 42 | Circular Array Loop | Medium | Direction rules with slow and fast |
| 43 | A Faster Hare | Medium | When other speeds meet and when they never do |
| 44 | Shared Nodes Despite Loops | Medium | Joining lists that may also loop |
| 45 | Fibonacci Repeats Mod m | Medium | Encoding a pair of values as one state |
| 46 | Teleporting Tortoise | Medium | A different detector, counted against Floyd |
| 47 | Pollard's Rho Factor Finder | Medium | Slow and fast with a greatest common divisor |
| 48 | One-Pass Palindrome Check | Medium | Reversing the front half while walking |
| 49 | Loop Start With a Fixed Gap | Medium | Gap equal to the loop length |
| 50 | A Loop-Aware Chain Toolkit | Medium | A class that reuses every technique |

## Problems

### Problem 01: Does the Chain Loop Back

- **Difficulty:** Beginner
- **Concepts:** tortoise and hare, `===` on nodes, the guard `fast !== null && fast.next !== null`
- **Problem description:** A linked list should end in `null`, but a bug may make the last node point back at an earlier node, so that following `next` never ends. Write `hasLoop(head)` that returns `true` when the list loops back on itself and `false` when it ends. Use two pointers and no `Set`.
- **Input:** `head`, the first node of the list, or `null` for an empty list.
- **Output:** A boolean.
- **Constraints:** `0 <= number of nodes <= 10000`. Use O(1) extra memory. Values may repeat; only node identity matters.
- **Example:**

  ```text
  Input:  hasLoop(buildChain([1, 2, 3, 4, 5]))       Output: false
  Input:  hasLoop(buildChain([1, 2, 3, 4, 5], 2))    Output: true
  Input:  hasLoop(null)                              Output: false
  ```

- **Explanation:** In the second list the last node (5) points back at the node holding 3, so a walker circles through 3, 4, 5 forever. A walker on the first list reaches `null`.
- **Hints:**
  - **Hint 1:** Picture two runners on a track. What do they do if the track is a circle, and what if it ends at a wall?
  - **Hint 2:** Start both pointers on the head. Move one a single step and the other two steps per round. Check that the faster pointer can still move two steps before you move it.
  - **Hint 3:** `while fast and fast.next exist: slow = slow.next; fast = fast.next.next; if slow is the same node as fast: return true`. After the loop return `false`.
- **Starter code:**

  ```js
  function hasLoop(head) {
    // TODO: move slow one step and fast two steps; compare the nodes themselves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Find the Middle Station

- **Difficulty:** Beginner
- **Concepts:** slow and fast on a list that ends, the second middle, empty list
- **Problem description:** A bus line is stored as a linked list of station names. Write `middleValue(head)` that returns the value of the middle station without counting the stations first. When the number of stations is even there are two middle stations: return the **second** one. Return `null` for an empty list.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** The middle node's value, or `null`.
- **Constraints:** `0 <= number of nodes <= 10000`. One pass, O(1) extra memory.
- **Example:**

  ```text
  Input:  middleValue(buildChain([1, 2, 3, 4, 5]))   Output: 3
  Input:  middleValue(buildChain([1, 2, 3, 4]))      Output: 3
  Input:  middleValue(buildChain([]))                Output: null
  ```

- **Explanation:** With five nodes the middle is the third. With four nodes the middles are 2 and 3, and we want the second, which is 3.
- **Hints:**
  - **Hint 1:** If one pointer moves twice as fast as another, where is the slow one when the fast one finishes?
  - **Hint 2:** Run both from the head. The loop continues only while the fast pointer can take two more steps.
  - **Hint 3:** `slow = head; fast = head; while fast is not null and fast.next is not null: slow = slow.next; fast = fast.next.next`. Return the value of `slow`, or `null` if the list was empty.
- **Starter code:**

  ```js
  function middleValue(head) {
    // TODO: slow and fast pointers; return the value where slow stops
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Take the First Middle

- **Difficulty:** Beginner
- **Concepts:** the other loop guard, first middle, why the guard changes the stopping node
- **Problem description:** Problem 02 returns the second middle for even lengths. Write `firstMiddleValue(head)` that returns the value of the **first** middle instead: for `[1, 2, 3, 4]` that is 2. Odd lengths still return the exact middle. Return `null` for an empty list. This version is useful when you want to cut a list into two halves with the extra node in the first half.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** The value of the first middle node, or `null`.
- **Constraints:** `0 <= number of nodes <= 10000`. One pass, O(1) extra memory.
- **Example:**

  ```text
  Input:  firstMiddleValue(buildChain([1, 2, 3, 4]))      Output: 2
  Input:  firstMiddleValue(buildChain([1, 2, 3, 4, 5]))   Output: 3
  Input:  firstMiddleValue(buildChain([8]))               Output: 8
  ```

- **Explanation:** For `[1, 2, 3, 4]` the loop must stop one round earlier than in Problem 02, so the slow pointer stays on 2.
- **Hints:**
  - **Hint 1:** Ask a different question in the loop test: can the fast pointer take two more steps *and still land on a node*?
  - **Hint 2:** The test now reads `fast.next` and `fast.next.next`, so handle an empty list before the loop.
  - **Hint 3:** If `head` is `null` return `null`. Otherwise `slow = fast = head` and `while fast.next is not null and fast.next.next is not null: slow = slow.next; fast = fast.next.next`.
- **Starter code:**

  ```js
  function firstMiddleValue(head) {
    // TODO: guard with fast.next and fast.next.next so slow stops one round earlier
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Rounds Until the Runners Meet

- **Difficulty:** Beginner
- **Concepts:** counting rounds, a counter inside the chase loop, `-1` as "never"
- **Problem description:** A **round** is one pass of the loop in which the slow pointer moves one node and the fast pointer moves two. Write `roundsUntilMeeting(head)` that returns how many rounds pass before the two pointers stand on the same node. Return `-1` if the list has no loop. Both pointers start on the head and the meeting test happens after each round.
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** A whole number: the round count, or `-1`.
- **Constraints:** `0 <= number of nodes <= 10000`.
- **Example:**

  ```text
  Input:  roundsUntilMeeting(buildChain([1, 2, 3, 4, 5], 2))   Output: 3
  Input:  roundsUntilMeeting(buildChain([7], 0))               Output: 1
  Input:  roundsUntilMeeting(buildChain([1, 2, 3]))            Output: -1
  ```

- **Explanation:** In the first list the pointers go (slow, fast): (2, 3), (3, 5), (4, 4). They meet after round 3. A single node pointing at itself meets after round 1. The third list ends, so the answer is `-1`.
- **Hints:**
  - **Hint 1:** This is Problem 01 plus a counter. When should the counter go up?
  - **Hint 2:** Increase the counter once per pass, right after both pointers have moved and before comparing.
  - **Hint 3:** `rounds = 0; loop while fast can move: move both; rounds = rounds + 1; if same node return rounds`. After the loop return `-1`.
- **Starter code:**

  ```js
  function roundsUntilMeeting(head) {
    // TODO: Problem 01's loop with a round counter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Count the Loop Passes

- **Difficulty:** Beginner
- **Concepts:** counting operations, relation between passes and length, predict then verify
- **Problem description:** The middle-finding loop moves `slow` once and `fast` twice per pass. Write `countMiddlePasses(head)` that runs that loop on a list that ends (no loop) and returns how many times the loop body ran. Predict the pattern first: how does the count relate to the number of nodes `n`? Write your guess as a comment, then check it with the examples.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** The number of passes the loop made.
- **Constraints:** `0 <= number of nodes <= 10000`.
- **Example:**

  ```text
  Input:  countMiddlePasses(buildChain([1, 2, 3, 4, 5]))   Output: 2
  Input:  countMiddlePasses(buildChain([1, 2, 3, 4]))      Output: 2
  Input:  countMiddlePasses(buildChain([9]))               Output: 0
  ```

- **Explanation:** For five nodes `fast` goes 1 → 3 → 5 and then cannot move again, so the loop ran twice. For four nodes `fast` goes 1 → 3 → `null`, again twice. The pattern is half of `n`, rounded down.
- **Hints:**
  - **Hint 1:** Make a counter variable next to `slow` and `fast`.
  - **Hint 2:** Increase it once inside the loop body, never outside.
  - **Hint 3:** Use the loop from Problem 02 and add `passes = passes + 1` in the body. Return `passes` at the end.
- **Starter code:**

  ```js
  function countMiddlePasses(head) {
    // TODO: run the slow/fast loop and count its passes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Lap the Tortoise

- **Difficulty:** Beginner
- **Concepts:** relative speed, the gap shrinking by one per round, wrap-around with `%`
- **Problem description:** Two runners are on a circular track with `trackLength` cells numbered `0` to `trackLength - 1`. The tortoise starts on cell `0` and the hare starts on cell `gap`. Each round the tortoise moves 1 cell forward and the hare moves 2 cells forward, wrapping from the last cell back to cell 0. Write `roundsToLap(trackLength, gap)` that returns the number of rounds until both runners are on the same cell (0 if they start together). This is the "gap shrinks by one" argument of the lesson, with numbers instead of nodes.
- **Input:** `trackLength` (whole number), `gap` (whole number, the hare's starting cell).
- **Output:** The number of rounds.
- **Constraints:** `1 <= trackLength <= 1000`, `0 <= gap < trackLength`.
- **Example:**

  ```text
  Input:  roundsToLap(8, 3)   Output: 5
  Input:  roundsToLap(5, 0)   Output: 0
  Input:  roundsToLap(6, 1)   Output: 5
  ```

- **Explanation:** On a track of 8 cells with the hare on cell 3, the tortoise is 5 cells ahead of the hare going forward. The hare gains one cell per round, so after 5 rounds both stand on cell 5.
- **Hints:**
  - **Hint 1:** Keep two variables for the two cells and one counter.
  - **Hint 2:** Move both cells each round, using `% trackLength` so they wrap. Stop when the cells are equal.
  - **Hint 3:** `while slowCell != fastCell: slowCell = (slowCell + 1) % L; fastCell = (fastCell + 2) % L; rounds = rounds + 1`. Afterwards compare your answers with `(L - gap) % L`.
- **Starter code:**

  ```js
  function roundsToLap(trackLength, gap) {
    // TODO: simulate the two runners on the ring
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Length of the Loop

- **Difficulty:** Beginner
- **Concepts:** meeting node, counting one lap, returning `0` for "no loop"
- **Problem description:** Write `loopLength(head)` that returns the number of nodes in the loop of a list, or `0` if the list ends. First run the tortoise and hare until they meet. The meeting node is inside the loop. Then walk one pointer from there around the loop, counting nodes, until it returns to the meeting node.
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** The number of nodes in the loop, or `0`.
- **Constraints:** `0 <= number of nodes <= 10000`. Use O(1) extra memory.
- **Example:**

  ```text
  Input:  loopLength(buildChain([1, 2, 3, 4, 5], 2))   Output: 3
  Input:  loopLength(buildChain([7], 0))               Output: 1
  Input:  loopLength(buildChain([1, 2, 3]))            Output: 0
  ```

- **Explanation:** In the first list the loop is 3 → 4 → 5 → 3, which has 3 nodes. The 1 and 2 before it are the lead-in and do not count.
- **Hints:**
  - **Hint 1:** The meeting node belongs to the loop, even if the list has a long lead-in.
  - **Hint 2:** Start a counter at 1 (the meeting node itself) and walk until you are back on that node.
  - **Hint 3:** On `slow === fast`: `count = 1; walker = slow.next; while walker != slow: walker = walker.next; count = count + 1`; return `count`. If the hare falls off, return 0.
- **Starter code:**

  ```js
  function loopLength(head) {
    // TODO: find the meeting node, then count one lap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Nth From the End With a Gap

- **Difficulty:** Beginner
- **Concepts:** head start, two pointers at equal speed, `null` when the list is too short
- **Problem description:** Write `nthFromEnd(head, n)` that returns the value of the nth node counting from the end of the list (`n = 1` is the last node). Do it in one pass, without counting the length first and without copying to an array. Give a pointer called `ahead` a head start of `n` nodes. Then move `ahead` and `behind` together. When `ahead` falls off the end, `behind` is the answer. Return `null` if the list has fewer than `n` nodes.
- **Input:** `head` (first node of an acyclic list, or `null`), `n` (whole number, at least 1).
- **Output:** The value of the nth node from the end, or `null`.
- **Constraints:** `0 <= number of nodes <= 10000`, `1 <= n <= 10000`.
- **Example:**

  ```text
  Input:  nthFromEnd(buildChain([1, 2, 3, 4, 5]), 2)   Output: 4
  Input:  nthFromEnd(buildChain([1, 2, 3, 4, 5]), 5)   Output: 1
  Input:  nthFromEnd(buildChain([1, 2, 3, 4, 5]), 6)   Output: null
  ```

- **Explanation:** The two pointers stay exactly n nodes apart. When the front one has passed the last node, the rear one is n nodes from the end. For `n = 5` the rear pointer never leaves the head. For `n = 6` the head start runs off the end.
- **Hints:**
  - **Hint 1:** What stays the same while both pointers move one step at a time?
  - **Hint 2:** First loop `n` times moving only `ahead`. If `ahead` is `null` before you finish, the list is too short.
  - **Hint 3:** After the head start, `behind = head; while ahead is not null: ahead = ahead.next; behind = behind.next`. Return `behind`'s value.
- **Starter code:**

  ```js
  function nthFromEnd(head, n) {
    // TODO: give ahead a head start of n, then move both together
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Sum Before the Middle

- **Difficulty:** Beginner
- **Concepts:** accumulating inside the slow and fast loop, middle without counting
- **Problem description:** Write `sumBeforeMiddle(head)` that returns the sum of the values of all nodes that come **before** the middle node, where the middle is the second middle for even lengths (as in Problem 02). Add each value as the slow pointer leaves its node. The list holds numbers. An empty list or a one-node list gives `0`.
- **Input:** `head`, the first node of an acyclic list of numbers, or `null`.
- **Output:** The sum.
- **Constraints:** `0 <= number of nodes <= 10000`. One pass.
- **Example:**

  ```text
  Input:  sumBeforeMiddle(buildChain([1, 2, 3, 4, 5]))   Output: 3
  Input:  sumBeforeMiddle(buildChain([1, 2, 3, 4]))      Output: 3
  Input:  sumBeforeMiddle(buildChain([5]))               Output: 0
  ```

- **Explanation:** For `[1, 2, 3, 4, 5]` the middle is 3 and the nodes before it are 1 and 2. For `[1, 2, 3, 4]` the second middle is 3 and again 1 and 2 come before it.
- **Hints:**
  - **Hint 1:** Every node the slow pointer steps off is a node before the middle.
  - **Hint 2:** Add `slow.value` to the total in the loop body, before you move `slow`.
  - **Hint 3:** `total = 0; while fast and fast.next exist: total = total + slow.value; slow = slow.next; fast = fast.next.next`. Return `total`.
- **Starter code:**

  ```js
  function sumBeforeMiddle(head) {
    // TODO: add slow's value each time slow moves on
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Split the Chain in Two

- **Difficulty:** Beginner
- **Concepts:** the first middle as the cut point, breaking a link, returning two heads
- **Problem description:** Write `splitChain(head)` that cuts a list into two lists and returns `[firstHead, secondHead]`. The first list gets the first half; when the length is odd it gets the extra node. Cut by setting the `next` of the last node of the first half to `null`. Do not create new nodes. For an empty list return `[null, null]`, and for a one-node list return `[head, null]`.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** An array of two heads.
- **Constraints:** `0 <= number of nodes <= 10000`. One pass to find the cut, O(1) extra memory.
- **Example:**

  ```text
  Input:  splitChain(buildChain([1, 2, 3, 4, 5]))   Output: [1, 2, 3] and [4, 5]
  Input:  splitChain(buildChain([1, 2, 3, 4]))      Output: [1, 2] and [3, 4]
  Input:  splitChain(buildChain([9]))               Output: [9] and []
  ```

- **Explanation:** The last node of the first half is the first middle (Problem 03's stopping node). Its old `next` is the head of the second half.
- **Hints:**
  - **Hint 1:** Which node must become the end of the first list?
  - **Hint 2:** Use the guard from Problem 03. Save `slow.next` before you break the link.
  - **Hint 3:** After the loop: `secondHead = slow.next; slow.next = null; return [head, secondHead]`. Handle the empty list first.
- **Starter code:**

  ```js
  function splitChain(head) {
    // TODO: find the first middle, remember its next, cut the link
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Crashing Detector

- **Difficulty:** Beginner
- **Concepts:** debugging, order of conditions with `&&`, `TypeError` on `null`
- **Problem description:** A student wrote a loop detector that works for some lists but crashes with `TypeError: Cannot read properties of null (reading 'next')` on others. Find the cause and repair the function so that it returns `true` for a list with a loop and `false` for a list that ends, for every length from 0 upwards. Do not change what the loop does when it works; fix the bug.
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** A boolean.
- **Constraints:** `0 <= number of nodes <= 10000`.
- **Example:**

  ```text
  Input:  detectLoopSafely(buildChain([1, 2]))          Output: false (the buggy version crashes)
  Input:  detectLoopSafely(buildChain([1, 2, 3], 0))    Output: true
  Input:  detectLoopSafely(null)                        Output: false (the buggy version crashes)
  ```

- **Explanation:** After one round on `[1, 2]` the hare is `null`. The buggy test reads `fast.next` before checking that `fast` exists, so JavaScript tries to read a property of `null`. An empty list crashes the same way on the first test.
- **Hints:**
  - **Hint 1:** Which line reads something from `fast`? What if `fast` is `null` at that moment?
  - **Hint 2:** `a && b` evaluates `b` only if `a` is true. Which condition must be evaluated first so the second is safe?
  - **Hint 3:** The guard must be `fast !== null && fast.next !== null`: first "is there a node?", then "does it have a next?".
- **Starter code:**

  ```js
  function detectLoopSafely(head) {
    let slow = head;
    let fast = head;
    while (fast.next !== null && fast !== null) { // TODO: fix this condition
      slow = slow.next;
      fast = fast.next.next;
      if (slow === fast) {
        return true;
      }
    }
    return false;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Value Trap

- **Difficulty:** Beginner
- **Concepts:** debugging, node identity versus equal values, `null` safety
- **Problem description:** This detector compares the **values** of the two pointers. Sometimes it reports a loop in a list that ends, and sometimes it crashes. Repair `hasLoopByNodes` so that it is correct for any values, including a list such as `4 → 4 → 4 → 4`.
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** A boolean.
- **Constraints:** `0 <= number of nodes <= 10000`. Values may repeat.
- **Example:**

  ```text
  Input:  hasLoopByNodes(buildChain([4, 4, 4, 4]))        Output: false (the buggy version says true)
  Input:  hasLoopByNodes(buildChain([1, 2]))              Output: false (the buggy version crashes)
  Input:  hasLoopByNodes(buildChain([4, 5, 4, 5], 0))     Output: true
  ```

- **Explanation:** In `4 → 4 → 4 → 4` the pointers land on different nodes holding the same value after one round, which is not a loop. In `[1, 2]` the hare becomes `null` and `fast.value` fails.
- **Hints:**
  - **Hint 1:** What does a loop mean: the same value, or the same node?
  - **Hint 2:** In JavaScript, `===` on two objects is true only if they are the very same object.
  - **Hint 3:** Replace the value comparison by a comparison of the two pointers themselves. `null === null` is fine, so the crash disappears too.
- **Starter code:**

  ```js
  function hasLoopByNodes(head) {
    let slow = head;
    let fast = head;
    while (fast !== null && fast.next !== null) {
      slow = slow.next;
      fast = fast.next.next;
      if (slow.value === fast.value) { // TODO: fix this comparison
        return true;
      }
    }
    return false;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Does the Jump Array Loop

- **Difficulty:** Beginner
- **Concepts:** an array as a linked list, indexes as pointers, a stop marker
- **Problem description:** A board game is stored in an array `jumps`. Standing on cell `i`, you must jump to cell `jumps[i]`. If `jumps[i]` is `-1` the game ends. You start on cell `0`. Write `jumpsLoop(jumps)` that returns `true` if you would jump forever (you revisit a cell) and `false` if you reach a `-1`. Use a slow and a fast pointer that hold **cell numbers**, with no `Set` and no counting of jumps. An empty array has no cells, so return `false`.
- **Input:** `jumps`, an array of whole numbers; each is `-1` or a valid index of the array.
- **Output:** A boolean.
- **Constraints:** `0 <= jumps.length <= 10000`.
- **Example:**

  ```text
  Input:  jumpsLoop([1, 2, 3, -1])   Output: false
  Input:  jumpsLoop([1, 2, 3, 1])    Output: true
  Input:  jumpsLoop([-1])            Output: false
  ```

- **Explanation:** The first board visits 0, 1, 2, 3 and stops. In the second board cell 3 sends you back to cell 1, so you circle through 1, 2, 3 forever.
- **Hints:**
  - **Hint 1:** `jumps[i]` plays the role of `node.next`, and `-1` plays the role of `null`.
  - **Hint 2:** The hare takes two jumps per round, so before each round check that neither of its two jumps would land on `-1`.
  - **Hint 3:** `slow = fast = 0; while fast is not -1 and jumps[fast] is not -1: slow = jumps[slow]; fast = jumps[jumps[fast]]; if slow equals fast return true`. Return `false` afterwards.
- **Starter code:**

  ```js
  function jumpsLoop(jumps) {
    // TODO: slow and fast hold cell numbers; -1 means the game ends
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Balanced Halves

- **Difficulty:** Beginner
- **Concepts:** summing during the slow and fast walk, odd versus even length, an odd-length middle
- **Problem description:** Write `halvesBalanced(head)` that returns `true` when the sum of the first half of a list of numbers equals the sum of the second half. For an odd number of nodes the middle node belongs to neither half. Empty and one-node lists are balanced (both sums are 0). Find the halves with the slow and fast pointers.
- **Input:** `head`, the first node of an acyclic list of numbers, or `null`.
- **Output:** A boolean.
- **Constraints:** `0 <= number of nodes <= 10000`.
- **Example:**

  ```text
  Input:  halvesBalanced(buildChain([1, 2, 3, 2, 1]))   Output: true
  Input:  halvesBalanced(buildChain([2, 3, 1, 4]))      Output: true
  Input:  halvesBalanced(buildChain([1, 2, 3]))         Output: false
  ```

- **Explanation:** In `[1, 2, 3, 2, 1]` the halves are `1 + 2` and `2 + 1`, both 3, and the 3 in the middle is ignored. In `[1, 2, 3]` the halves are 1 and 3.
- **Hints:**
  - **Hint 1:** Problem 09 already gives the sum of the first half.
  - **Hint 2:** After the loop, is `fast` on a node or on `null`? That tells you whether the length is odd or even. For an odd length, step past the middle.
  - **Hint 3:** `front = 0`; in the loop `front = front + slow.value`, then move. After it: `if fast is not null: slow = slow.next`. Then add up everything from `slow` to the end and compare.
- **Starter code:**

  ```js
  function halvesBalanced(head) {
    // TODO: front sum while walking, skip the middle if odd, then the back sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Take the Middle Pair

- **Difficulty:** Beginner
- **Concepts:** telling odd from even length with the first-middle loop, returning an array
- **Problem description:** Write `middlePair(head)` that returns the middle value or values as an array: one element for a list with an odd number of nodes, two elements (first middle, then second middle) for an even number, and an empty array for an empty list. Use the guard from Problem 03 (`fast.next !== null && fast.next.next !== null`), then look at `fast.next` to tell the cases apart.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** An array of 0, 1 or 2 values.
- **Constraints:** `0 <= number of nodes <= 10000`. One pass.
- **Example:**

  ```text
  Input:  middlePair(buildChain([1, 2, 3, 4]))      Output: [2, 3]
  Input:  middlePair(buildChain([1, 2, 3, 4, 5]))   Output: [3]
  Input:  middlePair(buildChain([]))                Output: []
  ```

- **Explanation:** With four nodes the middles are 2 and 3. With five there is a single middle, 3.
- **Hints:**
  - **Hint 1:** When the first-middle loop stops, `slow` is on the first middle. What does `fast` look like for an even length, and for an odd length?
  - **Hint 2:** For an even length `fast` sits on the second-to-last node, so `fast.next` exists. For an odd length `fast` sits on the last node.
  - **Hint 3:** Handle `null` first. After the loop: if `fast.next` is not `null`, return the values of `slow` and `slow.next`; otherwise return the value of `slow`.
- **Starter code:**

  ```js
  function middlePair(head) {
    // TODO: first-middle loop, then decide between one and two values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Delete the Middle Node

- **Difficulty:** Beginner
- **Concepts:** a `before` pointer that trails slow, unlinking a node, small lists
- **Problem description:** Write `deleteMiddle(head)` that removes the middle node of a list and returns the head of the changed list. For an even number of nodes remove the **second** of the two middles. A list with one node becomes empty, so return `null` for it. To delete a node you must change the `next` of the node **before** it, so keep a pointer that always trails `slow` by one node.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** The head of the list after the deletion.
- **Constraints:** `0 <= number of nodes <= 10000`. One pass, O(1) extra memory.
- **Example:**

  ```text
  Input:  deleteMiddle(buildChain([1, 2, 3, 4, 5]))   Output: 1 -> 2 -> 4 -> 5
  Input:  deleteMiddle(buildChain([1, 2, 3, 4]))      Output: 1 -> 2 -> 4
  Input:  deleteMiddle(buildChain([7]))               Output: empty list (null)
  ```

- **Explanation:** In `[1, 2, 3, 4, 5]` the middle is 3. The node before it (2) is made to point at 4, so 3 is skipped. In `[1, 2, 3, 4]` the second middle is 3, removed the same way.
- **Hints:**
  - **Hint 1:** Which node must change its `next`?
  - **Hint 2:** Keep `before` equal to the node `slow` just left, and update it in the loop right before `slow` moves.
  - **Hint 3:** If the list is empty or has one node return `null`. Loop as in Problem 02 with `before = slow` before `slow = slow.next`. Afterwards `before.next = slow.next` and return `head`.
- **Starter code:**

  ```js
  function deleteMiddle(head) {
    // TODO: track the node before slow, then bypass the middle
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Digit Square Step

- **Difficulty:** Beginner
- **Concepts:** a "next" rule on numbers, digit extraction, a sequence as an implicit list
- **Problem description:** Start with a positive whole number and replace it by the **sum of the squares of its digits**. Do it again with the new number, and again. For `19`: `1*1 + 9*9 = 82`, then `8*8 + 2*2 = 68`, then `6*6 + 8*8 = 100`, then `1`. Write `digitSquareChain(start, count)` that returns an array with the first `count` numbers of the sequence, starting with `start` itself. The rule is the "next" arrow of a list with no nodes; the next problems use it.
- **Input:** `start` (whole number, at least 1), `count` (whole number, at least 1).
- **Output:** An array of `count` numbers.
- **Constraints:** `1 <= start <= 1000000`, `1 <= count <= 50`.
- **Example:**

  ```text
  Input:  digitSquareChain(19, 5)   Output: [19, 82, 68, 100, 1]
  Input:  digitSquareChain(2, 4)    Output: [2, 4, 16, 37]
  Input:  digitSquareChain(7, 1)    Output: [7]
  ```

- **Explanation:** `2` becomes `4`, then `16`, then `1*1 + 6*6 = 37`. With `count = 1` there is only the start value.
- **Hints:**
  - **Hint 1:** First write a helper `nextDigitSquare(number)` that handles one step.
  - **Hint 2:** Take the last digit with `number % 10`, add its square to a total, and remove it with `Math.floor(number / 10)` until the number is 0.
  - **Hint 3:** `chain = [start]; repeat count - 1 times: chain.push(nextDigitSquare(last value of chain))`.
- **Starter code:**

  ```js
  function digitSquareChain(start, count) {
    // TODO: build the helper nextDigitSquare, then collect count values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Happy Number Check

- **Difficulty:** Beginner
- **Concepts:** slow and fast on a rule, `do...while`, deciding by the meeting value
- **Problem description:** A positive whole number is **happy** if repeating the digit-square rule from Problem 17 eventually reaches `1`. Otherwise the sequence falls into a loop that never contains 1. Write `isHappyByPointers(number)` that decides this using a slow and a fast pointer on the sequence: `slow` applies the rule once per round and `fast` twice. Do not use a `Set`. When the two values are equal, the sequence has settled into a loop; it is happy exactly if that value is 1.
- **Input:** `number`, a whole number from 1 upwards.
- **Output:** A boolean.
- **Constraints:** `1 <= number <= 1000000`.
- **Example:**

  ```text
  Input:  isHappyByPointers(19)   Output: true
  Input:  isHappyByPointers(2)    Output: false
  Input:  isHappyByPointers(1)    Output: true
  ```

- **Explanation:** `19 → 82 → 68 → 100 → 1 → 1`, and 1 maps to itself. `2 → 4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4`, a loop without 1.
- **Hints:**
  - **Hint 1:** The sequence always ends up in a loop (1 maps to itself, a loop of length 1), so the pointers always meet.
  - **Hint 2:** Start both at `number`. A `do...while` moves first and compares afterwards.
  - **Hint 3:** `do: slow = next(slow); fast = next(next(fast)) while slow != fast`; then return whether `slow` equals 1. Write your own `nextDigitSquare` helper.
- **Starter code:**

  ```js
  function isHappyByPointers(number) {
    // TODO: slow and fast on the digit-square rule; no Set
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Trace the Chase

- **Difficulty:** Beginner
- **Concepts:** recording the state of the pointers each round, reading a trace
- **Problem description:** Write `traceChase(head)` that runs the tortoise and hare and returns an array of strings, one per completed round, in the form `'slow=<value> fast=<value>'`, where a hare that has fallen off the end is written as `fast=null`. Record the round **after** both pointers have moved, then stop if they stand on the same node. A trace is what you write in a dry-run table, so this problem teaches you to read one. An empty list gives an empty array.
- **Input:** `head`, the first node of a list of numbers that may loop, or `null`.
- **Output:** An array of strings.
- **Constraints:** `0 <= number of nodes <= 10000`.
- **Example:**

  ```text
  Input:  traceChase(buildChain([1, 2, 3, 4, 5], 2))
  Output: ['slow=2 fast=3', 'slow=3 fast=5', 'slow=4 fast=4']
  Input:  traceChase(buildChain([1, 2, 3, 4]))
  Output: ['slow=2 fast=3', 'slow=3 fast=null']
  Input:  traceChase(buildChain([1, 2, 3]))
  Output: ['slow=2 fast=3']
  ```

- **Explanation:** In the first list the pointers meet on 4 after three rounds. In the second the hare reaches `null` during round 2. In the third the hare stands on the last node after round 1 and cannot move two steps again.
- **Hints:**
  - **Hint 1:** The loop is the loop detector from Problem 01, with a list that collects text.
  - **Hint 2:** Build the string with a template literal after moving both pointers. `fast` may be `null`, so choose between `'null'` and its value.
  - **Hint 3:** `rows = []; while the hare can move: move both; rows.push(text); if same node: return rows`. Return `rows` at the end.
- **Starter code:**

  ```js
  function traceChase(head) {
    // TODO: push one text line per round
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Where the Runners Meet

- **Difficulty:** Beginner
- **Concepts:** the meeting node, meeting node versus loop start, returning a value or `null`
- **Problem description:** Write `meetingValue(head)` that returns the **value** of the node where the tortoise and the hare first land on the same node, or `null` if the list has no loop. Run the examples and notice that the meeting node is **not** necessarily the first node of the loop. Phase two of the loop-start method (Problem 22) fixes that.
- **Input:** `head`, the first node of a list of numbers that may loop, or `null`.
- **Output:** The meeting node's value, or `null`.
- **Constraints:** `0 <= number of nodes <= 10000`. Values are unique in this problem so that you can tell nodes apart.
- **Example:**

  ```text
  Input:  meetingValue(buildChain([1, 2, 3, 4, 5], 2))                   Output: 4
  Input:  meetingValue(buildChain([10, 20, 30, 40, 50, 60, 70], 2))     Output: 60
  Input:  meetingValue(buildChain([1, 2, 3]))                            Output: null
  ```

- **Explanation:** In the first list the loop starts at 3 but the runners meet on 4. In the second the loop starts at 30 and they meet on 60.
- **Hints:**
  - **Hint 1:** The detector from Problem 01 already stands on the meeting node when it finds the loop.
  - **Hint 2:** Instead of returning `true`, return something read from that node.
  - **Hint 3:** On `slow === fast` return `slow.value`. After the loop return `null`.
- **Starter code:**

  ```js
  function meetingValue(head) {
    // TODO: return the value at the meeting node, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Ring, Lasso or Rope

- **Difficulty:** Basic
- **Concepts:** three shapes of a chain, what the meeting node reveals, `a + b = k·L`
- **Problem description:** A chain of nodes has one of three shapes. A **rope** ends in `null`. A **ring** has its last node pointing back at the head, so every node is in the loop. A **lasso** has a lead-in followed by a loop that does not include the head. Write `classifyChain(head)` that returns `'rope'`, `'ring'` or `'lasso'`. An empty list is a rope. Think about the proof in the lesson (section C.5): if the head itself is in the loop, then the lead-in `a` is 0. Where must the runners meet?
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** The string `'rope'`, `'ring'` or `'lasso'`.
- **Constraints:** `0 <= number of nodes <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  classifyChain(buildChain([1, 2, 3]))         Output: 'rope'
  Input:  classifyChain(buildChain([1, 2, 3], 0))      Output: 'ring'
  Input:  classifyChain(buildChain([1, 2, 3, 4], 2))   Output: 'lasso'
  ```

- **Explanation:** In the ring `1 → 2 → 3 → 1` the runners meet back on the head. In the lasso, `1 → 2 → 3 → 4 → 3`, the head 1 has nothing pointing at it, so the runners can never stand on it.
- **Hints:**
  - **Hint 1:** First decide rope or not, using the usual detector.
  - **Hint 2:** For the loop shapes, ask where the runners met. Can they meet on a node that no arrow points to?
  - **Hint 3:** When `slow === fast`, return `'ring'` if that node is `head`, otherwise `'lasso'`. Explain to yourself why a ring always meets on the head: `a = 0` forces `b = 0`.
- **Starter code:**

  ```js
  function classifyChain(head) {
    // TODO: rope when the hare falls off; otherwise look at where they meet
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Where the Loop Begins

- **Difficulty:** Basic
- **Concepts:** Floyd's second phase, restarting one pointer at the head, equal speeds
- **Problem description:** Write `loopStartNode(head)` that returns the **node** where the loop begins: the first node you reach from the head that is part of the loop. Return `null` if the list has no loop. After the runners meet, put one pointer back on `head`, keep the other on the meeting node, and move **both one step at a time**. They meet on the loop's first node (see lesson section C.5 for why).
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** A node, or `null`.
- **Constraints:** `0 <= number of nodes <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  loopStartNode(buildChain([1, 2, 3, 4, 5], 2))   Output: the node holding 3
  Input:  loopStartNode(buildChain([1, 2, 3], 0))         Output: the node holding 1
  Input:  loopStartNode(buildChain([1, 2, 3]))            Output: null
  ```

- **Explanation:** In the first list the loop is 3 → 4 → 5 → 3, so the first loop node is 3. In the second the whole list is the loop and the head is its first node.
- **Hints:**
  - **Hint 1:** Phase one is Problem 01. Do not return when they meet; use the meeting node.
  - **Hint 2:** Phase two uses two pointers moving at the same speed, one from the head and one from the meeting node.
  - **Hint 3:** `p = head; q = meeting node; while p != q: p = p.next; q = q.next`. Return `p`.
- **Starter code:**

  ```js
  function loopStartNode(head) {
    // TODO: phase one finds the meeting node, phase two walks from head and meeting node
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Cut the Nth From the Back

- **Difficulty:** Basic
- **Concepts:** gap pointers, dummy head, deleting the head by the same code
- **Problem description:** Write `removeNthFromBack(head, n)` that deletes the nth node from the end of a list (`n = 1` is the last node) and returns the head of the changed list. Make **one pass**: give a pointer a head start, then move two pointers together. To delete a node you need the node before it, and the node to delete may be the head itself, so start both pointers on a **dummy** node placed in front of the head. The caller promises that `1 <= n <= number of nodes`.
- **Input:** `head` (first node of an acyclic list), `n` (whole number).
- **Output:** The head of the list after the deletion, or `null` if it became empty.
- **Constraints:** `1 <= number of nodes <= 10000`, `1 <= n <= number of nodes`.
- **Example:**

  ```text
  Input:  removeNthFromBack(buildChain([1, 2, 3, 4, 5]), 2)   Output: 1 -> 2 -> 3 -> 5
  Input:  removeNthFromBack(buildChain([1, 2, 3, 4, 5]), 5)   Output: 2 -> 3 -> 4 -> 5
  Input:  removeNthFromBack(buildChain([1]), 1)               Output: empty list (null)
  ```

- **Explanation:** The 2nd from the end in the first list is 4, so 3 is made to skip it. The 5th from the end is the head 1, which is removed by the dummy node's `next` changing.
- **Hints:**
  - **Hint 1:** If `behind` ends on the node before the target, deleting is one line.
  - **Hint 2:** Start `behind` on the dummy. Move `ahead` (also from the dummy) n steps, then move both until `ahead.next` is `null`.
  - **Hint 3:** `dummy.next = head; ahead = behind = dummy; repeat n times: ahead = ahead.next; while ahead.next is not null: move both; behind.next = behind.next.next; return dummy.next`.
- **Starter code:**

  ```js
  function removeNthFromBack(head, n) {
    // TODO: dummy head, gap of n, delete after behind
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Palindromic Playlist

- **Difficulty:** Basic
- **Concepts:** middle, reversing the back half in place, walking two halves together
- **Problem description:** A **palindrome** reads the same forwards and backwards. Write `isPalindromeChain(head)` that returns `true` when the values of a list form a palindrome. Use O(1) extra memory: find the middle with slow and fast pointers, **reverse** the second half in place, then walk from the head and from the start of the reversed half, comparing values. You may leave the list changed afterwards (Problem 32 asks you to put it back). An empty list is a palindrome.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** A boolean.
- **Constraints:** `0 <= number of nodes <= 10000`. No array copy of the values.
- **Example:**

  ```text
  Input:  isPalindromeChain(buildChain([1, 2, 3, 2, 1]))   Output: true
  Input:  isPalindromeChain(buildChain([1, 2, 2, 1]))      Output: true
  Input:  isPalindromeChain(buildChain([1, 2, 3]))         Output: false
  ```

- **Explanation:** The halves of `[1, 2, 2, 1]` are `1, 2` and `2, 1`; read the second backwards and it matches the first. For `[1, 2, 3, 2, 1]` the middle 3 is compared with itself, which is harmless.
- **Hints:**
  - **Hint 1:** A list can only be walked forwards. How can you walk the second half backwards?
  - **Hint 2:** Reverse it: turn every `next` arrow around, starting from the middle node.
  - **Hint 3:** Find `slow` (second middle). `previous = null; while current: save current.next, point current.next to previous, advance both`. Then compare `head` and `previous` until `previous` is `null`.
- **Starter code:**

  ```js
  function isPalindromeChain(head) {
    // TODO: middle, reverse the second half, compare
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Lead-in Before the Loop

- **Difficulty:** Basic
- **Concepts:** both loop measurements together, the object result `{ leadIn, loopLength }`
- **Problem description:** Write `loopShape(head)` that returns an object `{ leadIn, loopLength }`, where `leadIn` is the number of nodes before the loop starts and `loopLength` is the number of nodes in the loop. Return `null` if the list has no loop. Combine what you learned in Problems 07 and 22: find the meeting node, count one lap for `loopLength`, then run phase two and count its steps for `leadIn`.
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** An object with two whole numbers, or `null`.
- **Constraints:** `0 <= number of nodes <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  loopShape(buildChain([1, 2, 3, 4, 5], 2))   Output: { leadIn: 2, loopLength: 3 }
  Input:  loopShape(buildChain([7], 0))               Output: { leadIn: 0, loopLength: 1 }
  Input:  loopShape(buildChain([1, 2, 3]))            Output: null
  ```

- **Explanation:** In the first list the nodes 1 and 2 come before the loop (`leadIn` 2), and the loop 3 → 4 → 5 has 3 nodes. The total number of distinct nodes is `leadIn + loopLength`.
- **Hints:**
  - **Hint 1:** The phase-two walk takes exactly `leadIn` steps.
  - **Hint 2:** Count those steps with a counter that grows once per step.
  - **Hint 3:** After the meeting: count the lap into `loopLength`; then `p = head; q = meeting; steps = 0; while p != q: move both; steps = steps + 1`. Return both numbers.
- **Starter code:**

  ```js
  function loopShape(head) {
    // TODO: meeting node, one lap for the length, phase two for the lead-in
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Cut the Loop

- **Difficulty:** Basic
- **Concepts:** finding the loop start, finding the node that closes the loop, repairing a list
- **Problem description:** A corrupted list has a loop. Write `cutLoop(head)` that repairs it by setting the `next` of the **last node of the loop** (the node whose `next` is the loop's first node) to `null`, so that the list now ends. Return `head`. If the list has no loop, change nothing. Use the pointer method: find the loop's first node (Problem 22), then walk from it until you stand on the node whose `next` is that first node.
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** `head` (the same node that came in), after the repair.
- **Constraints:** `0 <= number of nodes <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  cutLoop(buildChain([1, 2, 3, 4, 5], 2))   Output: list 1 -> 2 -> 3 -> 4 -> 5 that ends
  Input:  cutLoop(buildChain([1, 2, 3], 0))         Output: list 1 -> 2 -> 3 that ends
  Input:  cutLoop(buildChain([1, 2, 3]))            Output: unchanged
  ```

- **Explanation:** In the first list node 5 points back at 3. After the repair node 5 points at `null`, and all five values are still in order.
- **Hints:**
  - **Hint 1:** Which single arrow creates the loop?
  - **Hint 2:** Once you know the first node of the loop, walk around the loop until the next node is that first node.
  - **Hint 3:** `start = loop start; node = start; while node.next != start: node = node.next; node.next = null`. For a one-node ring the loop does not run and `start.next` is cut.
- **Starter code:**

  ```js
  function cutLoop(head) {
    // TODO: find the loop start, then cut the arrow that returns to it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Median of a Sorted Chain

- **Difficulty:** Basic
- **Concepts:** both middle guards, an average of two values, `null` for empty
- **Problem description:** The values of a list are numbers in increasing order, for example the sorted response times of a server. Write `chainMedian(head)` that returns the **median**: the middle value when the number of nodes is odd, and the average of the two middle values when it is even. Return `null` for an empty list. Find the middle with slow and fast pointers, in a single pass, without counting the nodes.
- **Input:** `head`, the first node of a sorted acyclic list of numbers, or `null`.
- **Output:** A number, or `null`.
- **Constraints:** `0 <= number of nodes <= 10000`.
- **Example:**

  ```text
  Input:  chainMedian(buildChain([1, 3, 5]))        Output: 3
  Input:  chainMedian(buildChain([1, 2, 3, 4]))     Output: 2.5
  Input:  chainMedian(buildChain([]))               Output: null
  ```

- **Explanation:** With four numbers the middle two are 2 and 3, and `(2 + 3) / 2 = 2.5`.
- **Hints:**
  - **Hint 1:** Problem 15 returns the middle values of any list.
  - **Hint 2:** Turn that array of one or two values into one number.
  - **Hint 3:** Use the first-middle loop. If `fast.next` is not `null` (even length) return `(slow.value + slow.next.value) / 2`, otherwise `slow.value`.
- **Starter code:**

  ```js
  function chainMedian(head) {
    // TODO: find the first middle, then use one or two values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Set Against Pointers

- **Difficulty:** Basic
- **Concepts:** comparing two detectors, memory versus moves, counting operations
- **Problem description:** A `Set` of visited nodes also detects loops, but it uses more memory. Write `compareDetectors(head)` that runs **both** detectors on the same list and returns `{ setAnswer, pointerAnswer, setPeakSize, pointerMoves }`. The Set detector walks from the head, adds each node to a `Set` and stops when it reaches `null` (answer `false`) or a node already in the set (answer `true`); `setPeakSize` is the final size of the set. The pointer detector is tortoise and hare, and `pointerMoves` counts each time it follows a `next` arrow (1 for slow plus 2 for fast, so 3 per round).
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** An object with two booleans and two whole numbers.
- **Constraints:** `0 <= number of nodes <= 10000`.
- **Example:**

  ```text
  Input:  compareDetectors(buildChain([1, 2, 3, 4, 5], 2))
  Output: { setAnswer: true, pointerAnswer: true, setPeakSize: 5, pointerMoves: 9 }
  Input:  compareDetectors(buildChain([1, 2, 3, 4]))
  Output: { setAnswer: false, pointerAnswer: false, setPeakSize: 4, pointerMoves: 6 }
  ```

- **Explanation:** The set must remember all 5 distinct nodes of the first list, while the pointers remember only two nodes at any time. The pointers use 3 rounds of 3 arrow-follows each, 9 in total.
- **Hints:**
  - **Hint 1:** Write the two detectors one after the other, each with its own loop.
  - **Hint 2:** Check `set.has(node)` before `set.add(node)`.
  - **Hint 3:** Pointer side: `moves = 0; each round: slow = slow.next (moves + 1); fast = fast.next.next (moves + 2)`. Return all four values in one object.
- **Starter code:**

  ```js
  function compareDetectors(head) {
    // TODO: run a Set detector and a pointer detector; report answers, set size and moves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Stations Visited Before Repeating

- **Difficulty:** Basic
- **Concepts:** an index array as a list, lead-in plus loop length, starting the hare one step ahead
- **Problem description:** A transport network has stations numbered `0` to `n - 1`. From station `i` a teleporter always sends you to station `dest[i]`. You start at station `start` and keep teleporting. Write `stationsVisited(dest, start)` that returns how many **distinct** stations you stand on before the first station that you have already visited comes up again (the start counts). Do not use a `Set`. Because every station has exactly one destination, the walk always ends in a loop, so the answer is the lead-in plus the loop length.
- **Input:** `dest` (array of valid station numbers), `start` (a station number).
- **Output:** The number of distinct stations visited.
- **Constraints:** `1 <= dest.length <= 10000`, `0 <= dest[i] < dest.length`.
- **Example:**

  ```text
  Input:  stationsVisited([1, 2, 3, 1], 0)   Output: 4
  Input:  stationsVisited([1, 0, 3, 2], 0)   Output: 2
  Input:  stationsVisited([0], 0)            Output: 1
  ```

- **Explanation:** From 0 you visit 0, 1, 2, 3 and then return to 1: four distinct stations. In `[1, 0, 3, 2]` you bounce between 0 and 1 and never see 2 or 3.
- **Hints:**
  - **Hint 1:** The array is a list where `dest[i]` is the `next` arrow, and there is no `null`.
  - **Hint 2:** Start `slow` at `dest[start]` and `fast` at `dest[dest[start]]`, then loop until they are equal. Compute the loop length and the lead-in as in Problem 25.
  - **Hint 3:** Phase two starts with `fromStart = start` and `fromMeeting = meeting station`, moving both with `dest[...]` until equal; the steps taken are the lead-in.
- **Starter code:**

  ```js
  function stationsVisited(dest, start) {
    // TODO: meeting station, loop length, lead-in; return their sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Where the Jump Loop Begins

- **Difficulty:** Basic
- **Concepts:** phase two on an array of indexes, `-1` as a stop marker
- **Problem description:** This uses the board from Problem 13. You stand on cell `0`; on cell `i` you jump to cell `jumps[i]`; a `-1` ends the game. Write `jumpLoopEntrance(jumps)` that returns the number of the **first cell of the loop** you walk into, or `-1` if the game ends. An empty array also gives `-1`. Use slow and fast pointers holding cell numbers, then phase two from cell 0 and from the meeting cell.
- **Input:** `jumps`, an array whose entries are `-1` or valid cell numbers.
- **Output:** A cell number, or `-1`.
- **Constraints:** `0 <= jumps.length <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  jumpLoopEntrance([1, 2, 3, 1])    Output: 1
  Input:  jumpLoopEntrance([1, 2, 0])       Output: 0
  Input:  jumpLoopEntrance([1, 2, 3, -1])   Output: -1
  ```

- **Explanation:** In the first board you walk 0, 1, 2, 3, 1, 2, 3, ... so the loop `1, 2, 3` is entered at cell 1. In the second board the whole walk is the loop starting at cell 0.
- **Hints:**
  - **Hint 1:** Phase one is exactly Problem 13, but remember the meeting cell.
  - **Hint 2:** Phase two: one pointer starts at cell 0, the other at the meeting cell, and both jump one cell at a time.
  - **Hint 3:** `p = 0; q = meeting; while p != q: p = jumps[p]; q = jumps[q]`. Return `p`; return `-1` if the hare reaches `-1`.
- **Starter code:**

  ```js
  function jumpLoopEntrance(jumps) {
    // TODO: phase one with cell numbers, then phase two
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Duplicate Without Extra Memory

- **Difficulty:** Intermediate
- **Concepts:** array as a list, a duplicate is the loop's first node, phase two, no `Set`, no sorting
- **Problem description:** An array `nums` holds `n + 1` whole numbers, each between `1` and `n` inclusive. Exactly one number appears more than once (it may appear many times); every other number appears once. Write `findRepeatedNumber(nums)` that returns the repeated number. Do **not** change the array, do not sort it and do not use a `Set`: use O(1) extra memory. Treat index `i` as a node whose `next` is `nums[i]`. Because no value is 0, nothing points at index 0, so the walk from index 0 enters a loop. The repeated number is the node with two arrows pointing at it, which is the loop's first node.
- **Input:** `nums`, an array of `n + 1` whole numbers in `1..n`.
- **Output:** The repeated number.
- **Constraints:** `1 <= n <= 10000`. Exactly one value is repeated.
- **Example:**

  ```text
  Input:  findRepeatedNumber([1, 3, 4, 2, 2])   Output: 2
  Input:  findRepeatedNumber([3, 1, 3, 4, 2])   Output: 3
  Input:  findRepeatedNumber([1, 1])            Output: 1
  ```

- **Explanation:** For `[1, 3, 4, 2, 2]` the walk from index 0 goes 0 → 1 → 3 → 2 → 4 → 2 → 4 ..., so the loop starts at 2, the repeated value. Two indexes (3 and 4) hold the value 2, so two arrows point at node 2.
- **Hints:**
  - **Hint 1:** Draw the arrows `i → nums[i]` for the first example.
  - **Hint 2:** Find the meeting node with slow and fast pointers holding indexes, then run phase two from index 0.
  - **Hint 3:** `slow = nums[0]; fast = nums[nums[0]]; while slow != fast: slow = nums[slow]; fast = nums[nums[fast]]`; then `p = 0; while p != fast: p = nums[p]; fast = nums[fast]`; return `p`.
- **Starter code:**

  ```js
  function findRepeatedNumber(nums) {
    // TODO: phase one finds a meeting index, phase two finds the loop's first index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Palindrome Chain Restored

- **Difficulty:** Intermediate
- **Concepts:** reversing a half, reversing it back, restoring before every `return`
- **Problem description:** Problem 24 leaves the list damaged. Write `isPalindromeAndRestore(head)` that returns whether the values form a palindrome and leaves the list **exactly as it was**: same nodes, same order, same arrows. Reverse the second half in place for the comparison, and then reverse it again before returning. The restore must happen even when the comparison finds a mismatch early, so do not `return` from inside the comparison loop; remember the answer in a variable instead.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** A boolean, with the list unchanged afterwards.
- **Constraints:** `0 <= number of nodes <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  isPalindromeAndRestore(buildChain([1, 2, 2, 1]))    Output: true, list still 1 -> 2 -> 2 -> 1
  Input:  isPalindromeAndRestore(buildChain([1, 2, 3]))       Output: false, list still 1 -> 2 -> 3
  Input:  isPalindromeAndRestore(buildChain([]))              Output: true
  ```

- **Explanation:** Reversing the back half of `[1, 2, 3]` gives `3 → 2`; comparing 1 with 3 fails. The second reversal turns it back, so the caller still sees `1 → 2 → 3`.
- **Hints:**
  - **Hint 1:** Write a small helper `reverseFrom(node)` that returns the new first node of a reversed chain. You use it twice.
  - **Hint 2:** Keep the head of the reversed half in a variable so you can reverse it again.
  - **Hint 3:** Reverse from the middle; compare while recording a flag (use `break` on a mismatch); reverse the reversed half again; return the flag.
- **Starter code:**

  ```js
  function isPalindromeAndRestore(head) {
    // TODO: reverse the second half, compare, reverse it back, then return
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Maximum Twin Sum

- **Difficulty:** Intermediate
- **Concepts:** pairing positions `i` and `n - 1 - i`, reversing the second half, a running maximum
- **Problem description:** A list has an **even** number `n` of nodes. The **twin** of the node at position `i` (counting from 0) is the node at position `n - 1 - i`, so the first and last are twins, the second and second-to-last are twins, and so on. The **twin sum** of a pair is the sum of its two values. Write `maxTwinSum(head)` that returns the largest twin sum. Find the middle, reverse the second half, then walk the two halves together. You may change the list.
- **Input:** `head`, the first node of an acyclic list with an even number of nodes (at least 2).
- **Output:** The largest twin sum.
- **Constraints:** `2 <= n <= 10000`, `n` is even, `1 <= value <= 100000`.
- **Example:**

  ```text
  Input:  maxTwinSum(buildChain([5, 4, 2, 1]))   Output: 6
  Input:  maxTwinSum(buildChain([4, 2, 2, 3]))   Output: 7
  Input:  maxTwinSum(buildChain([1, 100000]))    Output: 100001
  ```

- **Explanation:** In `[5, 4, 2, 1]` the twin sums are `5 + 1 = 6` and `4 + 2 = 6`, so the maximum is 6. In `[4, 2, 2, 3]` they are `4 + 3 = 7` and `2 + 2 = 4`.
- **Hints:**
  - **Hint 1:** Twins are the k-th node from the front and the k-th node from the back. Reversing the second half lines them up front to front.
  - **Hint 2:** With an even length the slow pointer stops on the first node of the second half (the second middle).
  - **Hint 3:** Reverse from `slow`. Then `front = head; back = reversed head`; while `back` is not `null`: update the maximum with `front.value + back.value` and move both.
- **Starter code:**

  ```js
  function maxTwinSum(head) {
    // TODO: middle, reverse the second half, pair the values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Reorder From Both Ends

- **Difficulty:** Intermediate
- **Concepts:** split at the first middle, reverse, weave two lists together
- **Problem description:** Rearrange a list `L0 → L1 → L2 → ... → Ln-1` into `L0 → Ln-1 → L1 → Ln-2 → L2 → ...` : one node from the front, one from the back, alternately. Write `reorderChain(head)` that does this **in place by relinking the existing nodes** (do not create nodes and do not just swap values) and returns `head`. Do it in three steps: split at the first middle, reverse the second half, then weave the halves. The first half keeps the extra node when the length is odd.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** `head`, now pointing to the reordered list.
- **Constraints:** `0 <= number of nodes <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  reorderChain(buildChain([1, 2, 3, 4]))      Output: 1 -> 4 -> 2 -> 3
  Input:  reorderChain(buildChain([1, 2, 3, 4, 5]))   Output: 1 -> 5 -> 2 -> 4 -> 3
  Input:  reorderChain(buildChain([1]))               Output: 1
  ```

- **Explanation:** Split `[1, 2, 3, 4, 5]` into `1, 2, 3` and `4, 5`. Reverse the second to `5, 4`. Take one from each in turn: 1, 5, 2, 4, 3.
- **Hints:**
  - **Hint 1:** Problem 10 splits, and Problem 24 reverses. You are combining them.
  - **Hint 2:** While weaving, save both `next` nodes **before** you change any arrow.
  - **Hint 3:** `while second is not null: nextFirst = first.next; nextSecond = second.next; first.next = second; second.next = nextFirst; first = nextFirst; second = nextSecond`.
- **Starter code:**

  ```js
  function reorderChain(head) {
    // TODO: split, reverse the back half, weave
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Swap the Kth From Each End

- **Difficulty:** Intermediate
- **Concepts:** a gap that starts at a node, kth from the start versus kth from the end
- **Problem description:** Write `swapKthValues(head, k)` that swaps the **values** of the kth node from the start and the kth node from the end (the first is `k = 1`), and returns `head`. Use one pass after reaching the kth node: walk to the kth node from the start, then let one pointer continue to the end while a second pointer starts at the head and moves the same number of steps. That second pointer ends on the kth node from the end. If both are the same node, nothing changes.
- **Input:** `head` (first node of an acyclic list), `k` (whole number).
- **Output:** `head` after the swap.
- **Constraints:** `1 <= k <= number of nodes <= 10000`.
- **Example:**

  ```text
  Input:  swapKthValues(buildChain([1, 2, 3, 4, 5]), 2)   Output: 1 -> 4 -> 3 -> 2 -> 5
  Input:  swapKthValues(buildChain([1, 2, 3, 4, 5]), 1)   Output: 5 -> 2 -> 3 -> 4 -> 1
  Input:  swapKthValues(buildChain([1, 2, 3, 4, 5]), 3)   Output: 1 -> 2 -> 3 -> 4 -> 5
  ```

- **Explanation:** The 2nd from the start is 2 and the 2nd from the end is 4, so their values trade places. For `k = 3` both pointers are on the middle node.
- **Hints:**
  - **Hint 1:** Once you stand on the kth node from the start, how many nodes remain after it?
  - **Hint 2:** A pointer that starts at the head and moves that many steps ends k nodes from the end.
  - **Hint 3:** `first = kth node; ahead = first; behind = head; while ahead.next is not null: ahead = ahead.next; behind = behind.next`. Swap `first.value` and `behind.value` with a temporary variable.
- **Starter code:**

  ```js
  function swapKthValues(head, k) {
    // TODO: find the kth from the start, then the kth from the end, then swap values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Where Two Chains Join

- **Difficulty:** Intermediate
- **Concepts:** two lists of different lengths, switching heads, equal total distance
- **Problem description:** Two lists that end in `null` may **join**: from some node on, both lists are the very same nodes (a shared tail, not equal copies). Write `joinPoint(headA, headB)` that returns the first shared node, or `null` if the lists never join. Do not use a `Set` and do not count the lengths. Walk two pointers, one from each head. When a pointer reaches the end of its list it jumps to the **head of the other list**. Both pointers then travel `lengthA + lengthB` nodes in total, so they reach the join node on the same step, or reach `null` together if there is none.
- **Input:** `headA`, `headB`: heads of two acyclic lists (each may be `null`).
- **Output:** The first shared node, or `null`.
- **Constraints:** `0 <= number of nodes <= 10000` per list. The lists must not be modified. To test, build the shared tail first (`const tail = buildChain([8, 9])`), then put new nodes in front: `new ListNode(2, tail)`.
- **Example:**

  ```text
  A: 1 -> 2 -> [8 -> 9]     B: 5 -> [8 -> 9]    (bracketed nodes are shared)
  Input:  joinPoint(A, B)              Output: the node holding 8
  Input:  joinPoint(buildChain([1, 2]), buildChain([1, 2]))   Output: null
  ```

- **Explanation:** In the second call the two lists look alike but share no node, so they never join: the pointers meet on `null` after walking both lists.
- **Hints:**
  - **Hint 1:** If the lists had equal lengths, moving both pointers in step would meet on the join node. How can you make the lengths effectively equal?
  - **Hint 2:** A pointer that has walked list A and then list B has gone `lengthA + lengthB` nodes, just like the other one.
  - **Hint 3:** `while pa != pb: pa = (pa is null) ? headB : pa.next; pb = (pb is null) ? headA : pb.next`. Return `pa`.
- **Starter code:**

  ```js
  function joinPoint(headA, headB) {
    // TODO: two pointers that switch to the other list's head at the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Cycle in Any Rule

- **Difficulty:** Intermediate
- **Concepts:** a rule as the next step, passing a function, lead-in and loop length of a sequence
- **Problem description:** A sequence starts at `start` and each number is produced from the previous one by a rule: `next(x)`. Because the rule gives one answer per input and the numbers are limited, the sequence must eventually repeat. Write `findRuleCycle(start, next)` that returns `{ leadIn, length }`: `leadIn` is the number of values before the repeating part, and `length` is the number of values in the repeating part. Use slow and fast pointers holding values, no `Set` and no array of the whole sequence.
- **Input:** `start` (whole number), `next` (a function from a whole number to a whole number whose sequence repeats).
- **Output:** An object with two whole numbers.
- **Constraints:** The sequence from `start` takes at most 100000 steps to repeat.
- **Example:**

  ```text
  Input:  findRuleCycle(3, (x) => (x * x + 1) % 10)   Output: { leadIn: 1, length: 6 }
  Input:  findRuleCycle(5, (x) => (x + 3) % 12)       Output: { leadIn: 0, length: 4 }
  Input:  findRuleCycle(4, (x) => x)                  Output: { leadIn: 0, length: 1 }
  ```

- **Explanation:** For the first rule the sequence is `3, 0, 1, 2, 5, 6, 7, 0, ...`. The value 3 is visited once (the lead-in), and `0, 1, 2, 5, 6, 7` repeat forever (length 6). In the second, `5, 8, 11, 2, 5, ...` repeats at once.
- **Hints:**
  - **Hint 1:** This is Problem 25, but the "node" is a number and `.next` is `next(x)`.
  - **Hint 2:** Start `slow` at `next(start)` and `fast` at `next(next(start))`, so you can compare before moving.
  - **Hint 3:** Meet: `while slow != fast: slow = next(slow); fast = next(next(fast))`. Length: lap once from the meeting value. Lead-in: `a = start; b = meeting; while a != b: a = next(a); b = next(b)` and count.
- **Starter code:**

  ```js
  function findRuleCycle(start, next) {
    // TODO: meeting value, loop length, lead-in; the rule is the function next
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Digit-Square Loop Length

- **Difficulty:** Intermediate
- **Concepts:** reusing a generic detector, noticing a pattern in results, equal values on different nodes
- **Problem description:** The digit-square rule (Problem 17) sends every positive whole number into some loop. Write `digitSquareLoopLength(number)` that returns the **length of the loop** the sequence from `number` ends up in. Use the idea from Problem 37 with the rule `nextDigitSquare`. Then run your function for every number from 1 to 1000 and look at the set of answers you get. You should find that only two different lengths ever appear. Which two, and what do they mean for happy numbers?
- **Input:** `number`, a whole number from 1 upwards.
- **Output:** The loop length.
- **Constraints:** `1 <= number <= 1000000`.
- **Example:**

  ```text
  Input:  digitSquareLoopLength(19)   Output: 1
  Input:  digitSquareLoopLength(4)    Output: 8
  Input:  digitSquareLoopLength(1)    Output: 1
  ```

- **Explanation:** `19` reaches `1`, and `1` maps to itself: a loop of length 1. The number `4` is inside the loop `4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4` of length 8.
- **Hints:**
  - **Hint 1:** Find the meeting value of the slow and fast pointers on the rule; it is inside the loop.
  - **Hint 2:** Walk once around from the meeting value, counting values until you are back on it.
  - **Hint 3:** `slow = next(number); fast = next(next(number))`; repeat until equal; then `length = 1; x = next(meeting); while x != meeting: x = next(x); length = length + 1`.
- **Starter code:**

  ```js
  function digitSquareLoopLength(number) {
    // TODO: write nextDigitSquare, find the meeting value, count one lap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Split a Ring in Two

- **Difficulty:** Intermediate
- **Concepts:** slow and fast on a circular list, loop condition against `head`, closing two rings
- **Problem description:** A **circular** list has its last node pointing back at the head, so there is no `null`. Write `splitRing(head)` that splits it into two circular lists and returns `[firstHead, secondHead]`. The first ring takes the first half; when the length is odd it gets the extra node. A one-node ring returns `[head, null]` and an empty list returns `[null, null]`. Use slow and fast pointers, but the fast pointer stops when it is about to land on `head` rather than on `null`. After finding the middle, make the last node of each half point back to its own first node.
- **Input:** `head`, the first node of a circular list, or `null`.
- **Output:** An array of two heads. Both rings must be properly closed.
- **Constraints:** `0 <= number of nodes <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  splitRing(buildChain([1, 2, 3, 4, 5], 0))   Output: ring 1 -> 2 -> 3 -> (1)  and ring 4 -> 5 -> (4)
  Input:  splitRing(buildChain([1, 2, 3, 4], 0))      Output: ring 1 -> 2 -> (1)  and ring 3 -> 4 -> (3)
  Input:  splitRing(buildChain([7], 0))               Output: [the node 7, null]
  ```

- **Explanation:** The loop guard is `fast.next !== head && fast.next.next !== head` (compare with Problem 03's guard, where `null` plays the role of `head`).
- **Hints:**
  - **Hint 1:** Where does `slow` stop for five nodes and for four nodes?
  - **Hint 2:** You need the last node of the whole ring. It is `fast` if `fast.next === head`, otherwise `fast.next`.
  - **Hint 3:** `second = slow.next; slow.next = head; last.next = second; return [head, second]`.
- **Starter code:**

  ```js
  function splitRing(head) {
    // TODO: find the first middle of the ring, then close both halves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Merge the Two Sorted Halves

- **Difficulty:** Intermediate
- **Concepts:** the first middle as the split point, merging with a dummy head, stable ties
- **Problem description:** A list is made of two sorted runs: its first `ceil(n / 2)` nodes are in increasing order, and the remaining nodes are also in increasing order, but the two runs do not fit together. Write `mergeSortedHalves(head)` that rearranges the nodes into one increasing list by relinking them (no new data nodes) and returns the new head. Find the split with slow and fast pointers, cut the list in two, then merge: repeatedly take the smaller of the two front nodes. When values tie, take the node from the first run first.
- **Input:** `head`, the first node of an acyclic list made of two sorted runs, or `null`.
- **Output:** The head of the merged increasing list.
- **Constraints:** `0 <= number of nodes <= 10000`.
- **Example:**

  ```text
  Input:  mergeSortedHalves(buildChain([1, 4, 6, 2, 3, 5]))   Output: 1 -> 2 -> 3 -> 4 -> 5 -> 6
  Input:  mergeSortedHalves(buildChain([2, 5, 9, 1, 7]))      Output: 1 -> 2 -> 5 -> 7 -> 9
  Input:  mergeSortedHalves(buildChain([3]))                  Output: 3
  ```

- **Explanation:** In the second list there are five nodes, so the first run is the first three nodes `2, 5, 9` and the second run is `1, 7`.
- **Hints:**
  - **Hint 1:** Problem 10 cuts a list into the two runs.
  - **Hint 2:** A dummy node in front of the result means you never need a special case for the first node.
  - **Hint 3:** `tail = dummy; while both runs have nodes: attach the smaller front node to tail.next; advance that run; tail = tail.next`. Then attach whatever remains and return `dummy.next`.
- **Starter code:**

  ```js
  function mergeSortedHalves(head) {
    // TODO: split at the first middle, then merge the runs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Sort the Chain by Halving

- **Difficulty:** Medium
- **Concepts:** merge sort on a linked list, finding the middle to split, recursion, merging with a dummy head
- **Problem description:** Write `sortChain(head)` that sorts a linked list of numbers in increasing order by **relinking its nodes** and returns the new head. A list cannot be indexed, so you cannot cut it by position; instead find the first middle with slow and fast pointers, cut there, sort each half with the same function (recursion), and merge the two sorted halves by repeatedly taking the smaller front node. Ties must take the node from the first half first, so equal values keep their original order. An empty list or one node is already sorted.
- **Input:** `head`, the first node of an acyclic list of numbers, or `null`.
- **Output:** The head of the sorted list.
- **Constraints:** `0 <= number of nodes <= 10000`. Do not copy the values into an array.
- **Example:**

  ```text
  Input:  sortChain(buildChain([4, 2, 1, 3]))      Output: 1 -> 2 -> 3 -> 4
  Input:  sortChain(buildChain([5, 1, 4, 2, 3]))   Output: 1 -> 2 -> 3 -> 4 -> 5
  Input:  sortChain(buildChain([]))                Output: empty list (null)
  ```

- **Explanation:** `[4, 2, 1, 3]` splits into `[4, 2]` and `[1, 3]`, which sort to `[2, 4]` and `[1, 3]`, and merge to `[1, 2, 3, 4]`.
- **Hints:**
  - **Hint 1:** The base case of the recursion is a list with fewer than two nodes.
  - **Hint 2:** The split is Problem 10 and the merge is Problem 40. Write the merge as its own helper that takes two heads.
  - **Hint 3:** `if fewer than 2 nodes: return head; cut at the first middle; return merge(sortChain(firstHalf), sortChain(secondHalf))`.
- **Starter code:**

  ```js
  function sortChain(head) {
    // TODO: base case, split at the first middle, recurse, merge
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Circular Array Loop

- **Difficulty:** Medium
- **Concepts:** an array as a list with computed arrows, direction rules, ignoring length-1 loops
- **Problem description:** An array `nums` is **circular**: after the last element comes the first, and before the first comes the last. The number `nums[i]` tells you how far to move from index `i`: a positive number moves forward that many places, a negative number moves backward, wrapping around the ends. A **valid loop** is a repeating walk of **two or more** different indexes in which every move goes in the same direction (all forward or all backward). A walk that returns to the same index after one move does not count. Write `hasCircularArrayLoop(nums)` that returns `true` if any starting index leads into a valid loop. Use slow and fast pointers and O(1) extra memory.
- **Input:** `nums`, an array of non-zero whole numbers.
- **Output:** A boolean.
- **Constraints:** `1 <= nums.length <= 1000`, no element is 0.
- **Example:**

  ```text
  Input:  hasCircularArrayLoop([2, -1, 1, 2, 2])   Output: true
  Input:  hasCircularArrayLoop([-1, 2])            Output: false
  Input:  hasCircularArrayLoop([1])                Output: false
  ```

- **Explanation:** In the first array, starting at 0 you go 0 → 2 → 3 → 0, all forward: a loop of length 3. In `[1]` index 0 moves to itself, a loop of length 1, which does not count. In `[-1, 2]` index 0 goes to 1 (backward by 1 from 0 wraps to 1), then forward 2 from 1 lands on 1 again: length 1, and the directions differ too.
- **Hints:**
  - **Hint 1:** Define `step(i) = ((i + nums[i]) % n + n) % n`. Why is the extra `+ n` needed for negative numbers?
  - **Hint 2:** For each start, remember its direction (sign of `nums[start]`). Stop that start as soon as a move changes direction or returns to the same index.
  - **Hint 3:** From each start run slow and fast with a helper that returns `-1` when the move is not allowed. If they meet on an index (not `-1`), return `true`.
- **Starter code:**

  ```js
  function hasCircularArrayLoop(nums) {
    // TODO: for each start, slow and fast with a direction check
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: A Faster Hare

- **Difficulty:** Medium
- **Concepts:** why speeds 1 and 2 are special, relative speed modulo the loop length, discovering a rule by experiment
- **Problem description:** Two runners are on a ring with `cycleLength` cells (numbered from 0). The slow runner starts on cell 0 and the fast runner starts on cell `gap`. Each round the slow runner moves `slowSpeed` cells forward and the fast runner moves `fastSpeed` cells forward, wrapping around the ring. Write `roundsWithSpeeds(cycleLength, gap, slowSpeed, fastSpeed)` that returns the number of rounds until both stand on the same cell (0 if they start together), or `-1` if that never happens. Then run it for speeds `(1, 2)` and `(1, 3)` over many ring sizes and gaps. With speeds 1 and 2 you should never see `-1`; with 1 and 3 you will. Explain in a comment why, using how much the distance between the runners changes per round.
- **Input:** `cycleLength`, `gap`, `slowSpeed`, `fastSpeed` (whole numbers, `fastSpeed > slowSpeed`).
- **Output:** The number of rounds, or `-1`.
- **Constraints:** `1 <= cycleLength <= 1000`, `0 <= gap < cycleLength`, `1 <= slowSpeed < fastSpeed <= 10`.
- **Example:**

  ```text
  Input:  roundsWithSpeeds(8, 3, 1, 2)   Output: 5
  Input:  roundsWithSpeeds(6, 1, 1, 3)   Output: -1
  Input:  roundsWithSpeeds(7, 1, 1, 3)   Output: 3
  ```

- **Explanation:** With speeds 1 and 3 the distance changes by 2 per round. On a ring of 6 cells with a gap of 1, an odd distance plus even changes can never reach a multiple of 6, so they never meet. On a ring of 7 the distances 1, 3, 5, 7 reach 7 after 3 rounds.
- **Hints:**
  - **Hint 1:** The positions repeat after at most `cycleLength` rounds, so you never need to simulate more than that.
  - **Hint 2:** Check for a meeting before moving, so a gap of 0 gives 0 rounds.
  - **Hint 3:** `for round = 0 to cycleLength: if slow cell equals fast cell return round; move both with % cycleLength`. If the loop finishes, return `-1`.
- **Starter code:**

  ```js
  function roundsWithSpeeds(cycleLength, gap, slowSpeed, fastSpeed) {
    // TODO: simulate at most cycleLength rounds
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Shared Nodes Despite Loops

- **Difficulty:** Medium
- **Concepts:** joining lists that may loop, three cases (no loops, one loop, two loops), identity of loop nodes
- **Problem description:** Two lists may share nodes (from some node on, they are the same nodes), and either list may end in `null` or end in a loop. Write `chainsShareNode(headA, headB)` that returns `true` if the two lists have at least one node in common. Work out the three cases. (1) Neither loops: they share a node exactly when their **last nodes** are the same node. (2) Exactly one loops: they cannot share a node, because a shared node would force both lists to follow the same arrows afterwards. (3) Both loop: they share a node exactly when they end in the **same loop**; find a loop node of A and walk once around its loop looking for a loop node of B. Do not use a `Set`.
- **Input:** `headA`, `headB`: heads of lists that may loop, either may be `null`.
- **Output:** A boolean.
- **Constraints:** `0 <= number of distinct nodes <= 10000` per list. O(1) extra memory.
- **Example:**

  ```text
  A: 1 -> 2 -> [7 -> 8 -> 9 -> (7)]     B: 5 -> [7 -> 8 -> 9 -> (7)]    (shared loop in brackets)
  Input:  chainsShareNode(A, B)         Output: true
  Input:  chainsShareNode(A, buildChain([5, 6, 7], 1))   Output: false (B has its own, different loop)
  Input:  chainsShareNode(null, A)      Output: false
  ```

- **Explanation:** A and B both walk into the same ring `7, 8, 9`, so they share nodes. The second B loops through its own nodes, so no node is shared.
- **Hints:**
  - **Hint 1:** Write one helper that returns a node inside the loop (the meeting node) or `null`, and another that returns the last node of an acyclic list.
  - **Hint 2:** For two loops, start from A's loop node and go round once; compare each node with B's loop node.
  - **Hint 3:** `loopA = loopNode(A); loopB = loopNode(B)`. If both `null`: compare last nodes. If exactly one is `null`: `false`. Otherwise walk `node = loopA` one lap and return `true` if `node === loopB`.
- **Starter code:**

  ```js
  function chainsShareNode(headA, headB) {
    // TODO: classify each list, then handle the three cases
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Fibonacci Repeats Mod m

- **Difficulty:** Medium
- **Concepts:** encoding a pair as one state, a rule on pairs, a sequence that must repeat
- **Problem description:** The Fibonacci numbers are `0, 1, 1, 2, 3, 5, 8, ...`, each the sum of the two before. Keep only the remainder after dividing by `m`. For `m = 3` the remainders are `0, 1, 1, 2, 0, 2, 2, 1, 0, 1, 1, ...` and the pattern repeats after 8 numbers. That repeat length is the **period** of Fibonacci modulo `m`. Write `fibonacciPeriod(m)` that returns the period using slow and fast pointers, without storing the sequence. A single remainder does not determine the next one, but a **pair** does: the state `(a, b)` is followed by `(b, (a + b) % m)`. Encode the pair as the single number `a * m + b`, and use the rule on that number.
- **Input:** `m`, a whole number.
- **Output:** The period (a whole number of at least 1).
- **Constraints:** `1 <= m <= 1000`. (For `m = 1` every remainder is 0, so the period is 1.)
- **Example:**

  ```text
  Input:  fibonacciPeriod(2)    Output: 3
  Input:  fibonacciPeriod(3)    Output: 8
  Input:  fibonacciPeriod(10)   Output: 60
  ```

- **Explanation:** Modulo 2 the sequence is `0, 1, 1, 0, 1, 1, ...`, which repeats every 3 numbers. The pair states begin at `(0, 1)` and the pair sequence returns to `(0, 1)` after exactly one period.
- **Hints:**
  - **Hint 1:** Decode a state with `a = Math.floor(code / m)` and `b = code % m`.
  - **Hint 2:** Start at the state `(0, 1 % m)`. The pair rule can be reversed, so the start is inside the loop: the period is the loop length.
  - **Hint 3:** Slow and fast on `next(code)` until they meet, then count one lap. This is Problem 37's method.
- **Starter code:**

  ```js
  function fibonacciPeriod(m) {
    // TODO: next(code) on encoded pairs, meeting state, one lap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Teleporting Tortoise

- **Difficulty:** Medium
- **Concepts:** Brent's cycle detection, a tortoise that jumps, loop length first and lead-in second
- **Problem description:** Floyd's method calls the rule three times per round. **Brent's method** makes the tortoise stand still while only the hare moves, one call per step. Whenever the hare has taken `power` steps since the tortoise last moved, the tortoise **teleports** to the hare's position and `power` doubles (1, 2, 4, 8, ...). When the hare lands on the tortoise's position, the number of steps the hare took since the last teleport is the loop length. Write `brentCycle(start, next)` that returns `{ leadIn, length }` as in Problem 37. After you have `length`, find `leadIn` by moving a pointer `length` steps ahead of `start`, and then moving both from `start` together until they meet.
- **Input:** `start` (whole number), `next` (a function whose sequence eventually repeats).
- **Output:** An object with `leadIn` and `length`.
- **Constraints:** The sequence repeats within 100000 steps. Do not store the values.
- **Example:**

  ```text
  Input:  brentCycle(3, (x) => (x * x + 1) % 10)   Output: { leadIn: 1, length: 6 }
  Input:  brentCycle(5, (x) => (x + 3) % 12)       Output: { leadIn: 0, length: 4 }
  Input:  brentCycle(4, (x) => x)                  Output: { leadIn: 0, length: 1 }
  ```

- **Explanation:** For the first rule the sequence is `3, 0, 1, 2, 5, 6, 7, 0, ...`. Once the tortoise has teleported to a value inside the loop and the window `power` is at least the loop length, the hare comes round to it, and its step count is 6.
- **Hints:**
  - **Hint 1:** Keep four variables: `tortoise`, `hare`, `power` (window size) and `length` (steps since the last teleport).
  - **Hint 2:** At the top of each pass: if `power === length`, set `tortoise = hare`, double `power` and reset `length` to 0. Then move the hare once and add one to `length`.
  - **Hint 3:** `tortoise = start; hare = next(start); power = 1; length = 1; while tortoise != hare: (teleport if power == length); hare = next(hare); length = length + 1`. Then the lead-in as described.
- **Starter code:**

  ```js
  function brentCycle(start, next) {
    // TODO: only the hare moves; the tortoise teleports at powers of two
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Pollard's Rho Factor Finder

- **Difficulty:** Medium
- **Concepts:** slow and fast on a number sequence, the greatest common divisor as a collision detector, retrying with another constant
- **Problem description:** To find a factor of a composite number `n`, build the sequence `x0 = 2`, `x(k+1) = (x(k) * x(k) + c) % n`, starting with `c = 1`. Run a slow pointer (one step per round) and a fast pointer (two steps per round) on it. Each round compute `d = gcd(|slow - fast|, n)`. If `d` is 1, keep going. If `d` is strictly between 1 and `n`, it is a factor of `n`: return it. If `d` equals `n`, this constant failed, so restart with `c + 1`. Why does it work? Modulo a hidden prime factor `p` of `n` the sequence repeats after about `sqrt(p)` steps, much sooner than modulo `n`, and when the two pointers agree modulo `p`, `p` divides `|slow - fast|`. Write `rhoFactor(n)` returning any factor `d` with `1 < d < n`. For an even `n` return 2 at once.
- **Input:** `n`, a composite whole number that is even or has two different prime factors.
- **Output:** A whole number `d` with `1 < d < n` and `n % d === 0`.
- **Constraints:** `15 <= n <= 1000000`. Write your own `gcd` helper (Euclid's algorithm).
- **Example:**

  ```text
  Input:  rhoFactor(8051)   Output: 97   (83 is also correct, since 8051 = 83 * 97)
  Input:  rhoFactor(91)     Output: 7    (13 is also correct)
  Input:  rhoFactor(90)     Output: 2
  ```

- **Explanation:** For `n = 91` the first round gives `slow = 5`, `fast = 26`, and `gcd(21, 91) = 7`. For `n = 8051` the pointers reach `slow = 677` and `fast = 871` in round 3, and `gcd(194, 8051) = 97`.
- **Hints:**
  - **Hint 1:** `slow = f(slow)` and `fast = f(f(fast))` with the same function `f(x) = (x * x + c) % n`.
  - **Hint 2:** Use `Math.abs(slow - fast)`. Check the three cases of `d` separately: 1, `n`, and anything else.
  - **Hint 3:** `for c = 1, 2, ...: slow = fast = 2; d = 1; while d == 1: move both; d = gcd(|slow - fast|, n); if d != n return d`.
- **Starter code:**

  ```js
  function rhoFactor(n) {
    // TODO: slow and fast on f(x) = (x * x + c) % n, gcd each round, retry with c + 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: One-Pass Palindrome Check

- **Difficulty:** Medium
- **Concepts:** reversing the first half while walking, the odd-length middle, one pass to find and prepare the halves
- **Problem description:** Problem 24 reverses the **second** half after finding the middle. Here the list is prepared during the single walk that finds the middle: every time the slow pointer leaves a node, turn that node's `next` arrow around so that it points to the node before it. When the walk ends, the first half is a reversed chain starting at `previous`, and the slow pointer is at the start of the second half (or on the middle node if the length is odd). Then compare the reversed first half with the second half. Write `isPalindromeOnePass(head)`; the list may be left changed afterwards. An empty or one-node list is a palindrome.
- **Input:** `head`, the first node of an acyclic list, or `null`.
- **Output:** A boolean.
- **Constraints:** `0 <= number of nodes <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  isPalindromeOnePass(buildChain([1, 2, 3, 2, 1]))   Output: true
  Input:  isPalindromeOnePass(buildChain([1, 2, 2, 1]))      Output: true
  Input:  isPalindromeOnePass(buildChain([1, 2, 3]))         Output: false
  ```

- **Explanation:** For `[1, 2, 3, 2, 1]` the walk reverses `1, 2` into `2 → 1`, and `slow` stops on 3, the middle. Skip the middle and compare `2 → 1` with `2 → 1`.
- **Hints:**
  - **Hint 1:** Moving `fast` does not depend on `slow`, so move `fast` first. Then `slow` can safely have its arrow turned.
  - **Hint 2:** Turning an arrow around needs the next node saved first: `rest = slow.next; slow.next = previous; previous = slow; slow = rest`.
  - **Hint 3:** After the loop, if `fast` is not `null` the length is odd: step `slow` past the middle. Compare `previous` with `slow` until either ends.
- **Starter code:**

  ```js
  function isPalindromeOnePass(head) {
    // TODO: reverse the first half while sliding, then compare the two halves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Loop Start With a Fixed Gap

- **Difficulty:** Medium
- **Concepts:** a second way to find the loop start, a gap equal to the loop length, proving a method by comparison
- **Problem description:** Phase two of Floyd's method is not the only way to find the loop's first node. Here is another, built from earlier problems. First compute the loop length `L` (Problem 07). Then start `behind` on the head and `ahead` exactly `L` nodes further along, and move both one step at a time. When `behind` steps onto the loop's first node, `ahead` has gone exactly once around the loop and is on the same node, so they meet there. Write `loopStartByGap(head)` returning the loop's first node, or `null` if there is no loop. Explain in a comment why `ahead` is back on the same node.
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** A node, or `null`.
- **Constraints:** `0 <= number of nodes <= 10000`. O(1) extra memory.
- **Example:**

  ```text
  Input:  loopStartByGap(buildChain([1, 2, 3, 4, 5], 2))   Output: the node holding 3
  Input:  loopStartByGap(buildChain([1, 2, 3], 0))         Output: the node holding 1
  Input:  loopStartByGap(buildChain([1, 2, 3]))            Output: null
  ```

- **Explanation:** For the first list `L = 3`, so `ahead` starts on node 4 while `behind` is on 1. The pairs are (1, 4), (2, 5), (3, 3), so they meet on 3.
- **Hints:**
  - **Hint 1:** Once `behind` is on the loop's first node, how many nodes has `ahead` gone past it?
  - **Hint 2:** A gap of `L` nodes inside a loop of `L` nodes is the same node.
  - **Hint 3:** Get `L` from the meeting node (one lap). Advance `ahead` `L` steps from the head. Then `while behind != ahead: move both one step`. Return `behind`.
- **Starter code:**

  ```js
  function loopStartByGap(head) {
    // TODO: loop length first, then a gap of that many nodes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: A Loop-Aware Chain Toolkit

- **Difficulty:** Medium
- **Concepts:** a class that wraps a list, reusing a helper, safe operations on lists that may loop
- **Problem description:** Build a class `ChainInspector` whose constructor receives `head` and stores it. Every method must finish on any list, including lists that loop, and use O(1) extra memory. Methods: `hasLoop()` returns a boolean. `loopLength()` returns the loop's node count, or 0. `loopStart()` returns the loop's first node, or `null`. `size()` returns the number of **distinct** nodes (the lead-in plus the loop, or the plain length if there is no loop). `middleValue()` returns the middle value (second middle when even) of a list that ends, or `null` when the list is empty or loops. `nthFromEnd(n)` returns the value of the nth node from the end (1 is the last) of a list that ends, or `null` if it loops or is shorter than `n`. `describe()` returns a string: `'empty'`, `'rope of 5 nodes'`, `'ring of 3 nodes'` (the head is in the loop) or `'lasso: 2 before a loop of 3'`.
- **Input:** `head`, the first node of a list that may loop, or `null`.
- **Output:** A working class.
- **Constraints:** `0 <= number of distinct nodes <= 10000`. Share one private-style helper (for example `meetingNode()`) between the loop methods.
- **Example:**

  ```text
  const lasso = new ChainInspector(buildChain([1, 2, 3, 4, 5], 2));
  lasso.hasLoop()    -> true        lasso.loopLength()  -> 3
  lasso.loopStart().value -> 3      lasso.size()        -> 5
  lasso.describe()   -> 'lasso: 2 before a loop of 3'
  const rope = new ChainInspector(buildChain([1, 2, 3, 4, 5]));
  rope.middleValue() -> 3   rope.nthFromEnd(2) -> 4   rope.describe() -> 'rope of 5 nodes'
  ```

- **Explanation:** In the lasso, the nodes 1 and 2 form the lead-in and the loop is 3, 4, 5, so `size()` is 5. For a looping list `middleValue()` and `nthFromEnd` have no meaning, so they return `null`.
- **Hints:**
  - **Hint 1:** Almost every method starts with "does it loop, and where did the pointers meet?".
  - **Hint 2:** `size()` is `leadIn + loopLength` when it loops, so count the nodes before `loopStart()`.
  - **Hint 3:** Write `meetingNode()` first. Build `hasLoop`, `loopLength` and `loopStart` on it. The other methods check `hasLoop()` first and then use the gap and middle templates from the lesson.
- **Starter code:**

  ```js
  class ChainInspector {
    constructor(head) {
      this.head = head;
    }

    meetingNode() {
      // TODO: slow and fast; return the meeting node or null
    }

    hasLoop() {
      // TODO
    }

    loopLength() {
      // TODO
    }

    loopStart() {
      // TODO
    }

    size() {
      // TODO
    }

    middleValue() {
      // TODO
    }

    nthFromEnd(n) {
      // TODO
    }

    describe() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can write the loop test, with the guard in the right order and the comparison after the move.
- [ ] I can explain why the runners must meet, using the shrinking gap.
- [ ] I can find the middle of a list and choose the first or second middle.
- [ ] I can find the loop length and the loop's first node, and explain phase two.
- [ ] I can find the nth node from the end with a gap, and delete it using a dummy head.
- [ ] I can find a repeated state in a number sequence or an index array without a `Set`.
- [ ] I can reverse the back half of a list and use it to check a palindrome or reorder a list.
- [ ] I can say when a `Set` is the better tool and compare the memory of both.
- [ ] I can dry-run a fast and slow solution in a table and match it to the code.

## Solutions and Explanations

### Solution 01: Does the Chain Loop Back

```js
const assert = require('node:assert/strict');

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

assert.equal(hasLoop(buildChain([1, 2, 3, 4, 5])), false);
assert.equal(hasLoop(buildChain([1, 2, 3, 4, 5], 2)), true);
assert.equal(hasLoop(null), false);
assert.equal(hasLoop(buildChain([7], 0)), true); // one node pointing at itself
assert.equal(hasLoop(buildChain([3, 3, 3])), false); // additional test: equal values, no loop
console.log('Solution 01: all tests passed');
```

**Approach:** The tortoise moves one node per round and the hare two. If the list ends, the hare falls off first and the loop stops. If the list loops, both end up inside the loop and the gap between them drops by one each round, so they must land on the same node. The comparison uses `===` on nodes, not values. The `while` test checks `fast !== null` first so `fast.next` is never read from `null`.

**Dry run (`[1, 2, 3]` with the last node pointing back to index 0):**

| Step | slow | fast | same node? |
|---|---|---|---|
| start | 1 | 1 | not tested |
| round 1 | 2 | 3 | no |
| round 2 | 3 | 2 | no |
| round 3 | 1 | 1 | yes, return `true` |

**Time complexity:** O(n), where n is the number of nodes. The runners meet within about `a + L` rounds, never more than n.

**Space complexity:** O(1) auxiliary. Two pointer variables, no `Set`.

**Edge cases:** An empty list skips the loop (`false`). One node ending in `null` has `fast.next === null`, so `false`. One node pointing at itself meets after round 1. Equal values never fool the test because nodes are compared.

**Additional test:** `buildChain([3, 3, 3])` returns `false` (asserted above).

### Solution 02: Find the Middle Station

```js
const assert = require('node:assert/strict');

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

function middleValue(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  return slow === null ? null : slow.value;
}

assert.equal(middleValue(buildChain([1, 2, 3, 4, 5])), 3);
assert.equal(middleValue(buildChain([1, 2, 3, 4])), 3);
assert.equal(middleValue(buildChain([])), null);
assert.equal(middleValue(buildChain([8])), 8);
assert.equal(middleValue(buildChain([5, 6])), 6); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** The hare covers two nodes for every one the tortoise covers. When the hare can no longer take two steps, the tortoise has walked half of the list and stands on the middle. With an even number of nodes the hare finishes by stepping to `null`, which leaves the tortoise on the second middle. An empty list leaves `slow` as `null`, so the last line checks for that before reading `.value`.

**Dry run (`[1, 2, 3, 4]`):**

| Step | slow | fast | loop continues? |
|---|---|---|---|
| start | 1 | 1 | yes (1 has a next) |
| after round 1 | 2 | 3 | yes (3 has a next) |
| after round 2 | 3 | `null` | no |

**Time complexity:** O(n), where n is the number of nodes. The hare visits about n nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list gives `null`. One node: the loop does not run and its value is returned. Two nodes: `fast` becomes `null` after one round, so `slow` is the second node.

**Additional test:** `[5, 6]` gives `6` (asserted above).

### Solution 03: Take the First Middle

```js
const assert = require('node:assert/strict');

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

function firstMiddleValue(head) {
  if (head === null) {
    return null;
  }
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  return slow.value;
}

assert.equal(firstMiddleValue(buildChain([1, 2, 3, 4])), 2);
assert.equal(firstMiddleValue(buildChain([1, 2, 3, 4, 5])), 3);
assert.equal(firstMiddleValue(buildChain([8])), 8);
assert.equal(firstMiddleValue(null), null);
assert.equal(firstMiddleValue(buildChain([5, 6])), 5); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** The earlier guard asked "can the hare stand on a node after two steps?" (`null` counts). This guard asks "can the hare take two steps and still land on a real node?" so the loop stops one round earlier when the length is even. The `slow` pointer is then the last node of the first half. The empty list is handled first because the guard reads `fast.next`.

**Dry run (`[1, 2, 3, 4]`):**

| Step | slow | fast | `fast.next` | `fast.next.next` | continue? |
|---|---|---|---|---|---|
| start | 1 | 1 | 2 | 3 | yes |
| after round 1 | 2 | 3 | 4 | `null` | no |

Return the value of `slow`, which is 2.

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list returns `null`. One node: `fast.next` is `null`, the loop does not run, return that value. Two nodes return the first value.

**Additional test:** `[5, 6]` gives `5` (asserted above).

### Solution 04: Rounds Until the Runners Meet

```js
const assert = require('node:assert/strict');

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

function roundsUntilMeeting(head) {
  let slow = head;
  let fast = head;
  let rounds = 0;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    rounds += 1;
    if (slow === fast) {
      return rounds;
    }
  }
  return -1;
}

assert.equal(roundsUntilMeeting(buildChain([1, 2, 3, 4, 5], 2)), 3);
assert.equal(roundsUntilMeeting(buildChain([7], 0)), 1);
assert.equal(roundsUntilMeeting(buildChain([1, 2, 3])), -1);
assert.equal(roundsUntilMeeting(null), -1);
assert.equal(roundsUntilMeeting(buildChain([10, 20, 30], 1)), 2); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** This is the loop test from Problem 01 with a counter. The counter increases after both pointers have moved, so it counts completed rounds, and it increases before the comparison so the meeting round is included. Returning `-1` after the loop means the hare fell off the end.

**Dry run (`[10, 20, 30]` with 30 pointing back to 20):**

| Step | slow | fast | rounds | same node? |
|---|---|---|---|---|
| start | 10 | 10 | 0 | not tested |
| round 1 | 20 | 30 | 1 | no |
| round 2 | 30 | 30 | 2 | yes, return 2 |

The hare went 30 → 20 → 30 in round 2.

**Time complexity:** O(n), where n is the number of nodes. The count is at most `a + L`.

**Space complexity:** O(1) auxiliary. One extra counter.

**Edge cases:** An empty list or a list ending in `null` returns `-1`. A single self-pointing node gives 1.

**Additional test:** `[10, 20, 30]` looping to index 1 gives `2` (asserted above).

### Solution 05: Count the Loop Passes

```js
const assert = require('node:assert/strict');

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

// Guess: the loop runs floor(n / 2) times, because the hare moves two nodes per pass.
function countMiddlePasses(head) {
  let slow = head;
  let fast = head;
  let passes = 0;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    passes += 1;
  }
  return passes;
}

assert.equal(countMiddlePasses(buildChain([1, 2, 3, 4, 5])), 2);
assert.equal(countMiddlePasses(buildChain([1, 2, 3, 4])), 2);
assert.equal(countMiddlePasses(buildChain([9])), 0);
assert.equal(countMiddlePasses(null), 0);
for (let length = 0; length <= 12; length += 1) {
  const values = Array.from({ length }, (unused, index) => index); // additional test
  assert.equal(countMiddlePasses(buildChain(values)), Math.floor(length / 2));
}
console.log('Solution 05: all tests passed');
```

**Approach:** The loop body runs once per two nodes the hare advances over, so for `n` nodes it runs `floor(n / 2)` times. The counter is placed inside the loop body, so it counts passes. The final `for` loop in the tests checks the guess for every length from 0 to 12.

**Dry run (`[1, 2, 3, 4, 5]`):**

| Step | slow | fast | passes |
|---|---|---|---|
| start | 1 | 1 | 0 |
| after pass 1 | 2 | 3 | 1 |
| after pass 2 | 3 | 5 | 2 |
| test | | | `fast.next` is `null`, stop |

**Time complexity:** O(n), where n is the number of nodes: about n / 2 passes, each with constant work.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero or one node means no passes. For `n = 2`, `fast` moves to `null` after one pass, so the answer is 1 which equals `floor(2 / 2)`.

**Additional test:** every length from 0 to 12 matches `Math.floor(length / 2)` (asserted above).

### Solution 06: Lap the Tortoise

```js
const assert = require('node:assert/strict');

function roundsToLap(trackLength, gap) {
  let slowCell = 0;
  let fastCell = gap;
  let rounds = 0;
  while (slowCell !== fastCell) {
    slowCell = (slowCell + 1) % trackLength;
    fastCell = (fastCell + 2) % trackLength;
    rounds += 1;
  }
  return rounds;
}

assert.equal(roundsToLap(8, 3), 5);
assert.equal(roundsToLap(5, 0), 0);
assert.equal(roundsToLap(6, 1), 5);
assert.equal(roundsToLap(1, 0), 0);
for (let length = 1; length <= 12; length += 1) {
  for (let gap = 0; gap < length; gap += 1) {
    assert.equal(roundsToLap(length, gap), (length - gap) % length); // additional test: the formula
  }
}
console.log('Solution 06: all tests passed');
```

**Approach:** Count how many cells the hare must still run, going forward, to reach the tortoise's cell. Each round the hare runs 2 and the tortoise 1, so that distance drops by exactly 1. A distance that drops by one at a time must reach 0, and 0 means the same cell. So the loop always ends, after `(trackLength - gap) % trackLength` rounds. The `%` keeps both cell numbers on the track.

**Dry run (`trackLength = 8`, `gap = 3`):**

| Round | slowCell | fastCell | cells the hare must still run |
|---|---|---|---|
| start | 0 | 3 | 5 |
| 1 | 1 | 5 | 4 |
| 2 | 2 | 7 | 3 |
| 3 | 3 | 1 | 2 |
| 4 | 4 | 3 | 1 |
| 5 | 5 | 5 | 0 |

**Time complexity:** O(L), where L is `trackLength`: at most L rounds.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `gap = 0` returns 0 because the loop never runs. A track of 1 cell has everyone on cell 0. The formula `(L - gap) % L` also gives 0 for `gap = 0`.

**Additional test:** every `(length, gap)` pair up to length 12 equals the formula (asserted above).

### Solution 07: Length of the Loop

```js
const assert = require('node:assert/strict');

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

function loopLength(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      let count = 1; // the meeting node itself
      let walker = slow.next;
      while (walker !== slow) {
        walker = walker.next;
        count += 1;
      }
      return count;
    }
  }
  return 0;
}

assert.equal(loopLength(buildChain([1, 2, 3, 4, 5], 2)), 3);
assert.equal(loopLength(buildChain([7], 0)), 1);
assert.equal(loopLength(buildChain([1, 2, 3])), 0);
assert.equal(loopLength(null), 0);
assert.equal(loopLength(buildChain([1, 2, 3, 4, 5, 6], 0)), 6); // additional test: the whole list is a ring
console.log('Solution 07: all tests passed');
```

**Approach:** The two runners can only meet inside the loop, so the meeting node is a loop node. Keep `slow` standing there and send a second pointer once around the loop. The number of nodes it passes before returning is the loop length. The counter starts at 1 because the meeting node is part of the loop and the walker begins on the node after it.

**Dry run (`[1, 2, 3, 4, 5]`, last node pointing to index 2):** the runners meet on 4 (after round 3), then:

| Step | walker | count |
|---|---|---|
| start | 5 | 1 |
| after step 1 | 3 | 2 |
| after step 2 | 4 | 3 |
| test | `walker === slow` | return 3 |

**Time complexity:** O(n), where n is the number of nodes: at most about `a + L` rounds, then L steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No loop returns 0. A self-pointing node: `walker = slow.next` is `slow`, so the count stays 1. A ring of 6 returns 6.

**Additional test:** `[1, 2, 3, 4, 5, 6]` looped to index 0 gives `6` (asserted above).

### Solution 08: Nth From the End With a Gap

```js
const assert = require('node:assert/strict');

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

function nthFromEnd(head, n) {
  let ahead = head;
  for (let step = 0; step < n; step += 1) {
    if (ahead === null) {
      return null; // fewer than n nodes
    }
    ahead = ahead.next;
  }
  let behind = head;
  while (ahead !== null) {
    ahead = ahead.next;
    behind = behind.next;
  }
  return behind.value;
}

assert.equal(nthFromEnd(buildChain([1, 2, 3, 4, 5]), 2), 4);
assert.equal(nthFromEnd(buildChain([1, 2, 3, 4, 5]), 5), 1);
assert.equal(nthFromEnd(buildChain([1, 2, 3, 4, 5]), 6), null);
assert.equal(nthFromEnd(null, 1), null);
assert.equal(nthFromEnd(buildChain([1, 2, 3, 4, 5]), 1), 5); // additional test: the last node
console.log('Solution 08: all tests passed');
```

**Approach:** Send `ahead` n nodes forward first. Now `behind` and `ahead` are n nodes apart, and moving both one step at a time keeps that distance. When `ahead` is `null` (one step past the last node), `behind` is n nodes before that position, which is the nth node from the end. If `ahead` becomes `null` during the head start, the list has fewer than n nodes.

**Dry run (`[1, 2, 3, 4, 5]`, `n = 2`):**

| Step | ahead | behind |
|---|---|---|
| after head start (2 moves) | 3 | 1 |
| move 1 | 4 | 2 |
| move 2 | 5 | 3 |
| move 3 | `null` | 4 |

Return `behind`'s value, 4.

**Time complexity:** O(n), where n is the number of nodes: one pass for `ahead`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n` equal to the length leaves `behind` on the head. `n` larger than the length returns `null` during the head start. An empty list returns `null` on the first step.

**Additional test:** `n = 1` returns the last value, 5 (asserted above).

### Solution 09: Sum Before the Middle

```js
const assert = require('node:assert/strict');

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

function sumBeforeMiddle(head) {
  let total = 0;
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    total += slow.value; // slow is about to leave this node, so it lies before the middle
    slow = slow.next;
    fast = fast.next.next;
  }
  return total;
}

assert.equal(sumBeforeMiddle(buildChain([1, 2, 3, 4, 5])), 3);
assert.equal(sumBeforeMiddle(buildChain([1, 2, 3, 4])), 3);
assert.equal(sumBeforeMiddle(buildChain([5])), 0);
assert.equal(sumBeforeMiddle(null), 0);
assert.equal(sumBeforeMiddle(buildChain([10, 20, 30, 40, 50, 60])), 60); // additional test: 10 + 20 + 30
console.log('Solution 09: all tests passed');
```

**Approach:** The slow pointer stops on the middle, so every node it steps off on the way is before the middle. Adding `slow.value` just before moving `slow` collects exactly those nodes, in the same pass that finds the middle. No second walk and no length count are needed.

**Dry run (`[1, 2, 3, 4, 5]`):**

| Step | slow | fast | total |
|---|---|---|---|
| start | 1 | 1 | 0 |
| pass 1 | 2 | 3 | 1 |
| pass 2 | 3 | 5 | 3 |
| test | | `fast.next` is `null` | stop, return 3 |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary. One total variable.

**Edge cases:** Empty and one-node lists never enter the loop, so `0`. For two nodes the loop runs once and returns the first value.

**Additional test:** `[10, 20, 30, 40, 50, 60]` gives `60` (asserted above).

### Solution 10: Split the Chain in Two

```js
const assert = require('node:assert/strict');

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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function splitChain(head) {
  if (head === null) {
    return [null, null];
  }
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  const secondHead = slow.next; // remember the rest before cutting
  slow.next = null;
  return [head, secondHead];
}

const [oddFirst, oddSecond] = splitChain(buildChain([1, 2, 3, 4, 5]));
assert.deepEqual([toArray(oddFirst), toArray(oddSecond)], [[1, 2, 3], [4, 5]]);
const [evenFirst, evenSecond] = splitChain(buildChain([1, 2, 3, 4]));
assert.deepEqual([toArray(evenFirst), toArray(evenSecond)], [[1, 2], [3, 4]]);
const [singleFirst, singleSecond] = splitChain(buildChain([9]));
assert.deepEqual([toArray(singleFirst), singleSecond], [[9], null]);
assert.deepEqual(splitChain(null), [null, null]);
const [pairFirst, pairSecond] = splitChain(buildChain([5, 6])); // additional test
assert.deepEqual([toArray(pairFirst), toArray(pairSecond)], [[5], [6]]);
console.log('Solution 10: all tests passed');
```

**Approach:** The loop from Problem 03 stops with `slow` on the last node of the first half. The node after it is the start of the second half. Save that node in `secondHead` first, then set `slow.next = null` to cut the chain. Doing it in the other order would lose the second half. No nodes are created, only one arrow is changed.

**Dry run (`[1, 2, 3, 4, 5]`):**

| Step | slow | fast | action |
|---|---|---|---|
| start | 1 | 1 | `fast.next.next` exists |
| pass 1 | 2 | 3 | `fast.next.next` exists |
| pass 2 | 3 | 5 | `fast.next` is `null`, stop |
| cut | 3 | | `secondHead` = 4, `3.next = null` |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list returns `[null, null]`. One node: the loop does not run, `slow.next` is `null`, so the second head is `null`. Two nodes split into one and one.

**Additional test:** `[5, 6]` splits into `[5]` and `[6]` (asserted above).

### Solution 11: Fix the Crashing Detector

```js
const assert = require('node:assert/strict');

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

function brokenDetect(head) {
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast !== null) { // wrong order
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      return true;
    }
  }
  return false;
}

function detectLoopSafely(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) { // check the node first, then its next
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      return true;
    }
  }
  return false;
}

assert.equal(detectLoopSafely(buildChain([1, 2])), false);
assert.equal(detectLoopSafely(buildChain([1, 2, 3], 0)), true);
assert.equal(detectLoopSafely(null), false);
assert.equal(detectLoopSafely(buildChain([1, 2, 3, 4, 5])), false);
assert.throws(() => brokenDetect(buildChain([1, 2])), TypeError); // additional test: the bug is real
assert.throws(() => brokenDetect(null), TypeError);
console.log('Solution 11: all tests passed');
```

**Approach:** The condition `fast.next !== null && fast !== null` evaluates its left side first. When `fast` is `null`, reading `fast.next` throws. The hare becomes `null` on every list whose length is even (and on the empty list). Swapping the two checks makes `&&` stop at `fast !== null` when `fast` is `null`, so `fast.next` is never read from `null`. Odd-length lists hid the bug because `fast` stops on the last node, not on `null`.

**Dry run (`[1, 2]`):**

| Step | slow | fast | broken test | fixed test |
|---|---|---|---|---|
| start | 1 | 1 | `1.next !== null` true, `fast !== null` true | true |
| after round 1 | 2 | `null` | reads `null.next`: **TypeError** | `fast !== null` false: stop, return `false` |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list: the fixed test stops at once. One node: `fast.next` is `null`, so `false`. A self-pointing node meets in round 1.

**Additional test:** the broken version really throws a `TypeError` on `[1, 2]` and on `null` (asserted above).

### Solution 12: Fix the Value Trap

```js
const assert = require('node:assert/strict');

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

function brokenByValue(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow.value === fast.value) {
      return true;
    }
  }
  return false;
}

function hasLoopByNodes(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) { // the same node, not equal values
      return true;
    }
  }
  return false;
}

assert.equal(hasLoopByNodes(buildChain([4, 4, 4, 4])), false);
assert.equal(hasLoopByNodes(buildChain([1, 2])), false);
assert.equal(hasLoopByNodes(buildChain([4, 5, 4, 5], 0)), true);
assert.equal(hasLoopByNodes(null), false);
assert.equal(brokenByValue(buildChain([4, 4, 4, 4])), true); // additional test: the wrong answer
assert.throws(() => brokenByValue(buildChain([1, 2])), TypeError);
console.log('Solution 12: all tests passed');
```

**Approach:** A loop means the pointers stand on the same **node**. Two different nodes can hold the same number, so comparing `slow.value` with `fast.value` can say "loop" when there is none. It can also crash: when the hare has just become `null`, `fast.value` reads a property of `null`. Comparing `slow === fast` fixes both, because `===` on objects asks whether they are one and the same object, and `null === null` is allowed.

**Dry run (`[4, 4, 4, 4]`, no loop):**

| Step | slow (node) | fast (node) | value test | node test |
|---|---|---|---|---|
| start | 1st | 1st | | |
| after round 1 | 2nd | 3rd | 4 === 4, wrongly `true` | different nodes, continue |
| after round 2 | 3rd | `null` | | `fast` is `null`, loop stops, `false` |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Lists of equal values are the trap. Lists of length 2 or 4 make the hare `null`. Empty list returns `false`.

**Additional test:** the broken version returns `true` for `[4, 4, 4, 4]` and throws on `[1, 2]` (asserted above).

### Solution 13: Does the Jump Array Loop

```js
const assert = require('node:assert/strict');

function jumpsLoop(jumps) {
  if (jumps.length === 0) {
    return false;
  }
  let slow = 0;
  let fast = 0;
  // fast needs two safe jumps: from itself and from the cell it lands on.
  while (fast !== -1 && jumps[fast] !== -1) {
    slow = jumps[slow];
    fast = jumps[jumps[fast]];
    if (slow === fast) {
      return true;
    }
  }
  return false;
}

assert.equal(jumpsLoop([1, 2, 3, -1]), false);
assert.equal(jumpsLoop([1, 2, 3, 1]), true);
assert.equal(jumpsLoop([-1]), false);
assert.equal(jumpsLoop([]), false);
assert.equal(jumpsLoop([0]), true); // additional test: a cell that jumps to itself
assert.equal(jumpsLoop([2, 0, -1]), false); // cell 1 is a dead end that is never visited
console.log('Solution 13: all tests passed');
```

**Approach:** `jumps[i]` is the `next` arrow of cell `i`, and `-1` is `null`. The cells are the nodes. The slow pointer jumps once per round and the fast pointer twice. The loop condition checks that the hare can make both jumps: it is not on `-1`, and the cell it stands on does not send it to `-1`. Meeting on the same cell proves a loop. If the hare reaches `-1` first, the walk ends.

**Dry run (`[1, 2, 3, 1]`):**

| Step | slow | fast | same cell? |
|---|---|---|---|
| start | 0 | 0 | not tested |
| round 1 | 1 | 2 | no |
| round 2 | 2 | 1 | no |
| round 3 | 3 | 3 | yes, `true` |

**Time complexity:** O(n), where n is the number of cells.

**Space complexity:** O(1) auxiliary. The input array is only read.

**Edge cases:** An empty array has no cell 0, so `false` before any indexing. `[-1]` stops at once. `[0]` meets in round 1. A loop that cell 0 never reaches is ignored because only the walk from cell 0 matters.

**Additional test:** `[0]` gives `true` and `[2, 0, -1]` gives `false` (asserted above).

### Solution 14: Balanced Halves

```js
const assert = require('node:assert/strict');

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

function halvesBalanced(head) {
  let frontSum = 0;
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    frontSum += slow.value;
    slow = slow.next;
    fast = fast.next.next;
  }
  if (fast !== null) {
    slow = slow.next; // odd length: fast is on the last node, so slow is on the middle; skip it
  }
  let backSum = 0;
  while (slow !== null) {
    backSum += slow.value;
    slow = slow.next;
  }
  return frontSum === backSum;
}

assert.equal(halvesBalanced(buildChain([1, 2, 3, 2, 1])), true);
assert.equal(halvesBalanced(buildChain([2, 3, 1, 4])), true);
assert.equal(halvesBalanced(buildChain([1, 2, 3])), false);
assert.equal(halvesBalanced(null), true);
assert.equal(halvesBalanced(buildChain([9])), true);
assert.equal(halvesBalanced(buildChain([5, 6])), false); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** While the slow pointer walks to the middle it adds every node it leaves, which is the first half. When the loop ends the hare tells the parity: if `fast` is on a node (the last one) the length is odd and `slow` is on the middle node, which belongs to neither half, so step over it. If `fast` is `null` the length is even and `slow` is already on the first node of the second half. Then add everything from `slow` to the end and compare.

**Dry run (`[1, 2, 3, 2, 1]`):**

| Step | slow | fast | frontSum |
|---|---|---|---|
| start | 1st (1) | 1st | 0 |
| pass 1 | 2nd (2) | 3rd | 1 |
| pass 2 | 3rd (3) | 5th | 3 |
| after loop | `fast` is on a node, so skip: slow = 4th (2) | | 3 |

Back sum: 2 + 1 = 3, equal to `frontSum`, so `true`.

**Time complexity:** O(n), where n is the number of nodes: the hare walks n nodes and the second sum walks about n / 2.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list: both sums 0, `true`. One node: `fast` is on it, so the middle is skipped, the back sum is 0, `true`. Two nodes compare the two values.

**Additional test:** `[5, 6]` gives `false` (asserted above).

### Solution 15: Take the Middle Pair

```js
const assert = require('node:assert/strict');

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

function middlePair(head) {
  if (head === null) {
    return [];
  }
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  if (fast.next !== null) {
    return [slow.value, slow.next.value]; // even length: two middles
  }
  return [slow.value]; // odd length: one middle
}

assert.deepEqual(middlePair(buildChain([1, 2, 3, 4])), [2, 3]);
assert.deepEqual(middlePair(buildChain([1, 2, 3, 4, 5])), [3]);
assert.deepEqual(middlePair(buildChain([])), []);
assert.deepEqual(middlePair(buildChain([8])), [8]);
assert.deepEqual(middlePair(buildChain([5, 6])), [5, 6]); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** The first-middle loop leaves `slow` on the first middle. For an even length the hare stops on the second-to-last node, so it still has a `next` (the last node); for an odd length the hare stops on the last node, whose `next` is `null`. That one test separates the two cases. In the even case the second middle is `slow.next`.

**Dry run (`[1, 2, 3, 4]`):**

| Step | slow | fast | `fast.next` | `fast.next.next` |
|---|---|---|---|---|
| start | 1 | 1 | 2 | 3 |
| after pass 1 | 2 | 3 | 4 | `null` |

The loop stops. `fast.next` is not `null`, so return `[2, 3]`.

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary (the returned array has at most two elements).

**Edge cases:** Empty list returns `[]` before the loop. One node returns `[value]`. Two nodes: the loop does not run and `fast.next` exists, so both values are returned.

**Additional test:** `[5, 6]` gives `[5, 6]` (asserted above).

### Solution 16: Delete the Middle Node

```js
const assert = require('node:assert/strict');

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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function deleteMiddle(head) {
  if (head === null || head.next === null) {
    return null; // nothing left after removing the only node
  }
  let before = null;
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    before = slow; // the node slow is about to leave
    slow = slow.next;
    fast = fast.next.next;
  }
  before.next = slow.next; // bypass the middle
  return head;
}

assert.deepEqual(toArray(deleteMiddle(buildChain([1, 2, 3, 4, 5]))), [1, 2, 4, 5]);
assert.deepEqual(toArray(deleteMiddle(buildChain([1, 2, 3, 4]))), [1, 2, 4]);
assert.equal(deleteMiddle(buildChain([7])), null);
assert.equal(deleteMiddle(null), null);
assert.deepEqual(toArray(deleteMiddle(buildChain([5, 6]))), [5]); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** The loop finds the middle exactly as in Problem 02, but it also remembers the node that `slow` stood on just before each move. When the loop ends, `before` is the node right before the middle. Setting `before.next = slow.next` makes the list skip the middle. The head never changes, because the head can only be the middle in lists of length 1, which are handled first.

**Dry run (`[1, 2, 3, 4, 5]`):**

| Step | before | slow | fast |
|---|---|---|---|
| start | `null` | 1 | 1 |
| pass 1 | 1 | 2 | 3 |
| pass 2 | 2 | 3 | 5 |
| stop | 2 | 3 | `fast.next` is `null` |

`2.next = 3.next` (which is 4), so the list is `1 → 2 → 4 → 5`.

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-node lists return `null` before the loop, which also guarantees `before` is not `null` later. Two nodes: the loop runs once, `before` is the head, and the second node is removed.

**Additional test:** `[5, 6]` becomes `[5]` (asserted above).

### Solution 17: Digit Square Step

```js
const assert = require('node:assert/strict');

function nextDigitSquare(number) {
  let total = 0;
  let rest = number;
  while (rest > 0) {
    const digit = rest % 10;
    total += digit * digit;
    rest = Math.floor(rest / 10);
  }
  return total;
}

function digitSquareChain(start, count) {
  const chain = [start];
  for (let step = 1; step < count; step += 1) {
    chain.push(nextDigitSquare(chain[chain.length - 1]));
  }
  return chain;
}

assert.deepEqual(digitSquareChain(19, 5), [19, 82, 68, 100, 1]);
assert.deepEqual(digitSquareChain(2, 4), [2, 4, 16, 37]);
assert.deepEqual(digitSquareChain(7, 1), [7]);
assert.deepEqual(digitSquareChain(1, 3), [1, 1, 1]); // 1 maps to itself
assert.deepEqual(digitSquareChain(4, 9), [4, 16, 37, 58, 89, 145, 42, 20, 4]); // additional test: a loop of 8
console.log('Solution 17: all tests passed');
```

**Approach:** The rule "sum of the squares of the digits" gives every number exactly one next number, so the numbers form an implicit list. The helper peels the last digit with `% 10`, squares and adds it, then drops that digit with `Math.floor(rest / 10)`. The chain starts with the start value and adds `count - 1` more.

**Dry run (`digitSquareChain(19, 5)`):**

| Step | last value | digits | next value |
|---|---|---|---|
| 1 | 19 | 1, 9 | 1 + 81 = 82 |
| 2 | 82 | 8, 2 | 64 + 4 = 68 |
| 3 | 68 | 6, 8 | 36 + 64 = 100 |
| 4 | 100 | 1, 0, 0 | 1 |

**Time complexity:** O(count × d), where d is the number of digits of the values (at most 7 here), so effectively O(count).

**Space complexity:** O(count) for the returned array; O(1) auxiliary besides it.

**Edge cases:** `count = 1` skips the loop. `start = 1` stays at 1 forever. Values never grow large: after the first step a number is at most `81 × digits`.

**Additional test:** `digitSquareChain(4, 9)` shows the 8-number loop coming back to 4 (asserted above).

### Solution 18: Happy Number Check

```js
const assert = require('node:assert/strict');

function nextDigitSquare(number) {
  let total = 0;
  let rest = number;
  while (rest > 0) {
    const digit = rest % 10;
    total += digit * digit;
    rest = Math.floor(rest / 10);
  }
  return total;
}

function isHappyByPointers(number) {
  let slow = number;
  let fast = number;
  do {
    slow = nextDigitSquare(slow);
    fast = nextDigitSquare(nextDigitSquare(fast));
  } while (slow !== fast);
  return slow === 1;
}

assert.equal(isHappyByPointers(19), true);
assert.equal(isHappyByPointers(2), false);
assert.equal(isHappyByPointers(1), true);
assert.equal(isHappyByPointers(7), true);
assert.equal(isHappyByPointers(4), false);
const happyUpTo100 = [];
for (let number = 1; number <= 100; number += 1) {
  if (isHappyByPointers(number)) {
    happyUpTo100.push(number); // additional test
  }
}
assert.deepEqual(happyUpTo100, [1, 7, 10, 13, 19, 23, 28, 31, 32, 44, 49, 68, 70, 79, 82, 86, 91, 94, 97, 100]);
console.log('Solution 18: all tests passed');
```

**Approach:** The sequence is a list with a rule for `next`. Numbers stay small, so the sequence must repeat, which means it ends in a loop and the runners must meet. If the loop is the one-number loop `1 → 1`, the number is happy. Any other loop does not contain 1. So after the meeting, `slow === 1` decides the answer. `do...while` is used because both pointers start on the same number and we must move before comparing.

**Dry run (`isHappyByPointers(2)`):**

| Round | slow | fast |
|---|---|---|
| start | 2 | 2 |
| 1 | 4 | 16 |
| 2 | 16 | 58 |
| 3 | 37 | 145 |
| 4 | 58 | 20 |
| 5 | 89 | 16 |
| 6 | 145 | 145 |

They meet on 145, which is not 1, so the answer is `false`.

**Time complexity:** O(log n) per rule application times the number of rounds. After the first step every value is at most 81 times the number of digits, so the number of rounds is bounded by a small constant and the cost is about O(number of digits).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `1` is happy: round 1 gives (1, 1) and they meet on 1. Numbers like 4 start inside the unhappy loop.

**Additional test:** the 20 happy numbers up to 100 are checked (asserted above).

### Solution 19: Trace the Chase

```js
const assert = require('node:assert/strict');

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

function traceChase(head) {
  const rows = [];
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    const fastText = fast === null ? 'null' : fast.value;
    rows.push(`slow=${slow.value} fast=${fastText}`);
    if (slow === fast) {
      return rows;
    }
  }
  return rows;
}

assert.deepEqual(traceChase(buildChain([1, 2, 3, 4, 5], 2)), ['slow=2 fast=3', 'slow=3 fast=5', 'slow=4 fast=4']);
assert.deepEqual(traceChase(buildChain([1, 2, 3, 4])), ['slow=2 fast=3', 'slow=3 fast=null']);
assert.deepEqual(traceChase(buildChain([1, 2, 3])), ['slow=2 fast=3']);
assert.deepEqual(traceChase(null), []);
assert.deepEqual(traceChase(buildChain([7], 0)), ['slow=7 fast=7']); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** This is the loop detector with an array that collects one line per round. The line is written after both pointers have moved, because that is the state a dry-run table records. `fast` can be `null` after a move on even-length lists, so its text is chosen first. `slow` is never `null` after a move inside the loop, because the hare is always at least as far along. Returning at a meeting stops the trace where the pointers coincide.

**Dry run (`[1, 2, 3, 4]`, no loop):**

| Step | slow | fast | text recorded | continue? |
|---|---|---|---|---|
| start | 1 | 1 | | yes |
| round 1 | 2 | 3 | `slow=2 fast=3` | yes (3 has a next) |
| round 2 | 3 | `null` | `slow=3 fast=null` | no |

**Time complexity:** O(n), where n is the number of nodes (about n / 2 rounds, or `a + L` with a loop).

**Space complexity:** O(r) for the returned strings, where r is the number of rounds; O(1) auxiliary besides it.

**Edge cases:** Empty list returns `[]`. A self-pointing node gives one row. A list of two nodes ends with `fast=null`.

**Additional test:** `buildChain([7], 0)` gives `['slow=7 fast=7']` (asserted above).

### Solution 20: Where the Runners Meet

```js
const assert = require('node:assert/strict');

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

function meetingValue(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      return slow.value;
    }
  }
  return null;
}

assert.equal(meetingValue(buildChain([1, 2, 3, 4, 5], 2)), 4);
assert.equal(meetingValue(buildChain([10, 20, 30, 40, 50, 60, 70], 2)), 60);
assert.equal(meetingValue(buildChain([1, 2, 3])), null);
assert.equal(meetingValue(null), null);
assert.equal(meetingValue(buildChain([8, 9], 0)), 8); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** The loop detector already stands on the meeting node at the moment it finds a loop, so it returns that node's value instead of `true`. The meeting node is somewhere inside the loop, not necessarily at its start: by the time the tortoise reaches the loop's first node, the hare is already some way around. Phase two (Problem 22) uses the meeting node to find the real start.

**Dry run (`[10, 20, 30, 40, 50, 60, 70]`, 70 points back to 30):**

| Step | slow | fast |
|---|---|---|
| start | 10 | 10 |
| round 1 | 20 | 30 |
| round 2 | 30 | 50 |
| round 3 | 40 | 70 |
| round 4 | 50 | 40 |
| round 5 | 60 | 60 |

They meet on 60, which is 3 nodes past the loop's start at 30.

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list or a list that ends returns `null`. For `[8, 9]` pointing back to index 0: round 1 gives slow 9, fast 8; round 2 gives slow 8, fast 8, so they meet on 8.

**Additional test:** `buildChain([8, 9], 0)` returns `8` (asserted above).

### Solution 21: Ring, Lasso or Rope

```js
const assert = require('node:assert/strict');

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

function classifyChain(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      return slow === head ? 'ring' : 'lasso';
    }
  }
  return 'rope';
}

assert.equal(classifyChain(buildChain([1, 2, 3])), 'rope');
assert.equal(classifyChain(buildChain([1, 2, 3], 0)), 'ring');
assert.equal(classifyChain(buildChain([1, 2, 3, 4], 2)), 'lasso');
assert.equal(classifyChain(null), 'rope');
for (let length = 1; length <= 8; length += 1) { // additional test: every ring and lasso up to 8 nodes
  const values = Array.from({ length }, (unused, index) => index);
  assert.equal(classifyChain(buildChain(values, 0)), 'ring');
  for (let cycleTo = 1; cycleTo < length; cycleTo += 1) {
    assert.equal(classifyChain(buildChain(values, cycleTo)), 'lasso');
  }
}
console.log('Solution 21: all tests passed');
```

**Approach:** If the hare falls off the end the chain is a rope. Otherwise the runners meet inside the loop. In the lesson's notation they meet after the tortoise has walked `a + b` steps, with `a + b = k·L`. In a ring the head is the loop's first node, so `a = 0` and then `b = k·L` means the meeting node is the loop start again: the head. In a lasso the head has no arrow pointing at it, so the runners can never stand on it. So "met on the head" means ring, and any other meeting node means lasso.

**Dry run (`[1, 2, 3, 4]` with 4 pointing back to index 2, a lasso):**

| Step | slow | fast | same node? |
|---|---|---|---|
| start | 1 | 1 | not tested |
| round 1 | 2 | 3 | no |
| round 2 | 3 | 3 | yes; is it the head (1)? No: `'lasso'` |

For the ring `[1, 2, 3]` the pointers go (2, 3), (3, 2), (1, 1) and meet on the head.

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list is a rope. One node pointing at itself: meets on the head in round 1, a ring. One node ending in `null` is a rope.

**Additional test:** all rings and lassos up to 8 nodes are classified correctly (asserted above).

### Solution 22: Where the Loop Begins

```js
const assert = require('node:assert/strict');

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

function nodeAt(head, index) {
  let node = head;
  for (let step = 0; step < index; step += 1) {
    node = node.next;
  }
  return node;
}

function loopStartNode(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      let fromHead = head;
      let fromMeeting = slow;
      while (fromHead !== fromMeeting) {
        fromHead = fromHead.next;
        fromMeeting = fromMeeting.next;
      }
      return fromHead;
    }
  }
  return null;
}

const first = buildChain([1, 2, 3, 4, 5], 2);
assert.equal(loopStartNode(first), nodeAt(first, 2));
const ring = buildChain([1, 2, 3], 0);
assert.equal(loopStartNode(ring), ring);
assert.equal(loopStartNode(buildChain([1, 2, 3])), null);
assert.equal(loopStartNode(null), null);
const long = buildChain([1, 2, 3, 4, 5, 6, 7], 2); // additional test: meeting node is not the start
assert.equal(loopStartNode(long).value, 3);
console.log('Solution 22: all tests passed');
```

**Approach:** Let `a` be the steps from the head to the loop's first node, `b` the steps from there to the meeting node, and `L` the loop length. At the meeting the tortoise has walked `a + b` and the hare `2(a + b)`, so the hare did whole extra laps: `a + b = k·L`, which gives `a = (k - 1)·L + (L - b)`. A pointer on the meeting node that walks `a` steps goes `L - b` steps to the loop's first node and then `k - 1` full laps, ending on that node. A pointer from the head also needs `a` steps to get there. They arrive together, so walking both one step at a time until they are equal finds the node.

**Dry run (`[1..7]`, 7 points back to node 3):** phase one meets on 6. Phase two:

| Step | fromHead | fromMeeting |
|---|---|---|
| start | 1 | 6 |
| step 1 | 2 | 7 |
| step 2 | 3 | 3 |

They are the same node, so the loop starts at 3.

**Time complexity:** O(n), where n is the number of nodes: phase one at most `a + L` rounds, phase two `a` steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No loop returns `null`. A ring returns the head (phase two takes 0 steps because the runners met on the head). The meeting node and the start are often different nodes.

**Additional test:** `[1..7]` looping to index 2 gives the node holding 3 (asserted above).

### Solution 23: Cut the Nth From the Back

```js
const assert = require('node:assert/strict');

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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function removeNthFromBack(head, n) {
  const dummy = new ListNode(null, head);
  let ahead = dummy;
  let behind = dummy;
  for (let step = 0; step < n; step += 1) {
    ahead = ahead.next;
  }
  while (ahead.next !== null) {
    ahead = ahead.next;
    behind = behind.next;
  }
  behind.next = behind.next.next; // behind is the node just before the target
  return dummy.next;
}

assert.deepEqual(toArray(removeNthFromBack(buildChain([1, 2, 3, 4, 5]), 2)), [1, 2, 3, 5]);
assert.deepEqual(toArray(removeNthFromBack(buildChain([1, 2, 3, 4, 5]), 5)), [2, 3, 4, 5]);
assert.equal(removeNthFromBack(buildChain([1]), 1), null);
assert.deepEqual(toArray(removeNthFromBack(buildChain([1, 2, 3, 4, 5]), 1)), [1, 2, 3, 4]); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** Both pointers start on a dummy node in front of the head. `ahead` takes n steps, so it is n nodes in front. Then both move together until `ahead` is on the last node (`ahead.next` is `null`). At that moment `behind` is n nodes behind the last node, which makes it the node **before** the nth from the end. Deleting after it is one line. The dummy makes deleting the head the same as any other deletion, and `dummy.next` is the new head.

**Dry run (`[1, 2, 3, 4, 5]`, `n = 2`):**

| Step | ahead | behind |
|---|---|---|
| start | dummy | dummy |
| after head start | 2 | dummy |
| move 1 | 3 | 1 |
| move 2 | 4 | 2 |
| move 3 | 5 | 3 |

`ahead.next` is `null`, so stop. `3.next = 4.next` (5), giving `1, 2, 3, 5`.

**Time complexity:** O(n), where n is the number of nodes: one pass.

**Space complexity:** O(1) auxiliary (the dummy is one extra node).

**Edge cases:** `n` equal to the length leaves `behind` on the dummy, so the head is removed. A one-node list with `n = 1` gives an empty list (`dummy.next` becomes `null`). `n = 1` removes the last node.

**Additional test:** `n = 1` on five nodes gives `[1, 2, 3, 4]` (asserted above).

### Solution 24: Palindromic Playlist

```js
const assert = require('node:assert/strict');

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

function isPalindromeChain(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  let previous = null; // reverse from the middle to the end
  let current = slow;
  while (current !== null) {
    const rest = current.next;
    current.next = previous;
    previous = current;
    current = rest;
  }
  let front = head;
  let back = previous;
  while (back !== null) {
    if (front.value !== back.value) {
      return false;
    }
    front = front.next;
    back = back.next;
  }
  return true;
}

assert.equal(isPalindromeChain(buildChain([1, 2, 3, 2, 1])), true);
assert.equal(isPalindromeChain(buildChain([1, 2, 2, 1])), true);
assert.equal(isPalindromeChain(buildChain([1, 2, 3])), false);
assert.equal(isPalindromeChain(null), true);
assert.equal(isPalindromeChain(buildChain([5])), true);
assert.equal(isPalindromeChain(buildChain([1, 2, 3, 4, 2, 1])), false); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** A palindrome's second half, read backwards, equals its first half. A list cannot be read backwards, but its second half can be **reversed in place**. The slow pointer stops on the middle (the second middle for even lengths), so reversing from there turns the back half around. Then one pointer from the head and one from the reversed half walk forward together comparing values. The reversed half is never longer than the first half plus the middle, so the comparison stops when the back pointer ends.

**Dry run (`[1, 2, 3, 2, 1]`):** `slow` stops on 3. Reversing from 3 gives `1 → 2 → 3` (the last two nodes now come first, and 3 is the last of this chain).

| Step | front | back | equal? |
|---|---|---|---|
| 1 | 1 | 1 | yes |
| 2 | 2 | 2 | yes |
| 3 | 3 | 3 | yes |
| end | `null` | `null` | return `true` |

**Time complexity:** O(n), where n is the number of nodes: the middle search, the reversal and the comparison are each one pass.

**Space complexity:** O(1) auxiliary. No array of values.

**Edge cases:** Empty list: the reversal does nothing and `back` is `null`, so `true`. One node: compared with itself. The list is left changed after the call, as the problem allows.

**Additional test:** `[1, 2, 3, 4, 2, 1]` gives `false` (asserted above).

### Solution 25: Lead-in Before the Loop

```js
const assert = require('node:assert/strict');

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

function loopShape(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      let loopLength = 1;
      for (let walker = slow.next; walker !== slow; walker = walker.next) {
        loopLength += 1;
      }
      let fromHead = head;
      let fromMeeting = slow;
      let leadIn = 0;
      while (fromHead !== fromMeeting) {
        fromHead = fromHead.next;
        fromMeeting = fromMeeting.next;
        leadIn += 1;
      }
      return { leadIn, loopLength };
    }
  }
  return null;
}

assert.deepEqual(loopShape(buildChain([1, 2, 3, 4, 5], 2)), { leadIn: 2, loopLength: 3 });
assert.deepEqual(loopShape(buildChain([7], 0)), { leadIn: 0, loopLength: 1 });
assert.equal(loopShape(buildChain([1, 2, 3])), null);
assert.equal(loopShape(null), null);
assert.deepEqual(loopShape(buildChain([1, 2, 3, 4, 5, 6, 7, 8], 5)), { leadIn: 5, loopLength: 3 }); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** After the runners meet, two separate walks give the two numbers. One lap from the meeting node counts the loop nodes. Phase two, with one pointer from the head and one from the meeting node moving together, takes exactly `a` steps, which is the lead-in, so counting those steps gives `leadIn`. Both walks use only pointers and counters.

**Dry run (`[1, 2, 3, 4, 5]`, 5 points back to node 3):** the runners meet on 4.

| Step | walker | loopLength |
|---|---|---|
| lap start | 5 | 1 |
| lap step 1 | 3 | 2 |
| lap step 2 | 4 | 3 |

| Phase two | fromHead | fromMeeting | leadIn |
|---|---|---|---|
| start | 1 | 4 | 0 |
| step 1 | 2 | 5 | 1 |
| step 2 | 3 | 3 | 2 |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No loop returns `null`. A ring has lead-in 0. A one-node ring has `loopLength` 1. The number of distinct nodes is `leadIn + loopLength`.

**Additional test:** an 8-node list looping back to index 5 gives `{ leadIn: 5, loopLength: 3 }` (asserted above).

### Solution 26: Cut the Loop

```js
const assert = require('node:assert/strict');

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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function cutLoop(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      let loopStart = head;
      let fromMeeting = slow;
      while (loopStart !== fromMeeting) {
        loopStart = loopStart.next;
        fromMeeting = fromMeeting.next;
      }
      let last = loopStart;
      while (last.next !== loopStart) {
        last = last.next; // walk round the loop until the next node is the loop start
      }
      last.next = null;
      return head;
    }
  }
  return head;
}

assert.deepEqual(toArray(cutLoop(buildChain([1, 2, 3, 4, 5], 2))), [1, 2, 3, 4, 5]);
assert.deepEqual(toArray(cutLoop(buildChain([1, 2, 3], 0))), [1, 2, 3]);
assert.deepEqual(toArray(cutLoop(buildChain([1, 2, 3]))), [1, 2, 3]);
assert.equal(cutLoop(null), null);
assert.deepEqual(toArray(cutLoop(buildChain([7], 0))), [7]); // additional test: one node pointing at itself
console.log('Solution 26: all tests passed');
```

**Approach:** Finding the loop's first node is Problem 22. The arrow that creates the loop belongs to the one node whose `next` is that first node, so walk around the loop from the first node until the following node is the first node again, and set that node's `next` to `null`. `toArray` in the tests would never finish on a list that still looped, so each test also proves the repair.

**Dry run (`[1, 2, 3, 4, 5]`, 5 points back to 3):** the runners meet on 4. Phase two gives `loopStart` = 3. Then:

| Step | last | `last.next` | is it the loop start (3)? |
|---|---|---|---|
| start | 3 | 4 | no |
| step 1 | 4 | 5 | no |
| step 2 | 5 | 3 | yes: set `5.next = null` |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No loop: the function returns the head untouched. A one-node ring: `last = loopStart` and `last.next` is already the loop start, so it is cut at once. In a ring the head is the loop start, and the last node of the loop is the original last node.

**Additional test:** the one-node ring `[7]` becomes the single-node list `[7]` (asserted above).

### Solution 27: Median of a Sorted Chain

```js
const assert = require('node:assert/strict');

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

function chainMedian(head) {
  if (head === null) {
    return null;
  }
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  if (fast.next !== null) {
    return (slow.value + slow.next.value) / 2; // even length: average of the two middles
  }
  return slow.value;
}

assert.equal(chainMedian(buildChain([1, 3, 5])), 3);
assert.equal(chainMedian(buildChain([1, 2, 3, 4])), 2.5);
assert.equal(chainMedian(buildChain([])), null);
assert.equal(chainMedian(buildChain([7])), 7);
assert.equal(chainMedian(buildChain([10, 20])), 15); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** In a sorted list the median sits at the middle position, so the middle-finding walk locates it without counting. With the first-middle guard, `slow` stops on the first middle. If `fast.next` still exists the length is even, so the median is the average of `slow` and the node after it. Otherwise `slow` is the single middle.

**Dry run (`[1, 2, 3, 4]`):**

| Step | slow | fast | `fast.next` | `fast.next.next` |
|---|---|---|---|---|
| start | 1 | 1 | 2 | 3 |
| after pass 1 | 2 | 3 | 4 | `null` |

The loop stops; `fast.next` exists, so the answer is `(2 + 3) / 2 = 2.5`.

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list gives `null`. One node gives its value. Two nodes give their average. The average of two integers can be a fraction, which JavaScript numbers support.

**Additional test:** `[10, 20]` gives `15` (asserted above).

### Solution 28: Set Against Pointers

```js
const assert = require('node:assert/strict');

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

function compareDetectors(head) {
  const seen = new Set();
  let setAnswer = false;
  for (let node = head; node !== null; node = node.next) {
    if (seen.has(node)) {
      setAnswer = true;
      break;
    }
    seen.add(node);
  }

  let slow = head;
  let fast = head;
  let pointerMoves = 0;
  let pointerAnswer = false;
  while (fast !== null && fast.next !== null) {
    slow = slow.next; // 1 arrow followed
    fast = fast.next.next; // 2 arrows followed
    pointerMoves += 3;
    if (slow === fast) {
      pointerAnswer = true;
      break;
    }
  }
  return { setAnswer, pointerAnswer, setPeakSize: seen.size, pointerMoves };
}

assert.deepEqual(compareDetectors(buildChain([1, 2, 3, 4, 5], 2)), {
  setAnswer: true, pointerAnswer: true, setPeakSize: 5, pointerMoves: 9,
});
assert.deepEqual(compareDetectors(buildChain([1, 2, 3, 4])), {
  setAnswer: false, pointerAnswer: false, setPeakSize: 4, pointerMoves: 6,
});
assert.deepEqual(compareDetectors(null), { setAnswer: false, pointerAnswer: false, setPeakSize: 0, pointerMoves: 0 });
assert.deepEqual(compareDetectors(buildChain([7], 0)), { setAnswer: true, pointerAnswer: true, setPeakSize: 1, pointerMoves: 3 });
const bigRing = Array.from({ length: 100 }, (unused, index) => index); // additional test
const report = compareDetectors(buildChain(bigRing, 0));
assert.equal(report.setPeakSize, 100); // the set stores every node
assert.equal(report.pointerAnswer, report.setAnswer);
assert.ok(report.pointerMoves <= 300); // at most 100 rounds of 3 moves
console.log('Solution 28: all tests passed');
```

**Approach:** The Set detector walks one node at a time and remembers every node, so its memory grows with the number of distinct nodes. The pointer detector remembers two nodes, but follows about three arrows per round. Both give the same answer. The code runs them one after the other on the same list so that the numbers can be compared: memory in `setPeakSize`, work in `pointerMoves`.

**Dry run (`[1, 2, 3, 4, 5]`, 5 points back to 3; the Set detector first):**

| Step | node | already in set? | set size after |
|---|---|---|---|
| 1 | 1 | no | 1 |
| 2 | 2 | no | 2 |
| 3 | 3 | no | 3 |
| 4 | 4 | no | 4 |
| 5 | 5 | no | 5 |
| 6 | 3 | **yes**, answer `true` | 5 |

The pointer detector takes 3 rounds (slow 2, 3, 4; fast 3, 5, 4) at 3 arrows each, so `pointerMoves` is 9.

**Time complexity:** O(n), where n is the number of nodes, for both detectors.

**Space complexity:** O(n) auxiliary for the Set detector (`setPeakSize` nodes); O(1) for the pointer detector. This function uses both, so it is O(n) overall.

**Edge cases:** Empty list: nothing stored, no moves. A one-node ring: the set stores 1 node and the pointers take 3 moves. A list that ends has `setPeakSize` equal to the length.

**Additional test:** a ring of 100 nodes stores 100 nodes in the set but needs at most 300 pointer moves (asserted above).

### Solution 29: Stations Visited Before Repeating

```js
const assert = require('node:assert/strict');

function stationsVisited(dest, start) {
  let slow = dest[start]; // both pointers start one step in, so we can compare before the loop
  let fast = dest[dest[start]];
  while (slow !== fast) {
    slow = dest[slow];
    fast = dest[dest[fast]];
  }
  let loopLength = 1;
  for (let walker = dest[slow]; walker !== slow; walker = dest[walker]) {
    loopLength += 1;
  }
  let fromStart = start;
  let fromMeeting = slow;
  let leadIn = 0;
  while (fromStart !== fromMeeting) {
    fromStart = dest[fromStart];
    fromMeeting = dest[fromMeeting];
    leadIn += 1;
  }
  return leadIn + loopLength;
}

assert.equal(stationsVisited([1, 2, 3, 1], 0), 4);
assert.equal(stationsVisited([1, 0, 3, 2], 0), 2);
assert.equal(stationsVisited([0], 0), 1);
assert.equal(stationsVisited([1, 2, 0, 0], 3), 4); // additional test: start outside the loop
assert.equal(stationsVisited([1, 2, 0, 0], 1), 3);
console.log('Solution 29: all tests passed');
```

**Approach:** Every station has exactly one destination and there is no "stop", so the walk must end in a loop. The stations seen are the lead-in (before the loop) plus the loop. Starting `slow` and `fast` one step in lets us test `slow !== fast` in the loop condition, because they start on different values unless the cycle is tiny. A lap from the meeting station gives the loop length; phase two gives the lead-in.

**Dry run (`dest = [1, 2, 3, 1]`, `start = 0`):**

| Step | slow | fast | note |
|---|---|---|---|
| start | 1 | 2 | `dest[0] = 1`, `dest[1] = 2` |
| round 1 | 2 | 1 | fast: `dest[dest[2]]` = `dest[3]` = 1 |
| round 2 | 3 | 3 | meet on station 3 |

Loop length: from 3 the walker visits 1, 2, 3, so 3. Phase two: (0, 3) then (1, 1), so lead-in 1. Answer 4.

**Time complexity:** O(n), where n is the number of stations.

**Space complexity:** O(1) auxiliary. The array is only read.

**Edge cases:** A station that teleports to itself: `slow` and `fast` both equal that station at once, loop length 1, lead-in 0, answer 1. Starting inside a loop gives lead-in 0.

**Additional test:** `[1, 2, 0, 0]` from station 3 gives 4, and from station 1 gives 3 (asserted above).

### Solution 30: Where the Jump Loop Begins

```js
const assert = require('node:assert/strict');

function jumpLoopEntrance(jumps) {
  if (jumps.length === 0) {
    return -1;
  }
  let slow = 0;
  let fast = 0;
  while (fast !== -1 && jumps[fast] !== -1) {
    slow = jumps[slow];
    fast = jumps[jumps[fast]];
    if (slow === fast) {
      let fromStart = 0;
      let fromMeeting = slow;
      while (fromStart !== fromMeeting) {
        fromStart = jumps[fromStart];
        fromMeeting = jumps[fromMeeting];
      }
      return fromStart;
    }
  }
  return -1;
}

assert.equal(jumpLoopEntrance([1, 2, 3, 1]), 1);
assert.equal(jumpLoopEntrance([1, 2, 0]), 0);
assert.equal(jumpLoopEntrance([1, 2, 3, -1]), -1);
assert.equal(jumpLoopEntrance([]), -1);
assert.equal(jumpLoopEntrance([0]), 0);
assert.equal(jumpLoopEntrance([1, 2, 3, 4, 5, 3]), 3); // additional test: lead-in of 3 cells
console.log('Solution 30: all tests passed');
```

**Approach:** This is Problem 22 on an index array, with `-1` taking the place of `null`. Phase one is Problem 13's loop: the hare needs two safe jumps, so the loop condition checks both. When the runners meet, phase two puts one pointer on cell 0 and leaves one on the meeting cell, and both jump one cell at a time until they stand on the same cell. That cell is the first cell of the loop, by the same `a = (k - 1)·L + (L - b)` argument.

**Dry run (`[1, 2, 3, 1]`):** phase one meets on cell 3 (rounds: (1, 2), (2, 1), (3, 3)). Phase two:

| Step | fromStart | fromMeeting |
|---|---|---|
| start | 0 | 3 |
| step 1 | 1 | `jumps[3]` = 1 |

They agree on cell 1, which is returned.

**Time complexity:** O(n), where n is the number of cells.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array returns `-1` before indexing. `[-1]` never enters the loop, `-1`. `[0]` is a loop starting at cell 0 (`fromStart` and `fromMeeting` are equal at once).

**Additional test:** `[1, 2, 3, 4, 5, 3]` returns `3` (asserted above).

### Solution 31: Duplicate Without Extra Memory

```js
const assert = require('node:assert/strict');

function findRepeatedNumber(nums) {
  let slow = nums[0];
  let fast = nums[nums[0]];
  while (slow !== fast) {
    slow = nums[slow];
    fast = nums[nums[fast]];
  }
  let fromStart = 0;
  while (fromStart !== fast) {
    fromStart = nums[fromStart];
    fast = nums[fast];
  }
  return fromStart;
}

assert.equal(findRepeatedNumber([1, 3, 4, 2, 2]), 2);
assert.equal(findRepeatedNumber([3, 1, 3, 4, 2]), 3);
assert.equal(findRepeatedNumber([1, 1]), 1);
assert.equal(findRepeatedNumber([2, 2, 2, 2, 2]), 2);
for (let n = 1; n <= 10; n += 1) { // additional test: every repeated value, two layouts, array unchanged
  for (let repeated = 1; repeated <= n; repeated += 1) {
    const ascending = Array.from({ length: n }, (unused, index) => index + 1).concat(repeated);
    const descending = ascending.slice().reverse();
    const before = descending.slice();
    assert.equal(findRepeatedNumber(ascending), repeated);
    assert.equal(findRepeatedNumber(descending), repeated);
    assert.deepEqual(descending, before);
  }
}
console.log('Solution 31: all tests passed');
```

**Approach:** Think of index `i` as a node and `nums[i]` as its `next`. All values are in `1..n`, so every arrow points to an index from 1 to n and nothing points at index 0: starting from index 0 you must walk into a loop. A value that appears twice is a node with two arrows pointing in, and in a walk that node is the first one where the path from the start meets the loop. That is the first node of the loop, so phase one (find the meeting point) and phase two (restart one pointer at index 0) find it. The array is only read.

**Dry run (`[1, 3, 4, 2, 2]`):**

| Step | slow | fast |
|---|---|---|
| start | 1 | 3 |
| round 1 | 3 | 4 |
| round 2 | 2 | 4 |
| round 3 | 4 | 4 (meet) |
| phase 2 start | 0 | 4 |
| step 1 | 1 | 2 |
| step 2 | 3 | 4 |
| step 3 | 2 | 2 (equal) |

Return 2.

**Time complexity:** O(n), where n + 1 is the length of the array.

**Space complexity:** O(1) auxiliary. A `Set` or sorting copy would cost O(n) space; sorting in place would change the array.

**Edge cases:** `[1, 1]`: both pointers start on 1, phase two moves them to 1. A value repeated many times (`[2, 2, 2, 2, 2]`) still gives the loop's first node. The input must really satisfy the promises; otherwise an index could be out of range.

**Additional test:** every repeated value for `n` up to 10, in ascending and descending layouts, is found and the array is unchanged (asserted above).

### Solution 32: Palindrome Chain Restored

```js
const assert = require('node:assert/strict');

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

function nodesOf(head) {
  const nodes = [];
  for (let node = head; node !== null; node = node.next) {
    nodes.push(node);
  }
  return nodes;
}

function reverseFrom(node) {
  let previous = null;
  let current = node;
  while (current !== null) {
    const rest = current.next;
    current.next = previous;
    previous = current;
    current = rest;
  }
  return previous;
}

function isPalindromeAndRestore(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  const backHead = reverseFrom(slow);
  let same = true;
  let front = head;
  let back = backHead;
  while (back !== null) {
    if (front.value !== back.value) {
      same = false;
      break; // do not return yet: the list must be restored first
    }
    front = front.next;
    back = back.next;
  }
  reverseFrom(backHead); // turn the second half back
  return same;
}

const cases = [[1, 2, 2, 1], [1, 2, 3], [], [1, 2, 3, 2, 1], [1, 2, 3, 4, 2, 1], [8]];
const expected = [true, false, true, true, false, true];
cases.forEach((values, index) => {
  const head = buildChain(values);
  const before = nodesOf(head);
  assert.equal(isPalindromeAndRestore(head), expected[index]);
  const after = nodesOf(head);
  assert.equal(after.length, before.length); // additional test: same nodes in the same order
  after.forEach((node, position) => assert.equal(node, before[position]));
});
console.log('Solution 32: all tests passed');
```

**Approach:** Reverse the second half exactly as in Problem 24, compare, and then reverse the same half again. A second reversal of a reversed chain gives the original arrows. The only trap is returning from inside the comparison loop: that would skip the restore step. So the loop sets a flag and uses `break`, and the function returns the flag after restoring. The helper `reverseFrom` is used twice.

**Dry run (`[1, 2, 3]`):**

| Step | state |
|---|---|
| middle search | `slow` = 2 |
| reverse from 2 | back half is `3 → 2`; first half still `1 → 2` |
| compare | front 1, back 3: different, `same = false`, `break` |
| restore | `reverseFrom(3 → 2)` gives `2 → 3`; list is `1 → 2 → 3` again |

**Time complexity:** O(n), where n is the number of nodes: a constant number of passes.

**Space complexity:** O(1) auxiliary. The tests build arrays to check the result, but the function itself uses a few variables.

**Edge cases:** Empty list: `slow` is `null`, the helper returns `null`, answer `true`. One node: compared with itself. A mismatch on the very first comparison is still followed by the restore.

**Additional test:** for six sample lists the nodes are the same objects in the same order after the call (asserted above).

### Solution 33: Maximum Twin Sum

```js
const assert = require('node:assert/strict');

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

function maxTwinSum(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  let previous = null; // reverse the second half
  let current = slow;
  while (current !== null) {
    const rest = current.next;
    current.next = previous;
    previous = current;
    current = rest;
  }
  let best = 0;
  let front = head;
  let back = previous;
  while (back !== null) {
    best = Math.max(best, front.value + back.value);
    front = front.next;
    back = back.next;
  }
  return best;
}

assert.equal(maxTwinSum(buildChain([5, 4, 2, 1])), 6);
assert.equal(maxTwinSum(buildChain([4, 2, 2, 3])), 7);
assert.equal(maxTwinSum(buildChain([1, 100000])), 100001);
assert.equal(maxTwinSum(buildChain([1, 2, 3, 4, 5, 6])), 7); // additional test
assert.equal(maxTwinSum(buildChain([10, 1, 1, 10])), 20);
console.log('Solution 33: all tests passed');
```

**Approach:** Twin positions are `i` and `n - 1 - i`: the front of the first half pairs with the back of the second half. If the second half is reversed, its first node is the old last node, so walking the first half and the reversed second half together visits the twins in pairs. For an even length the slow pointer stops exactly on the first node of the second half, so no middle node needs to be skipped. A running maximum keeps the best sum.

**Dry run (`[5, 4, 2, 1]`):** `slow` stops on 2; the second half `2 → 1` becomes `1 → 2`.

| Step | front | back | sum | best |
|---|---|---|---|---|
| 1 | 5 | 1 | 6 | 6 |
| 2 | 4 | 2 | 6 | 6 |
| end | | `null` | | 6 |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary. The list is left with its second half reversed, which the problem allows.

**Edge cases:** Two nodes: the loop runs once and gives the sum of the two values. All values are at least 1, so starting `best` at 0 is safe.

**Additional test:** `[1, 2, 3, 4, 5, 6]` gives `7` and `[10, 1, 1, 10]` gives `20` (asserted above).

### Solution 34: Reorder From Both Ends

```js
const assert = require('node:assert/strict');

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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function reorderChain(head) {
  if (head === null || head.next === null) {
    return head;
  }
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  let second = slow.next; // the second half starts after the first middle
  slow.next = null; // cut

  let previous = null; // reverse the second half
  while (second !== null) {
    const rest = second.next;
    second.next = previous;
    previous = second;
    second = rest;
  }
  second = previous;

  let first = head; // weave
  while (second !== null) {
    const nextFirst = first.next;
    const nextSecond = second.next;
    first.next = second;
    second.next = nextFirst;
    first = nextFirst;
    second = nextSecond;
  }
  return head;
}

assert.deepEqual(toArray(reorderChain(buildChain([1, 2, 3, 4]))), [1, 4, 2, 3]);
assert.deepEqual(toArray(reorderChain(buildChain([1, 2, 3, 4, 5]))), [1, 5, 2, 4, 3]);
assert.deepEqual(toArray(reorderChain(buildChain([1]))), [1]);
assert.equal(reorderChain(null), null);
assert.deepEqual(toArray(reorderChain(buildChain([1, 2]))), [1, 2]); // additional test
assert.deepEqual(toArray(reorderChain(buildChain([1, 2, 3, 4, 5, 6]))), [1, 6, 2, 5, 3, 4]);
console.log('Solution 34: all tests passed');
```

**Approach:** The wanted order takes one node from the front and one from the back, alternately. The back of the list is hard to reach, but a reversed second half starts with the old last node. So: split at the first middle (the first half keeps the extra node for odd lengths), reverse the second half, and weave the two chains. While weaving, both `next` nodes are saved before any arrow changes. The first half is never shorter than the second, so the weave ends when the second chain runs out, and the last first-half node already points to `null` from the cut.

**Dry run (`[1, 2, 3, 4, 5]`):** the split gives `1 → 2 → 3` and `4 → 5`; reversed second half `5 → 4`.

| Step | first | second | arrows set |
|---|---|---|---|
| 1 | 1 | 5 | `1.next = 5`, `5.next = 2` |
| 2 | 2 | 4 | `2.next = 4`, `4.next = 3` |
| end | 3 | `null` | stop; `3.next` is `null` |

Result: `1 → 5 → 2 → 4 → 3`.

**Time complexity:** O(n), where n is the number of nodes: a split, a reversal and a weave.

**Space complexity:** O(1) auxiliary. No node is created.

**Edge cases:** Empty and one-node lists are returned unchanged. Two nodes split into one and one and come out in the same order.

**Additional test:** `[1, 2]` stays `[1, 2]` and `[1..6]` becomes `[1, 6, 2, 5, 3, 4]` (asserted above).

### Solution 35: Swap the Kth From Each End

```js
const assert = require('node:assert/strict');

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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function swapKthValues(head, k) {
  let first = head;
  for (let step = 1; step < k; step += 1) {
    first = first.next; // the kth node from the start
  }
  let ahead = first;
  let behind = head;
  while (ahead.next !== null) {
    ahead = ahead.next;
    behind = behind.next; // ends on the kth node from the end
  }
  const temporary = first.value;
  first.value = behind.value;
  behind.value = temporary;
  return head;
}

assert.deepEqual(toArray(swapKthValues(buildChain([1, 2, 3, 4, 5]), 2)), [1, 4, 3, 2, 5]);
assert.deepEqual(toArray(swapKthValues(buildChain([1, 2, 3, 4, 5]), 1)), [5, 2, 3, 4, 1]);
assert.deepEqual(toArray(swapKthValues(buildChain([1, 2, 3, 4, 5]), 3)), [1, 2, 3, 4, 5]);
assert.deepEqual(toArray(swapKthValues(buildChain([9]), 1)), [9]);
assert.deepEqual(toArray(swapKthValues(buildChain([1, 2, 3, 4]), 2)), [1, 3, 2, 4]); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** Walking to the kth node from the start takes `k - 1` steps. From there, `n - k` nodes remain. A second pointer that starts on the head and moves while the first pointer runs to the end also moves `n - k` steps, so it ends on position `n - k + 1`, the kth node from the end. This is the gap idea again: the distance between `ahead` and `behind` is `k - 1`. Only the values are swapped, using a temporary variable.

**Dry run (`[1, 2, 3, 4, 5]`, `k = 2`):** `first` = 2.

| Step | ahead | behind |
|---|---|---|
| start | 2 | 1 |
| move 1 | 3 | 2 |
| move 2 | 4 | 3 |
| move 3 | 5 | 4 |

`ahead.next` is `null`, so stop. Swap the values 2 and 4: `1, 4, 3, 2, 5`.

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `k = 1` swaps the first and last values. A middle `k` makes `first` and `behind` the same node, so the swap changes nothing. One node: both pointers are the head.

**Additional test:** `[1, 2, 3, 4]` with `k = 2` becomes `[1, 3, 2, 4]` (asserted above).

### Solution 36: Where Two Chains Join

```js
const assert = require('node:assert/strict');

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

function withTail(values, tail) {
  let head = tail;
  for (let index = values.length - 1; index >= 0; index -= 1) {
    head = new ListNode(values[index], head);
  }
  return head;
}

function joinPoint(headA, headB) {
  let pointerA = headA;
  let pointerB = headB;
  while (pointerA !== pointerB) {
    pointerA = pointerA === null ? headB : pointerA.next;
    pointerB = pointerB === null ? headA : pointerB.next;
  }
  return pointerA;
}

const tail = buildChain([8, 9]);
const listA = withTail([1, 2], tail);
const listB = withTail([5], tail);
assert.equal(joinPoint(listA, listB), tail);
assert.equal(joinPoint(buildChain([1, 2]), buildChain([1, 2])), null);
assert.equal(joinPoint(null, listA), null);
assert.equal(joinPoint(listA, listA), listA);
assert.equal(joinPoint(withTail([1, 2, 3], tail), tail), tail); // additional test: B is only the shared tail
console.log('Solution 36: all tests passed');
```

**Approach:** If list A has `a` nodes before the join, B has `b` nodes before it, and the shared tail has `c` nodes, a pointer that walks A and then B travels `a + c + b` nodes before reaching the join the second time, and so does the pointer that walks B and then A. Both therefore stand on the join node on the same step. If the lists never join, both pointers walk `lengthA + lengthB` nodes and reach `null` on the same step, so `pointerA === pointerB` (both `null`) ends the loop. The jump to the other head happens when a pointer is `null`, which is one step after the last node.

**Dry run (A = `1 → 2 → 8 → 9`, B = `5 → 8 → 9`, 8 and 9 shared):**

| Step | pointerA | pointerB |
|---|---|---|
| start | 1 | 5 |
| 1 | 2 | 8 |
| 2 | 8 | 9 |
| 3 | 9 | `null` |
| 4 | `null` | 1 (jumped to A) |
| 5 | 5 (jumped to B) | 2 |
| 6 | 8 | 8 |

They are the same node, so return it.

**Time complexity:** O(a + b + c), that is O(lengthA + lengthB), where each length counts all nodes of that list.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If one list is empty, the pointers meet on `null`. The same list twice meets at once on the head. Equal-looking lists that share no node return `null`.

**Additional test:** list B being only the shared tail returns that tail (asserted above).

### Solution 37: Cycle in Any Rule

```js
const assert = require('node:assert/strict');

function findRuleCycle(start, next) {
  let slow = next(start);
  let fast = next(next(start));
  while (slow !== fast) {
    slow = next(slow);
    fast = next(next(fast));
  }
  let length = 1;
  for (let value = next(slow); value !== slow; value = next(value)) {
    length += 1;
  }
  let fromStart = start;
  let fromMeeting = slow;
  let leadIn = 0;
  while (fromStart !== fromMeeting) {
    fromStart = next(fromStart);
    fromMeeting = next(fromMeeting);
    leadIn += 1;
  }
  return { leadIn, length };
}

assert.deepEqual(findRuleCycle(3, (x) => (x * x + 1) % 10), { leadIn: 1, length: 6 });
assert.deepEqual(findRuleCycle(5, (x) => (x + 3) % 12), { leadIn: 0, length: 4 });
assert.deepEqual(findRuleCycle(4, (x) => x), { leadIn: 0, length: 1 });
assert.deepEqual(findRuleCycle(0, (x) => (x * x + 1) % 10), { leadIn: 0, length: 6 });
assert.deepEqual(findRuleCycle(20, (x) => (x === 0 ? 0 : Math.floor(x / 2))), { leadIn: 5, length: 1 }); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** A rule `next(x)` is a list whose arrows are computed instead of stored. Everything from Problem 25 carries over, with `next(x)` in place of `node.next` and `===` on numbers in place of `===` on nodes. Starting `slow` and `fast` one and two steps in lets the loop test `slow !== fast` before moving. After they meet, a lap from the meeting value gives the length, and phase two from `start` and the meeting value gives the lead-in.

**Dry run (rule `(x * x + 1) % 10`, `start = 3`):**

| Step | slow | fast |
|---|---|---|
| start | 0 | 1 |
| round 1 | 1 | 5 |
| round 2 | 2 | 7 |
| round 3 | 5 | 1 |
| round 4 | 6 | 5 |
| round 5 | 7 | 7 |

Meeting value 7. A lap from 7 visits 0, 1, 2, 5, 6, 7: length 6. Phase two: (3, 7) then (0, 0): lead-in 1.

**Time complexity:** O(lead-in + length) calls to `next`, with a small constant. Real cost depends on how expensive `next` is.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A fixed point (`next(x) = x`) has length 1 and lead-in 0. A start inside the loop has lead-in 0. The rule must really repeat; otherwise the function would not stop.

**Additional test:** halving down to 0 from 20 gives `{ leadIn: 5, length: 1 }` (asserted above).

### Solution 38: Digit-Square Loop Length

```js
const assert = require('node:assert/strict');

function nextDigitSquare(number) {
  let total = 0;
  let rest = number;
  while (rest > 0) {
    const digit = rest % 10;
    total += digit * digit;
    rest = Math.floor(rest / 10);
  }
  return total;
}

function digitSquareLoopLength(number) {
  let slow = nextDigitSquare(number);
  let fast = nextDigitSquare(nextDigitSquare(number));
  while (slow !== fast) {
    slow = nextDigitSquare(slow);
    fast = nextDigitSquare(nextDigitSquare(fast));
  }
  let length = 1;
  for (let value = nextDigitSquare(slow); value !== slow; value = nextDigitSquare(value)) {
    length += 1;
  }
  return length;
}

assert.equal(digitSquareLoopLength(19), 1);
assert.equal(digitSquareLoopLength(4), 8);
assert.equal(digitSquareLoopLength(1), 1);
assert.equal(digitSquareLoopLength(2), 8);
const lengthsSeen = new Set();
let happyCount = 0;
for (let number = 1; number <= 1000; number += 1) { // additional test: only two lengths ever appear
  const length = digitSquareLoopLength(number);
  lengthsSeen.add(length);
  if (length === 1) {
    happyCount += 1;
  }
}
assert.deepEqual([...lengthsSeen].sort((a, b) => a - b), [1, 8]);
assert.equal(happyCount, 143); // 143 happy numbers up to 1000
console.log('Solution 38: all tests passed');
```

**Approach:** Apply the generic detector of Problem 37 with the digit-square rule. The meeting value is inside the loop, and one lap from it counts the loop. The experiment in the tests shows the surprise: for every number up to 1000 the length is 1 (the sequence reaches the self-loop `1 → 1`, so the number is happy) or 8 (the loop `4, 16, 37, 58, 89, 145, 42, 20`). No other loop exists, which is why "happy or falls into the 8-loop" is a complete description.

**Dry run (`number = 4`):**

| Round | slow | fast |
|---|---|---|
| start | 16 | 37 |
| 1 | 37 | 89 |
| 2 | 58 | 42 |
| 3 | 89 | 4 |
| 4 | 145 | 37 |
| 5 | 42 | 89 |
| 6 | 20 | 42 |
| 7 | 4 | 4 |

They meet on 4. A lap visits 16, 37, 58, 89, 145, 42, 20, 4: length 8.

**Time complexity:** O(number of rounds × digits). The rounds are bounded by a small constant for any input here, so about O(digits).

**Space complexity:** O(1) auxiliary (the test code uses a `Set` of lengths, but the function does not).

**Edge cases:** `1` maps to itself: `slow` and `fast` are both 1 at the start, length 1. Numbers that are already in the 8-loop (4, 16, ...) return 8.

**Additional test:** all numbers from 1 to 1000 have length 1 or 8, and exactly 143 have length 1 (asserted above).

### Solution 39: Split a Ring in Two

```js
const assert = require('node:assert/strict');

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

function ringToArray(head) {
  if (head === null) {
    return [];
  }
  const values = [head.value];
  for (let node = head.next; node !== head; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function splitRing(head) {
  if (head === null) {
    return [null, null];
  }
  if (head.next === head) {
    return [head, null];
  }
  let slow = head;
  let fast = head;
  while (fast.next !== head && fast.next.next !== head) {
    slow = slow.next;
    fast = fast.next.next;
  }
  const last = fast.next === head ? fast : fast.next; // the last node of the whole ring
  const secondHead = slow.next;
  slow.next = head; // close the first ring
  last.next = secondHead; // close the second ring
  return [head, secondHead];
}

const [fiveFirst, fiveSecond] = splitRing(buildChain([1, 2, 3, 4, 5], 0));
assert.deepEqual([ringToArray(fiveFirst), ringToArray(fiveSecond)], [[1, 2, 3], [4, 5]]);
const [fourFirst, fourSecond] = splitRing(buildChain([1, 2, 3, 4], 0));
assert.deepEqual([ringToArray(fourFirst), ringToArray(fourSecond)], [[1, 2], [3, 4]]);
const single = buildChain([7], 0);
assert.deepEqual(splitRing(single), [single, null]);
assert.deepEqual(splitRing(null), [null, null]);
for (let length = 2; length <= 9; length += 1) { // additional test: sizes and order for every length
  const values = Array.from({ length }, (unused, index) => index);
  const [firstRing, secondRing] = splitRing(buildChain(values, 0));
  const firstValues = ringToArray(firstRing);
  const secondValues = ringToArray(secondRing);
  assert.equal(firstValues.length, Math.ceil(length / 2));
  assert.deepEqual(firstValues.concat(secondValues), values);
}
console.log('Solution 39: all tests passed');
```

**Approach:** In a ring there is no `null`, so the guards compare with `head`: the hare may step only while two more steps do not reach `head`. This is Problem 03's first-middle guard with `head` in place of `null`. `slow` stops on the last node of the first half. The last node of the whole ring is `fast` when the length is odd and `fast.next` when it is even. Setting `slow.next = head` closes the first ring and `last.next = secondHead` closes the second. Both changes must happen after `secondHead` and `last` have been saved.

**Dry run (ring `1 → 2 → 3 → 4 → 5 → (1)`):**

| Step | slow | fast | guard |
|---|---|---|---|
| start | 1 | 1 | `fast.next` = 2, `fast.next.next` = 3, neither is the head: go on |
| pass 1 | 2 | 3 | `fast.next` = 4, `fast.next.next` = 5: go on |
| pass 2 | 3 | 5 | `fast.next === head`: stop |

`last` = 5 (`fast.next === head`), `secondHead` = 4. Set `3.next = 1` and `5.next = 4`. Rings `1, 2, 3` and `4, 5`.

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list returns `[null, null]`. A one-node ring returns `[head, null]` early. Two nodes: the loop stops at once because `fast.next.next === head`, giving two one-node rings.

**Additional test:** for lengths 2 to 9 the first ring has `ceil(n / 2)` nodes and the two rings together hold the original order (asserted above).

### Solution 40: Merge the Two Sorted Halves

```js
const assert = require('node:assert/strict');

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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function mergeSortedHalves(head) {
  if (head === null || head.next === null) {
    return head;
  }
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  let second = slow.next;
  slow.next = null; // cut between the two runs
  let first = head;

  const dummy = new ListNode(0);
  let tail = dummy;
  while (first !== null && second !== null) {
    if (second.value < first.value) {
      tail.next = second;
      second = second.next;
    } else {
      tail.next = first; // ties go to the first run
      first = first.next;
    }
    tail = tail.next;
  }
  tail.next = first !== null ? first : second;
  return dummy.next;
}

assert.deepEqual(toArray(mergeSortedHalves(buildChain([1, 4, 6, 2, 3, 5]))), [1, 2, 3, 4, 5, 6]);
assert.deepEqual(toArray(mergeSortedHalves(buildChain([2, 5, 9, 1, 7]))), [1, 2, 5, 7, 9]);
assert.deepEqual(toArray(mergeSortedHalves(buildChain([3]))), [3]);
assert.equal(mergeSortedHalves(null), null);
assert.deepEqual(toArray(mergeSortedHalves(buildChain([5, 1]))), [1, 5]); // additional test
assert.deepEqual(toArray(mergeSortedHalves(buildChain([1, 3, 3, 2, 3]))), [1, 2, 3, 3, 3]);
console.log('Solution 40: all tests passed');
```

**Approach:** Two sorted runs merge by always taking the smaller front node. The runs' boundary is the first middle: the first run has `ceil(n / 2)` nodes, which is where the first-middle loop stops. Cut there, then merge. A dummy node in front of the result means the first attached node needs no special case. When one run is used up, the rest of the other run is already sorted, so it is attached in one step.

**Dry run (`[2, 5, 9, 1, 7]`):** the first middle is 9, so the runs are `2 → 5 → 9` and `1 → 7`.

| Step | first | second | attached |
|---|---|---|---|
| 1 | 2 | 1 | 1 (second is smaller) |
| 2 | 2 | 7 | 2 |
| 3 | 5 | 7 | 5 |
| 4 | 9 | 7 | 7 |
| end | 9 | `null` | attach the rest, 9 |

Result: `1 → 2 → 5 → 7 → 9`.

**Time complexity:** O(n), where n is the number of nodes: one pass to find the split, one merge.

**Space complexity:** O(1) auxiliary. The dummy is one extra node; no data node is created.

**Edge cases:** Empty and one-node lists return at once. Two nodes: each run has one node. Equal values keep the first run's node first.

**Additional test:** `[5, 1]` gives `[1, 5]` and `[1, 3, 3, 2, 3]` gives `[1, 2, 3, 3, 3]` (asserted above).

### Solution 41: Sort the Chain by Halving

```js
const assert = require('node:assert/strict');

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

function toArray(head) {
  const values = [];
  for (let node = head; node !== null; node = node.next) {
    values.push(node.value);
  }
  return values;
}

function mergeTwo(first, second) {
  const dummy = new ListNode(0);
  let tail = dummy;
  while (first !== null && second !== null) {
    if (second.value < first.value) {
      tail.next = second;
      second = second.next;
    } else {
      tail.next = first; // ties: the first half goes first, which keeps the sort stable
      first = first.next;
    }
    tail = tail.next;
  }
  tail.next = first !== null ? first : second;
  return dummy.next;
}

function sortChain(head) {
  if (head === null || head.next === null) {
    return head;
  }
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  const secondHalf = slow.next;
  slow.next = null;
  return mergeTwo(sortChain(head), sortChain(secondHalf));
}

assert.deepEqual(toArray(sortChain(buildChain([4, 2, 1, 3]))), [1, 2, 3, 4]);
assert.deepEqual(toArray(sortChain(buildChain([5, 1, 4, 2, 3]))), [1, 2, 3, 4, 5]);
assert.equal(sortChain(null), null);
assert.deepEqual(toArray(sortChain(buildChain([2, 2, 1, 1, 3]))), [1, 1, 2, 2, 3]);
const scrambled = Array.from({ length: 300 }, (unused, index) => (index * 37) % 101); // additional test
const expected = scrambled.slice().sort((a, b) => a - b);
assert.deepEqual(toArray(sortChain(buildChain(scrambled))), expected);
console.log('Solution 41: all tests passed');
```

**Approach:** Merge sort needs to split the input in half. An array can be cut by index, a list cannot, but the slow and fast pointers find the first middle in one pass. Cut the list there, sort each half with the same function, and merge the two sorted halves by taking the smaller front node each time. Lists of fewer than two nodes are already sorted, which is the base case that ends the recursion. Merging uses a dummy head, so no special case is needed for the first node.

**Dry run (`[4, 2, 1, 3]`):**

| Call | Split at first middle | Result |
|---|---|---|
| `sortChain(4, 2, 1, 3)` | `4, 2` and `1, 3` | merge of the two results |
| `sortChain(4, 2)` | `4` and `2` | merge gives `2, 4` |
| `sortChain(1, 3)` | `1` and `3` | merge gives `1, 3` |
| merge `2, 4` with `1, 3` | take 1, 2, 3, then the rest 4 | `1, 2, 3, 4` |

**Time complexity:** O(n log n), where n is the number of nodes: about log n levels of splitting, each level doing O(n) work for finding middles and merging.

**Space complexity:** O(log n) auxiliary for the recursion stack; no node is copied.

**Edge cases:** Empty and one-node lists return at once. Two nodes split into one and one. Equal values keep their original order.

**Additional test:** a scrambled list of 300 values matches the result of `Array.prototype.sort` (asserted above).

### Solution 42: Circular Array Loop

```js
const assert = require('node:assert/strict');

function nextInDirection(nums, index, forward) {
  if ((nums[index] > 0) !== forward) {
    return -1; // the direction changed
  }
  const size = nums.length;
  const target = (((index + nums[index]) % size) + size) % size; // the extra + size fixes negative remainders
  return target === index ? -1 : target; // a loop of length 1 does not count
}

function hasCircularArrayLoop(nums) {
  for (let start = 0; start < nums.length; start += 1) {
    const forward = nums[start] > 0;
    let slow = start;
    let fast = start;
    do {
      slow = nextInDirection(nums, slow, forward);
      fast = nextInDirection(nums, fast, forward);
      if (fast !== -1) {
        fast = nextInDirection(nums, fast, forward);
      }
    } while (slow !== -1 && fast !== -1 && slow !== fast);
    if (slow !== -1 && slow === fast) {
      return true;
    }
  }
  return false;
}

assert.equal(hasCircularArrayLoop([2, -1, 1, 2, 2]), true);
assert.equal(hasCircularArrayLoop([-1, 2]), false);
assert.equal(hasCircularArrayLoop([1]), false);
assert.equal(hasCircularArrayLoop([-1, -2, -3, -4, -5, 6]), false);
assert.equal(hasCircularArrayLoop([1, -1, 5, 1, 4]), true); // additional test: the loop 3 -> 4 -> 3 is forward
assert.equal(hasCircularArrayLoop([-2, 1, -1, -2, -2]), false);
console.log('Solution 42: all tests passed');
```

**Approach:** Each index has exactly one next index, so the array is a list with computed arrows. A valid loop needs two things on top of the usual meeting: every move has the same direction as the start, and no move returns to the same index. The helper `nextInDirection` returns `-1` for any forbidden move, which acts like `null`. For each start, slow takes one allowed move and fast takes two. If either hits `-1`, that start has no valid loop. If they meet on an index, they are in a loop of two or more same-direction moves.

**Dry run (`[2, -1, 1, 2, 2]`, start 0, forward):**

| Step | slow | fast |
|---|---|---|
| start | 0 | 0 |
| round 1 | 2 | 3 |
| round 2 | 3 | 2 |
| round 3 | 0 | 0 |

Index 0 jumps forward 2 to 2, then 1 to 3, then 2 to 5, which wraps to 0. They meet on 0, so return `true`.

**Time complexity:** O(n²) in the worst case, where n is the array length: n starts, each taking up to about n rounds. Marking visited indexes on a copy of the array would give O(n) time at the cost of O(n) space.

**Space complexity:** O(1) auxiliary, and the input is not changed.

**Edge cases:** `[1]` points to itself and is rejected. Negative numbers use `((x % n) + n) % n` because `%` can return a negative remainder in JavaScript. A direction change is rejected even if the indexes repeat.

**Additional test:** `[1, -1, 5, 1, 4]` is `true` because of the forward loop `3 → 4 → 3` (asserted above).

### Solution 43: A Faster Hare

```js
const assert = require('node:assert/strict');

function roundsWithSpeeds(cycleLength, gap, slowSpeed, fastSpeed) {
  let slowCell = 0;
  let fastCell = gap;
  for (let round = 0; round <= cycleLength; round += 1) {
    if (slowCell === fastCell) {
      return round;
    }
    slowCell = (slowCell + slowSpeed) % cycleLength;
    fastCell = (fastCell + fastSpeed) % cycleLength;
  }
  return -1; // the positions repeat after cycleLength rounds, so they never meet
}

assert.equal(roundsWithSpeeds(8, 3, 1, 2), 5);
assert.equal(roundsWithSpeeds(6, 1, 1, 3), -1);
assert.equal(roundsWithSpeeds(7, 1, 1, 3), 3);
assert.equal(roundsWithSpeeds(5, 0, 1, 2), 0);
for (let length = 1; length <= 12; length += 1) { // additional test: the experiment from the problem
  for (let gap = 0; gap < length; gap += 1) {
    assert.equal(roundsWithSpeeds(length, gap, 1, 2), (length - gap) % length); // never -1
    const neverMeet = length % 2 === 0 && gap % 2 === 1;
    assert.equal(roundsWithSpeeds(length, gap, 1, 3) === -1, neverMeet);
  }
}
console.log('Solution 43: all tests passed');
```

**Approach:** Only the distance between the runners matters. Each round it changes by `fastSpeed - slowSpeed`. With speeds 1 and 2 it changes by exactly 1, so the distance steps through every value on the way to 0 and they always meet. With speeds 1 and 3 it changes by 2 per round. If the ring length is even and the gap is odd, the distance stays odd and can never reach a multiple of the ring length, so they never meet; on an odd ring every distance is eventually reached. Each position repeats every `cycleLength` rounds, so simulating `cycleLength` rounds is enough to decide.

**Dry run (`cycleLength = 7`, `gap = 1`, speeds 1 and 3):**

| Round | slowCell | fastCell | same? |
|---|---|---|---|
| 0 | 0 | 1 | no |
| 1 | 1 | 4 | no |
| 2 | 2 | 0 | no (4 + 3 = 7 wraps to 0) |
| 3 | 3 | 3 | yes, return 3 |

**Time complexity:** O(L), where L is `cycleLength`: at most L + 1 loop passes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `gap = 0` returns 0. A ring of one cell always returns 0. Speeds that differ by a multiple of the ring length keep the distance fixed, giving `-1` unless `gap` is 0.

**Additional test:** speeds (1, 2) always meet, and speeds (1, 3) fail exactly when the ring length is even and the gap is odd, for all rings up to 12 (asserted above).

### Solution 44: Shared Nodes Despite Loops

```js
const assert = require('node:assert/strict');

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

function withTail(values, tail) {
  let head = tail;
  for (let index = values.length - 1; index >= 0; index -= 1) {
    head = new ListNode(values[index], head);
  }
  return head;
}

function loopNode(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      return slow; // some node inside the loop
    }
  }
  return null;
}

function lastNode(head) {
  let node = head;
  while (node !== null && node.next !== null) {
    node = node.next;
  }
  return node;
}

function chainsShareNode(headA, headB) {
  const loopA = loopNode(headA);
  const loopB = loopNode(headB);
  if (loopA === null && loopB === null) {
    const lastA = lastNode(headA);
    return lastA !== null && lastA === lastNode(headB);
  }
  if (loopA === null || loopB === null) {
    return false;
  }
  let node = loopA;
  do {
    if (node === loopB) {
      return true;
    }
    node = node.next;
  } while (node !== loopA);
  return false;
}

const ring = buildChain([7, 8, 9], 0);
const listA = withTail([1, 2], ring);
const listB = withTail([5], ring);
assert.equal(chainsShareNode(listA, listB), true);
assert.equal(chainsShareNode(listA, buildChain([5, 6, 7], 1)), false);
assert.equal(chainsShareNode(null, listA), false);
const tail = buildChain([8, 9]);
assert.equal(chainsShareNode(withTail([1, 2], tail), withTail([5], tail)), true);
assert.equal(chainsShareNode(buildChain([1, 2, 3]), buildChain([1, 2, 3])), false);
assert.equal(chainsShareNode(buildChain([1, 2, 3], 0), buildChain([1, 2, 3])), false);
assert.equal(chainsShareNode(listA, listA), true); // additional test: the same list twice
console.log('Solution 44: all tests passed');
```

**Approach:** Every node has one `next`, so once two lists share a node they follow identical arrows from then on. That gives three cases. If neither list loops, both end in `null`, so sharing means the same last node. If exactly one loops, a shared node would force the other to loop too, so the answer is `false`. If both loop, they share a node exactly when they end in the same loop: take any loop node of A and walk once around the loop, looking for any loop node of B. The meeting node from slow and fast is a convenient loop node.

**Dry run (A = `1 → 2 → [7 → 8 → 9 → (7)]`, B = `5 → [7 → 8 → 9 → (7)]`):**

| Step | result |
|---|---|
| `loopNode(A)` | the pointers meet on 8 |
| `loopNode(B)` | the pointers meet on 9 |
| walk A's loop from 8: node 8 | is it B's node 9? no |
| next node 9 | yes, return `true` |

**Time complexity:** O(a + b), where a and b are the numbers of distinct nodes in the two lists.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list has no last node, so the no-loop case returns `false`. Two lists that look equal but are separate nodes share nothing. The same list passed twice shares everything.

**Additional test:** `chainsShareNode(listA, listA)` returns `true` (asserted above).

### Solution 45: Fibonacci Repeats Mod m

```js
const assert = require('node:assert/strict');

function fibonacciPeriod(m) {
  const next = (code) => {
    const a = Math.floor(code / m);
    const b = code % m;
    return b * m + ((a + b) % m); // the pair (a, b) becomes (b, (a + b) % m)
  };
  const start = 1 % m; // the pair (0, 1 % m), encoded as 0 * m + (1 % m)
  let slow = next(start);
  let fast = next(next(start));
  while (slow !== fast) {
    slow = next(slow);
    fast = next(next(fast));
  }
  let length = 1;
  for (let code = next(slow); code !== slow; code = next(code)) {
    length += 1;
  }
  return length;
}

function periodByBruteForce(m) {
  let a = 0;
  let b = 1 % m;
  let steps = 0;
  do {
    const sum = (a + b) % m;
    a = b;
    b = sum;
    steps += 1;
  } while (!(a === 0 && b === 1 % m));
  return steps;
}

assert.equal(fibonacciPeriod(2), 3);
assert.equal(fibonacciPeriod(3), 8);
assert.equal(fibonacciPeriod(10), 60);
assert.equal(fibonacciPeriod(1), 1);
for (let m = 1; m <= 60; m += 1) { // additional test: compare with direct simulation
  assert.equal(fibonacciPeriod(m), periodByBruteForce(m));
}
console.log('Solution 45: all tests passed');
```

**Approach:** The next remainder depends on the two before it, so one remainder is not a state. The pair `(a, b)` is a state, and the rule `(a, b) → (b, (a + b) % m)` gives one next state. Encoding the pair as `a * m + b` turns it into one number, so slow and fast pointers can work on numbers. Because the pair rule can be run backwards (`a` equals `(next b - b) mod m`), no state has two predecessors, so the start state is inside the loop and the period is the loop length. One lap from the meeting state counts it.

**Dry run (`m = 3`, codes of the pairs):**

| Round | slow | fast |
|---|---|---|
| start | 4 | 5 |
| 1 | 5 | 2 |
| 2 | 6 | 7 |
| 3 | 2 | 1 |
| 4 | 8 | 5 |
| 5 | 7 | 2 |
| 6 | 3 | 7 |
| 7 | 1 | 1 |

They meet on code 1 (the pair `(0, 1)`). One lap visits `4, 5, 6, 2, 8, 7, 3, 1`: 8 states, so the period is 8.

**Time complexity:** O(m), because the period is at most `6m` and the detector takes a small constant times that many steps.

**Space complexity:** O(1) auxiliary. The sequence is never stored.

**Edge cases:** `m = 1`: every remainder is 0, the start code is 0 and maps to itself, so the period is 1. `m = 2` gives 3. The start is `1 % m` so that `m = 1` encodes correctly.

**Additional test:** the result equals a direct simulation for every `m` from 1 to 60 (asserted above).

### Solution 46: Teleporting Tortoise

```js
const assert = require('node:assert/strict');

function brentCycle(start, next) {
  let tortoise = start;
  let hare = next(start);
  let power = 1;
  let length = 1;
  while (tortoise !== hare) {
    if (power === length) {
      tortoise = hare; // teleport
      power = power * 2;
      length = 0;
    }
    hare = next(hare);
    length += 1;
  }
  // length is now the loop length. Put `ahead` that many steps in front of `behind`.
  let behind = start;
  let ahead = start;
  for (let step = 0; step < length; step += 1) {
    ahead = next(ahead);
  }
  let leadIn = 0;
  while (behind !== ahead) {
    behind = next(behind);
    ahead = next(ahead);
    leadIn += 1;
  }
  return { leadIn, length };
}

assert.deepEqual(brentCycle(3, (x) => (x * x + 1) % 10), { leadIn: 1, length: 6 });
assert.deepEqual(brentCycle(5, (x) => (x + 3) % 12), { leadIn: 0, length: 4 });
assert.deepEqual(brentCycle(4, (x) => x), { leadIn: 0, length: 1 });
assert.deepEqual(brentCycle(0, (x) => (x + 1) % 7), { leadIn: 0, length: 7 }); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** Only the hare moves each step. The tortoise stays put and jumps to the hare whenever the hare has walked `power` steps, and the window `power` doubles. Once the window is at least the loop length, the tortoise sits inside the loop and the hare must come round to it, so the steps counted since the last jump equal the loop length. The lead-in then comes from the gap trick: `ahead` starts `length` steps in front of `behind`, and they meet at the loop's first value.

**Dry run (`start = 5`, rule `(x + 3) % 12`):**

| Step | tortoise | hare | power | length |
|---|---|---|---|---|
| start | 5 | 8 | 1 | 1 |
| jump, move | 8 | 11 | 2 | 1 |
| move | 8 | 2 | 2 | 2 |
| jump, move | 2 | 5 | 4 | 1 |
| three moves | 2 | 2 | 4 | 4 |

The values match with `length = 4`. Then `ahead` goes 5, 8, 11, 2, 5 and meets `behind = 5` at once, so `leadIn = 0`.

**Time complexity:** O(lead-in + loop length) calls of the rule, where the hare takes at most a small multiple of that many steps.

**Space complexity:** O(1) auxiliary. Only a handful of variables are kept.

**Edge cases:** A rule that returns its input (`x => x`) matches on the first check, so the length is 1. A full-cycle rule has lead-in 0.

**Additional test:** `brentCycle(0, (x) => (x + 1) % 7)` returns `{ leadIn: 0, length: 7 }` (asserted above).

### Solution 47: Pollard's Rho Factor Finder

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function rhoFactor(n) {
  if (n % 2 === 0) {
    return 2;
  }
  for (let c = 1; ; c += 1) {
    const step = (x) => (x * x + c) % n;
    let slow = 2;
    let fast = 2;
    let divisor = 1;
    while (divisor === 1) {
      slow = step(slow);
      fast = step(step(fast));
      divisor = gcd(Math.abs(slow - fast), n);
    }
    if (divisor !== n) {
      return divisor;
    }
    // divisor === n: this constant failed, try c + 1
  }
}

assert.equal(rhoFactor(91), 7);
assert.equal(rhoFactor(90), 2);
assert.equal(rhoFactor(8051), 97);
assert.equal(rhoFactor(15), 3);
for (const n of [21, 35, 143, 10403, 999999, 1000000]) { // additional test
  const found = rhoFactor(n);
  assert.ok(found > 1 && found < n && n % found === 0);
}
console.log('Solution 47: all tests passed');
```

**Approach:** Slow and fast walk the sequence `x -> (x * x + c) % n`. Modulo a hidden prime factor `p` the sequence repeats after about `sqrt(p)` steps, so the pointers agree modulo `p` long before they agree modulo `n`. At that moment `p` divides `|slow - fast|`, so `gcd(|slow - fast|, n)` is at least `p`. A gcd of 1 means keep going, a value between 1 and `n` is a factor, and `n` means the pointers collided modulo every factor, so restart with `c + 1`.

**Dry run (`n = 8051`, `c = 1`):**

| Round | slow | fast | gcd(abs(slow - fast), n) |
|---|---|---|---|
| 1 | 5 | 26 | 1 |
| 2 | 26 | 7474 | 1 |
| 3 | 677 | 871 | 97 |

The gcd is 97, strictly between 1 and 8051, so it is returned.

**Time complexity:** About O(n^(1/4)) rounds expected, since the smallest prime factor is at most `sqrt(n)`, plus O(log n) per gcd. This is an expectation, not a worst-case guarantee.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Even `n` returns 2 before any walking. If a constant fails (`divisor === n`), the outer loop retries. The input is promised to be composite with two different prime factors, otherwise no constant could ever succeed.

**Additional test:** every result for `21, 35, 143, 10403, 999999, 1000000` divides `n` and lies strictly between 1 and `n` (asserted above).

### Solution 48: One-Pass Palindrome Check

```js
const assert = require('node:assert/strict');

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

function isPalindromeOnePass(head) {
  let previous = null;
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    fast = fast.next.next; // move fast first, it does not depend on slow
    const rest = slow.next; // save before turning the arrow around
    slow.next = previous;
    previous = slow;
    slow = rest;
  }
  if (fast !== null) {
    slow = slow.next; // odd length: skip the middle node
  }
  while (previous !== null && slow !== null) {
    if (previous.value !== slow.value) {
      return false;
    }
    previous = previous.next;
    slow = slow.next;
  }
  return true;
}

assert.equal(isPalindromeOnePass(buildChain([1, 2, 3, 2, 1])), true);
assert.equal(isPalindromeOnePass(buildChain([1, 2, 2, 1])), true);
assert.equal(isPalindromeOnePass(buildChain([1, 2, 3])), false);
assert.equal(isPalindromeOnePass(null), true);
assert.equal(isPalindromeOnePass(buildChain([4])), true);
assert.equal(isPalindromeOnePass(buildChain([1, 2, 3, 4, 2, 1])), false); // additional test
console.log('Solution 48: all tests passed');
```

**Approach:** While `fast` moves two nodes, `slow` moves one, and each node `slow` leaves has its arrow turned to point backwards. When `fast` runs out, the first half is a reversed chain starting at `previous`, and `slow` is at the second half. For an odd length `fast` stops on the last node, so `slow` is on the middle and is stepped over. Then the two chains are compared value by value.

**Dry run (`[1, 2, 3, 2, 1]`):**

| Step | fast on | previous chain | slow on |
|---|---|---|---|
| start | 1 | empty | 1 |
| after pass 1 | 3 | 1 | 2 |
| after pass 2 | last 1 | 2 → 1 | 3 |
| odd length: step past middle | last 1 | 2 → 1 | second 2 |

Comparing `2 → 1` with `2 → 1` matches, so the result is `true`.

**Time complexity:** O(n), where n is the number of nodes: one walk plus one comparison pass.

**Space complexity:** O(1) auxiliary. The list is changed in place (allowed by the problem).

**Edge cases:** `null` and a one-node list never enter the loop and compare nothing, so both return `true`. Even lengths leave `fast` as `null` and skip nothing.

**Additional test:** `[1, 2, 3, 4, 2, 1]` returns `false` (asserted above).

### Solution 49: Loop Start With a Fixed Gap

```js
const assert = require('node:assert/strict');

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

function loopStartByGap(head) {
  let slow = head;
  let fast = head;
  let meeting = null;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      meeting = slow;
      break;
    }
  }
  if (meeting === null) {
    return null;
  }
  let loopLength = 1;
  for (let node = meeting.next; node !== meeting; node = node.next) {
    loopLength += 1;
  }
  let behind = head;
  let ahead = head;
  for (let step = 0; step < loopLength; step += 1) {
    ahead = ahead.next;
  }
  // When behind reaches the loop's first node, ahead has gone exactly one lap
  // (loopLength steps in a loop of loopLength nodes), so it is on the same node.
  while (behind !== ahead) {
    behind = behind.next;
    ahead = ahead.next;
  }
  return behind;
}

const lasso = buildChain([1, 2, 3, 4, 5], 2);
assert.equal(loopStartByGap(lasso).value, 3);
assert.equal(loopStartByGap(buildChain([1, 2, 3], 0)).value, 1);
assert.equal(loopStartByGap(buildChain([1, 2, 3])), null);
assert.equal(loopStartByGap(null), null);
assert.equal(loopStartByGap(buildChain([9], 0)).value, 9);
assert.equal(loopStartByGap(buildChain([1, 2, 3, 4, 5, 6], 4)).value, 5); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** First slow and fast find any node inside the loop, and one lap from it counts the loop length `L`. Then `ahead` is placed `L` nodes in front of `behind`. When `behind` steps onto the loop's first node, `ahead` has walked `L` steps inside a loop of `L` nodes, so it is back on that same node. Before that moment they cannot be on the same node, so the first meeting is the loop start.

**Dry run (`[1, 2, 3, 4, 5]`, tail joins node 3):**

| Step | behind | ahead |
|---|---|---|
| loop length counted | - | - |
| `L = 3`, ahead moved 3 | 1 | 4 |
| move both | 2 | 5 |
| move both | 3 | 3 |

They meet on the node holding 3.

**Time complexity:** O(n), where n is the number of distinct nodes: detection, one lap, then at most n steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list or a list that ends returns `null`. A single node pointing at itself has `L = 1` and returns that node. A loop starting at the head has `behind` and `ahead` meet after `L` moves, back at the head.

**Additional test:** `[1, 2, 3, 4, 5, 6]` joined back to index 4 returns the node holding 5 (asserted above).

### Solution 50: A Loop-Aware Chain Toolkit

```js
const assert = require('node:assert/strict');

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

class ChainInspector {
  constructor(head) {
    this.head = head;
  }

  meetingNode() {
    let slow = this.head;
    let fast = this.head;
    while (fast !== null && fast.next !== null) {
      slow = slow.next;
      fast = fast.next.next;
      if (slow === fast) {
        return slow;
      }
    }
    return null;
  }

  hasLoop() {
    return this.meetingNode() !== null;
  }

  loopLength() {
    const meeting = this.meetingNode();
    if (meeting === null) {
      return 0;
    }
    let length = 1;
    for (let node = meeting.next; node !== meeting; node = node.next) {
      length += 1;
    }
    return length;
  }

  loopStart() {
    const meeting = this.meetingNode();
    if (meeting === null) {
      return null;
    }
    let first = this.head;
    let inside = meeting;
    while (first !== inside) {
      first = first.next;
      inside = inside.next;
    }
    return first;
  }

  size() {
    if (!this.hasLoop()) {
      let count = 0;
      for (let node = this.head; node !== null; node = node.next) {
        count += 1;
      }
      return count;
    }
    return this.leadIn() + this.loopLength();
  }

  leadIn() {
    const start = this.loopStart();
    let count = 0;
    for (let node = this.head; node !== start; node = node.next) {
      count += 1;
    }
    return count;
  }

  middleValue() {
    if (this.head === null || this.hasLoop()) {
      return null;
    }
    let slow = this.head;
    let fast = this.head;
    while (fast !== null && fast.next !== null) {
      slow = slow.next;
      fast = fast.next.next;
    }
    return slow.value;
  }

  nthFromEnd(n) {
    if (this.hasLoop()) {
      return null;
    }
    let lead = this.head;
    for (let step = 0; step < n; step += 1) {
      if (lead === null) {
        return null;
      }
      lead = lead.next;
    }
    let trail = this.head;
    while (lead !== null) {
      lead = lead.next;
      trail = trail.next;
    }
    return trail === null ? null : trail.value;
  }

  describe() {
    if (this.head === null) {
      return 'empty';
    }
    if (!this.hasLoop()) {
      return `rope of ${this.size()} nodes`;
    }
    if (this.loopStart() === this.head) {
      return `ring of ${this.loopLength()} nodes`;
    }
    return `lasso: ${this.leadIn()} before a loop of ${this.loopLength()}`;
  }
}

const lasso = new ChainInspector(buildChain([1, 2, 3, 4, 5], 2));
assert.equal(lasso.hasLoop(), true);
assert.equal(lasso.loopLength(), 3);
assert.equal(lasso.loopStart().value, 3);
assert.equal(lasso.size(), 5);
assert.equal(lasso.describe(), 'lasso: 2 before a loop of 3');
assert.equal(lasso.middleValue(), null);
const rope = new ChainInspector(buildChain([1, 2, 3, 4, 5]));
assert.equal(rope.middleValue(), 3);
assert.equal(rope.nthFromEnd(2), 4);
assert.equal(rope.nthFromEnd(6), null);
assert.equal(rope.describe(), 'rope of 5 nodes');
assert.equal(new ChainInspector(buildChain([1, 2, 3], 0)).describe(), 'ring of 3 nodes');
assert.equal(new ChainInspector(null).describe(), 'empty');
assert.equal(new ChainInspector(buildChain([1, 2, 3, 4])).middleValue(), 3); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** Every method starts from one shared helper, `meetingNode()`, which runs slow and fast and returns the meeting node or `null`. The loop methods build on it: a lap from the meeting node gives the length, and moving one pointer from the head and one from the meeting node finds the start. The list-that-ends methods return `null` when a loop exists, then use the middle template and the gap template. `size()` adds the lead-in to the loop length.

**Dry run (`describe()` on `[1, 2, 3, 4, 5]` with the tail joined to node 3):**

| Step | result |
|---|---|
| head is not `null` | continue |
| `hasLoop()` | slow and fast meet on 5, so true |
| `loopStart()` | pointers from node 1 and node 5 meet on 3 |
| it is not the head | so not a ring |
| `leadIn()` counts nodes 1, 2 | 2 |
| `loopLength()` | 3 |

The result is `'lasso: 2 before a loop of 3'`.

**Time complexity:** O(n) per method, where n is the number of distinct nodes.

**Space complexity:** O(1) auxiliary for every method.

**Edge cases:** An empty list is `'empty'`, has size 0 and returns `null` from the value methods. `nthFromEnd` with `n` larger than the length returns `null` once `lead` runs off the end. A loop that includes the head is a ring.

**Additional test:** `[1, 2, 3, 4]` has `middleValue()` equal to 3, the second middle (asserted above).
