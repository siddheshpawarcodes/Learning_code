# Mixed Data Structure Interview Problems: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 8** · **Level 3**
> **Prerequisites:** [Mixed Array and String Interview Problems](../02-array-and-string-interview-problems/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Reverse, merge, cut, fold and sort linked lists without losing the rest of the list.
- Build designs (min and max stacks, queue from stacks, LRU cache, iterators, tries) with the cost per operation the statement demands.
- Combine two structures (map plus list, array plus map, heap plus map) and say what each one is for.
- Solve tree questions (bounds for a BST, lowest common ancestor, serialization) with recursion or an explicit stack.
- Model a story as a graph (courses, islands, accounts, towns) and choose topological order, BFS or union-find.
- Use heaps for top-k and running-median questions, and compare them with sorting.
- Write the justification sentence an interviewer wants: operations, chosen structure, trade-off, complexity with named variables.

## The concept in brief

A data-structure interview problem rarely names its structure. You list the operations the problem needs, write the cost each must have, and pick the structure whose cheap operation matches. When one structure is not enough you keep two and let a map join them (key to node, value to position, name to score).

| Pairing | What it buys |
|---|---|
| Map + doubly linked list | find by key and reorder in O(1): LRU cache |
| Stack + parallel stack | O(1) minimum or maximum of what remains |
| Array + map | O(1) random pick with O(1) removal |
| Map + heap | top-k of counts or scores; stale heap entries are skipped (lazy deletion) |
| Parent array (union-find) | merge groups and ask "same group?" in almost O(1) |
| Adjacency list + counters | topological order, cycle detection |

## Syntax and important rules

- Designs are classes: `class Name { constructor(...) {...} method() {...} }`. State lives on `this`; helper methods get descriptive names.
- Every starter assumes the helpers below (paste them above your code). Solutions paste what they use, so each solution runs on its own.

```js
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }
class TreeNode { constructor(value, left = null, right = null) { this.value = value; this.left = left; this.right = right; } }
```

- Tests build trees by hand: `new TreeNode(1, new TreeNode(2), new TreeNode(3))`. A missing child is `null`.
- A **dummy head** (a fake node before the real head) removes "what if the head changes" branches.
- For heaps, solutions paste a small `MinHeap` taking an `isBefore(a, b)` comparator, as in the lesson. `sort` is allowed where it is the sensible tool.
- Say what `n`, `k`, `V`, `E` mean in every complexity statement; separate auxiliary space from total space.
- Where the statement promises O(1) per operation, a slower solution counts as wrong even if its outputs are right.

## Worked examples

### Worked Example 1: Middle of a Chain

**Task:** return the value of the middle node of a non-empty linked list (the second middle when the length is even).
**By hand:** `[1,2,3,4]`: two middles, 2 and 3, so answer 3.
**Idea:** two walkers; `fast` moves two steps while `slow` moves one. When `fast` runs out, `slow` is in the middle.

```text
slow = fast = head
while fast and fast.next: slow = slow.next; fast = fast.next.next
return slow.value
```

```js
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }

function middleValue(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  return slow.value;
}

console.log(middleValue(fromArray([1, 2, 3, 4])), middleValue(fromArray([7])));
```

```output
3 7
```

Time O(n), space O(1), where n is the number of nodes.

### Worked Example 2: Nodes on Each Level

**Task:** given a binary tree, return how many nodes each level has, top to bottom.
**By hand:** root with two children, and one grandchild: `[1, 2, 1]`.
**Idea:** a queue holds the current level; process exactly `queue.length` nodes (the level size), pushing their children for the next round.

```js
class TreeNode { constructor(value, left = null, right = null) { this.value = value; this.left = left; this.right = right; } }

function levelSizes(root) {
  const sizes = [];
  if (root === null) return sizes;
  let level = [root];
  while (level.length > 0) {
    sizes.push(level.length);
    const nextLevel = [];
    for (const node of level) {
      if (node.left !== null) nextLevel.push(node.left);
      if (node.right !== null) nextLevel.push(node.right);
    }
    level = nextLevel;
  }
  return sizes;
}

const tree = new TreeNode(1, new TreeNode(2, new TreeNode(4)), new TreeNode(3));
console.log(levelSizes(tree).join(' '), levelSizes(null).length);
```

```output
1 2 1 0
```

Time O(n), space O(w), where w is the widest level.

## How to use this file

1. Before any code, write the justification sentence: "operations / structure / trade-off".
2. Try the problem, then use the hints one at a time. Hint 3 is an idea, not code.
3. Run your own tests, including the empty and one-item cases.
4. Compare with the solution: not only the output, but the structure choice and the complexity.
5. Redo any problem you needed Hint 3 for, two days later, from a blank file.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 01 | Flip the Chain | Beginner | Reverse a list with three pointers |
| 02 | Spot the Loop | Beginner | Detect a cycle with a visited set |
| 03 | Zip Two Sorted Chains | Beginner | Merge with a dummy head |
| 04 | Strip a Value From the Chain | Beginner | Delete every match, head included |
| 05 | Track the Largest Value | Beginner | Parallel stack for the maximum |
| 06 | Two Piles Make a Line | Beginner | Queue from two stacks |
| 07 | Visit Counter | Beginner | Map-backed class |
| 08 | First Repeat in the Chain | Beginner | Set while walking a list |
| 09 | Sum of Left Leaves | Beginner | Tree recursion with a flag |
| 10 | Find the Town Judge | Beginner | Graph degrees |
| 11 | Peek Ahead Iterator | Beginner | Iterator with one item of lookahead |
| 12 | Mutual Followers | Beginner | Map of Sets |
| 13 | Delete Without the Head | Beginner | Remove a node given only that node |
| 14 | One Value Tree | Beginner | Tree check with an early exit |
| 15 | Word Book Prefix Check | Beginner | Trie insert, search, prefix |
| 16 | Courses Ready to Start | Beginner | In-degrees of a graph |
| 17 | Keep the Three Best | Beginner | Heap of size k |
| 18 | Odd Positions First | Beginner | Two chains stitched together |
| 19 | Cache That Remembers Order | Beginner | LRU with a Map alone |
| 20 | How Long Is the Loop | Beginner | Cycle length |
| 21 | Break the Cycle | Basic | Find the loop start and break it |
| 22 | BST Check With Bounds | Basic | Validate a BST with low and high |
| 23 | Lowest Shared Boss | Basic | Lowest common ancestor |
| 24 | Island Count by Merging | Basic | Union-find on a grid |
| 25 | Pick Random With Removal | Basic | Array plus map |
| 26 | Walk a Nested List | Basic | Iterator with an explicit stack |
| 27 | Palindrome Chain by Halving | Basic | Reverse the second half |
| 28 | Busiest Numbers by Bucket | Basic | Top-k by frequency buckets |
| 29 | Suggest by Prefix | Basic | Trie collection |
| 30 | Overlay Two Trees | Basic | Recursive merge of trees |
| 31 | Order the Course Plan | Intermediate | Topological order, cycle test |
| 32 | Copy Every Town | Intermediate | Clone a graph with a map |
| 33 | Connect Ropes at Minimum Cost | Intermediate | Min-heap greedy |
| 34 | Min Stack in Constant Space | Intermediate | Encode the minimum in the values |
| 35 | Sort the Chain | Intermediate | Merge sort on a list |
| 36 | Fold the Chain | Intermediate | Middle, reverse, interleave |
| 37 | Tree to Text and Back | Intermediate | Serialize and rebuild a tree |
| 38 | Distance Between Two Nodes | Intermediate | LCA plus depths |
| 39 | Shorten Words to Roots | Intermediate | Trie shortest prefix |
| 40 | Middle of a Growing Stream | Intermediate | Median with two heaps |
| 41 | Evict the Stalest Entry | Medium | LRU: map plus doubly linked list |
| 42 | Pop the Largest Out of a Stack | Medium | Stack with removal from the middle |
| 43 | Accounts That Share an Email | Medium | Union-find with maps |
| 44 | Leaderboard With Stale Entries | Medium | Heap plus map, lazy deletion |
| 45 | News Feed of the Latest Ten | Medium | Merge lists with a heap |
| 46 | Flatten Child Chains | Medium | Multilevel list flattening |
| 47 | Islands as Land Is Added | Medium | Online union-find |
| 48 | Dictionary With Wildcard Search | Medium | Trie with backtracking |
| 49 | Pop the Most Frequent | Medium | Stack of stacks by frequency |
| 50 | Queue That Knows Its Minimum | Medium | Two stacks, each with a minimum |

## Problems

### Problem 01: Flip the Chain

- **Difficulty:** Beginner
- **Concepts:** linked list, reversal, three pointers
- **Problem description:** Reverse a singly linked list in place and return the new head. Reversing is the building block of many harder list questions.
- **Input:** `head`, the first `ListNode` or `null`.
- **Output:** the head of the reversed list.
- **Constraints:** `0 <= n <= 10000` nodes; reuse the nodes, do not create new ones.
- **Example:**

  ```text
  Input:  reverseChain(1 -> 2 -> 3)
  Output: 3 -> 2 -> 1
  Input:  reverseChain(null)
  Output: null
  ```

- **Explanation:** every arrow is turned around, so the old tail becomes the head.
- **Hints:**
  - **Hint 1:** What do you lose if you turn a node's arrow before saving where it pointed?
  - **Hint 2:** Keep `previous`, `current` and the saved `next`.
  - **Hint 3:** Loop: save `next = current.next`; set `current.next = previous`; move `previous = current`, `current = next`. Answer: `previous`.
- **Starter code:**

  ```js
  function reverseChain(head) {
    // TODO: reverse the arrows and return the new head
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Spot the Loop

- **Difficulty:** Beginner
- **Concepts:** linked list, cycle, `Set`
- **Problem description:** A list may be corrupted so that a node's `next` points back to an earlier node. Report whether the list loops forever. Use a set of visited nodes (extra memory is fine here).
- **Input:** `head`, the first node or `null`.
- **Output:** `true` if walking `next` never reaches `null`, otherwise `false`.
- **Constraints:** `0 <= n <= 10000` nodes.
- **Example:**

  ```text
  Input:  hasLoop(1 -> 2 -> 3 -> back to 2)
  Output: true
  Input:  hasLoop(1 -> 2 -> 3)
  Output: false
  ```

- **Explanation:** in the first list the walk visits node 2 a second time.
- **Hints:**
  - **Hint 1:** How would you notice that you have been somewhere before?
  - **Hint 2:** A `Set` can hold node objects, not only numbers.
  - **Hint 3:** Walk; if the current node is already in the set return `true`; otherwise add it. Reaching `null` means `false`.
- **Starter code:**

  ```js
  function hasLoop(head) {
    // TODO: return true when the list contains a cycle
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Zip Two Sorted Chains

- **Difficulty:** Beginner
- **Concepts:** linked list, merge, dummy head
- **Problem description:** Merge two ascending sorted lists into one ascending list by relinking the existing nodes. When values tie, take the node from the first list first.
- **Input:** `first`, `second`: heads of sorted lists (either may be `null`).
- **Output:** the head of the merged list.
- **Constraints:** each list has at most 5000 nodes.
- **Example:**

  ```text
  Input:  zipChains(1 -> 4, 2 -> 3 -> 5)
  Output: 1 -> 2 -> 3 -> 4 -> 5
  Input:  zipChains(null, 7)
  Output: 7
  ```

- **Explanation:** at each step the smaller front node is appended.
- **Hints:**
  - **Hint 1:** Which two nodes can be the next one in the answer?
  - **Hint 2:** A dummy head node avoids special-casing the first append.
  - **Hint 3:** `tail = dummy`; while both exist, attach the smaller (ties: `first`) and advance it; then attach the non-empty rest; return `dummy.next`.
- **Starter code:**

  ```js
  function zipChains(first, second) {
    // TODO: merge the two sorted lists
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Strip a Value From the Chain

- **Difficulty:** Beginner
- **Concepts:** linked list, deletion, dummy head
- **Problem description:** Remove every node whose value equals `target`, including nodes at the front, and return the head.
- **Input:** `head`, `target` (a number).
- **Output:** the head of the list without matching nodes.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  stripValue(6 -> 6 -> 1 -> 6 -> 2, 6)
  Output: 1 -> 2
  Input:  stripValue(5 -> 5, 5)
  Output: null
  ```

- **Explanation:** even the first two nodes go, so the head changes.
- **Hints:**
  - **Hint 1:** What is awkward about deleting the head?
  - **Hint 2:** Put a dummy node in front, then work with `previous` and `current`.
  - **Hint 3:** If `previous.next.value === target` skip it with `previous.next = previous.next.next`; otherwise move `previous` forward.
- **Starter code:**

  ```js
  function stripValue(head, target) {
    // TODO: remove all nodes equal to target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Track the Largest Value

- **Difficulty:** Beginner
- **Concepts:** stack design, parallel stack, O(1)
- **Problem description:** Design `MaxTracker` with `push(value)`, `pop()` (returns the removed value) and `max()` (largest value currently stored, `undefined` when empty). All three must be O(1).
- **Input:** method calls with numbers.
- **Output:** as described per method.
- **Constraints:** `pop` is only called on a non-empty tracker.
- **Example:**

  ```text
  Input:  push(2) push(9) push(4) max() pop() pop() max()
  Output: 9, 4, 9, 2
  ```

- **Explanation:** after popping 4 and then 9 only 2 remains, so the maximum "rewinds" to 2.
- **Hints:**
  - **Hint 1:** Scanning for the maximum would cost O(n).
  - **Hint 2:** What if every stored item remembered the maximum at its depth?
  - **Hint 3:** Keep a second stack: push `max(value, top of second)`; pop both together; `max()` reads the second stack's top.
- **Starter code:**

  ```js
  class MaxTracker {
    constructor() {
      // TODO: set up the two stacks
    }
    push(value) {}
    pop() {}
    max() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Two Piles Make a Line

- **Difficulty:** Beginner
- **Concepts:** queue from two stacks, amortized cost
- **Problem description:** Build a first-in-first-out queue `LineOfPiles` using only two arrays used as stacks (push and pop at the end only). Methods: `enqueue(value)`, `dequeue()`, `peek()`, `isEmpty()`.
- **Input:** method calls.
- **Output:** `dequeue` and `peek` return the oldest value; `isEmpty` returns a boolean.
- **Constraints:** `dequeue` and `peek` are only called on a non-empty queue; amortized O(1) per call.
- **Example:**

  ```text
  Input:  enqueue(1) enqueue(2) dequeue() enqueue(3) dequeue() dequeue()
  Output: 1, 2, 3
  ```

- **Explanation:** the oldest item leaves first even though a stack gives the newest first.
- **Hints:**
  - **Hint 1:** Pouring one stack into another reverses its order.
  - **Hint 2:** Keep an `inbox` for pushes and an `outbox` for removals.
  - **Hint 3:** When `outbox` is empty, pop everything from `inbox` into it; then the top of `outbox` is the oldest item.
- **Starter code:**

  ```js
  class LineOfPiles {
    constructor() {
      // TODO: inbox and outbox
    }
    enqueue(value) {}
    dequeue() {}
    peek() {}
    isEmpty() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Visit Counter

- **Difficulty:** Beginner
- **Concepts:** hash map, class design
- **Problem description:** Design `VisitCounter` with `visit(page)`, `countOf(page)` (0 for unknown pages) and `busiest()` (the page with the most visits; on a tie the alphabetically smaller page; `null` if nothing was visited).
- **Input:** page names as strings.
- **Output:** as described.
- **Constraints:** `visit` and `countOf` O(1); `busiest` may be O(p) for p distinct pages.
- **Example:**

  ```text
  Input:  visit(b) visit(a) visit(b) visit(a) countOf(a) busiest() countOf(z)
  Output: 2, a, 0
  ```

- **Explanation:** `a` and `b` both have 2 visits; `a` is alphabetically smaller.
- **Hints:**
  - **Hint 1:** What lookup gives a count by name quickly?
  - **Hint 2:** `counts.get(page) || 0` handles the unknown page.
  - **Hint 3:** In `busiest`, scan the map once, keeping the best page and its count; replace only on a larger count or an equal count with a smaller name.
- **Starter code:**

  ```js
  class VisitCounter {
    constructor() {
      // TODO
    }
    visit(page) {}
    countOf(page) {}
    busiest() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: First Repeat in the Chain

- **Difficulty:** Beginner
- **Concepts:** linked list, `Set`, first duplicate
- **Problem description:** Walk a list from the head and return the value of the first node whose value was already seen earlier. Return `null` when all values are distinct.
- **Input:** `head` of a list without a loop.
- **Output:** the repeated value or `null`.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  firstRepeat(3 -> 1 -> 4 -> 1 -> 3)
  Output: 1
  Input:  firstRepeat(1 -> 2 -> 3)
  Output: null
  ```

- **Explanation:** the second `1` is met before the second `3`.
- **Hints:**
  - **Hint 1:** What do you need to remember while walking?
  - **Hint 2:** A set answers "seen before?" in O(1).
  - **Hint 3:** For each node: if its value is in the set return it, else add it.
- **Starter code:**

  ```js
  function firstRepeat(head) {
    // TODO: return the first value seen twice, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Sum of Left Leaves

- **Difficulty:** Beginner
- **Concepts:** binary tree, recursion
- **Problem description:** A leaf is a node with no children. Return the sum of the values of all leaves that are the **left** child of their parent.
- **Input:** `root`, a `TreeNode` or `null`.
- **Output:** the sum (a number).
- **Constraints:** `0 <= n <= 10000`; a lone root is not a left leaf.
- **Example:**

  ```text
  Input:  sumLeftLeaves(3 with left 9, right 20 (left 15, right 7))
  Output: 24
  Input:  sumLeftLeaves(5)
  Output: 0
  ```

- **Explanation:** left leaves are 9 and 15.
- **Hints:**
  - **Hint 1:** A node cannot tell by itself whether it is a left child.
  - **Hint 2:** Let the parent check `node.left` before recursing.
  - **Hint 3:** `visit(node)`: if `node.left` is a leaf add its value, else recurse left; always recurse right.
- **Starter code:**

  ```js
  function sumLeftLeaves(root) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Find the Town Judge

- **Difficulty:** Beginner
- **Concepts:** graph modelling, in-degree and out-degree
- **Problem description:** In a town of people `1..n`, the judge trusts nobody and is trusted by everybody else. `trust` lists pairs `[a, b]`: `a` trusts `b`. Return the judge's label or `-1`.
- **Input:** `n`, `trust` (array of pairs).
- **Output:** the label or `-1`.
- **Constraints:** `1 <= n <= 1000`; no duplicate pairs.
- **Example:**

  ```text
  Input:  findJudge(3, [[1,3],[2,3]])
  Output: 3
  Input:  findJudge(3, [[1,3],[2,3],[3,1]])
  Output: -1
  ```

- **Explanation:** in the second case 3 trusts someone, so 3 is not a judge.
- **Hints:**
  - **Hint 1:** Each pair is a directed edge. What do the judge's edges look like?
  - **Hint 2:** Count edges out and edges in for every person.
  - **Hint 3:** `score[b] += 1`, `score[a] -= 1`; the judge's score is exactly `n - 1`.
- **Starter code:**

  ```js
  function findJudge(n, trust) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Peek Ahead Iterator

- **Difficulty:** Beginner
- **Concepts:** iterator design, lookahead
- **Problem description:** Design `PeekIterator` over an array. `next()` returns the next item and moves on, `peek()` returns the next item without moving, and `hasNext()` says whether items remain. Do not copy the array.
- **Input:** `items`, an array.
- **Output:** as described.
- **Constraints:** `next` and `peek` are only called when `hasNext()` is true; all methods O(1).
- **Example:**

  ```text
  Input:  PeekIterator([4, 7]): peek() next() peek() next() hasNext()
  Output: 4, 4, 7, 7, false
  ```

- **Explanation:** `peek` never advances; `next` does.
- **Hints:**
  - **Hint 1:** What single number describes how far you have read?
  - **Hint 2:** Store a position index, not a copy.
  - **Hint 3:** `peek` reads `items[position]`; `next` reads it and adds 1; `hasNext` is `position < items.length`.
- **Starter code:**

  ```js
  class PeekIterator {
    constructor(items) {
      // TODO
    }
    next() {}
    peek() {}
    hasNext() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Mutual Followers

- **Difficulty:** Beginner
- **Concepts:** map of sets, set intersection
- **Problem description:** Design `FollowBook` with `follow(user, target)`, `unfollow(user, target)` and `commonFollowing(a, b)`: the accounts that **both** `a` and `b` follow, sorted alphabetically.
- **Input:** user names as strings.
- **Output:** `commonFollowing` returns a sorted array (empty if none or unknown users).
- **Constraints:** following twice counts once; unfollowing someone you do not follow does nothing.
- **Example:**

  ```text
  Input:  follow(ann,x) follow(ann,y) follow(bob,y) follow(bob,z) commonFollowing(ann,bob)
  Output: ["y"]
  Input:  commonFollowing(ann, nobody)
  Output: []
  ```

- **Explanation:** only `y` is followed by both.
- **Hints:**
  - **Hint 1:** What should each user's follows be stored in so duplicates vanish?
  - **Hint 2:** A `Map` from user to a `Set` of targets.
  - **Hint 3:** Loop over the smaller set and keep targets present in the other; sort the result.
- **Starter code:**

  ```js
  class FollowBook {
    constructor() {
      // TODO
    }
    follow(user, target) {}
    unfollow(user, target) {}
    commonFollowing(a, b) {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Delete Without the Head

- **Difficulty:** Beginner
- **Concepts:** linked list, deleting from a node alone
- **Problem description:** You are given only a node in the middle of a singly linked list (never the last node), not the head. Delete that node from the list. The function returns nothing.
- **Input:** `node`, a `ListNode` that has a `next`.
- **Output:** nothing; the list visible from the head must no longer contain this node's value.
- **Constraints:** `node.next` is not `null`.
- **Example:**

  ```text
  Input:  list 1 -> 2 -> 3 -> 4, node = the node holding 2
  After:  1 -> 3 -> 4
  ```

- **Explanation:** nothing can reach the node before it, so the node becomes a copy of its successor.
- **Hints:**
  - **Hint 1:** Without the previous node you cannot change its arrow.
  - **Hint 2:** What if this node took over the next node's identity?
  - **Hint 3:** Copy `node.next.value` into `node`, then set `node.next = node.next.next`.
- **Starter code:**

  ```js
  function deleteWithoutHead(node) {
    // TODO: remove this node using only the node itself
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: One Value Tree

- **Difficulty:** Beginner
- **Concepts:** binary tree, recursion, early exit
- **Problem description:** Return `true` when every node in the binary tree holds the same value. An empty tree counts as `true`.
- **Input:** `root`, a `TreeNode` or `null`.
- **Output:** a boolean.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  isOneValue(1 with children 1 and 1)
  Output: true
  Input:  isOneValue(2 with children 2 and 5)
  Output: false
  ```

- **Explanation:** the second tree contains a 5.
- **Hints:**
  - **Hint 1:** Compare against what, exactly?
  - **Hint 2:** Remember the root's value and test every node against it.
  - **Hint 3:** `check(node)`: `null` is fine; a different value fails; otherwise both children must pass.
- **Starter code:**

  ```js
  function isOneValue(root) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Word Book Prefix Check

- **Difficulty:** Beginner
- **Concepts:** trie, insert, search, prefix
- **Problem description:** Design `WordBook` as a trie of lowercase words: `add(word)`, `has(word)` (the exact word was added) and `hasPrefix(prefix)` (some added word starts with it).
- **Input:** lowercase strings.
- **Output:** booleans.
- **Constraints:** each operation O(length of the string); the empty prefix is never tested.
- **Example:**

  ```text
  Input:  add(cart) has(car) hasPrefix(car) has(cart)
  Output: false, true, true
  ```

- **Explanation:** `car` is on a path of the trie but no word ends there.
- **Hints:**
  - **Hint 1:** Words that start alike should share their start.
  - **Hint 2:** Each node: a `Map` letter to child and an `isWord` flag.
  - **Hint 3:** Write one helper `walk(text)` returning the node reached or `null`; `has` needs `isWord`, `hasPrefix` needs only a node.
- **Starter code:**

  ```js
  class WordBook {
    constructor() {
      // TODO: a root node
    }
    add(word) {}
    has(word) {}
    hasPrefix(prefix) {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Courses Ready to Start

- **Difficulty:** Beginner
- **Concepts:** graph modelling, in-degree
- **Problem description:** Courses are numbered `0..count-1`. Each pair `[course, before]` says `before` must be finished first. Return, ascending, the courses that can be started right now because they have no prerequisites.
- **Input:** `count`, `prerequisites`.
- **Output:** a sorted array of course numbers.
- **Constraints:** `1 <= count <= 1000`.
- **Example:**

  ```text
  Input:  readyCourses(4, [[1,0],[2,1],[3,1]])
  Output: [0]
  Input:  readyCourses(3, [])
  Output: [0, 1, 2]
  ```

- **Explanation:** only course 0 waits for nobody.
- **Hints:**
  - **Hint 1:** Think of each pair as an arrow into `course`.
  - **Hint 2:** A course with no arrow into it is ready.
  - **Hint 3:** Keep `waitingFor[course]`; add 1 per pair; return indexes still at 0.
- **Starter code:**

  ```js
  function readyCourses(count, prerequisites) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Keep the Three Best

- **Difficulty:** Beginner
- **Concepts:** min-heap of size k, top-k
- **Problem description:** Return the three highest scores, highest first (fewer if there are fewer scores). Do not sort the whole array: keep a min-heap of at most three scores. Paste a `MinHeap` like the lesson's.
- **Input:** `scores`, an array of numbers.
- **Output:** an array of up to three numbers, descending.
- **Constraints:** `0 <= n <= 100000`; duplicates count separately.
- **Example:**

  ```text
  Input:  topThree([5, 1, 9, 3, 7])
  Output: [9, 7, 5]
  Input:  topThree([4, 4])
  Output: [4, 4]
  ```

- **Explanation:** 9, 7 and 5 are the largest three.
- **Hints:**
  - **Hint 1:** Which of four candidates would you throw away?
  - **Hint 2:** The smallest, and a min-heap shows the smallest first.
  - **Hint 3:** Push each score; if size exceeds 3 pop once. Pop all, then reverse.
- **Starter code:**

  ```js
  function topThree(scores) {
    // TODO: use a min-heap of size 3
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Odd Positions First

- **Difficulty:** Beginner
- **Concepts:** linked list, relinking, two sub-chains
- **Problem description:** Regroup a list so that all nodes at odd positions (1st, 3rd, ...) come first, followed by nodes at even positions, keeping the original order inside each group. Judge by position, not by value. Reuse the nodes.
- **Input:** `head`.
- **Output:** the new head.
- **Constraints:** `0 <= n <= 10000`; O(1) extra space.
- **Example:**

  ```text
  Input:  oddPositionsFirst(10 -> 20 -> 30 -> 40 -> 50)
  Output: 10 -> 30 -> 50 -> 20 -> 40
  Input:  oddPositionsFirst(null)
  Output: null
  ```

- **Explanation:** positions 1, 3, 5 hold 10, 30, 50.
- **Hints:**
  - **Hint 1:** Build two chains while walking once.
  - **Hint 2:** Keep `odd`, `even` and remember the first even node.
  - **Hint 3:** While `even` and `even.next` exist: `odd.next = even.next; odd = odd.next; even.next = odd.next; even = even.next`. Finally `odd.next = firstEven`.
- **Starter code:**

  ```js
  function oddPositionsFirst(head) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Cache That Remembers Order

- **Difficulty:** Beginner
- **Concepts:** LRU cache, `Map` insertion order
- **Problem description:** Design `MapCache(capacity)` with `get(key)` (value or `-1`) and `put(key, value)`. Using a key (get or put) makes it the most recent. When a `put` would exceed `capacity`, evict the least recently used key. Use only a `Map`, relying on its insertion order.
- **Input:** `capacity >= 1`; keys and values are numbers.
- **Output:** `get` returns the value or `-1`.
- **Constraints:** O(1) per operation.
- **Example:**

  ```text
  Input:  MapCache(2): put(1,1) put(2,2) get(1) put(3,3) get(2) get(1)
  Output: 1, -1, 1
  ```

- **Explanation:** after `get(1)`, key 2 is the stalest, so `put(3,3)` evicts it.
- **Hints:**
  - **Hint 1:** A `Map` iterates oldest insertion first.
  - **Hint 2:** Delete then set a key to move it to the end.
  - **Hint 3:** The stalest key is `map.keys().next().value`.
- **Starter code:**

  ```js
  class MapCache {
    constructor(capacity) {
      // TODO
    }
    get(key) {}
    put(key, value) {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: How Long Is the Loop

- **Difficulty:** Beginner
- **Concepts:** linked list, cycle length, `Map`
- **Problem description:** Return the number of nodes inside the cycle of a list, or `0` when it has no cycle. (The nodes before the cycle do not count.)
- **Input:** `head`, the first node or `null`.
- **Output:** the cycle length.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  loopLength(1 -> 2 -> 3 -> 4 -> back to 2)
  Output: 3
  Input:  loopLength(1 -> 2)
  Output: 0
  ```

- **Explanation:** the loop is 2, 3, 4.
- **Hints:**
  - **Hint 1:** The first repeated node is where the loop starts.
  - **Hint 2:** Remember the step number at which each node was first seen.
  - **Hint 3:** On meeting a node seen at step `s` now at step `t`, the answer is `t - s`.
- **Starter code:**

  ```js
  function loopLength(head) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Break the Cycle

- **Difficulty:** Basic
- **Concepts:** linked list, cycle start, fast and slow pointers
- **Problem description:** A list may contain a loop. Break it by setting the `next` of the last node inside the loop (the node that points back) to `null`, so the list becomes a normal list. Use O(1) extra space. Return the head.
- **Input:** `head`, the first node or `null`.
- **Output:** the same head, with the loop removed (unchanged when there is no loop).
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  cutLoop(1 -> 2 -> 3 -> 4 -> back to 2)
  After:  1 -> 2 -> 3 -> 4
  Input:  cutLoop(1 -> 2)
  After:  1 -> 2
  ```

- **Explanation:** node 4 pointed back to 2; its `next` becomes `null`.
- **Hints:**
  - **Hint 1:** First detect the loop with a slow and a fast pointer.
  - **Hint 2:** After they meet, restart one pointer at the head and move both one step at a time: they meet at the loop's first node.
  - **Hint 3:** If the loop starts at the head, walk until `fast.next === head`. Otherwise advance both while `slow.next !== fast.next`; then `fast` is the last loop node.
- **Starter code:**

  ```js
  function cutLoop(head) {
    // TODO: remove the loop in O(1) space, return head
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: BST Check With Bounds

- **Difficulty:** Basic
- **Concepts:** BST validation, recursion with bounds
- **Problem description:** Return `true` when a binary tree is a valid binary search tree: every value in a node's left subtree is strictly smaller, and every value in its right subtree strictly larger. Checking only the parent and child is not enough.
- **Input:** `root`, a `TreeNode` or `null`.
- **Output:** a boolean.
- **Constraints:** values are numbers; duplicates make the tree invalid.
- **Example:**

  ```text
  Input:  isBst(5 with left 1, right 8 (left 6, right 9))
  Output: true
  Input:  isBst(5 with left 1, right 8 (left 4, right 9))
  Output: false
  ```

- **Explanation:** in the second tree 4 sits in the right subtree of 5 but is smaller than 5.
- **Hints:**
  - **Hint 1:** What range of values is allowed at each position?
  - **Hint 2:** Pass a `low` and a `high` bound down the recursion.
  - **Hint 3:** `check(node, low, high)`: fail if `value <= low` or `value >= high`; go left with `high = value`, right with `low = value`. Start with `-Infinity` and `Infinity`.
- **Starter code:**

  ```js
  function isBst(root) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Lowest Shared Boss

- **Difficulty:** Basic
- **Concepts:** binary tree, lowest common ancestor
- **Problem description:** In an organisation chart stored as a binary tree, return the value of the lowest node that has both `p` and `q` in its subtree (a node counts as being in its own subtree).
- **Input:** `root`, and two different values `p`, `q` that both exist in the tree (values are unique).
- **Output:** the value of the lowest common ancestor.
- **Constraints:** `2 <= n <= 10000`.
- **Example:**

  ```text
  Input:  lowestSharedBoss(3 (5 (6, 2), 1), 6, 2)
  Output: 5
  Input:  lowestSharedBoss(3 (5 (6, 2), 1), 5, 1)
  Output: 3
  ```

- **Explanation:** 5 is above both 6 and 2; 3 is the lowest above 5 and 1.
- **Hints:**
  - **Hint 1:** Ask each subtree "do you contain p or q?".
  - **Hint 2:** A node that gets an answer from both sides is the meeting point.
  - **Hint 3:** `find(node)`: `null` gives `null`; a node equal to `p` or `q` returns itself; else search both sides: both non-null returns `node`, otherwise return the non-null one.
- **Starter code:**

  ```js
  function lowestSharedBoss(root, p, q) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Island Count by Merging

- **Difficulty:** Basic
- **Concepts:** union-find, grid as a graph
- **Problem description:** A grid holds `1` (land) and `0` (water). An island is a group of land cells joined up, down, left or right. Count the islands using union-find: start with every land cell as its own island and merge neighbouring land cells.
- **Input:** `grid`, an array of rows of `0`/`1`.
- **Output:** the number of islands.
- **Constraints:** up to `100 x 100` cells; an empty grid has 0 islands.
- **Example:**

  ```text
  Input:  countIslands([[1,1,0],[0,1,0],[0,0,1]])
  Output: 2
  Input:  countIslands([[0,0]])
  Output: 0
  ```

- **Explanation:** the top-left L shape is one island, the lone cell at the bottom right another.
- **Hints:**
  - **Hint 1:** Number each cell `row * width + column`.
  - **Hint 2:** Each successful merge of two different groups lowers the island count by one.
  - **Hint 3:** `islands = number of land cells`; for each land cell try its right and lower neighbour; if `union` returns true do `islands -= 1`.
- **Starter code:**

  ```js
  function countIslands(grid) {
    // TODO: use a UnionFind with find and union
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Pick Random With Removal

- **Difficulty:** Basic
- **Concepts:** array plus map, swap-remove
- **Problem description:** Design `RandomBag` of distinct numbers: `insert(value)` (returns `true` if it was absent), `remove(value)` (returns `true` if it was present) and `pick(roll)`, which returns the item at index `Math.floor(roll * size)` of your internal array (`roll` is a number from 0 up to but excluding 1, passed in so tests are repeatable). All O(1) average.
- **Input:** numbers; `roll` in `[0, 1)`.
- **Output:** booleans for `insert`/`remove`; a stored number for `pick`.
- **Constraints:** `pick` is only called on a non-empty bag.
- **Example:**

  ```text
  Input:  insert(5) insert(5) insert(7) remove(5) pick(0.9)
  Output: true, false, true, true, 7
  ```

- **Explanation:** after removing 5 only 7 remains.
- **Hints:**
  - **Hint 1:** Random access needs an array; finding a value needs a map.
  - **Hint 2:** Removing from the middle of an array is O(n), unless the hole is filled by the last item.
  - **Hint 3:** Map value to index. To remove: move the last item into the removed slot, update its index, pop, delete the map entry.
- **Starter code:**

  ```js
  class RandomBag {
    constructor() {
      // TODO: items array and index map
    }
    insert(value) {}
    remove(value) {}
    pick(roll) {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Walk a Nested List

- **Difficulty:** Basic
- **Concepts:** iterator, explicit stack, nested arrays
- **Problem description:** A list contains numbers and further lists, nested to any depth, like `[1, [2, [3]], 4]`. Design `NestedWalker` with `hasNext()` and `next()` that hand out the numbers in left-to-right order **lazily**: do not flatten the whole list up front.
- **Input:** `list`, a nested array of numbers.
- **Output:** `next()` returns the next number; `hasNext()` a boolean.
- **Constraints:** `next` is only called when `hasNext()` is true; empty inner lists may appear.
- **Example:**

  ```text
  Input:  NestedWalker([1, [2, [3]], 4]): next() until hasNext() is false
  Output: 1, 2, 3, 4
  Input:  NestedWalker([[], [[]]]): hasNext()
  Output: false
  ```

- **Explanation:** empty inner lists contain no numbers.
- **Hints:**
  - **Hint 1:** Where are you in each open list?
  - **Hint 2:** Keep a stack of frames, each with a list and a position.
  - **Hint 3:** In `hasNext`: pop finished frames; if the current item is a list, step past it and push a frame for it; stop when it is a number.
- **Starter code:**

  ```js
  class NestedWalker {
    constructor(list) {
      // TODO: a stack of frames
    }
    hasNext() {}
    next() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Palindrome Chain by Halving

- **Difficulty:** Basic
- **Concepts:** linked list, middle, reverse, restore
- **Problem description:** Return `true` when the values of a list read the same forwards and backwards, using O(1) extra space (no array copy). The list must be back in its original order when you return.
- **Input:** `head`.
- **Output:** a boolean.
- **Constraints:** `0 <= n <= 10000`; an empty list is a palindrome.
- **Example:**

  ```text
  Input:  isPalindromeChain(1 -> 2 -> 2 -> 1)
  Output: true
  Input:  isPalindromeChain(1 -> 2 -> 3)
  Output: false
  ```

- **Explanation:** the second half reversed (1, 2) matches the first half.
- **Hints:**
  - **Hint 1:** Compare the first half with the reversed second half.
  - **Hint 2:** Find the end of the first half with slow and fast pointers.
  - **Hint 3:** Reverse from `slow.next`, compare node by node while the reversed half has nodes, then reverse it again and reattach.
- **Starter code:**

  ```js
  function isPalindromeChain(head) {
    // TODO: O(1) extra space, restore the list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Busiest Numbers by Bucket

- **Difficulty:** Basic
- **Concepts:** frequency map, bucket by count, top-k
- **Problem description:** Return the `k` most frequent numbers of an array, most frequent first; numbers with equal counts come in ascending order. Solve it in O(n + d log d) style with buckets indexed by frequency instead of a heap (d is the number of distinct values).
- **Input:** `numbers`, `k`.
- **Output:** an array of `k` numbers.
- **Constraints:** `1 <= k <=` the number of distinct values.
- **Example:**

  ```text
  Input:  busiestNumbers([1, 1, 1, 2, 2, 3], 2)
  Output: [1, 2]
  Input:  busiestNumbers([4, 5, 4, 5, 6], 3)
  Output: [4, 5, 6]
  ```

- **Explanation:** in the second example 4 and 5 tie, and 4 is smaller.
- **Hints:**
  - **Hint 1:** Count first.
  - **Hint 2:** A count can be at most `n`, so an array index can stand for a count.
  - **Hint 3:** `buckets[count]` lists the numbers with that count; scan from `n` down to 1, sorting each bucket ascending, stop at `k` items.
- **Starter code:**

  ```js
  function busiestNumbers(numbers, k) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Suggest by Prefix

- **Difficulty:** Basic
- **Concepts:** trie, depth-first collection
- **Problem description:** Design `Suggester` with `add(word)` and `suggest(prefix, limit)`, which returns at most `limit` added words that start with `prefix`, in alphabetical order. A word equal to the prefix counts.
- **Input:** lowercase strings; `limit >= 1`.
- **Output:** an array of words.
- **Constraints:** words are added once each.
- **Example:**

  ```text
  Input:  add(car) add(cart) add(cat) add(dog) suggest(ca, 2)
  Output: ["car", "cart"]
  Input:  suggest(x, 5)
  Output: []
  ```

- **Explanation:** `car`, `cart`, `cat` match; the first two alphabetically are returned.
- **Hints:**
  - **Hint 1:** Walk to the prefix node first.
  - **Hint 2:** Visiting child letters in sorted order yields alphabetical words.
  - **Hint 3:** `collect(node, text)`: if `node.isWord` push `text`; for each sorted letter recurse; stop when `limit` words are found.
- **Starter code:**

  ```js
  class Suggester {
    constructor() {
      // TODO
    }
    add(word) {}
    suggest(prefix, limit) {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Overlay Two Trees

- **Difficulty:** Basic
- **Concepts:** binary tree, recursion, building a new tree
- **Problem description:** Overlay tree `b` on tree `a`: where both have a node at the same position the new node holds the **sum** of the two values; where only one has a node, copy that node. Return a new tree; do not change the inputs.
- **Input:** `a`, `b`: roots of trees (either may be `null`).
- **Output:** the root of the merged tree.
- **Constraints:** `0 <= n <= 5000` per tree.
- **Example:**

  ```text
  Input:  a = 1 (left 3), b = 2 (right 4)
  Output: 3 (left 3, right 4)
  Input:  overlayTrees(null, null)
  Output: null
  ```

- **Explanation:** roots add to 3; `a` only has a left child and `b` only a right child, so both are copied.
- **Hints:**
  - **Hint 1:** What if one of the two nodes is missing?
  - **Hint 2:** When both exist, build a node from the sum and recurse on the left pair and the right pair.
  - **Hint 3:** `merge(x, y)`: if `x` is `null` copy `y`; if `y` is `null` copy `x`; otherwise `new TreeNode(x.value + y.value, merge(x.left, y.left), merge(x.right, y.right))`.
- **Starter code:**

  ```js
  function overlayTrees(a, b) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Order the Course Plan

- **Difficulty:** Intermediate
- **Concepts:** graph modelling, topological order, cycle detection
- **Problem description:** Each pair `[course, before]` means `before` must be finished before `course`. Return one order in which all courses can be taken, or an empty array if a cycle makes it impossible. To make the answer unique: start with the ready courses in ascending order, and when a course is finished, add the courses it unlocks in the order their pairs appear in `prerequisites`; process courses first-in-first-out.
- **Input:** `count` (courses `0..count-1`), `prerequisites`.
- **Output:** an array with every course once, or `[]`.
- **Constraints:** `1 <= count <= 2000`.
- **Example:**

  ```text
  Input:  orderCourses(4, [[1,0],[2,0],[3,1],[3,2]])
  Output: [0, 1, 2, 3]
  Input:  orderCourses(2, [[0,1],[1,0]])
  Output: []
  ```

- **Explanation:** 3 needs both 1 and 2, so it comes last; the second plan is a cycle.
- **Hints:**
  - **Hint 1:** Vertices are courses; each pair is an edge `before -> course`.
  - **Hint 2:** Count prerequisites per course; courses at zero can go.
  - **Hint 3:** Queue the zero courses; take one, append it to the order, lower the count of the courses it unlocks and queue those reaching zero. If the order is shorter than `count`, return `[]`.
- **Starter code:**

  ```js
  function orderCourses(count, prerequisites) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Copy Every Town

- **Difficulty:** Intermediate
- **Concepts:** graph cloning, map from original to copy
- **Problem description:** Towns form an undirected graph: each `Town` has an `id` and a `neighbors` array of towns. Return a deep copy of the connected graph reachable from `start`: new `Town` objects with the same ids and the same connections. Cycles are common.
- **Input:** `start`, a `Town` or `null`.
- **Output:** the copy of `start`, or `null`.
- **Constraints:** up to 100 towns; ids are unique.
- **Example:**

  ```text
  Input:  copyTowns(A) where A - B, B - C, C - A
  Output: a new A' with neighbours B', C' that link to each other
  Input:  copyTowns(null)
  Output: null
  ```

- **Explanation:** no new town may point at an original town.
- **Hints:**
  - **Hint 1:** What happens if you copy neighbours recursively without remembering anything?
  - **Hint 2:** A `Map` from original to copy stops endless loops.
  - **Hint 3:** `copy(town)`: if in the map return its copy; else create the copy, store it **before** recursing, then copy each neighbour.
- **Starter code:**

  ```js
  class Town {
    constructor(id) {
      this.id = id;
      this.neighbors = [];
    }
  }

  function copyTowns(start) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Connect Ropes at Minimum Cost

- **Difficulty:** Intermediate
- **Concepts:** min-heap, greedy
- **Problem description:** Joining two ropes costs the sum of their lengths, and the joined rope is a new rope. Join all ropes into one with the smallest total cost. Use a min-heap (paste the lesson's `MinHeap`).
- **Input:** `lengths`, an array of positive integers.
- **Output:** the minimum total cost (0 for zero or one rope).
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  ropeCost([4, 3, 2, 6])
  Output: 29
  Input:  ropeCost([9])
  Output: 0
  ```

- **Explanation:** 2+3=5, then 4+5=9, then 6+9=15; total 5+9+15=29.
- **Hints:**
  - **Hint 1:** Short ropes are paid for again and again if joined late. Which should be joined first?
  - **Hint 2:** Always join the two shortest; you need "smallest two" repeatedly.
  - **Hint 3:** Heap all lengths; while size > 1 pop two, add their sum to `cost`, push the sum.
- **Starter code:**

  ```js
  function ropeCost(lengths) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Min Stack in Constant Space

- **Difficulty:** Intermediate
- **Concepts:** min stack, encoding, O(1) extra space
- **Problem description:** Design `ConstantMinStack` with `push(x)`, `pop()` (returns the value), `top()` and `min()`, all O(1), using one array of numbers plus a **single** number for the minimum (no second stack). Store in the array the difference between each value and the minimum at push time.
- **Input:** numbers.
- **Output:** `pop`/`top`/`min` return numbers.
- **Constraints:** `pop`, `top`, `min` are called only on a non-empty stack.
- **Example:**

  ```text
  Input:  push(5) push(3) push(7) min() pop() pop() min()
  Output: 3, 7, 3, 5
  ```

- **Explanation:** after the 3 is popped, the minimum returns to 5.
- **Hints:**
  - **Hint 1:** A negative difference marks a push that created a new minimum.
  - **Hint 2:** That difference also tells you the old minimum.
  - **Hint 3:** Push `x - min` (first push stores 0, `min = x`); if `x < min` set `min = x`. On pop of difference `d`: if `d < 0` the value is `min` and the old minimum is `min - d`; else the value is `min + d`.
- **Starter code:**

  ```js
  class ConstantMinStack {
    constructor() {
      // TODO: one array and one number
    }
    push(x) {}
    pop() {}
    top() {}
    min() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Sort the Chain

- **Difficulty:** Intermediate
- **Concepts:** linked list, merge sort, split
- **Problem description:** Sort a singly linked list ascending in O(n log n) time by relinking its nodes (no array copy). Ties keep their original order.
- **Input:** `head`.
- **Output:** the head of the sorted list.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  sortChain(4 -> 2 -> 1 -> 3)
  Output: 1 -> 2 -> 3 -> 4
  Input:  sortChain(null)
  Output: null
  ```

- **Explanation:** split, sort the halves, merge.
- **Hints:**
  - **Hint 1:** A list cannot be indexed, so which sort suits it?
  - **Hint 2:** Merge sort: a list splits in the middle with slow and fast pointers and merges in O(1) extra space.
  - **Hint 3:** Base case: zero or one node. Cut the list after the end of the first half, sort both halves recursively, merge (ties from the left half).
- **Starter code:**

  ```js
  function sortChain(head) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Fold the Chain

- **Difficulty:** Intermediate
- **Concepts:** linked list, middle, reverse, interleave
- **Problem description:** Reorder a list `L0 -> L1 -> ... -> Ln` into `L0 -> Ln -> L1 -> Ln-1 -> L2 -> ...` by relinking nodes in place, with O(1) extra space. Return nothing; the head stays the head.
- **Input:** `head`.
- **Output:** nothing; the list is changed.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  foldChain(1 -> 2 -> 3 -> 4 -> 5)
  After:  1 -> 5 -> 2 -> 4 -> 3
  Input:  foldChain(1 -> 2 -> 3 -> 4)
  After:  1 -> 4 -> 2 -> 3
  ```

- **Explanation:** alternately take from the front and from the back.
- **Hints:**
  - **Hint 1:** The back half read backwards is what you need.
  - **Hint 2:** Find the end of the first half, cut there, and reverse the second half.
  - **Hint 3:** Then zip: `next1 = a.next; next2 = b.next; a.next = b; b.next = next1; a = next1; b = next2` while `b` exists.
- **Starter code:**

  ```js
  function foldChain(head) {
    // TODO: change the list in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Tree to Text and Back

- **Difficulty:** Intermediate
- **Concepts:** tree serialization, preorder, sentinel
- **Problem description:** Write `serialize(root)` to turn a binary tree into a string, and `deserialize(text)` to rebuild an identical tree. Use preorder with `#` for a missing child, values separated by commas, so the tree needs no other information.
- **Input:** `root` for `serialize`; the string for `deserialize`.
- **Output:** a string, and a tree.
- **Constraints:** values are non-negative integers; the empty tree is `"#"`.
- **Example:**

  ```text
  Input:  serialize(1 (left 2, right 3 (left 4)))
  Output: "1,2,#,#,3,4,#,#,#"
  Input:  serialize(null)
  Output: "#"
  ```

- **Explanation:** preorder visits 1, 2, then 2's two empty children, then 3, 4 and their empties.
- **Hints:**
  - **Hint 1:** Without the `#` markers the shape would be ambiguous.
  - **Hint 2:** Deserialize reads tokens in the same order serialize wrote them.
  - **Hint 3:** `build()`: take the next token; `#` gives `null`; else create a node and set `left = build()`, then `right = build()`.
- **Starter code:**

  ```js
  function serialize(root) {
    // TODO
  }

  function deserialize(text) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Distance Between Two Nodes

- **Difficulty:** Intermediate
- **Concepts:** binary tree, lowest common ancestor, depth
- **Problem description:** Return the number of edges on the path between the nodes holding values `p` and `q` in a binary tree.
- **Input:** `root`, `p`, `q` (values exist and are unique; `p` may equal `q`).
- **Output:** the edge count.
- **Constraints:** `1 <= n <= 10000`.
- **Example:**

  ```text
  Input:  treeDistance(3 (5 (6, 2), 1), 6, 1)
  Output: 3
  Input:  treeDistance(3 (5 (6, 2), 1), 5, 5)
  Output: 0
  ```

- **Explanation:** 6 up to 5 up to 3, then down to 1: three edges.
- **Hints:**
  - **Hint 1:** Any path between two nodes bends at their lowest common ancestor.
  - **Hint 2:** Distance equals the depth of each below that ancestor, added.
  - **Hint 3:** Find the ancestor, then write `depthOf(node, value)` returning edges down to the value.
- **Starter code:**

  ```js
  function treeDistance(root, p, q) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Shorten Words to Roots

- **Difficulty:** Intermediate
- **Concepts:** trie, shortest matching prefix
- **Problem description:** Given a list of root words and a sentence, replace every word by the **shortest** root that is a prefix of it; words with no matching root stay unchanged.
- **Input:** `roots` (array of lowercase strings), `sentence` (words separated by single spaces).
- **Output:** the new sentence.
- **Constraints:** `roots` has at most 1000 entries.
- **Example:**

  ```text
  Input:  shortenWords(["cat","bat","rat"], "the cattle was rattled by the battery")
  Output: "the cat was rat by the bat"
  Input:  shortenWords(["a","aa"], "aaa")
  Output: "a"
  ```

- **Explanation:** for `aaa`, both `a` and `aa` match; the shortest wins.
- **Hints:**
  - **Hint 1:** Checking every root against every word is slow.
  - **Hint 2:** Put the roots in a trie; walk each word letter by letter.
  - **Hint 3:** Stop as soon as the current node ends a root; if the path breaks first, keep the whole word.
- **Starter code:**

  ```js
  function shortenWords(roots, sentence) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Middle of a Growing Stream

- **Difficulty:** Intermediate
- **Concepts:** running median, two heaps
- **Problem description:** Design `MedianStream` with `add(number)` and `median()`. The median is the middle value of all numbers added so far (the average of the two middle values when the count is even). `add` should be O(log n) and `median` O(1). Use a max-heap for the lower half and a min-heap for the upper half.
- **Input:** numbers.
- **Output:** `median()` returns a number.
- **Constraints:** `median` is called only after at least one `add`.
- **Example:**

  ```text
  Input:  add(5) median() add(2) median() add(8) median()
  Output: 5, 3.5, 5
  ```

- **Explanation:** sorted values are `[5]`, `[2, 5]`, `[2, 5, 8]`.
- **Hints:**
  - **Hint 1:** The median sits where the lower half meets the upper half.
  - **Hint 2:** Keep the halves within one item of each other in size.
  - **Hint 3:** Push into `lower`, move its top to `upper`, and if `upper` is bigger than `lower` move its top back. Odd count: top of `lower`; even: average of both tops.
- **Starter code:**

  ```js
  class MedianStream {
    constructor() {
      // TODO: lower (max-heap) and upper (min-heap)
    }
    add(number) {}
    median() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Evict the Stalest Entry

- **Difficulty:** Medium
- **Concepts:** LRU cache, map plus doubly linked list, sentinels
- **Problem description:** Design `StaleCache(capacity)` where using an entry (`get` or `put`) makes it the most recent. `get(key)` returns the value or `-1`. `put(key, value)` stores it and **returns the key that was evicted**, or `null` if nothing was. `stalestKey()` returns the least recently used key without changing anything (`null` when empty). All O(1). Build the ordering yourself with a doubly linked list; do not rely on `Map` order.
- **Input:** `capacity >= 1`; keys and values are numbers.
- **Output:** as described.
- **Constraints:** a `put` for an existing key updates it and evicts nothing.
- **Example:**

  ```text
  Input:  StaleCache(2): put(1,1) put(2,2) get(1) stalestKey() put(3,3) get(2)
  Output: null, null, 1, 2, 2, -1
  ```

- **Explanation:** after `get(1)` key 2 is the stalest, so `put(3,3)` evicts 2.
- **Hints:**
  - **Hint 1:** Which operation must be O(1) that an array or a plain map cannot do?
  - **Hint 2:** A map from key to list node finds a node; the list reorders it.
  - **Hint 3:** Dummy `head` and `tail` nodes; newest after `head`, stalest before `tail`. Store the key in the node so an eviction can delete the map entry.
- **Starter code:**

  ```js
  class StaleCache {
    constructor(capacity) {
      // TODO: Map, sentinels, helpers unlink and addFront
    }
    get(key) {}
    put(key, value) {}
    stalestKey() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Pop the Largest Out of a Stack

- **Difficulty:** Medium
- **Concepts:** stack design, parallel stack, removal from the middle
- **Problem description:** Design `MaxStackPlus` with `push(x)`, `pop()`, `top()`, `peekMax()` (all O(1)) and `popMax()`, which removes and returns the largest value (the **topmost** one if it appears several times); `popMax` may be O(n).
- **Input:** numbers.
- **Output:** each method returns its value.
- **Constraints:** methods are called only on a non-empty stack.
- **Example:**

  ```text
  Input:  push(5) push(1) push(5) top() popMax() top() peekMax() pop() top()
  Output: 5, 5, 1, 5, 1, 5
  ```

- **Explanation:** `popMax` removes the upper 5, leaving 5, 1.
- **Hints:**
  - **Hint 1:** `peekMax` is the max-stack idea from Problem 05.
  - **Hint 2:** To remove from the middle, set aside what lies above it.
  - **Hint 3:** `popMax`: `biggest = peekMax()`; pop into a buffer until `top() === biggest`; pop that one; push the buffer back in reverse order with `push` so both stacks stay aligned.
- **Starter code:**

  ```js
  class MaxStackPlus {
    constructor() {
      // TODO
    }
    push(x) {}
    pop() {}
    top() {}
    peekMax() {}
    popMax() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Accounts That Share an Email

- **Difficulty:** Medium
- **Concepts:** union-find, grouping by shared key
- **Problem description:** Each account is `[name, email1, email2, ...]`. Two accounts belong to the same person if they share **any** email (sharing chains count). Merge them. Return one array per person: `[name, ...emails]` with emails sorted ascending, and the people sorted by their first email. Accounts that merge always carry the same name.
- **Input:** `accounts`, an array of arrays of strings.
- **Output:** the merged accounts.
- **Constraints:** `1 <= accounts.length <= 1000`; each account has at least one email.
- **Example:**

  ```text
  Input:  mergeAccounts([["Ann","a@x","b@x"],["Bob","c@x"],["Ann","b@x","d@x"]])
  Output: [["Ann","a@x","b@x","d@x"],["Bob","c@x"]]
  ```

- **Explanation:** both Ann accounts contain `b@x`.
- **Hints:**
  - **Hint 1:** Accounts are vertices; a shared email is an edge.
  - **Hint 2:** A map from email to the first account that had it finds the edges.
  - **Hint 3:** Union the current account with the owner of each already-seen email. Then group emails by root account, sort, prepend the name.
- **Starter code:**

  ```js
  function mergeAccounts(accounts) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Leaderboard With Stale Entries

- **Difficulty:** Medium
- **Concepts:** heap plus map, lazy deletion
- **Problem description:** Design `Leaderboard` with `setScore(player, score)` (new or changed score) and `top(k)`, which returns the names of the `k` highest-scoring players, best first, ties broken by name ascending. Use a max-heap of `[score, player]` entries and a map of true scores. Do not search the heap to change an entry: leave the old entry and skip it when it comes to the top.
- **Input:** names (strings) and scores (numbers).
- **Output:** `top` returns an array (shorter if fewer players).
- **Constraints:** `top` must leave the leaderboard unchanged.
- **Example:**

  ```text
  Input:  setScore(ann,5) setScore(bob,9) setScore(cy,7) top(2) setScore(bob,1) top(2)
  Output: ["bob","cy"], ["cy","ann"]
  ```

- **Explanation:** Bob's old entry `[9, bob]` is stale after his score drops to 1.
- **Hints:**
  - **Hint 1:** Updating inside a heap is awkward. What if you only ever add?
  - **Hint 2:** An entry is valid only if its score equals the map's current score.
  - **Hint 3:** In `top`: pop entries; drop stale ones for good; skip a player already taken; collect `k` valid entries; push the valid ones back.
- **Starter code:**

  ```js
  class Leaderboard {
    constructor() {
      // TODO: scores Map and a max-heap
    }
    setScore(player, score) {}
    top(k) {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: News Feed of the Latest Ten

- **Difficulty:** Medium
- **Concepts:** k-way merge, heap, map of lists
- **Problem description:** Design `Feed` with `post(user, postId)`, `follow(user, other)` and `getFeed(user)`: up to the 10 most recent post ids from the user and everyone they follow, newest first. Post ids increase with time (larger means newer). Do not merge by concatenating and sorting everything: use a heap over each author's newest remaining post.
- **Input:** names (strings), `postId` (increasing numbers).
- **Output:** `getFeed` returns an array of at most 10 ids.
- **Constraints:** a user may follow the same person twice (counts once); users never need to follow themselves explicitly.
- **Example:**

  ```text
  Input:  post(ann,1) post(bob,2) post(ann,3) post(bob,4) follow(ann,bob) getFeed(ann)
  Output: [4, 3, 2, 1]
  ```

- **Explanation:** Ann sees her own posts and Bob's, newest first.
- **Hints:**
  - **Hint 1:** Each author's list is already in time order.
  - **Hint 2:** Only the newest post of each list can be the next feed item.
  - **Hint 3:** Heap `[postId, index, list]` entries by largest id; pop one, output it, push the previous post of that list; stop at 10.
- **Starter code:**

  ```js
  class Feed {
    constructor() {
      // TODO
    }
    post(user, postId) {}
    follow(user, other) {}
    getFeed(user) {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Flatten Child Chains

- **Difficulty:** Medium
- **Concepts:** doubly linked list, child pointers, explicit stack
- **Problem description:** A `MultiNode` has `value`, `prev`, `next` and `child` (the head of another doubly linked list, which may have children too). Flatten everything into one doubly linked list: each child list goes right after its parent, before the parent's old next node. Every `child` becomes `null`. Return the head.
- **Input:** `head`, a `MultiNode` or `null`.
- **Output:** the head of the flattened list.
- **Constraints:** up to 1000 nodes; a deep nesting should not overflow the call stack, so avoid recursion.
- **Example:**

  ```text
  Input:  1 <-> 2 <-> 3, node 2 has child 4 <-> 5, node 4 has child 6
  Output: 1 <-> 2 <-> 4 <-> 6 <-> 5 <-> 3
  ```

- **Explanation:** the child chain of 2 is spliced in after 2; 6 goes after 4.
- **Hints:**
  - **Hint 1:** When you dive into a child, where must you come back to?
  - **Hint 2:** Remember the parent's old `next` on a stack.
  - **Hint 3:** Walk; at a node with a child push `node.next` (if any), link `node.next = child` (fix `prev`), clear `child`. At the end of a chain, pop a saved node and link it.
- **Starter code:**

  ```js
  class MultiNode {
    constructor(value) {
      this.value = value;
      this.prev = null;
      this.next = null;
      this.child = null;
    }
  }

  function flattenChains(head) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Islands as Land Is Added

- **Difficulty:** Medium
- **Concepts:** online union-find, grid as a graph
- **Problem description:** A `rows x cols` map starts as all water. Each position in `positions` turns one cell into land (a position that is already land changes nothing). After every position, record the current number of islands (land cells joined up, down, left, right).
- **Input:** `rows`, `cols`, `positions` (array of `[row, col]`).
- **Output:** an array with one island count per position.
- **Constraints:** `1 <= rows, cols <= 100`; up to 10000 positions. Re-counting the grid after each step is too slow.
- **Example:**

  ```text
  Input:  islandsAfterEach(3, 3, [[0,0],[0,1],[2,2],[1,2],[1,1]])
  Output: [1, 1, 2, 2, 1]
  ```

- **Explanation:** the last cell (1,1) joins the two separate islands.
- **Hints:**
  - **Hint 1:** Adding a cell changes the count by +1 minus the number of different islands it touches.
  - **Hint 2:** Union-find merges groups without rescanning.
  - **Hint 3:** On a new land cell: `islands += 1`; for each land neighbour, if `find` differs, union and `islands -= 1`. Use a map for the parents, since only land cells exist.
- **Starter code:**

  ```js
  function islandsAfterEach(rows, cols, positions) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Dictionary With Wildcard Search

- **Difficulty:** Medium
- **Concepts:** trie, recursion over branches
- **Problem description:** Design `WildDictionary` with `addWord(word)` and `search(pattern)`. In a pattern each `.` matches any single letter; other characters must match exactly, and the whole word must match.
- **Input:** lowercase words; patterns of lowercase letters and `.`.
- **Output:** `search` returns a boolean.
- **Constraints:** up to 10000 words of length at most 25.
- **Example:**

  ```text
  Input:  addWord(bad) addWord(dad) addWord(mad) search(pad) search(.ad) search(b..) search(b.)
  Output: false, true, true, false
  ```

- **Explanation:** `.ad` matches `bad`; `b.` is too short for `bad`.
- **Hints:**
  - **Hint 1:** For an exact letter there is one way to go; for `.` there are many.
  - **Hint 2:** Recurse with the node and the position in the pattern.
  - **Hint 3:** `match(node, i)`: at the end return `node.isWord`; for `.` try every child (true if any works); else follow the one child or fail.
- **Starter code:**

  ```js
  class WildDictionary {
    constructor() {
      // TODO
    }
    addWord(word) {}
    search(pattern) {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Pop the Most Frequent

- **Difficulty:** Medium
- **Concepts:** stack of stacks, frequency map
- **Problem description:** Design `FrequencyStack` with `push(x)` and `pop()`. `pop` removes and returns the value that currently occurs most often in the stack; on a tie it removes the one closest to the top. Both operations O(1).
- **Input:** numbers.
- **Output:** `pop` returns a number.
- **Constraints:** `pop` is only called on a non-empty stack.
- **Example:**

  ```text
  Input:  push 5, 7, 5, 7, 4, 5 then pop() four times
  Output: 5, 7, 5, 4
  ```

- **Explanation:** 5 occurs three times, then 5 and 7 tie at two, and 7 is nearer the top.
- **Hints:**
  - **Hint 1:** What would a stack for each frequency level contain?
  - **Hint 2:** When `x` becomes its f-th occurrence, push it onto level f's stack.
  - **Hint 3:** Keep `counts`, `levels` (frequency to stack) and `maxLevel`. Pop from `levels[maxLevel]`; if that stack empties, `maxLevel -= 1`; lower the count.
- **Starter code:**

  ```js
  class FrequencyStack {
    constructor() {
      // TODO
    }
    push(x) {}
    pop() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Queue That Knows Its Minimum

- **Difficulty:** Medium
- **Concepts:** queue from two stacks, min stack, amortized cost
- **Problem description:** Design `MinQueue` with `enqueue(x)`, `dequeue()` and `min()` (the smallest value currently in the queue). Build it from two stacks, each remembering the smallest value at or below every entry. All operations amortized O(1).
- **Input:** numbers.
- **Output:** `dequeue` and `min` return numbers.
- **Constraints:** `dequeue` and `min` are called only on a non-empty queue.
- **Example:**

  ```text
  Input:  enqueue(4) enqueue(2) enqueue(6) min() dequeue() min() dequeue() min()
  Output: 2, 4, 2, 2, 6
  ```

- **Explanation:** the 2 leaves second, after which the minimum is 6.
- **Hints:**
  - **Hint 1:** Combine Problem 06 and Problem 05.
  - **Hint 2:** The queue's minimum is the smaller of the two stacks' current minimums.
  - **Hint 3:** Store `[value, smallest at or below]` entries. When pouring `inbox` into `outbox`, recompute the smallest with each push.
- **Starter code:**

  ```js
  class MinQueue {
    constructor() {
      // TODO: inbox and outbox, entries carry their running minimum
    }
    enqueue(x) {}
    dequeue() {}
    min() {}
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

- [ ] I wrote a justification sentence (operations, structure, trade-off) before coding.
- [ ] I can reverse, merge, cut and fold a linked list and test the empty and single-node cases.
- [ ] I can build a min stack, a queue from two stacks and an LRU cache from memory.
- [ ] I can validate a BST with bounds and find a lowest common ancestor.
- [ ] I can model courses, islands and accounts as graphs and pick the right tool.
- [ ] I can find the top `k` and a running median with heaps and compare with sorting.
- [ ] I state time and space with every variable named.

## Solutions and Explanations

### Solution 01: Flip the Chain

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }

function reverseChain(head) {
  let previous = null;
  let current = head;
  while (current !== null) {
    const next = current.next; // save before overwriting the arrow
    current.next = previous;
    previous = current;
    current = next;
  }
  return previous;
}

assert.deepEqual(toArray(reverseChain(fromArray([1, 2, 3]))), [3, 2, 1]);
assert.equal(reverseChain(null), null);
assert.deepEqual(toArray(reverseChain(fromArray([8]))), [8]);
console.log('Solution 01: all tests passed');
```

**Approach:** a linked list is the structure because the task is about relinking. Walk once and turn each node's arrow to point at the node behind it; `previous` collects the reversed part.

**Dry run (list 1, 2, 3):**

| Step | previous | current | next saved |
|---|---|---|---|
| start | null | 1 | |
| node 1 done | 1 | 2 | 2 |
| node 2 done | 2 | 3 | 3 |
| node 3 done | 3 | null | null |

**Time complexity:** O(n), n = number of nodes.

**Space complexity:** O(1) auxiliary; nodes are reused.

**Edge cases:** an empty list returns `null`; one node returns itself.

**Additional test:** `[8]` reverses to `[8]`.

### Solution 02: Spot the Loop

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }

function hasLoop(head) {
  const seen = new Set();
  let node = head;
  while (node !== null) {
    if (seen.has(node)) return true;
    seen.add(node);
    node = node.next;
  }
  return false;
}

const third = new ListNode(3);
const second = new ListNode(2, third);
const first = new ListNode(1, second);
assert.equal(hasLoop(first), false);
third.next = second;
assert.equal(hasLoop(first), true);
assert.equal(hasLoop(null), false);
console.log('Solution 02: all tests passed');
```

**Approach:** a `Set` of visited node objects (compared by identity) answers "have I been here?" in O(1), so one walk decides. A loop means the walk meets a node twice.

**Dry run (1, 2, 3, back to 2):**

| Step | node | seen after | result |
|---|---|---|---|
| 1 | 1 | {1} | continue |
| 2 | 2 | {1,2} | continue |
| 3 | 3 | {1,2,3} | continue |
| 4 | 2 | (already in set) | return true |

**Time complexity:** O(n), n = nodes before the first repeat.

**Space complexity:** O(n) auxiliary for the set.

**Edge cases:** empty list is `false`; a single node pointing at itself is `true`.

**Additional test:** the same nodes without the back-link return `false` (asserted first).

#### Improved approach: fast and slow pointers

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }

function hasLoopConstantSpace(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) return true; // the fast walker lapped the slow one
  }
  return false;
}

const b = new ListNode(2);
const a = new ListNode(1, b);
assert.equal(hasLoopConstantSpace(a), false);
b.next = a;
assert.equal(hasLoopConstantSpace(a), true);
assert.equal(hasLoopConstantSpace(null), false);
console.log('Solution 02 improved: all tests passed');
```

**Trade-offs:** O(1) auxiliary space instead of O(n), but it only answers yes/no and the reasoning (a lap must happen) is subtler. Prefer the set when memory is cheap and clarity matters.

### Solution 03: Zip Two Sorted Chains

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }

function zipChains(first, second) {
  const dummy = new ListNode(0);
  let tail = dummy;
  while (first !== null && second !== null) {
    if (second.value < first.value) {
      tail.next = second;
      second = second.next;
    } else {
      tail.next = first; // ties go to the first list
      first = first.next;
    }
    tail = tail.next;
  }
  tail.next = first !== null ? first : second;
  return dummy.next;
}

assert.deepEqual(toArray(zipChains(fromArray([1, 4]), fromArray([2, 3, 5]))), [1, 2, 3, 4, 5]);
assert.deepEqual(toArray(zipChains(null, fromArray([7]))), [7]);
assert.deepEqual(toArray(zipChains(fromArray([2, 2]), fromArray([2]))), [2, 2, 2]);
console.log('Solution 03: all tests passed');
```

**Approach:** the next node of the answer is always one of the two fronts, so compare fronts and attach the smaller. The dummy head means the first attach needs no special case; the leftover of one list is already sorted and attaches whole.

**Dry run (1,4 with 2,3,5):**

| Step | fronts | attached | answer so far |
|---|---|---|---|
| 1 | 1 vs 2 | 1 | 1 |
| 2 | 4 vs 2 | 2 | 1,2 |
| 3 | 4 vs 3 | 3 | 1,2,3 |
| 4 | 4 vs 5 | 4 | 1,2,3,4 |
| end | first empty | rest of second (5) | 1,2,3,4,5 |

**Time complexity:** O(a + b), the two list lengths.

**Space complexity:** O(1) auxiliary; one dummy node.

**Edge cases:** one list empty; equal values keep the first list's node first.

**Additional test:** `[2,2]` with `[2]` gives three 2s.

### Solution 04: Strip a Value From the Chain

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }

function stripValue(head, target) {
  const dummy = new ListNode(0, head);
  let previous = dummy;
  while (previous.next !== null) {
    if (previous.next.value === target) {
      previous.next = previous.next.next; // skip it, stay put: the new next may match too
    } else {
      previous = previous.next;
    }
  }
  return dummy.next;
}

assert.deepEqual(toArray(stripValue(fromArray([6, 6, 1, 6, 2]), 6)), [1, 2]);
assert.equal(stripValue(fromArray([5, 5]), 5), null);
assert.deepEqual(toArray(stripValue(fromArray([1, 2]), 9)), [1, 2]);
console.log('Solution 04: all tests passed');
```

**Approach:** a singly linked list deletes a node by changing its predecessor's arrow, so we stand one node behind. The dummy head gives the real head a predecessor. After a deletion we do not advance, because the next node may also match.

**Dry run (6, 6, 1, 6, 2; target 6):**

| Step | previous | previous.next | action |
|---|---|---|---|
| 1 | dummy | 6 | skip |
| 2 | dummy | 6 | skip |
| 3 | dummy | 1 | advance |
| 4 | 1 | 6 | skip |
| 5 | 1 | 2 | advance |

**Time complexity:** O(n), n = nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** all nodes match (result `null`); empty list; no match.

**Additional test:** `[1,2]` with target 9 is unchanged.

### Solution 05: Track the Largest Value

```js
const assert = require('node:assert/strict');

class MaxTracker {
  constructor() {
    this.items = [];
    this.maximums = []; // maximums[i] = largest among items[0..i]
  }
  push(value) {
    const top = this.maximums.length - 1;
    const largest = top < 0 ? value : Math.max(value, this.maximums[top]);
    this.items.push(value);
    this.maximums.push(largest);
  }
  pop() {
    this.maximums.pop();
    return this.items.pop();
  }
  max() {
    return this.maximums[this.maximums.length - 1];
  }
}

const tracker = new MaxTracker();
tracker.push(2);
tracker.push(9);
tracker.push(4);
assert.equal(tracker.max(), 9);
assert.equal(tracker.pop(), 4);
assert.equal(tracker.pop(), 9);
assert.equal(tracker.max(), 2);
tracker.pop();
assert.equal(tracker.max(), undefined);
console.log('Solution 05: all tests passed');
```

**Approach:** a parallel stack stores the maximum at every depth, popped in step with the main stack, so the maximum rewinds correctly. We spend O(n) memory to turn an O(n) scan into O(1).

**Dry run:**

| Step | items | maximums | max() |
|---|---|---|---|
| push 2 | 2 | 2 | 2 |
| push 9 | 2,9 | 2,9 | 9 |
| push 4 | 2,9,4 | 2,9,9 | 9 |
| pop | 2,9 | 2,9 | 9 |
| pop | 2 | 2 | 2 |

**Time complexity:** O(1) per operation.

**Space complexity:** O(n) total for the second stack, n = items stored.

**Edge cases:** `max()` on an empty tracker is `undefined`; duplicate maxima are fine because each depth keeps its own entry.

**Additional test:** popping the only item leaves `max()` undefined (asserted).

### Solution 06: Two Piles Make a Line

```js
const assert = require('node:assert/strict');

class LineOfPiles {
  constructor() {
    this.inbox = [];
    this.outbox = [];
  }
  enqueue(value) {
    this.inbox.push(value);
  }
  refill() {
    if (this.outbox.length === 0) {
      while (this.inbox.length > 0) this.outbox.push(this.inbox.pop()); // pouring reverses the order
    }
  }
  dequeue() {
    this.refill();
    return this.outbox.pop();
  }
  peek() {
    this.refill();
    return this.outbox[this.outbox.length - 1];
  }
  isEmpty() {
    return this.inbox.length === 0 && this.outbox.length === 0;
  }
}

const line = new LineOfPiles();
line.enqueue(1);
line.enqueue(2);
assert.equal(line.dequeue(), 1);
line.enqueue(3);
assert.equal(line.peek(), 2);
assert.equal(line.dequeue(), 2);
assert.equal(line.dequeue(), 3);
assert.equal(line.isEmpty(), true);
console.log('Solution 06: all tests passed');
```

**Approach:** one stack reverses order; two stacks reverse it twice, which restores first-in-first-out. Pouring happens only when `outbox` is empty, so each item moves at most once, giving amortized O(1).

**Dry run:**

| Step | inbox | outbox | returns |
|---|---|---|---|
| enqueue 1, 2 | 1,2 | | |
| dequeue (pour) | | 2,1 | 1 |
| enqueue 3 | 3 | 2 | |
| dequeue | 3 | | 2 |
| dequeue (pour) | | 3 -> empty | 3 |

**Time complexity:** amortized O(1) per call; one call can cost O(n) when it pours n items.

**Space complexity:** O(n) total for the stored items.

**Edge cases:** pouring only into an empty `outbox` keeps older items ahead of newer ones; `isEmpty` must check both piles.

**Additional test:** `peek` after a dequeue and an enqueue returns 2 (asserted).

### Solution 07: Visit Counter

```js
const assert = require('node:assert/strict');

class VisitCounter {
  constructor() {
    this.counts = new Map();
  }
  visit(page) {
    this.counts.set(page, (this.counts.get(page) || 0) + 1);
  }
  countOf(page) {
    return this.counts.get(page) || 0;
  }
  busiest() {
    let bestPage = null;
    let bestCount = 0;
    for (const [page, count] of this.counts) {
      if (count > bestCount || (count === bestCount && page < bestPage)) {
        bestPage = page;
        bestCount = count;
      }
    }
    return bestPage;
  }
}

const counter = new VisitCounter();
assert.equal(counter.busiest(), null);
['b', 'a', 'b', 'a'].forEach((page) => counter.visit(page));
assert.equal(counter.countOf('a'), 2);
assert.equal(counter.busiest(), 'a');
assert.equal(counter.countOf('z'), 0);
console.log('Solution 07: all tests passed');
```

**Approach:** a hash map from page to count gives O(1) `visit` and `countOf`. `busiest` is the one operation allowed to scan, tracking the best so far with the tie rule.

**Dry run (visits b, a, b, a):**

| Step | counts | busiest scan state |
|---|---|---|
| visit b | b:1 | |
| visit a | b:1, a:1 | |
| visit b | b:2, a:1 | |
| visit a | b:2, a:2 | |
| scan b | | best b (2) |
| scan a | | tie, `a < b`, best a |

**Time complexity:** O(1) for `visit` and `countOf`; O(p) for `busiest`, p = distinct pages.

**Space complexity:** O(p).

**Edge cases:** an empty counter gives `null` (the first real page has count above 0); unknown pages count 0.

**Additional test:** `countOf('z')` is 0 (asserted).

### Solution 08: First Repeat in the Chain

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }

function firstRepeat(head) {
  const seen = new Set();
  for (let node = head; node !== null; node = node.next) {
    if (seen.has(node.value)) return node.value;
    seen.add(node.value);
  }
  return null;
}

assert.equal(firstRepeat(fromArray([3, 1, 4, 1, 3])), 1);
assert.equal(firstRepeat(fromArray([1, 2, 3])), null);
assert.equal(firstRepeat(null), null);
console.log('Solution 08: all tests passed');
```

**Approach:** a set answers "seen before?" in O(1), so a single walk finds the earliest second occurrence. A nested comparison of every pair would be O(n squared).

**Dry run (3, 1, 4, 1, 3):**

| Step | value | seen before? | seen after |
|---|---|---|---|
| 1 | 3 | no | {3} |
| 2 | 1 | no | {3,1} |
| 3 | 4 | no | {3,1,4} |
| 4 | 1 | yes, return 1 | |

**Time complexity:** O(n), n = nodes.

**Space complexity:** O(n) auxiliary.

**Edge cases:** empty list or all distinct returns `null`.

**Additional test:** empty list returns `null`.

### Solution 09: Sum of Left Leaves

```js
const assert = require('node:assert/strict');
class TreeNode { constructor(value, left = null, right = null) { this.value = value; this.left = left; this.right = right; } }

function isLeaf(node) {
  return node !== null && node.left === null && node.right === null;
}

function sumLeftLeaves(root) {
  if (root === null) return 0;
  const fromLeft = isLeaf(root.left) ? root.left.value : sumLeftLeaves(root.left);
  return fromLeft + sumLeftLeaves(root.right);
}

const tree = new TreeNode(3, new TreeNode(9), new TreeNode(20, new TreeNode(15), new TreeNode(7)));
assert.equal(sumLeftLeaves(tree), 24);
assert.equal(sumLeftLeaves(new TreeNode(5)), 0);
assert.equal(sumLeftLeaves(null), 0);
console.log('Solution 09: all tests passed');
```

**Approach:** a node cannot know it is a left child, so the parent inspects `root.left`. If it is a leaf, add it; otherwise recurse into it. The right side is always recursed (it can contain its own left leaves).

**Dry run (the example tree):**

| Call | left leaf? | contributes |
|---|---|---|
| node 3 | 9 is a leaf | 9, then right subtree |
| node 20 | 15 is a leaf | 15, then right subtree |
| node 7 | no children | 0 |
| total | | 24 |

**Time complexity:** O(n), every node is visited once; n = nodes.

**Space complexity:** O(h) call stack, h = tree height.

**Edge cases:** a lone root is not a left leaf; `null` returns 0. A 100,000-node chain would need an explicit stack.

**Additional test:** a lone root returns 0.

### Solution 10: Find the Town Judge

```js
const assert = require('node:assert/strict');

function findJudge(n, trust) {
  const score = new Array(n + 1).fill(0); // trusted-by count minus trusts count
  for (const [truster, trusted] of trust) {
    score[truster] -= 1;
    score[trusted] += 1;
  }
  for (let person = 1; person <= n; person++) {
    if (score[person] === n - 1) return person;
  }
  return -1;
}

assert.equal(findJudge(3, [[1, 3], [2, 3]]), 3);
assert.equal(findJudge(3, [[1, 3], [2, 3], [3, 1]]), -1);
assert.equal(findJudge(1, []), 1);
console.log('Solution 10: all tests passed');
```

**Approach:** model people as vertices and "trusts" as directed edges. The judge has in-degree `n - 1` and out-degree 0. One counter per person (in minus out) captures both: only a person with out-degree 0 can reach `n - 1`.

**Dry run (n = 3, edges 1 to 3, 2 to 3):**

| Step | score[1] | score[2] | score[3] |
|---|---|---|---|
| start | 0 | 0 | 0 |
| after [1,3] | -1 | 0 | 1 |
| after [2,3] | -1 | -1 | 2 |

Person 3 has score 2 = n - 1, so 3 is the judge.

**Time complexity:** O(n + e), e = number of trust pairs.

**Space complexity:** O(n).

**Edge cases:** `n = 1` with no pairs: the lone person is the judge (score 0 = n - 1); nobody qualifies gives `-1`.

**Additional test:** `findJudge(1, [])` returns 1.

### Solution 11: Peek Ahead Iterator

```js
const assert = require('node:assert/strict');

class PeekIterator {
  constructor(items) {
    this.items = items; // shared, not copied
    this.position = 0;
  }
  peek() {
    return this.items[this.position];
  }
  next() {
    const value = this.items[this.position];
    this.position += 1;
    return value;
  }
  hasNext() {
    return this.position < this.items.length;
  }
}

const it = new PeekIterator([4, 7]);
assert.equal(it.peek(), 4);
assert.equal(it.next(), 4);
assert.equal(it.peek(), 7);
assert.equal(it.next(), 7);
assert.equal(it.hasNext(), false);
assert.equal(new PeekIterator([]).hasNext(), false);
console.log('Solution 11: all tests passed');
```

**Approach:** an iterator is "an array plus a bookmark". The bookmark is one index, so `peek` reads without moving and `next` reads then moves. No copy is made, so memory stays O(1).

**Dry run (items 4, 7):**

| Call | position | returns |
|---|---|---|
| start | 0 | |
| `peek()` | 0 | 4 |
| `next()` | 1 | 4 |
| `peek()` | 1 | 7 |
| `next()` | 2 | 7 |
| `hasNext()` | 2 | false |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary (the array is shared).

**Edge cases:** an empty array has no next item; if the caller changes the array later the iterator sees the change.

**Additional test:** an empty iterator reports `hasNext() === false`.

### Solution 12: Mutual Followers

```js
const assert = require('node:assert/strict');

class FollowBook {
  constructor() {
    this.follows = new Map(); // user -> Set of accounts they follow
  }
  follow(user, target) {
    if (!this.follows.has(user)) this.follows.set(user, new Set());
    this.follows.get(user).add(target);
  }
  unfollow(user, target) {
    if (this.follows.has(user)) this.follows.get(user).delete(target);
  }
  commonFollowing(a, b) {
    const first = this.follows.get(a);
    const second = this.follows.get(b);
    if (!first || !second) return [];
    const [small, large] = first.size <= second.size ? [first, second] : [second, first];
    const common = [];
    for (const account of small) {
      if (large.has(account)) common.push(account);
    }
    return common.sort();
  }
}

const book = new FollowBook();
book.follow('ann', 'x');
book.follow('ann', 'y');
book.follow('bob', 'y');
book.follow('bob', 'z');
book.follow('bob', 'y');
assert.deepEqual(book.commonFollowing('ann', 'bob'), ['y']);
assert.deepEqual(book.commonFollowing('ann', 'nobody'), []);
book.unfollow('bob', 'y');
assert.deepEqual(book.commonFollowing('ann', 'bob'), []);
console.log('Solution 12: all tests passed');
```

**Approach:** a `Set` per user removes duplicate follows, and a `Map` finds a user's set in O(1). The common accounts are an intersection: loop over the smaller set and test membership in the larger, which is O(1) per test.

**Dry run (`commonFollowing(ann, bob)`):**

| Step | ann follows | bob follows | common |
|---|---|---|---|
| after follows | x, y | y, z | |
| loop x | x, y | y, z | (x not in bob) |
| loop y | x, y | y, z | y |
| sort | | | y |

**Time complexity:** O(s log s) per query, s = size of the smaller set (the sort dominates; the intersection is O(s)).

**Space complexity:** O(f) total for f follow relations.

**Edge cases:** unknown users give `[]`; duplicate follows collapse.

**Additional test:** after `unfollow('bob', 'y')` the result is `[]`.

### Solution 13: Delete Without the Head

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }

function deleteWithoutHead(node) {
  node.value = node.next.value; // become a copy of the successor
  node.next = node.next.next; // then skip the successor
}

const head = fromArray([1, 2, 3, 4]);
deleteWithoutHead(head.next);
assert.deepEqual(toArray(head), [1, 3, 4]);
deleteWithoutHead(head.next); // the node holding 3 has a successor
assert.deepEqual(toArray(head), [1, 4]);
const pair = fromArray([5, 6]);
deleteWithoutHead(pair);
assert.deepEqual(toArray(pair), [6]);
console.log('Solution 13: all tests passed');
```

**Approach:** a singly linked list can only change an arrow from the node before it, and we do not have that node. Instead the given node overwrites itself with its successor's value and bypasses the successor. The list now reads as if the original node were deleted.

**Dry run (1, 2, 3, 4; node holds 2):**

| Step | list |
|---|---|
| start | 1, 2, 3, 4 |
| `node.value = node.next.value` | 1, 3, 3, 4 |
| `node.next = node.next.next` | 1, 3, 4 |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** the last node cannot be removed this way (excluded by the constraint); other references to the old successor node now point at a detached node.

**Additional test:** `[5, 6]` with the head given becomes `[6]`.

### Solution 14: One Value Tree

```js
const assert = require('node:assert/strict');
class TreeNode { constructor(value, left = null, right = null) { this.value = value; this.left = left; this.right = right; } }

function isOneValue(root) {
  if (root === null) return true;
  const expected = root.value;
  function check(node) {
    if (node === null) return true;
    if (node.value !== expected) return false; // early exit on the first mismatch
    return check(node.left) && check(node.right);
  }
  return check(root);
}

assert.equal(isOneValue(new TreeNode(1, new TreeNode(1), new TreeNode(1))), true);
assert.equal(isOneValue(new TreeNode(2, new TreeNode(2), new TreeNode(5))), false);
assert.equal(isOneValue(null), true);
console.log('Solution 14: all tests passed');
```

**Approach:** every node must equal one fixed number, the root's value, so we carry that number in a closure and check each node. `&&` stops at the first failure, so a bad tree is rejected early.

**Dry run (2 with children 2 and 5):**

| Call | node | matches 2? | result |
|---|---|---|---|
| check | 2 (root) | yes | go left |
| check | 2 (left) | yes | its children are null |
| check | 5 (right) | no | false |

**Time complexity:** O(n) worst case, n = nodes.

**Space complexity:** O(h) call stack, h = height.

**Edge cases:** empty tree is `true`; a single node is `true`.

**Additional test:** `null` returns `true`.

### Solution 15: Word Book Prefix Check

```js
const assert = require('node:assert/strict');

class TrieNode {
  constructor() {
    this.children = new Map();
    this.isWord = false;
  }
}

class WordBook {
  constructor() {
    this.root = new TrieNode();
  }
  add(word) {
    let node = this.root;
    for (const letter of word) {
      if (!node.children.has(letter)) node.children.set(letter, new TrieNode());
      node = node.children.get(letter);
    }
    node.isWord = true;
  }
  walk(text) {
    let node = this.root;
    for (const letter of text) {
      node = node.children.get(letter);
      if (node === undefined) return null;
    }
    return node;
  }
  has(word) {
    const node = this.walk(word);
    return node !== null && node.isWord;
  }
  hasPrefix(prefix) {
    return this.walk(prefix) !== null;
  }
}

const book = new WordBook();
book.add('cart');
assert.equal(book.has('car'), false);
assert.equal(book.hasPrefix('car'), true);
assert.equal(book.has('cart'), true);
assert.equal(book.hasPrefix('cat'), false);
console.log('Solution 15: all tests passed');
```

**Approach:** a trie shares the path of common starts, so a prefix test costs the prefix length, not the number of words. One shared `walk` helper serves both queries: `has` also needs the `isWord` flag, `hasPrefix` only needs the path to exist.

**Dry run (`add('cart')`, then `has('car')`):**

| Step | node reached | isWord |
|---|---|---|
| walk c | c | false |
| walk a | ca | false |
| walk r | car | false |
| `has('car')` | car | false, so false |

**Time complexity:** O(L) per operation, L = length of the string.

**Space complexity:** O(total letters stored) in the worst case.

**Edge cases:** the empty prefix is not tested (the walk would return the root); a letter with no child ends the walk with `null`.

**Additional test:** `hasPrefix('cat')` is `false`.

### Solution 16: Courses Ready to Start

```js
const assert = require('node:assert/strict');

function readyCourses(count, prerequisites) {
  const waitingFor = new Array(count).fill(0);
  for (const [course] of prerequisites) waitingFor[course] += 1;
  const ready = [];
  for (let course = 0; course < count; course++) {
    if (waitingFor[course] === 0) ready.push(course);
  }
  return ready;
}

assert.deepEqual(readyCourses(4, [[1, 0], [2, 1], [3, 1]]), [0]);
assert.deepEqual(readyCourses(3, []), [0, 1, 2]);
assert.deepEqual(readyCourses(2, [[0, 1], [1, 0]]), []);
console.log('Solution 16: all tests passed');
```

**Approach:** courses are vertices and each pair is a directed edge from `before` to `course`. A course with no incoming edge (in-degree 0) has nothing to wait for. Counting incoming edges per course is one pass over the pairs.

**Dry run (4 courses, pairs [1,0] [2,1] [3,1]):**

| Step | waitingFor [0,1,2,3] |
|---|---|
| start | 0,0,0,0 |
| after [1,0] | 0,1,0,0 |
| after [2,1] | 0,1,1,0 |
| after [3,1] | 0,1,1,1 |

Only index 0 is still 0, so the answer is `[0]`.

**Time complexity:** O(count + p), p = number of pairs.

**Space complexity:** O(count).

**Edge cases:** no pairs means every course is ready; a cycle can leave no ready course at all.

**Additional test:** the two-course cycle returns `[]`.

### Solution 17: Keep the Three Best

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor(isBefore) { this.items = []; this.isBefore = isBefore; }
  size() { return this.items.length; }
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

function topThree(scores) {
  const heap = new MinHeap((a, b) => a < b);
  for (const score of scores) {
    heap.push(score);
    if (heap.size() > 3) heap.pop(); // the smallest of four can never be in the top three
  }
  const result = [];
  while (heap.size() > 0) result.push(heap.pop());
  return result.reverse();
}

assert.deepEqual(topThree([5, 1, 9, 3, 7]), [9, 7, 5]);
assert.deepEqual(topThree([4, 4]), [4, 4]);
assert.deepEqual(topThree([]), []);
console.log('Solution 17: all tests passed');
```

**Approach:** a min-heap of size 3 holds the best three so far, with the weakest on top ready to be evicted. Each score costs O(log 3), which beats sorting everything (O(n log n)) when n is large. The `MinHeap` is the lesson's.

**Dry run ([5, 1, 9, 3, 7]):**

| Step | heap contents after push/trim |
|---|---|
| 5, 1, 9 | 1, 5, 9 |
| 3 (size 4, pop 1) | 3, 5, 9 |
| 7 (size 4, pop 3) | 5, 7, 9 |
| pop all, reverse | 9, 7, 5 |

**Time complexity:** O(n log k) with k = 3, n = number of scores.

**Space complexity:** O(k) auxiliary.

**Edge cases:** fewer than three scores returns all of them descending; duplicates are kept.

**Additional test:** `[]` returns `[]`.

### Solution 18: Odd Positions First

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }

function oddPositionsFirst(head) {
  if (head === null) return null;
  let odd = head;
  let even = head.next;
  const firstEven = even;
  while (even !== null && even.next !== null) {
    odd.next = even.next;
    odd = odd.next;
    even.next = odd.next;
    even = even.next;
  }
  odd.next = firstEven; // attach the even chain after the last odd node
  return head;
}

assert.deepEqual(toArray(oddPositionsFirst(fromArray([10, 20, 30, 40, 50]))), [10, 30, 50, 20, 40]);
assert.equal(oddPositionsFirst(null), null);
assert.deepEqual(toArray(oddPositionsFirst(fromArray([1, 2]))), [1, 2]);
console.log('Solution 18: all tests passed');
```

**Approach:** keep two growing chains, odd-position nodes and even-position nodes, by hopping each pointer over its neighbour. At the end glue the even chain to the tail of the odd chain. Nodes are relinked, not copied.

**Dry run (10, 20, 30, 40, 50):**

| Step | odd chain | even chain |
|---|---|---|
| start | 10 | 20 |
| round 1 | 10, 30 | 20, 40 |
| round 2 | 10, 30, 50 | 20, 40 (`even.next` is null, stop) |
| glue | 10, 30, 50, 20, 40 | |

**Time complexity:** O(n), n = nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** empty list; one node (`even` is `null`, so `odd.next = null`); two nodes keep their order.

**Additional test:** `[1, 2]` stays `[1, 2]`.

### Solution 19: Cache That Remembers Order

```js
const assert = require('node:assert/strict');

class MapCache {
  constructor(capacity) {
    this.capacity = capacity;
    this.entries = new Map(); // oldest first, newest last
  }
  get(key) {
    if (!this.entries.has(key)) return -1;
    const value = this.entries.get(key);
    this.entries.delete(key); // re-inserting moves the key to the newest end
    this.entries.set(key, value);
    return value;
  }
  put(key, value) {
    this.entries.delete(key);
    this.entries.set(key, value);
    if (this.entries.size > this.capacity) {
      const stalest = this.entries.keys().next().value;
      this.entries.delete(stalest);
    }
  }
}

const cache = new MapCache(2);
cache.put(1, 1);
cache.put(2, 2);
assert.equal(cache.get(1), 1);
cache.put(3, 3);
assert.equal(cache.get(2), -1);
assert.equal(cache.get(1), 1);
cache.put(1, 10);
assert.equal(cache.get(1), 10);
console.log('Solution 19: all tests passed');
```

**Approach:** JavaScript's `Map` remembers insertion order and hashes by key, so one structure both finds and orders. "Use" means delete and re-insert; the first key in iteration order is always the least recently used. This is the short form; Problem 41 builds the ordering by hand.

**Dry run (capacity 2):**

| Step | Map order (oldest to newest) | result |
|---|---|---|
| put 1, put 2 | 1, 2 | |
| get 1 | 2, 1 | 1 |
| put 3 (size 3, evict 2) | 1, 3 | |
| get 2 | 1, 3 | -1 |

**Time complexity:** O(1) per operation on average.

**Space complexity:** O(capacity).

**Edge cases:** updating an existing key must not evict anything (delete first, then size is back to normal); capacity 1 works.

**Additional test:** `put(1, 10)` then `get(1)` returns 10.

### Solution 20: How Long Is the Loop

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }

function loopLength(head) {
  const firstSeenAt = new Map(); // node -> step number
  let step = 0;
  for (let node = head; node !== null; node = node.next) {
    if (firstSeenAt.has(node)) return step - firstSeenAt.get(node);
    firstSeenAt.set(node, step);
    step += 1;
  }
  return 0;
}

const n4 = new ListNode(4);
const n3 = new ListNode(3, n4);
const n2 = new ListNode(2, n3);
const n1 = new ListNode(1, n2);
assert.equal(loopLength(n1), 0);
n4.next = n2;
assert.equal(loopLength(n1), 3);
n4.next = n1;
assert.equal(loopLength(n1), 4);
assert.equal(loopLength(null), 0);
console.log('Solution 20: all tests passed');
```

**Approach:** the first node met twice is where the loop starts. If we remember the step at which each node was first seen, the gap between the two sightings is exactly the loop length.

**Dry run (1, 2, 3, 4, back to 2):**

| Step | node | action |
|---|---|---|
| 0 | 1 | record 0 |
| 1 | 2 | record 1 |
| 2 | 3 | record 2 |
| 3 | 4 | record 3 |
| 4 | 2 | seen at 1, return 4 - 1 = 3 |

**Time complexity:** O(n), n = nodes.

**Space complexity:** O(n) auxiliary for the map.

**Edge cases:** no loop returns 0; a loop through the head gives the full length.

**Additional test:** pointing the tail at the head returns 4.

### Solution 21: Break the Cycle

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }

function cutLoop(head) {
  let slow = head;
  let fast = head;
  while (fast !== null && fast.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow !== fast) continue;
    slow = head;
    if (slow === fast) { // the loop starts at the head
      while (fast.next !== slow) fast = fast.next;
    } else {
      while (slow.next !== fast.next) { // stop one step before the loop start
        slow = slow.next;
        fast = fast.next;
      }
    }
    fast.next = null; // fast is the last node of the loop
    return head;
  }
  return head;
}

const list = fromArray([1, 2, 3, 4]);
list.next.next.next.next = list.next; // 4 points back to 2
assert.deepEqual(toArray(cutLoop(list)), [1, 2, 3, 4]);
const ring = fromArray([1, 2, 3]);
ring.next.next.next = ring; // loop through the head
assert.deepEqual(toArray(cutLoop(ring)), [1, 2, 3]);
assert.deepEqual(toArray(cutLoop(fromArray([1, 2]))), [1, 2]);
assert.equal(cutLoop(null), null);
console.log('Solution 21: all tests passed');
```

**Approach:** slow and fast pointers meet inside a loop. If one pointer restarts at the head and both move one step, they meet at the loop's first node, because the head-to-start distance equals the remaining distance round the loop. Stopping when the two `next` fields agree leaves `fast` on the last loop node, whose arrow we cut.

**Dry run (1, 2, 3, 4, back to 2):**

| Step | slow | fast | note |
|---|---|---|---|
| 1 | 2 | 3 | |
| 2 | 3 | 2 | |
| 3 | 4 | 4 | meet |
| reset | 1 | 4 | `1.next` and `4.next` are both 2: stop |
| cut | | 4 | `4.next = null` |

**Time complexity:** O(n), n = nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** loop starting at the head needs its own branch; no loop returns the list unchanged; empty list.

**Additional test:** a 3-node ring through the head becomes `[1, 2, 3]`.

### Solution 22: BST Check With Bounds

```js
const assert = require('node:assert/strict');
class TreeNode { constructor(value, left = null, right = null) { this.value = value; this.left = left; this.right = right; } }

function isBst(root) {
  function check(node, low, high) {
    if (node === null) return true;
    if (node.value <= low || node.value >= high) return false;
    return check(node.left, low, node.value) && check(node.right, node.value, high);
  }
  return check(root, -Infinity, Infinity);
}

const good = new TreeNode(5, new TreeNode(1), new TreeNode(8, new TreeNode(6), new TreeNode(9)));
const bad = new TreeNode(5, new TreeNode(1), new TreeNode(8, new TreeNode(4), new TreeNode(9)));
assert.equal(isBst(good), true);
assert.equal(isBst(bad), false);
assert.equal(isBst(null), true);
assert.equal(isBst(new TreeNode(2, new TreeNode(2))), false);
console.log('Solution 22: all tests passed');
```

**Approach:** each position has an open interval of allowed values, shaped by every ancestor, not only the parent. Going left tightens `high` to the node's value; going right tightens `low`. Checking only parent and child misses the 4 under 8 in the second tree.

**Dry run (the bad tree):**

| Call | node | low | high | result |
|---|---|---|---|---|
| 1 | 5 | -inf | inf | ok |
| 2 | 1 | -inf | 5 | ok |
| 3 | 8 | 5 | inf | ok |
| 4 | 4 | 5 | 8 | 4 <= 5, false |

**Time complexity:** O(n), n = nodes.

**Space complexity:** O(h) call stack, h = height.

**Edge cases:** empty tree is valid; duplicates are invalid (`<=` and `>=`); values may be negative.

**Additional test:** a node with an equal left child returns `false`.

### Solution 23: Lowest Shared Boss

```js
const assert = require('node:assert/strict');
class TreeNode { constructor(value, left = null, right = null) { this.value = value; this.left = left; this.right = right; } }

function lowestSharedBoss(root, p, q) {
  function find(node) {
    if (node === null) return null;
    if (node.value === p || node.value === q) return node;
    const fromLeft = find(node.left);
    const fromRight = find(node.right);
    if (fromLeft !== null && fromRight !== null) return node; // p and q are on different sides
    return fromLeft !== null ? fromLeft : fromRight;
  }
  return find(root).value;
}

const tree = new TreeNode(3, new TreeNode(5, new TreeNode(6), new TreeNode(2)), new TreeNode(1));
assert.equal(lowestSharedBoss(tree, 6, 2), 5);
assert.equal(lowestSharedBoss(tree, 5, 1), 3);
assert.equal(lowestSharedBoss(tree, 5, 6), 5);
console.log('Solution 23: all tests passed');
```

**Approach:** a post-order search: each subtree reports the target it found (or `null`). The first node that hears from both sides is the lowest ancestor. If a node equals `p` or `q` it returns itself immediately, which is correct because the other target is either below it (it is the answer) or elsewhere.

**Dry run (6 and 2 in the example tree):**

| Call | returns |
|---|---|
| find(6) | node 6 |
| find(2) | node 2 |
| find(5) | both sides non-null, so node 5 |
| find(1) | null |
| find(3) | left found, right null, so node 5 |

**Time complexity:** O(n), n = nodes.

**Space complexity:** O(h) call stack.

**Edge cases:** one value is the ancestor of the other (answer is that value); a chain-shaped tree makes the recursion as deep as n.

**Additional test:** `lowestSharedBoss(tree, 5, 6)` returns 5.

### Solution 24: Island Count by Merging

```js
const assert = require('node:assert/strict');

class UnionFind {
  constructor(count) {
    this.parent = Array.from({ length: count }, (_, i) => i);
    this.size = new Array(count).fill(1);
  }
  find(item) {
    while (this.parent[item] !== item) {
      this.parent[item] = this.parent[this.parent[item]];
      item = this.parent[item];
    }
    return item;
  }
  union(a, b) {
    let rootA = this.find(a);
    let rootB = this.find(b);
    if (rootA === rootB) return false;
    if (this.size[rootA] < this.size[rootB]) [rootA, rootB] = [rootB, rootA];
    this.parent[rootB] = rootA;
    this.size[rootA] += this.size[rootB];
    return true;
  }
}

function countIslands(grid) {
  if (grid.length === 0) return 0;
  const width = grid[0].length;
  const groups = new UnionFind(grid.length * width);
  let islands = 0;
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < width; col++) {
      if (grid[row][col] === 0) continue;
      islands += 1;
      if (col + 1 < width && grid[row][col + 1] === 1 && groups.union(row * width + col, row * width + col + 1)) islands -= 1;
      if (row + 1 < grid.length && grid[row + 1][col] === 1 && groups.union(row * width + col, (row + 1) * width + col)) islands -= 1;
    }
  }
  return islands;
}

assert.equal(countIslands([[1, 1, 0], [0, 1, 0], [0, 0, 1]]), 2);
assert.equal(countIslands([[0, 0]]), 0);
assert.equal(countIslands([]), 0);
assert.equal(countIslands([[1, 0, 1], [1, 0, 1]]), 2);
console.log('Solution 24: all tests passed');
```

**Approach:** land cells are vertices and touching land cells share an edge; islands are connected groups. Count every land cell as one island, then each union that merges two different groups removes one island. Looking only right and down covers every neighbour pair once.

**Dry run ([[1,1,0],[0,1,0],[0,0,1]]):**

| Cell | counted as land | merge result | islands so far |
|---|---|---|---|
| (0,0) | +1 | right (0,1) is land, merged | 0 |
| (0,1) | +1 | below (1,1) is land, merged | 0 |
| (1,1) | +1 | no unmerged neighbour | 1 |
| (2,2) | +1 | none | 2 |

**Time complexity:** O(R x C x alpha), where alpha (inverse Ackermann) is practically a constant; R rows, C columns.

**Space complexity:** O(R x C) for the parent and size arrays.

**Edge cases:** empty grid; all water; a single column.

**Additional test:** `[[1,0,1],[1,0,1]]` has two vertical islands.

### Solution 25: Pick Random With Removal

```js
const assert = require('node:assert/strict');

class RandomBag {
  constructor() {
    this.items = [];
    this.indexOf = new Map(); // value -> position in items
  }
  insert(value) {
    if (this.indexOf.has(value)) return false;
    this.indexOf.set(value, this.items.length);
    this.items.push(value);
    return true;
  }
  remove(value) {
    if (!this.indexOf.has(value)) return false;
    const hole = this.indexOf.get(value);
    const last = this.items[this.items.length - 1];
    this.items[hole] = last; // the last item fills the hole
    this.indexOf.set(last, hole);
    this.items.pop();
    this.indexOf.delete(value); // delete after set: handles value === last
    return true;
  }
  pick(roll) {
    return this.items[Math.floor(roll * this.items.length)];
  }
}

const bag = new RandomBag();
assert.equal(bag.insert(5), true);
assert.equal(bag.insert(5), false);
assert.equal(bag.insert(7), true);
assert.equal(bag.remove(5), true);
assert.equal(bag.pick(0.9), 7);
assert.equal(bag.remove(5), false);
assert.equal(bag.remove(7), true);
assert.equal(bag.insert(7), true);
console.log('Solution 25: all tests passed');
```

**Approach:** an array gives O(1) random access, a map gives O(1) lookup of a value's position. Removing from the middle of an array shifts items, so we overwrite the hole with the last item and pop the end: O(1).

**Dry run (insert 5, 7 then remove 5):**

| Step | items | indexOf |
|---|---|---|
| insert 5, 7 | 5, 7 | 5:0, 7:1 |
| remove 5: hole 0, last 7 | 7, 7 | 5:0, 7:0 |
| pop | 7 | 5:0, 7:0 |
| delete 5 | 7 | 7:0 |

**Time complexity:** O(1) average per operation.

**Space complexity:** O(n), n = stored values.

**Edge cases:** removing the last item itself (the `set` then `delete` order handles it); removing the only item; inserting a duplicate.

**Additional test:** removing 7, then inserting 7 works again.

### Solution 26: Walk a Nested List

```js
const assert = require('node:assert/strict');

class NestedWalker {
  constructor(list) {
    this.stack = [{ items: list, index: 0 }];
  }
  hasNext() {
    while (this.stack.length > 0) {
      const frame = this.stack[this.stack.length - 1];
      if (frame.index === frame.items.length) {
        this.stack.pop(); // this list is finished
        continue;
      }
      const item = frame.items[frame.index];
      if (!Array.isArray(item)) return true; // a number is waiting
      frame.index += 1;
      this.stack.push({ items: item, index: 0 }); // dive into the inner list
    }
    return false;
  }
  next() {
    this.hasNext();
    const frame = this.stack[this.stack.length - 1];
    const value = frame.items[frame.index];
    frame.index += 1;
    return value;
  }
}

function drain(walker) {
  const out = [];
  while (walker.hasNext()) out.push(walker.next());
  return out;
}

assert.deepEqual(drain(new NestedWalker([1, [2, [3]], 4])), [1, 2, 3, 4]);
assert.equal(new NestedWalker([[], [[]]]).hasNext(), false);
assert.deepEqual(drain(new NestedWalker([])), []);
assert.deepEqual(drain(new NestedWalker([[[5]], 6])), [5, 6]);
console.log('Solution 26: all tests passed');
```

**Approach:** recursion would flatten everything up front. An explicit stack of frames (list plus position) remembers where we are in every open list, so we only advance as far as the next number. `hasNext` does the diving and popping; `next` relies on it.

**Dry run ([1, [2], 3]):**

| Call | stack of (list, index) | result |
|---|---|---|
| `hasNext` | ([1,[2],3], 0) | true (1 is a number) |
| `next` | ([1,[2],3], 1) | 1 |
| `hasNext` | ([1,[2],3], 2), ([2], 0) | true |
| `next` | ..., ([2], 1) | 2 |

**Time complexity:** O(1) amortized per `next`; O(n + d) overall, n = numbers, d = number of inner lists.

**Space complexity:** O(d) for the stack, d = maximum depth.

**Edge cases:** empty inner lists are skipped; calling `hasNext` twice is safe (it does not move past a number).

**Additional test:** `[[[5]], 6]` yields 5 then 6.

### Solution 27: Palindrome Chain by Halving

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }

function reverse(head) {
  let previous = null;
  while (head !== null) {
    const next = head.next;
    head.next = previous;
    previous = head;
    head = next;
  }
  return previous;
}

function isPalindromeChain(head) {
  if (head === null) return true;
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  const secondHalf = reverse(slow.next); // slow ends the first half
  let left = head;
  let right = secondHalf;
  let same = true;
  while (right !== null) {
    if (left.value !== right.value) same = false;
    left = left.next;
    right = right.next;
  }
  slow.next = reverse(secondHalf); // restore the original order
  return same;
}

const list = fromArray([1, 2, 2, 1]);
assert.equal(isPalindromeChain(list), true);
assert.deepEqual(toArray(list), [1, 2, 2, 1]);
assert.equal(isPalindromeChain(fromArray([1, 2, 3])), false);
assert.equal(isPalindromeChain(fromArray([1, 2, 3, 2, 1])), true);
assert.equal(isPalindromeChain(null), true);
console.log('Solution 27: all tests passed');
```

**Approach:** a palindrome equals its mirror, so reverse the second half and compare it to the first half node by node. Slow and fast pointers find where the first half ends. Reversing the half again afterwards leaves the caller's list as we found it.

**Dry run (1, 2, 2, 1):**

| Step | state |
|---|---|
| find end of first half | `slow` at the first 2 (index 1) |
| reverse `slow.next` | second half becomes 1, 2 |
| compare | 1=1, 2=2, so `same` stays true |
| restore | `slow.next` points at 2 then 1 again |

**Time complexity:** O(n), n = nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** odd length (the middle node is skipped by the comparison because the reversed half is shorter); one node; empty list.

**Additional test:** the list is `[1, 2, 2, 1]` after the call (asserted).

### Solution 28: Busiest Numbers by Bucket

```js
const assert = require('node:assert/strict');

function busiestNumbers(numbers, k) {
  const counts = new Map();
  for (const number of numbers) counts.set(number, (counts.get(number) || 0) + 1);
  const buckets = Array.from({ length: numbers.length + 1 }, () => []); // buckets[c] = numbers seen c times
  for (const [number, count] of counts) buckets[count].push(number);
  const result = [];
  for (let count = numbers.length; count >= 1 && result.length < k; count--) {
    buckets[count].sort((a, b) => a - b);
    for (const number of buckets[count]) {
      if (result.length < k) result.push(number);
    }
  }
  return result;
}

assert.deepEqual(busiestNumbers([1, 1, 1, 2, 2, 3], 2), [1, 2]);
assert.deepEqual(busiestNumbers([4, 5, 4, 5, 6], 3), [4, 5, 6]);
assert.deepEqual(busiestNumbers([7], 1), [7]);
console.log('Solution 28: all tests passed');
```

**Approach:** a map counts each number. A count is between 1 and n, so an array indexed by count can hold the numbers with that count. Scanning from the highest count down yields most frequent first, with no heap. Sorting inside a bucket applies the tie rule.

**Dry run ([4, 5, 4, 5, 6], k = 3):**

| Step | state |
|---|---|
| counts | 4:2, 5:2, 6:1 |
| buckets | [1]: 6, [2]: 4, 5 |
| count 5 to 3 | empty |
| count 2 | sorted 4, 5; result 4, 5 |
| count 1 | 6; result 4, 5, 6 |

**Time complexity:** O(n + d log d) in the worst case, n = array length, d = distinct values (the bucket sorts).

**Space complexity:** O(n) for the buckets.

**Edge cases:** ties inside one bucket; `k` equal to the number of distinct values; a single element.

**Additional test:** `([7], 1)` returns `[7]`.

### Solution 29: Suggest by Prefix

```js
const assert = require('node:assert/strict');

class TrieNode {
  constructor() {
    this.children = new Map();
    this.isWord = false;
  }
}

class Suggester {
  constructor() {
    this.root = new TrieNode();
  }
  add(word) {
    let node = this.root;
    for (const letter of word) {
      if (!node.children.has(letter)) node.children.set(letter, new TrieNode());
      node = node.children.get(letter);
    }
    node.isWord = true;
  }
  suggest(prefix, limit) {
    let node = this.root;
    for (const letter of prefix) {
      node = node.children.get(letter);
      if (node === undefined) return [];
    }
    const found = [];
    const collect = (current, text) => {
      if (found.length === limit) return;
      if (current.isWord) found.push(text);
      for (const letter of [...current.children.keys()].sort()) collect(current.children.get(letter), text + letter);
    };
    collect(node, prefix);
    return found;
  }
}

const suggester = new Suggester();
['car', 'cart', 'cat', 'dog'].forEach((word) => suggester.add(word));
assert.deepEqual(suggester.suggest('ca', 2), ['car', 'cart']);
assert.deepEqual(suggester.suggest('x', 5), []);
assert.deepEqual(suggester.suggest('car', 5), ['car', 'cart']);
assert.deepEqual(suggester.suggest('', 10), ['car', 'cart', 'cat', 'dog']);
console.log('Solution 29: all tests passed');
```

**Approach:** a trie reaches the prefix in O(prefix length). From there a depth-first walk visiting child letters in sorted order produces words alphabetically (a word comes before its extensions), and we stop at `limit`.

**Dry run (`suggest('ca', 2)`):**

| Step | node | action | found |
|---|---|---|---|
| walk c, a | ca | start collect | |
| collect | ca | not a word; letters r, t | |
| letter r | car | word | car |
| letter r then t | cart | word | car, cart |
| limit reached | | stop | car, cart |

**Time complexity:** O(p + m log a), p = prefix length, m = nodes visited, a = alphabet size (the key sort).

**Space complexity:** O(depth) recursion plus the output.

**Edge cases:** unknown prefix returns `[]`; empty prefix lists words from the root; `limit` larger than the matches.

**Additional test:** `suggest('car', 5)` includes `car` itself.

### Solution 30: Overlay Two Trees

```js
const assert = require('node:assert/strict');
class TreeNode { constructor(value, left = null, right = null) { this.value = value; this.left = left; this.right = right; } }

function overlayTrees(a, b) {
  if (a === null && b === null) return null;
  if (a === null) return new TreeNode(b.value, overlayTrees(null, b.left), overlayTrees(null, b.right)); // copy b
  if (b === null) return new TreeNode(a.value, overlayTrees(a.left, null), overlayTrees(a.right, null)); // copy a
  return new TreeNode(a.value + b.value, overlayTrees(a.left, b.left), overlayTrees(a.right, b.right));
}

function preorder(node) {
  return node === null ? [] : [node.value, ...preorder(node.left), ...preorder(node.right)];
}

const a = new TreeNode(1, new TreeNode(3));
const b = new TreeNode(2, null, new TreeNode(4));
const merged = overlayTrees(a, b);
assert.deepEqual(preorder(merged), [3, 3, 4]);
assert.equal(merged.left.value, 3);
assert.equal(merged.right.value, 4);
assert.notEqual(merged.left, a.left); // new nodes, inputs untouched
assert.equal(overlayTrees(null, null), null);
assert.deepEqual(preorder(a), [1, 3]);
console.log('Solution 30: all tests passed');
```

**Approach:** the two trees are walked in lockstep by position. Both present: a new node with the sum. One missing: copy the other subtree, which the same function does when the first argument is `null`. Because every node is rebuilt, the inputs stay untouched.

**Dry run (a = 1(left 3), b = 2(right 4)):**

| Call | a | b | result |
|---|---|---|---|
| root | 1 | 2 | new node 3 |
| left | 3 | null | copy 3 |
| right | null | 4 | copy 4 |

**Time complexity:** O(n + m), n and m the sizes of the two trees.

**Space complexity:** O(n + m) for the new tree; O(h) call stack.

**Edge cases:** both `null`; one tree `null` (a full copy); different shapes.

**Additional test:** the merged left node is a new object, and `preorder(a)` is still `[1, 3]`.

### Solution 31: Order the Course Plan

```js
const assert = require('node:assert/strict');

function orderCourses(count, prerequisites) {
  const leadsTo = Array.from({ length: count }, () => []);
  const waitingFor = new Array(count).fill(0);
  for (const [course, before] of prerequisites) {
    leadsTo[before].push(course);
    waitingFor[course] += 1;
  }
  const order = []; // doubles as the queue: we walk it while it grows
  for (let course = 0; course < count; course++) {
    if (waitingFor[course] === 0) order.push(course);
  }
  for (let i = 0; i < order.length; i++) {
    for (const next of leadsTo[order[i]]) {
      waitingFor[next] -= 1;
      if (waitingFor[next] === 0) order.push(next);
    }
  }
  return order.length === count ? order : [];
}

assert.deepEqual(orderCourses(4, [[1, 0], [2, 0], [3, 1], [3, 2]]), [0, 1, 2, 3]);
assert.deepEqual(orderCourses(2, [[0, 1], [1, 0]]), []);
assert.deepEqual(orderCourses(3, []), [0, 1, 2]);
console.log('Solution 31: all tests passed');
```

**Approach:** courses are vertices, prerequisites are directed edges, and a valid order exists exactly when the graph has no cycle. A queue of courses with nothing left to wait for (Kahn's method) builds the order; a cycle leaves its courses stuck above zero, so the order comes out too short.

**Dry run (4 courses, edges 0 to 1, 0 to 2, 1 to 3, 2 to 3):**

| Step | order | waitingFor [0,1,2,3] |
|---|---|---|
| start | 0 | 0,1,1,2 |
| take 0 | 0,1,2 | 0,0,0,2 |
| take 1 | 0,1,2 | 0,0,0,1 |
| take 2 | 0,1,2,3 | 0,0,0,0 |

**Time complexity:** O(V + E), V = courses, E = pairs.

**Space complexity:** O(V + E).

**Edge cases:** no pairs; a cycle returns `[]`; several valid orders exist but the tie rule fixes one.

**Additional test:** three independent courses give `[0, 1, 2]`.

### Solution 32: Copy Every Town

```js
const assert = require('node:assert/strict');

class Town {
  constructor(id) {
    this.id = id;
    this.neighbors = [];
  }
}

function copyTowns(start) {
  if (start === null) return null;
  const copies = new Map(); // original town -> its copy
  function copy(town) {
    if (copies.has(town)) return copies.get(town);
    const twin = new Town(town.id);
    copies.set(town, twin); // register before recursing, or a cycle never ends
    for (const neighbor of town.neighbors) twin.neighbors.push(copy(neighbor));
    return twin;
  }
  return copy(start);
}

const a = new Town('A');
const b = new Town('B');
const c = new Town('C');
a.neighbors = [b, c];
b.neighbors = [a, c];
c.neighbors = [a, b];
const copyOfA = copyTowns(a);
assert.equal(copyOfA.id, 'A');
assert.notEqual(copyOfA, a);
assert.notEqual(copyOfA.neighbors[0], b);
assert.equal(copyOfA.neighbors[0].neighbors[0], copyOfA);
assert.equal(copyOfA.neighbors[0].neighbors[1], copyOfA.neighbors[1]);
assert.equal(copyTowns(null), null);
console.log('Solution 32: all tests passed');
```

**Approach:** the map from original to copy does two jobs: it remembers which towns are already copied (the "visited" record that prevents infinite loops in cycles) and it lets two paths to the same town share one copy. The copy is stored before its neighbours are copied.

**Dry run (triangle A, B, C, copying from A):**

| Step | call | action |
|---|---|---|
| 1 | copy(A) | create A', store |
| 2 | copy(B) | create B', store |
| 3 | copy(A) from B | found, reuse A' |
| 4 | copy(C) | create C', link to A' and B' |
| 5 | back in A | A' gets B', C' |

**Time complexity:** O(V + E), V = towns, E = links.

**Space complexity:** O(V) for the map and the recursion.

**Edge cases:** `null` start; a single town with no neighbours; a town linked to itself (the map answers immediately).

**Additional test:** the copied neighbour is not the original `B` (asserted).

### Solution 33: Connect Ropes at Minimum Cost

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor(isBefore) { this.items = []; this.isBefore = isBefore; }
  size() { return this.items.length; }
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

function ropeCost(lengths) {
  const heap = new MinHeap((a, b) => a < b);
  for (const length of lengths) heap.push(length);
  let cost = 0;
  while (heap.size() > 1) {
    const joined = heap.pop() + heap.pop(); // the two shortest ropes
    cost += joined;
    heap.push(joined);
  }
  return cost;
}

assert.equal(ropeCost([4, 3, 2, 6]), 29);
assert.equal(ropeCost([9]), 0);
assert.equal(ropeCost([]), 0);
assert.equal(ropeCost([1, 2, 3, 4, 5]), 33);
console.log('Solution 33: all tests passed');
```

**Approach:** every join adds the lengths of the joined ropes to the cost, and a rope that is joined early gets re-counted in every later join. So join the two shortest each time (a greedy choice), and a min-heap hands out "the smallest two" in O(log n) instead of re-sorting.

**Dry run ([4, 3, 2, 6]):**

| Step | popped | joined | cost | heap after |
|---|---|---|---|---|
| 1 | 2, 3 | 5 | 5 | 4, 5, 6 |
| 2 | 4, 5 | 9 | 14 | 6, 9 |
| 3 | 6, 9 | 15 | 29 | 15 |

**Time complexity:** O(n log n), n = number of ropes.

**Space complexity:** O(n) for the heap.

**Edge cases:** zero or one rope costs 0; equal lengths.

**Additional test:** `[1, 2, 3, 4, 5]` costs 33.

### Solution 34: Min Stack in Constant Space

```js
const assert = require('node:assert/strict');

class ConstantMinStack {
  constructor() {
    this.differences = []; // value minus the minimum at push time
    this.smallest = 0;
  }
  push(x) {
    if (this.differences.length === 0) {
      this.differences.push(0);
      this.smallest = x;
      return;
    }
    this.differences.push(x - this.smallest);
    if (x < this.smallest) this.smallest = x; // a negative difference marks a new minimum
  }
  pop() {
    const difference = this.differences.pop();
    if (difference < 0) {
      const value = this.smallest;
      this.smallest = this.smallest - difference; // restore the previous minimum
      return value;
    }
    return this.smallest + difference;
  }
  top() {
    const difference = this.differences[this.differences.length - 1];
    return difference < 0 ? this.smallest : this.smallest + difference;
  }
  min() {
    return this.smallest;
  }
}

const stack = new ConstantMinStack();
stack.push(5);
stack.push(3);
stack.push(7);
assert.equal(stack.min(), 3);
assert.equal(stack.top(), 7);
assert.equal(stack.pop(), 7);
assert.equal(stack.pop(), 3);
assert.equal(stack.min(), 5);
stack.push(5);
stack.push(5);
assert.equal(stack.pop(), 5);
assert.equal(stack.min(), 5);
console.log('Solution 34: all tests passed');
```

**Approach:** instead of a whole second stack, each stored number is a difference from the minimum at that moment. A negative difference can only come from a push that set a new minimum, and it also encodes the old minimum (`min - difference`), so popping can rewind. Total space is one array plus one number.

**Dry run (push 5, 3, 7, then pop twice):**

| Step | differences | smallest | returns |
|---|---|---|---|
| push 5 | 0 | 5 | |
| push 3 | 0, -2 | 3 | |
| push 7 | 0, -2, 4 | 3 | |
| pop (4 is not negative) | 0, -2 | 3 | 7 |
| pop (-2): value = 3 | 0 | 5 | 3 |

**Time complexity:** O(1) per operation.

**Space complexity:** O(n) for the array, but only one number per item (no second stack); extra beyond that is O(1).

**Edge cases:** equal values (difference 0, minimum unchanged); the first push; with very large numbers floating point may lose precision, so this trick suits integers of moderate size.

**Additional test:** pushing 5 twice onto a stack whose minimum is 5 and popping once keeps `min()` at 5.

### Solution 35: Sort the Chain

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }

function mergeSorted(left, right) {
  const dummy = new ListNode(0);
  let tail = dummy;
  while (left !== null && right !== null) {
    if (right.value < left.value) {
      tail.next = right;
      right = right.next;
    } else {
      tail.next = left; // ties from the left keep the sort stable
      left = left.next;
    }
    tail = tail.next;
  }
  tail.next = left !== null ? left : right;
  return dummy.next;
}

function sortChain(head) {
  if (head === null || head.next === null) return head;
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  const right = slow.next;
  slow.next = null; // cut the list into two halves
  return mergeSorted(sortChain(head), sortChain(right));
}

assert.deepEqual(toArray(sortChain(fromArray([4, 2, 1, 3]))), [1, 2, 3, 4]);
assert.equal(sortChain(null), null);
assert.deepEqual(toArray(sortChain(fromArray([3, 3, 1]))), [1, 3, 3]);
assert.deepEqual(toArray(sortChain(fromArray([2, 1]))), [1, 2]);
console.log('Solution 35: all tests passed');
```

**Approach:** merge sort fits lists: finding the middle needs only pointers, and merging relinks nodes without extra arrays. Quicksort or heap sort would need random access. Split, sort each half, merge.

**Dry run (4, 2, 1, 3):**

| Step | action | result |
|---|---|---|
| split | 4,2 and 1,3 | |
| sort left | split 4 / 2, merge | 2,4 |
| sort right | split 1 / 3, merge | 1,3 |
| merge | 2 vs 1, 2 vs 3, 4 vs 3, rest | 1,2,3,4 |

**Time complexity:** O(n log n), n = nodes.

**Space complexity:** O(log n) auxiliary for the recursion; the nodes are reused.

**Edge cases:** empty and single-node lists return immediately; duplicates keep their original order.

**Additional test:** `[3, 3, 1]` becomes `[1, 3, 3]`.

### Solution 36: Fold the Chain

```js
const assert = require('node:assert/strict');
class ListNode { constructor(value, next = null) { this.value = value; this.next = next; } }
function fromArray(values) { let head = null; for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head); return head; }
function toArray(head) { const out = []; for (let node = head; node !== null; node = node.next) out.push(node.value); return out; }

function foldChain(head) {
  if (head === null || head.next === null) return;
  let slow = head;
  let fast = head;
  while (fast.next !== null && fast.next.next !== null) {
    slow = slow.next;
    fast = fast.next.next;
  }
  let second = slow.next; // second half, to be reversed
  slow.next = null;
  let previous = null;
  while (second !== null) {
    const next = second.next;
    second.next = previous;
    previous = second;
    second = next;
  }
  let first = head;
  second = previous;
  while (second !== null) {
    const nextFirst = first.next;
    const nextSecond = second.next;
    first.next = second;
    second.next = nextFirst;
    first = nextFirst;
    second = nextSecond;
  }
}

const five = fromArray([1, 2, 3, 4, 5]);
foldChain(five);
assert.deepEqual(toArray(five), [1, 5, 2, 4, 3]);
const four = fromArray([1, 2, 3, 4]);
foldChain(four);
assert.deepEqual(toArray(four), [1, 4, 2, 3]);
const one = fromArray([9]);
foldChain(one);
assert.deepEqual(toArray(one), [9]);
foldChain(null);
console.log('Solution 36: all tests passed');
```

**Approach:** the answer alternates front nodes with back nodes read backwards. A list cannot be read backwards, so reverse the second half, then zip the two halves. Three small steps (find middle, reverse, interleave) each use pointers only.

**Dry run (1, 2, 3, 4, 5):**

| Step | first half | second half |
|---|---|---|
| cut after `slow` (the 3) | 1,2,3 | 4,5 |
| reverse second | 1,2,3 | 5,4 |
| zip step 1 | 1,5 then 2,3 | 4 |
| zip step 2 | 1,5,2,4 then 3 | (empty) |

**Time complexity:** O(n), n = nodes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** an even length gives two equal halves and an odd length leaves the first half one node longer; both zip correctly; zero or one node returns at once.

**Additional test:** `[1, 2, 3, 4]` becomes `[1, 4, 2, 3]`.

### Solution 37: Tree to Text and Back

```js
const assert = require('node:assert/strict');
class TreeNode { constructor(value, left = null, right = null) { this.value = value; this.left = left; this.right = right; } }

function serialize(root) {
  const tokens = [];
  function walk(node) {
    if (node === null) {
      tokens.push('#'); // the marker that fixes the shape
      return;
    }
    tokens.push(String(node.value));
    walk(node.left);
    walk(node.right);
  }
  walk(root);
  return tokens.join(',');
}

function deserialize(text) {
  const tokens = text.split(',');
  let position = 0;
  function build() {
    const token = tokens[position];
    position += 1;
    if (token === '#') return null;
    const node = new TreeNode(Number(token));
    node.left = build();
    node.right = build();
    return node;
  }
  return build();
}

const tree = new TreeNode(1, new TreeNode(2), new TreeNode(3, new TreeNode(4)));
assert.equal(serialize(tree), '1,2,#,#,3,4,#,#,#');
assert.equal(serialize(null), '#');
assert.equal(serialize(deserialize('1,2,#,#,3,4,#,#,#')), '1,2,#,#,3,4,#,#,#');
assert.equal(deserialize('#'), null);
assert.equal(deserialize('7,#,#').value, 7);
console.log('Solution 37: all tests passed');
```

**Approach:** preorder alone cannot tell shapes apart, but preorder with an explicit marker for each missing child can: the token stream is a complete recipe. `deserialize` consumes tokens in the same order, so the recursion reads exactly the subtree that `serialize` wrote.

**Dry run (`deserialize("1,2,#,#,#")`):**

| Step | token | action |
|---|---|---|
| 1 | 1 | create 1; build left |
| 2 | 2 | create 2; build left |
| 3 | # | 2.left = null |
| 4 | # | 2.right = null |
| 5 | # | 1.right = null; done |

**Time complexity:** O(n) for each direction, n = nodes.

**Space complexity:** O(n) for the tokens; O(h) call stack.

**Edge cases:** the empty tree is `#`; a one-sided tree; negative values would also work, because only `#` is special.

**Additional test:** `deserialize('7,#,#')` is a lone node 7.

### Solution 38: Distance Between Two Nodes

```js
const assert = require('node:assert/strict');
class TreeNode { constructor(value, left = null, right = null) { this.value = value; this.left = left; this.right = right; } }

function treeDistance(root, p, q) {
  function lowestAncestor(node) {
    if (node === null || node.value === p || node.value === q) return node;
    const fromLeft = lowestAncestor(node.left);
    const fromRight = lowestAncestor(node.right);
    if (fromLeft !== null && fromRight !== null) return node;
    return fromLeft !== null ? fromLeft : fromRight;
  }
  function depthOf(node, value) { // edges from node down to value, or -1
    if (node === null) return -1;
    if (node.value === value) return 0;
    const inLeft = depthOf(node.left, value);
    if (inLeft >= 0) return inLeft + 1;
    const inRight = depthOf(node.right, value);
    return inRight >= 0 ? inRight + 1 : -1;
  }
  const ancestor = lowestAncestor(root);
  return depthOf(ancestor, p) + depthOf(ancestor, q);
}

const tree = new TreeNode(3, new TreeNode(5, new TreeNode(6), new TreeNode(2)), new TreeNode(1));
assert.equal(treeDistance(tree, 6, 1), 3);
assert.equal(treeDistance(tree, 6, 2), 2);
assert.equal(treeDistance(tree, 5, 5), 0);
assert.equal(treeDistance(tree, 3, 2), 2);
console.log('Solution 38: all tests passed');
```

**Approach:** the path between two nodes goes up to their lowest common ancestor and down again, so the distance is the sum of the two depths measured from that ancestor. Two small recursive helpers do it: one finds the ancestor, one measures a depth.

**Dry run (6 and 1 in the example tree):**

| Step | result |
|---|---|
| lowest ancestor of 6 and 1 | 3 |
| depth of 6 below 3 | 2 (3, 5, 6) |
| depth of 1 below 3 | 1 |
| sum | 3 |

**Time complexity:** O(n), n = nodes (three passes).

**Space complexity:** O(h) call stack.

**Edge cases:** `p === q` gives 0 (the ancestor is the node itself, both depths 0); one value being the ancestor of the other.

**Additional test:** distance from 3 to 2 is 2.

### Solution 39: Shorten Words to Roots

```js
const assert = require('node:assert/strict');

class TrieNode {
  constructor() {
    this.children = new Map();
    this.isRoot = false;
  }
}

function shortenWords(roots, sentence) {
  const top = new TrieNode();
  for (const root of roots) {
    let node = top;
    for (const letter of root) {
      if (!node.children.has(letter)) node.children.set(letter, new TrieNode());
      node = node.children.get(letter);
    }
    node.isRoot = true;
  }
  function shorten(word) {
    let node = top;
    for (let i = 0; i < word.length; i++) {
      node = node.children.get(word[i]);
      if (node === undefined) return word; // no root starts this word
      if (node.isRoot) return word.slice(0, i + 1); // first hit is the shortest root
    }
    return word;
  }
  return sentence.split(' ').map(shorten).join(' ');
}

assert.equal(shortenWords(['cat', 'bat', 'rat'], 'the cattle was rattled by the battery'), 'the cat was rat by the bat');
assert.equal(shortenWords(['a', 'aa'], 'aaa'), 'a');
assert.equal(shortenWords([], 'no roots here'), 'no roots here');
console.log('Solution 39: all tests passed');
```

**Approach:** the trie stores all roots as shared paths. Walking a word letter by letter, the first node marked as a root is the shortest matching root, so we stop there; a missing child means no root matches.

**Dry run (word `cattle`, roots cat, bat, rat):**

| Step | letter | node | action |
|---|---|---|---|
| 1 | c | c | not a root |
| 2 | a | ca | not a root |
| 3 | t | cat | root, return `cat` |

**Time complexity:** O(R + S) with R = total letters in roots, S = total letters in the sentence.

**Space complexity:** O(R) for the trie.

**Edge cases:** no roots; a root longer than the word (the walk ends first); several roots on one path.

**Additional test:** with no roots the sentence is unchanged.

### Solution 40: Middle of a Growing Stream

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor(isBefore) { this.items = []; this.isBefore = isBefore; }
  size() { return this.items.length; }
  peek() { return this.items[0]; }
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

class MedianStream {
  constructor() {
    this.lower = new MinHeap((a, b) => a > b); // max-heap: the smaller half
    this.upper = new MinHeap((a, b) => a < b); // min-heap: the larger half
  }
  add(number) {
    this.lower.push(number);
    this.upper.push(this.lower.pop()); // the biggest of the lower half crosses over
    if (this.upper.size() > this.lower.size()) this.lower.push(this.upper.pop()); // keep lower the bigger half
  }
  median() {
    if (this.lower.size() > this.upper.size()) return this.lower.peek();
    return (this.lower.peek() + this.upper.peek()) / 2;
  }
}

const stream = new MedianStream();
stream.add(5);
assert.equal(stream.median(), 5);
stream.add(2);
assert.equal(stream.median(), 3.5);
stream.add(8);
assert.equal(stream.median(), 5);
stream.add(1);
assert.equal(stream.median(), 3.5);
console.log('Solution 40: all tests passed');
```

**Approach:** the median lives at the boundary between the smaller half and the larger half. A max-heap on the smaller half and a min-heap on the larger half expose both boundary values in O(1), and each `add` rebalances in O(log n). Re-sorting after every add would cost O(n log n) each time.

**Dry run (add 5, 2, 8):**

| Step | lower (max-heap) | upper (min-heap) | median |
|---|---|---|---|
| add 5 | 5 | | 5 |
| add 2 | 2 | 5 | 3.5 |
| add 8 | 2, 5 | 8 | 5 |

**Time complexity:** `add` O(log n), `median` O(1), n = numbers added.

**Space complexity:** O(n) total.

**Edge cases:** one number; duplicates; the halves never differ by more than one item.

**Additional test:** after adding 1, the sorted data is 1, 2, 5, 8 and the median is 3.5.

### Solution 41: Evict the Stalest Entry

```js
const assert = require('node:assert/strict');

class Entry {
  constructor(key, value) {
    this.key = key;
    this.value = value;
    this.prev = null;
    this.next = null;
  }
}

class StaleCache {
  constructor(capacity) {
    this.capacity = capacity;
    this.entries = new Map(); // key -> Entry: finds an entry in O(1)
    this.head = new Entry(null, null); // sentinel on the newest side
    this.tail = new Entry(null, null); // sentinel on the stalest side
    this.head.next = this.tail;
    this.tail.prev = this.head;
  }
  unlink(entry) {
    entry.prev.next = entry.next;
    entry.next.prev = entry.prev;
  }
  addFront(entry) {
    entry.next = this.head.next;
    entry.prev = this.head;
    this.head.next.prev = entry;
    this.head.next = entry;
  }
  get(key) {
    if (!this.entries.has(key)) return -1;
    const entry = this.entries.get(key);
    this.unlink(entry);
    this.addFront(entry);
    return entry.value;
  }
  put(key, value) {
    if (this.entries.has(key)) {
      const entry = this.entries.get(key);
      entry.value = value;
      this.unlink(entry);
      this.addFront(entry);
      return null;
    }
    let evicted = null;
    if (this.entries.size === this.capacity) {
      const stalest = this.tail.prev;
      this.unlink(stalest);
      this.entries.delete(stalest.key); // the node stores its key for exactly this
      evicted = stalest.key;
    }
    const fresh = new Entry(key, value);
    this.entries.set(key, fresh);
    this.addFront(fresh);
    return evicted;
  }
  stalestKey() {
    return this.entries.size === 0 ? null : this.tail.prev.key;
  }
}

const cache = new StaleCache(2);
assert.equal(cache.put(1, 1), null);
assert.equal(cache.put(2, 2), null);
assert.equal(cache.get(1), 1);
assert.equal(cache.stalestKey(), 2);
assert.equal(cache.put(3, 3), 2);
assert.equal(cache.get(2), -1);
assert.equal(cache.put(1, 10), null);
assert.equal(cache.get(1), 10);
assert.equal(cache.stalestKey(), 3);
assert.equal(new StaleCache(1).stalestKey(), null);
console.log('Solution 41: all tests passed');
```

**Approach:** the map finds an entry by key; the doubly linked list keeps recency order and moves a held entry in O(1). Neither can do the other's job: an array or map has no cheap reorder, a list has no cheap lookup. Sentinels remove every "no neighbour" branch.

**Dry run (capacity 2):**

| Step | list (newest to stalest) | returns |
|---|---|---|
| put 1, put 2 | 2, 1 | null, null |
| get 1 | 1, 2 | 1 |
| put 3 (evict tail side, key 2) | 3, 1 | 2 |
| get 2 | 3, 1 | -1 |

**Time complexity:** O(1) per operation.

**Space complexity:** O(capacity) total.

**Edge cases:** updating an existing key evicts nothing; capacity 1; an empty cache has no stalest key.

**Additional test:** after `put(1, 10)` the stalest key is 3 (asserted).

### Solution 42: Pop the Largest Out of a Stack

```js
const assert = require('node:assert/strict');

class MaxStackPlus {
  constructor() {
    this.items = [];
    this.maximums = []; // maximums[i] = largest among items[0..i]
  }
  push(x) {
    const top = this.maximums.length - 1;
    this.items.push(x);
    this.maximums.push(top < 0 ? x : Math.max(x, this.maximums[top]));
  }
  pop() {
    this.maximums.pop();
    return this.items.pop();
  }
  top() {
    return this.items[this.items.length - 1];
  }
  peekMax() {
    return this.maximums[this.maximums.length - 1];
  }
  popMax() {
    const biggest = this.peekMax();
    const buffer = [];
    while (this.top() !== biggest) buffer.push(this.pop()); // set aside what lies above
    this.pop(); // the topmost copy of the maximum
    while (buffer.length > 0) this.push(buffer.pop()); // restore, rebuilding the maximums
    return biggest;
  }
}

const stack = new MaxStackPlus();
stack.push(5);
stack.push(1);
stack.push(5);
assert.equal(stack.top(), 5);
assert.equal(stack.popMax(), 5);
assert.equal(stack.top(), 1);
assert.equal(stack.peekMax(), 5);
assert.equal(stack.pop(), 1);
assert.equal(stack.top(), 5);
stack.push(2);
stack.push(9);
stack.push(3);
assert.equal(stack.popMax(), 9);
assert.equal(stack.top(), 3);
assert.equal(stack.peekMax(), 5);
console.log('Solution 42: all tests passed');
```

**Approach:** `push`, `pop`, `top` and `peekMax` use the parallel maximum stack (Problem 05). `popMax` must delete from the middle, which a stack cannot do directly, so we pop what lies above the maximum into a buffer, remove the maximum, and push the buffer back with `push` so the parallel stack is recomputed.

**Dry run (stack 5, 1, 5; `popMax`):**

| Step | items | buffer |
|---|---|---|
| start (stack 5, 2, 9, 3) | 5,2,9,3 | |
| pop 3 into the buffer | 5,2,9 | 3 |
| top is the maximum 9: pop it | 5,2 | 3 |
| push the buffer back | 5,2,3 | |

**Time complexity:** O(1) for the first four; `popMax` O(n), n = items above the maximum.

**Space complexity:** O(n) total.

**Edge cases:** several equal maxima (the topmost goes); the maximum on top; one item.

**Additional test:** after pushing 2, 9, 3 and `popMax`, `peekMax` is 5.

### Solution 43: Accounts That Share an Email

```js
const assert = require('node:assert/strict');

function mergeAccounts(accounts) {
  const parent = accounts.map((_, index) => index);
  function find(index) {
    while (parent[index] !== index) {
      parent[index] = parent[parent[index]]; // path halving
      index = parent[index];
    }
    return index;
  }
  const owner = new Map(); // email -> first account that had it
  accounts.forEach((account, index) => {
    for (let i = 1; i < account.length; i++) {
      if (owner.has(account[i])) {
        parent[find(index)] = find(owner.get(account[i])); // a shared email joins two accounts
      } else {
        owner.set(account[i], index);
      }
    }
  });
  const groups = new Map(); // root account -> emails
  for (const [email, index] of owner) {
    const root = find(index);
    if (!groups.has(root)) groups.set(root, []);
    groups.get(root).push(email);
  }
  const merged = [];
  for (const [root, emails] of groups) merged.push([accounts[root][0], ...emails.sort()]);
  return merged.sort((a, b) => (a[1] < b[1] ? -1 : 1));
}

assert.deepEqual(
  mergeAccounts([['Ann', 'a@x', 'b@x'], ['Bob', 'c@x'], ['Ann', 'b@x', 'd@x']]),
  [['Ann', 'a@x', 'b@x', 'd@x'], ['Bob', 'c@x']]
);
assert.deepEqual(mergeAccounts([['Cy', 'z@x']]), [['Cy', 'z@x']]);
assert.deepEqual(
  mergeAccounts([['Di', 'a@x'], ['Di', 'b@x'], ['Di', 'a@x', 'b@x']]),
  [['Di', 'a@x', 'b@x']]
);
console.log('Solution 43: all tests passed');
```

**Approach:** accounts are vertices and a shared email is an edge, so people are connected groups. Union-find merges groups as shared emails appear, even when sharing is indirect (A shares with B, B with C). A map from email to the first account owning it finds each edge in O(1).

**Dry run (the example):**

| Step | action | parent array |
|---|---|---|
| account 0 | owns a@x, b@x | 0,1,2 |
| account 1 | owns c@x | 0,1,2 |
| account 2: b@x seen (owner 0) | union 2 into 0 | 0,1,0 |
| account 2: d@x | owner 2 | 0,1,0 |
| group | root 0: a, b, d; root 1: c | |

**Time complexity:** O(E log E) overall, E = total emails (sorting dominates; union-find is near-constant per email).

**Space complexity:** O(E).

**Edge cases:** an email repeated inside one account; chains of sharing; accounts with one email.

**Additional test:** three accounts chained through two emails merge into one.

### Solution 44: Leaderboard With Stale Entries

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor(isBefore) { this.items = []; this.isBefore = isBefore; }
  size() { return this.items.length; }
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

class Leaderboard {
  constructor() {
    this.scores = new Map(); // the truth
    this.heap = new MinHeap((a, b) => a[0] > b[0] || (a[0] === b[0] && a[1] < b[1])); // best on top
  }
  setScore(player, score) {
    this.scores.set(player, score);
    this.heap.push([score, player]); // older entries for this player become stale
  }
  top(k) {
    const taken = [];
    const names = [];
    const seen = new Set();
    while (names.length < k && this.heap.size() > 0) {
      const entry = this.heap.pop();
      if (this.scores.get(entry[1]) !== entry[0]) continue; // stale: drop for good
      if (seen.has(entry[1])) continue; // duplicate of a valid entry
      seen.add(entry[1]);
      taken.push(entry);
      names.push(entry[1]);
    }
    for (const entry of taken) this.heap.push(entry); // leave the board unchanged
    return names;
  }
}

const board = new Leaderboard();
board.setScore('ann', 5);
board.setScore('bob', 9);
board.setScore('cy', 7);
assert.deepEqual(board.top(2), ['bob', 'cy']);
board.setScore('bob', 1);
assert.deepEqual(board.top(2), ['cy', 'ann']);
assert.deepEqual(board.top(5), ['cy', 'ann', 'bob']);
board.setScore('ann', 7);
assert.deepEqual(board.top(2), ['ann', 'cy']);
assert.deepEqual(new Leaderboard().top(3), []);
console.log('Solution 44: all tests passed');
```

**Approach:** a heap is fast at "best first" but slow to search and change. So an update just adds a new entry, and the map records the true score. When an entry reaches the top and disagrees with the map, it is stale and is discarded (lazy deletion). Valid entries taken by `top` are pushed back.

**Dry run (after `setScore(bob, 1)`, then `top(2)`):**

| Step | popped | valid? | names |
|---|---|---|---|
| 1 | [9, bob] | no (bob is 1) | |
| 2 | [7, cy] | yes | cy |
| 3 | [5, ann] | yes | cy, ann |
| end | push back cy, ann | | cy, ann |

**Time complexity:** `setScore` O(log m); `top(k)` O((k + s) log m), m = heap entries, s = stale entries removed.

**Space complexity:** O(m); stale entries are freed only when they reach the top.

**Edge cases:** the same score set twice (duplicate entries, skipped by `seen`); ties broken by name; `k` larger than the player count.

**Additional test:** an empty leaderboard returns `[]`.

### Solution 45: News Feed of the Latest Ten

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor(isBefore) { this.items = []; this.isBefore = isBefore; }
  size() { return this.items.length; }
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

class Feed {
  constructor() {
    this.posts = new Map(); // user -> post ids, oldest first
    this.following = new Map(); // user -> Set of followed users
  }
  post(user, postId) {
    if (!this.posts.has(user)) this.posts.set(user, []);
    this.posts.get(user).push(postId);
  }
  follow(user, other) {
    if (!this.following.has(user)) this.following.set(user, new Set());
    this.following.get(user).add(other);
  }
  getFeed(user) {
    const authors = new Set([user, ...(this.following.get(user) || [])]);
    const heap = new MinHeap((a, b) => a[0] > b[0]); // newest post id on top
    for (const author of authors) {
      const list = this.posts.get(author);
      if (list && list.length > 0) heap.push([list[list.length - 1], list.length - 1, list]);
    }
    const feed = [];
    while (feed.length < 10 && heap.size() > 0) {
      const [postId, index, list] = heap.pop();
      feed.push(postId);
      if (index > 0) heap.push([list[index - 1], index - 1, list]); // that author's next newest
    }
    return feed;
  }
}

const feed = new Feed();
feed.post('ann', 1);
feed.post('bob', 2);
feed.post('ann', 3);
feed.post('bob', 4);
assert.deepEqual(feed.getFeed('ann'), [3, 1]);
feed.follow('ann', 'bob');
feed.follow('ann', 'bob');
assert.deepEqual(feed.getFeed('ann'), [4, 3, 2, 1]);
for (let id = 10; id < 25; id++) feed.post('bob', id);
assert.equal(feed.getFeed('ann').length, 10);
assert.equal(feed.getFeed('ann')[0], 24);
assert.deepEqual(feed.getFeed('nobody'), []);
console.log('Solution 45: all tests passed');
```

**Approach:** each author's posts are already ordered, so the next feed item must be the newest unread post of some author. A max-heap holding one candidate per author yields the overall newest in O(log a); after taking it, that author's previous post becomes their next candidate. We stop at ten, never touching older posts.

**Dry run (Ann's feed, Ann posts 1 and 3, Bob posts 2 and 4):**

| Step | heap after | feed |
|---|---|---|
| start | [3 (ann)], [4 (bob)] | |
| pop 4 | [3], [2 (bob)] | 4 |
| pop 3 | [2], [1 (ann)] | 4, 3 |
| pop 2 | [1] | 4, 3, 2 |
| pop 1 | | 4, 3, 2, 1 |

**Time complexity:** `getFeed` O(a + 10 log a), a = authors followed; `post` and `follow` O(1).

**Space complexity:** O(a) for the heap; O(p) total for p posts.

**Edge cases:** users with no posts or no follows; a repeated follow (a `Set`); more than ten available posts.

**Additional test:** after 15 more posts, the feed has exactly 10 ids starting with 24.

### Solution 46: Flatten Child Chains

```js
const assert = require('node:assert/strict');

class MultiNode {
  constructor(value) {
    this.value = value;
    this.prev = null;
    this.next = null;
    this.child = null;
  }
}

function flattenChains(head) {
  const pending = []; // nodes to come back to after finishing a child chain
  let node = head;
  while (node !== null) {
    if (node.child !== null) {
      if (node.next !== null) pending.push(node.next);
      node.next = node.child;
      node.child.prev = node;
      node.child = null;
    }
    if (node.next === null && pending.length > 0) {
      const resume = pending.pop();
      node.next = resume;
      resume.prev = node;
    }
    node = node.next;
  }
  return head;
}

function chain(values) {
  const nodes = values.map((value) => new MultiNode(value));
  for (let i = 0; i + 1 < nodes.length; i++) {
    nodes[i].next = nodes[i + 1];
    nodes[i + 1].prev = nodes[i];
  }
  return nodes;
}

const top = chain([1, 2, 3]);
const middle = chain([4, 5]);
const deep = chain([6]);
top[1].child = middle[0];
middle[0].child = deep[0];
const flat = flattenChains(top[0]);
const forward = [];
let last = null;
for (let node = flat; node !== null; node = node.next) {
  forward.push(node.value);
  last = node;
}
const backward = [];
for (let node = last; node !== null; node = node.prev) backward.push(node.value);
assert.deepEqual(forward, [1, 2, 4, 6, 5, 3]);
assert.deepEqual(backward, [3, 5, 6, 4, 2, 1]);
assert.equal(top[1].child, null);
assert.equal(flattenChains(null), null);
console.log('Solution 46: all tests passed');
```

**Approach:** when a node has a child chain we splice it in right after the node. The node's old `next` is the place to return to, so it goes on a stack; when a chain ends, the most recently saved node is attached to its tail. A stack, not recursion, handles any nesting depth.

**Dry run (1-2-3, 2 has child 4-5, 4 has child 6):**

| Step | node | action | stack |
|---|---|---|---|
| 1 | 2 | save 3, link 2 to 4 | 3 |
| 2 | 4 | save 5, link 4 to 6 | 3, 5 |
| 3 | 6 | end of chain, resume 5 | 3 |
| 4 | 5 | end of chain, resume 3 | (empty) |

**Time complexity:** O(n), n = total nodes.

**Space complexity:** O(d) for the stack, d = nesting depth.

**Edge cases:** a child at the tail (nothing to save); empty list; fixing `prev` pointers (checked by walking backwards).

**Additional test:** walking `prev` from the last node yields the list reversed.

### Solution 47: Islands as Land Is Added

```js
const assert = require('node:assert/strict');

function islandsAfterEach(rows, cols, positions) {
  const parent = new Map(); // only land cells exist here
  function find(cell) {
    while (parent.get(cell) !== cell) {
      parent.set(cell, parent.get(parent.get(cell))); // path halving
      cell = parent.get(cell);
    }
    return cell;
  }
  let islands = 0;
  const counts = [];
  for (const [row, col] of positions) {
    const cell = row * cols + col;
    if (!parent.has(cell)) {
      parent.set(cell, cell);
      islands += 1; // a new island, until it touches others
      for (const [dRow, dCol] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const nRow = row + dRow;
        const nCol = col + dCol;
        if (nRow < 0 || nCol < 0 || nRow >= rows || nCol >= cols) continue;
        const neighbor = nRow * cols + nCol;
        if (!parent.has(neighbor)) continue;
        const rootA = find(cell);
        const rootB = find(neighbor);
        if (rootA !== rootB) {
          parent.set(rootA, rootB);
          islands -= 1; // two islands became one
        }
      }
    }
    counts.push(islands);
  }
  return counts;
}

assert.deepEqual(islandsAfterEach(3, 3, [[0, 0], [0, 1], [2, 2], [1, 2], [1, 1]]), [1, 1, 2, 2, 1]);
assert.deepEqual(islandsAfterEach(1, 1, [[0, 0], [0, 0]]), [1, 1]);
assert.deepEqual(islandsAfterEach(2, 2, []), []);
console.log('Solution 47: all tests passed');
```

**Approach:** a new land cell adds one island and then removes one for every distinct neighbouring island it joins. Union-find gives that merge-and-compare in near-constant time, so each step costs O(1) instead of re-counting the whole grid. A map holds parents because only land cells exist.

**Dry run (3 by 3, first four positions):**

| Step | cell | merges | islands |
|---|---|---|---|
| 1 | (0,0) | none | 1 |
| 2 | (0,1) | joins (0,0) | 1 |
| 3 | (2,2) | none | 2 |
| 4 | (1,2) | joins (2,2) | 2 |
| 5 | (1,1) | joins (0,1) and (1,2) | 1 |

**Time complexity:** O(p x alpha), p = positions; alpha is practically constant.

**Space complexity:** O(p) for the parent map.

**Edge cases:** repeated positions change nothing; no positions; a cell joining several islands at once.

**Additional test:** `[[0,0],[0,0]]` gives `[1, 1]`.

### Solution 48: Dictionary With Wildcard Search

```js
const assert = require('node:assert/strict');

class TrieNode {
  constructor() {
    this.children = new Map();
    this.isWord = false;
  }
}

class WildDictionary {
  constructor() {
    this.root = new TrieNode();
  }
  addWord(word) {
    let node = this.root;
    for (const letter of word) {
      if (!node.children.has(letter)) node.children.set(letter, new TrieNode());
      node = node.children.get(letter);
    }
    node.isWord = true;
  }
  search(pattern) {
    const match = (node, index) => {
      if (index === pattern.length) return node.isWord;
      const symbol = pattern[index];
      if (symbol === '.') {
        for (const child of node.children.values()) {
          if (match(child, index + 1)) return true; // any branch may work
        }
        return false;
      }
      const child = node.children.get(symbol);
      return child !== undefined && match(child, index + 1);
    };
    return match(this.root, 0);
  }
}

const dictionary = new WildDictionary();
['bad', 'dad', 'mad'].forEach((word) => dictionary.addWord(word));
assert.equal(dictionary.search('pad'), false);
assert.equal(dictionary.search('bad'), true);
assert.equal(dictionary.search('.ad'), true);
assert.equal(dictionary.search('b..'), true);
assert.equal(dictionary.search('b.'), false);
assert.equal(dictionary.search(''), false);
console.log('Solution 48: all tests passed');
```

**Approach:** a trie makes exact letters cheap (one child to follow). A `.` could be any letter, so we try every child and accept if any branch completes: a small backtracking search over the trie. At the end of the pattern the node must end a word, so `b.` does not match `bad`.

**Dry run (`search('.ad')`):**

| Step | pattern position | action |
|---|---|---|
| 1 | `.` at the root | try child b |
| 2 | `a` under b | follow a |
| 3 | `d` under ba | follow d |
| 4 | end of pattern | node `bad` is a word, true |

**Time complexity:** O(L) with no wildcards; worst case O(a^w x L) for w wildcards, a = alphabet size, L = pattern length (bounded by the trie size).

**Space complexity:** O(L) recursion; O(total letters) for the trie.

**Edge cases:** the empty pattern matches only if the empty word was added; a pattern longer than any word; all dots.

**Additional test:** `search('b.')` is `false` (asserted).

### Solution 49: Pop the Most Frequent

```js
const assert = require('node:assert/strict');

class FrequencyStack {
  constructor() {
    this.counts = new Map(); // value -> how many times it is in the stack
    this.levels = new Map(); // frequency f -> stack of values at their f-th occurrence
    this.maxLevel = 0;
  }
  push(x) {
    const frequency = (this.counts.get(x) || 0) + 1;
    this.counts.set(x, frequency);
    if (!this.levels.has(frequency)) this.levels.set(frequency, []);
    this.levels.get(frequency).push(x);
    if (frequency > this.maxLevel) this.maxLevel = frequency;
  }
  pop() {
    const level = this.levels.get(this.maxLevel);
    const x = level.pop(); // the most recent among the most frequent
    if (level.length === 0) this.maxLevel -= 1;
    this.counts.set(x, this.counts.get(x) - 1);
    return x;
  }
}

const stack = new FrequencyStack();
[5, 7, 5, 7, 4, 5].forEach((value) => stack.push(value));
assert.equal(stack.pop(), 5);
assert.equal(stack.pop(), 7);
assert.equal(stack.pop(), 5);
assert.equal(stack.pop(), 4);
const single = new FrequencyStack();
single.push(8);
assert.equal(single.pop(), 8);
single.push(1);
single.push(2);
assert.equal(single.pop(), 2);
console.log('Solution 49: all tests passed');
```

**Approach:** a value that is now its f-th occurrence is pushed onto the stack for level f. The deepest non-empty level always holds the most frequent values, and within one level the top is the most recently pushed, which is exactly the tie rule. `maxLevel` only ever moves by one on a pop, so everything is O(1).

**Dry run (push 5, 7, 5, 7, 4, 5):**

| Step | levels | maxLevel |
|---|---|---|
| after pushes | 1: 5,7,4; 2: 5,7; 3: 5 | 3 |
| pop | 3: (empty), returns 5 | 2 |
| pop | 2: 5, returns 7 | 2 |
| pop | 2: (empty), returns 5 | 1 |
| pop | 1: 5,7, returns 4 | 1 |

**Time complexity:** O(1) per operation.

**Space complexity:** O(n), n = items in the stack.

**Edge cases:** one item; all distinct values (level 1 behaves as a normal stack); the level count can only drop by one per pop.

**Additional test:** a reused stack pops 2 after pushing 1 then 2.

### Solution 50: Queue That Knows Its Minimum

```js
const assert = require('node:assert/strict');

class MinQueue {
  constructor() {
    this.inbox = []; // entries are [value, smallest value at or below it]
    this.outbox = [];
  }
  enqueue(x) {
    const top = this.inbox[this.inbox.length - 1];
    this.inbox.push([x, top === undefined ? x : Math.min(x, top[1])]);
  }
  refill() {
    if (this.outbox.length > 0) return;
    while (this.inbox.length > 0) {
      const [value] = this.inbox.pop();
      const top = this.outbox[this.outbox.length - 1];
      this.outbox.push([value, top === undefined ? value : Math.min(value, top[1])]); // minimums rebuilt in the new order
    }
  }
  dequeue() {
    this.refill();
    return this.outbox.pop()[0];
  }
  min() {
    const inTop = this.inbox[this.inbox.length - 1];
    const outTop = this.outbox[this.outbox.length - 1];
    if (inTop === undefined) return outTop[1];
    if (outTop === undefined) return inTop[1];
    return Math.min(inTop[1], outTop[1]);
  }
}

const queue = new MinQueue();
queue.enqueue(4);
queue.enqueue(2);
queue.enqueue(6);
assert.equal(queue.min(), 2);
assert.equal(queue.dequeue(), 4);
assert.equal(queue.min(), 2);
assert.equal(queue.dequeue(), 2);
assert.equal(queue.min(), 6);
queue.enqueue(1);
assert.equal(queue.min(), 1);
assert.equal(queue.dequeue(), 6);
assert.equal(queue.min(), 1);
console.log('Solution 50: all tests passed');
```

**Approach:** two stacks make a queue (Problem 06), and a stack can track its minimum (Problem 05). The queue's items are exactly the union of the two stacks' items, so its minimum is the smaller of the two stack minimums. Pouring recomputes the running minimums for the new order.

**Dry run (enqueue 4, 2, 6):**

| Step | inbox entries | outbox entries | min() |
|---|---|---|---|
| enqueue 4, 2, 6 | [4,4] [2,2] [6,2] | (empty) | 2 |
| dequeue: pour, then pop 4 | (empty) | [6,6] [2,2] | 2 |
| dequeue: pop 2 | (empty) | [6,6] | 6 |

**Time complexity:** amortized O(1) per operation; a single `dequeue` can cost O(n) when it pours n items.

**Space complexity:** O(n) total, one extra number per item.

**Edge cases:** one stack empty (use the other's minimum); duplicates of the minimum; pouring only when `outbox` is empty.

**Additional test:** after dequeuing 6 and enqueuing 1 earlier, `min()` is 1 (asserted).

