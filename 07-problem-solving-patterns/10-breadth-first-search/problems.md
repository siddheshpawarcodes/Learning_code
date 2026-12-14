# Breadth-First Search (BFS): 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Greedy Algorithms](../09-greedy-algorithms/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Write the BFS loop (head-index queue, visited record marked on enqueue) without looking, and trace it in a table.
- Produce visit orders, distances, levels, counts and full routes (with a `parent` record).
- Search grids with a direction list and a bounds check, including diagonal and knight moves.
- Start a multi-source BFS and explain why it needs only one pass.
- Model puzzles (locks, words, jugs, boards) as state, neighbours and goal, and search them with a `Map` or `Set`.
- Find connected components, test whether a graph is bipartite, and run Kahn's algorithm to order tasks or detect a cycle.
- State the cost as O(V + E) and say what `V` and `E` are in each problem.

## The concept in brief

**Breadth-first search** explores a graph in rings. A **queue** holds the vertices waiting to be explored; the front vertex is taken, and each neighbour not seen before is marked and put at the back. Vertices leave in non-decreasing order of distance, so the first arrival is a shortest path when every step costs one.

| Job | What changes in the loop |
|---|---|
| Visit order, reachability | nothing: record vertices as they leave the queue |
| Distances | `distance[next] = distance[vertex] + 1`, doubling as "visited" |
| Rounds or levels | take `levelSize` before the inner loop |
| Route | store `parent[next] = vertex`, then walk back and reverse |
| Several sources | queue every source first |
| Puzzle states | a `neighboursOf(state)` function, a `Map` of states |
| Components, bipartite | restart from each unvisited vertex; colour by level parity |
| Kahn's algorithm | queue the vertices with in-degree 0; subtract as they leave |

## Syntax and important rules

There is no new syntax. The queue is an array plus a `head` index.

```text
mark start visited; queue = [start]; head = 0
while head < queue.length:
    vertex = queue[head]; head += 1
    for next of neighbours(vertex):
        if next is not visited: mark it; queue.push(next)
```

1. **Mark on enqueue**, and mark the start before the loop.
2. Take from the front. `pop()` makes a stack and breaks "nearest first".
3. Check grid bounds **before** reading a cell.
4. Level counting: `levelSize` first, then loop that many times.
5. Use string or number keys for states in a `Map` or `Set`; arrays are compared by identity.
6. Graphs here are adjacency lists (`graph[v]` lists neighbours of vertex `v`, vertices `0` to `n - 1`) unless a problem says otherwise.
7. Complexity: say what `V` and `E` mean. BFS is O(V + E) time and O(V) auxiliary space; on a grid O(R * C).
8. BFS counts steps. For different step costs, a later topic (Dijkstra) is needed.

## Worked examples

### Worked Example 1: Fewest Hops Between Stations

**Restate the task.** Stations are linked as an adjacency list. Return the fewest links from `from` to `to`, or `-1` if there is no route.

**By hand.** `[[1, 2], [0, 3], [0, 3], [1, 2]]`, from 0 to 3: ring 1 is stations 1 and 2, ring 2 contains 3, so the answer is 2.

**Pseudocode.**

```text
if from == to: return 0
hops = array of -1; hops[from] = 0; queue = [from]
while the queue has items:
    take vertex; for each neighbour with hops -1: set hops = hops[vertex] + 1; if it is `to`, return it; queue it
return -1
```

```js
function fewestHops(graph, from, to) {
  if (from === to) {
    return 0;
  }
  const hops = new Array(graph.length).fill(-1);
  hops[from] = 0;
  const queue = [from];
  for (let head = 0; head < queue.length; head += 1) {
    const vertex = queue[head];
    for (const next of graph[vertex]) {
      if (hops[next] === -1) {
        hops[next] = hops[vertex] + 1;
        if (next === to) {
          return hops[next];
        }
        queue.push(next);
      }
    }
  }
  return -1;
}

console.log(fewestHops([[1, 2], [0, 3], [0, 3], [1, 2]], 0, 3));
console.log(fewestHops([[1], [0], []], 0, 2));
console.log(fewestHops([[1], [0]], 1, 1));
```

```output
2
-1
0
```

**Why it works.** Discovering `to` for the first time happens in the earliest possible ring. Time O(V + E), auxiliary space O(V).

### Worked Example 2: Fewest Presses on a Calculator

**Restate the task.** A calculator shows `start`. Button A adds 2, button B multiplies by 3. Return the fewest presses to show exactly `target` (never go above `target`), or `-1`.

**By hand.** From `2` to `12`: press A (2 to 4), then B (4 to 12): 2 presses. From `1` to `10`: every value reachable from 1 stays odd (odd + 2 and odd times 3 are odd), so 10 never appears and the answer is `-1`.

**Thinking.** The **state** is the number on the display, the **neighbours** are `n + 2` and `n * 3` (kept only if at most `target`), the **goal** is `target`. A `Set` of seen numbers is the visited record.

```js
function fewestPresses(start, target) {
  const seen = new Set([start]);
  let current = [start];
  let presses = 0;
  while (current.length > 0) {
    const nextLevel = [];
    for (const value of current) {
      if (value === target) {
        return presses;
      }
      for (const next of [value + 2, value * 3]) {
        if (next <= target && !seen.has(next)) {
          seen.add(next);
          nextLevel.push(next);
        }
      }
    }
    current = nextLevel;
    presses += 1;
  }
  return -1;
}

console.log(fewestPresses(2, 12));
console.log(fewestPresses(1, 10));
console.log(fewestPresses(5, 5));
```

```output
2
-1
0
```

**Why it works.** Each pass of the outer loop is one press, so the first level containing `target` gives the fewest. Time O(target) (at most that many different values), auxiliary space O(target).

## How to use this file

1. Read the problem and say the **state, neighbours and goal** aloud.
2. Draw a tiny example and run the queue by hand.
3. Write the code, then run your own tests, including a start that equals the goal and a goal that cannot be reached.
4. Open hints one at a time. Compare with the solution only after a real attempt.
5. Track progress with the checkboxes under each problem.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 01 | Visit Order From a Start | Beginner | BFS loop and visiting order |
| 02 | Count Reachable Vertices | Beginner | counting with a visited set |
| 03 | Can I Get There | Beginner | reachability with early exit |
| 04 | Within a Hop Limit | Beginner | stopping expansion at a limit |
| 05 | Distances to Everyone | Beginner | distance array as visited record |
| 06 | Farthest Reachable Distance | Beginner | distance of the last vertex taken |
| 07 | Levels as Lists | Beginner | level-by-level processing |
| 08 | Vertices at Exactly k Hops | Beginner | collecting one level |
| 09 | Hops From an Edge List | Beginner | building adjacency then searching |
| 10 | Trace the Queue | Beginner | predicting queue contents |
| 11 | Fix the Late Visited Mark | Beginner | marking on enqueue |
| 12 | Fix the Stack in Disguise | Beginner | front versus newest removal |
| 13 | Steps to the Far Corner | Beginner | grid BFS with bounds check |
| 14 | Knight Hops on a Small Board | Beginner | implicit graph, move list |
| 15 | Cells Within k Steps | Beginner | grid BFS with a limit |
| 16 | Does One Search Reach Everyone | Beginner | connectivity by counting |
| 17 | Shortest Route Written Out | Beginner | parent array and route |
| 18 | Closest Marked Vertex | Beginner | first hit is nearest |
| 19 | Count the Neighbour Checks | Beginner | counting work, O(V + E) |
| 20 | Zigzag Rows | Beginner | level order on a tree |
| 21 | Fewest Operations to a Number | Basic | state-space BFS with a bound |
| 22 | Spreading Mould | Basic | multi-source BFS with minutes |
| 23 | Nearest Zero for Every Cell | Basic | multi-source distances |
| 24 | Count the Friend Groups | Basic | connected components |
| 25 | Split Into Two Teams | Basic | bipartite check |
| 26 | Maze Moves as Letters | Basic | grid path reconstruction |
| 27 | Course Order With a Queue | Basic | Kahn's algorithm |
| 28 | Eight-Way Steps | Basic | changing the neighbour list |
| 29 | Rumour Spread Time | Basic | multi-source BFS on a graph |
| 30 | Nearest Exit From the Entrance | Basic | goal test on the border |
| 31 | Tasks Blocked by a Cycle | Intermediate | what Kahn's algorithm leaves behind |
| 32 | Possible Bipartition From Pairs | Intermediate | graph from pairs, two-colouring |
| 33 | Is It a Tree | Intermediate | edge count plus connectivity |
| 34 | Clone a Network | Intermediate | BFS with a Map of copies |
| 35 | Waves of Courses | Intermediate | Kahn's algorithm by levels |
| 36 | Count Shortest Routes | Intermediate | counting along levels |
| 37 | Gene Mutation Steps | Intermediate | generated neighbours, legal set |
| 38 | Word Ladder Length | Intermediate | wildcard buckets |
| 39 | Minimum Moves to Open the Lock | Intermediate | state space with dead ends |
| 40 | Water Jugs Steps | Intermediate | modelling a puzzle as states |
| 41 | Sliding Puzzle | Medium | board strings as states |
| 42 | Dice Game Fewest Rolls | Medium | jumps as edges |
| 43 | One Wall You May Break | Medium | extra flag in the state |
| 44 | Longest Path in a Tree | Medium | two BFS runs |
| 45 | Shortest Cycle | Medium | non-tree edges in BFS |
| 46 | Peel the Leaves | Medium | Kahn-style leaf peeling |
| 47 | Fewest Bus Rides | Medium | choosing buses as vertices |
| 48 | Is the Build Order Unique | Medium | queue size in Kahn's algorithm |
| 49 | Fewest Walls to Break | Medium | zero-cost and one-cost layers |
| 50 | Visit Every Vertex | Medium | vertex plus bitmask state |
## Problems

### Problem 01: Visit Order From a Start

- **Difficulty:** Beginner
- **Concepts:** queue, visited set, taking from the front
- **Problem description:** A graph is stored as an adjacency list: `graph[v]` lists the neighbours of vertex `v`. Write `bfsOrder(graph, start)` that returns the vertices in the order a breadth-first search takes them out of the queue, trying each vertex's neighbours in the order they are listed. Only vertices reachable from `start` appear.
- **Input:** `graph`, an array of arrays of vertex numbers; `start`, a valid vertex.
- **Output:** An array of vertex numbers, each at most once.
- **Constraints:** `1 <= graph.length <= 1000`; the graph is valid and may contain cycles.
- **Example:**

  ```text
  Input:  bfsOrder([[1, 2], [0, 3], [0, 3], [1, 2]], 0)
  Output: [0, 1, 2, 3]
  Input:  bfsOrder([[2, 1], [0], [0]], 0)
  Output: [0, 2, 1]
  ```

- **Explanation:** In the first graph, 0 queues 1 and 2; 1 finds 3; 2 finds nothing new because 3 is already queued. In the second, the neighbours are tried as listed, so 2 comes before 1.
- **Hints:**
  - **Hint 1:** Which vertex must be marked before the loop starts?
  - **Hint 2:** An array of booleans and a queue (array plus `head` index) are enough.
  - **Hint 3:** mark `start`; `queue = [start]`; while `head < queue.length`: take the front, then for each neighbour not yet marked: mark it and push it. The queue itself is the visiting order.
- **Starter code:**

  ```js
  function bfsOrder(graph, start) {
    // TODO: return the order vertices leave the queue
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Count Reachable Vertices

- **Difficulty:** Beginner
- **Concepts:** visited set, counting discoveries
- **Problem description:** A company network is split into islands of connected machines. Write `countReachable(graph, start)` that returns how many vertices can be reached from `start`, counting `start` itself.
- **Input:** `graph`, an adjacency list; `start`, a valid vertex.
- **Output:** A whole number, at least 1.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  countReachable([[1], [0], [3], [2]], 0)
  Output: 2
  Input:  countReachable([[]], 0)
  Output: 1
  ```

- **Explanation:** In the first graph, 0 and 1 form one island and 2 and 3 another. A lone vertex reaches only itself.
- **Hints:**
  - **Hint 1:** Do you need the order, or only how many?
  - **Hint 2:** Increase a counter each time a vertex is marked.
  - **Hint 3:** counter starts at 1 (the start); each time a neighbour is newly marked, counter plus 1 and queue it; return the counter after the queue empties.
- **Starter code:**

  ```js
  function countReachable(graph, start) {
    // TODO: count the vertices a search from start discovers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Can I Get There

- **Difficulty:** Beginner
- **Concepts:** reachability, early exit
- **Problem description:** Write `canReach(graph, from, to)` that returns `true` when a route of links exists from `from` to `to`, and `false` otherwise. Stop searching as soon as the answer is known.
- **Input:** `graph`, an adjacency list; `from` and `to`, valid vertices.
- **Output:** A boolean.
- **Constraints:** `1 <= graph.length <= 1000`. A vertex can always reach itself.
- **Example:**

  ```text
  Input:  canReach([[1], [0, 2], [1], []], 0, 2)
  Output: true
  Input:  canReach([[1], [0, 2], [1], []], 0, 3)
  Output: false
  ```

- **Explanation:** 0, 1 and 2 form a chain, while vertex 3 has no links.
- **Hints:**
  - **Hint 1:** What is the answer when `from` equals `to`?
  - **Hint 2:** Compare each newly discovered vertex with `to`.
  - **Hint 3:** if from equals to return true; run the BFS loop; when a newly marked neighbour equals `to`, return true; after the loop return false.
- **Starter code:**

  ```js
  function canReach(graph, from, to) {
    // TODO: search from `from` and stop when `to` is found
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Within a Hop Limit

- **Difficulty:** Beginner
- **Concepts:** distance array, stopping at a limit
- **Problem description:** A message may be forwarded at most `maxHops` times. Write `reachableWithin(graph, from, to, maxHops)` that returns `true` when `to` is at most `maxHops` links away from `from`.
- **Input:** `graph`, an adjacency list; `from`, `to`; `maxHops`, a whole number.
- **Output:** A boolean.
- **Constraints:** `0 <= maxHops <= 1000`.
- **Example:**

  ```text
  Input:  reachableWithin([[1], [0, 2], [1, 3], [2]], 0, 3, 3)
  Output: true
  Input:  reachableWithin([[1], [0, 2], [1, 3], [2]], 0, 3, 2)
  Output: false
  ```

- **Explanation:** The chain 0, 1, 2, 3 needs three links, so a limit of 2 is too small.
- **Hints:**
  - **Hint 1:** What does the first arrival at a vertex tell you?
  - **Hint 2:** Store each vertex's distance when it is discovered.
  - **Hint 3:** distance array of -1; distance[from] = 0; BFS loop; at the end answer `distance[to] !== -1 && distance[to] <= maxHops`. Bonus: stop expanding vertices whose distance already equals `maxHops`.
- **Starter code:**

  ```js
  function reachableWithin(graph, from, to, maxHops) {
    // TODO: is `to` at most maxHops links from `from`?
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Distances to Everyone

- **Difficulty:** Beginner
- **Concepts:** distance array as visited record
- **Problem description:** Write `distancesFrom(graph, start)` that returns an array where entry `v` is the fewest links from `start` to `v`, or `-1` when `v` cannot be reached.
- **Input:** `graph`, an adjacency list; `start`, a valid vertex.
- **Output:** An array with one number per vertex.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  distancesFrom([[1, 2], [0, 3], [0, 3], [1, 2], []], 0)
  Output: [0, 1, 1, 2, -1]
  Input:  distancesFrom([[]], 0)
  Output: [0]
  ```

- **Explanation:** Vertices 1 and 2 are one link away, 3 is two, and vertex 4 has no links at all.
- **Hints:**
  - **Hint 1:** Can one array answer both "seen?" and "how far?"
  - **Hint 2:** Fill it with `-1` and write the distance when a vertex is discovered.
  - **Hint 3:** distance[start] = 0; for each taken vertex and each neighbour with distance -1: distance[neighbour] = distance[vertex] + 1; queue it.
- **Starter code:**

  ```js
  function distancesFrom(graph, start) {
    // TODO: return the distance array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Farthest Reachable Distance

- **Difficulty:** Beginner
- **Concepts:** the last level, maximum of distances
- **Problem description:** Write `farthestDistance(graph, start)` that returns how many links away the farthest **reachable** vertex is. This number is sometimes called the vertex's eccentricity.
- **Input:** `graph`, an adjacency list; `start`, a valid vertex.
- **Output:** A whole number, 0 when nothing else is reachable.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  farthestDistance([[1, 2], [0, 3], [0, 3], [1, 2], []], 0)
  Output: 2
  Input:  farthestDistance([[]], 0)
  Output: 0
  ```

- **Explanation:** The unreachable vertex 4 is ignored; vertex 3 at distance 2 is the farthest.
- **Hints:**
  - **Hint 1:** Which vertex leaves the queue last?
  - **Hint 2:** Because distances never decrease along the queue, the last vertex taken has the maximum distance.
  - **Hint 3:** run the distance BFS, then take the largest value in the distance array (unreachable ones are -1 and never win).
- **Starter code:**

  ```js
  function farthestDistance(graph, start) {
    // TODO: the largest finite distance from start
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Levels as Lists

- **Difficulty:** Beginner
- **Concepts:** level-by-level processing, `levelSize`
- **Problem description:** Write `levelsOf(graph, start)` that returns the vertices grouped by distance: the first list holds only `start`, the second its direct neighbours, and so on. Inside a list keep the order of discovery.
- **Input:** `graph`, an adjacency list; `start`, a valid vertex.
- **Output:** An array of arrays of vertices.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  levelsOf([[1, 2], [0, 3], [0, 3], [1, 2]], 0)
  Output: [[0], [1, 2], [3]]
  Input:  levelsOf([[]], 0)
  Output: [[0]]
  ```

- **Explanation:** 0 is alone at distance 0, 1 and 2 are at distance 1 and 3 is at distance 2.
- **Hints:**
  - **Hint 1:** The queue holds one level at a time if you empty it before moving on.
  - **Hint 2:** Keep a `current` array and build a `nextLevel` array while looping over `current`.
  - **Hint 3:** levels = []; current = [start]; while current is not empty: push current to levels; nextLevel = []; for each vertex in current, queue unmarked neighbours into nextLevel; current = nextLevel.
- **Starter code:**

  ```js
  function levelsOf(graph, start) {
    // TODO: return the levels as an array of arrays
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Vertices at Exactly k Hops

- **Difficulty:** Beginner
- **Concepts:** levels, stopping early, sorting a result
- **Problem description:** Write `exactlyKHops(graph, start, k)` that returns, in increasing order, the vertices whose shortest distance from `start` is exactly `k`. Return an empty array if there are none.
- **Input:** `graph`, an adjacency list; `start`; `k`, a whole number.
- **Output:** A sorted array of vertices.
- **Constraints:** `0 <= k <= 1000`.
- **Example:**

  ```text
  Input:  exactlyKHops([[1, 2], [0, 3], [0, 3], [1, 2]], 0, 2)
  Output: [3]
  Input:  exactlyKHops([[1, 2], [0, 3], [0, 3], [1, 2]], 0, 3)
  Output: []
  ```

- **Explanation:** Only vertex 3 is two links away, and nothing is three links away. Shortest distance matters: 0 itself is not "two hops away" just because a walk could return to it.
- **Hints:**
  - **Hint 1:** You do not need levels beyond `k`.
  - **Hint 2:** Collect the vertices whose distance equals `k`, then sort them with a number comparator.
  - **Hint 3:** run the distance BFS; push every vertex with distance[v] === k into a result; sort the result ascending with `(a, b) => a - b`.
- **Starter code:**

  ```js
  function exactlyKHops(graph, start, k) {
    // TODO: sorted vertices at shortest distance exactly k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Hops From an Edge List

- **Difficulty:** Beginner
- **Concepts:** building an adjacency list, then BFS
- **Problem description:** Friendships arrive as pairs, not as an adjacency list. Write `hopsFromEdges(count, edges, from, to)` that builds the adjacency list (each pair links both people) and returns the fewest links from `from` to `to`, or `-1`.
- **Input:** `count`, the number of people (`0` to `count - 1`); `edges`, an array of `[a, b]` pairs; `from`, `to`.
- **Output:** A whole number, or `-1`.
- **Constraints:** `1 <= count <= 1000`; no pair is repeated.
- **Example:**

  ```text
  Input:  hopsFromEdges(4, [[0, 1], [1, 2], [2, 3]], 0, 3)
  Output: 3
  Input:  hopsFromEdges(3, [[0, 1]], 0, 2)
  Output: -1
  ```

- **Explanation:** The pairs form the chain 0-1-2-3. In the second call nobody is linked to person 2.
- **Hints:**
  - **Hint 1:** For an undirected pair, how many neighbour lists change?
  - **Hint 2:** Start with `count` empty arrays and push each end into the other's list.
  - **Hint 3:** neighbours = `count` empty lists; for each [a, b]: add b to neighbours[a] and a to neighbours[b]; then run the usual distance BFS from `from` and return distance[to].
- **Starter code:**

  ```js
  function hopsFromEdges(count, edges, from, to) {
    // TODO: build the adjacency list, then search
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Trace the Queue

- **Difficulty:** Beginner
- **Concepts:** predicting queue contents, dry run in code
- **Problem description:** First predict by hand, then implement. Write `queueTrace(graph, start)` that returns one string per vertex taken from the queue. Each string shows the queue contents (front to back, vertices separated by one space) **after** that vertex was taken and its new neighbours were queued.
- **Input:** `graph`, an adjacency list; `start`.
- **Output:** An array of strings, one per taken vertex (the last is usually the empty string).
- **Constraints:** `1 <= graph.length <= 100`.
- **Example:**

  ```text
  Input:  queueTrace([[1, 2], [0, 3], [0, 3], [1, 2]], 0)
  Output: ['1 2', '2 3', '3', '']
  Input:  queueTrace([[]], 0)
  Output: ['']
  ```

- **Explanation:** After 0 is taken the queue is `1 2`. Taking 1 adds 3: `2 3`. Taking 2 adds nothing: `3`. Taking 3 leaves it empty.
- **Hints:**
  - **Hint 1:** The waiting vertices are `queue[head]` to the end.
  - **Hint 2:** `queue.slice(head)` copies them; `join(' ')` makes the string.
  - **Hint 3:** after each take-and-expand step push `queue.slice(head).join(' ')` into the result array.
- **Starter code:**

  ```js
  function queueTrace(graph, start) {
    // TODO: record the waiting vertices after each step
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Late Visited Mark

- **Difficulty:** Beginner
- **Concepts:** marking on enqueue, counting queue pushes
- **Problem description:** The function below should return how many times a vertex is **pushed** onto the queue, which must equal the number of reachable vertices. It sometimes returns more because it marks vertices only when they are taken out. Write the corrected `countEnqueues(graph, start)`.

  ```js
  function countEnqueuesBuggy(graph, start) {
    const seen = new Set();
    const queue = [start];
    let pushes = 1;
    let head = 0;
    while (head < queue.length) {
      const vertex = queue[head];
      head += 1;
      if (seen.has(vertex)) continue;
      seen.add(vertex); // marked too late
      for (const next of graph[vertex]) {
        queue.push(next);
        pushes += 1;
      }
    }
    return pushes;
  }
  ```

- **Input:** `graph`, an adjacency list; `start`.
- **Output:** The number of pushes, which equals the number of reachable vertices.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  countEnqueues([[1, 2], [0, 3], [0, 3], [1, 2]], 0)
  Output: 4
  Input:  countEnqueues([[]], 0)
  Output: 1
  ```

- **Explanation:** The buggy version pushes vertex 3 twice (from 1 and from 2) and counts 7. The fixed version pushes each vertex once.
- **Hints:**
  - **Hint 1:** Who can discover vertex 3 before it is taken out?
  - **Hint 2:** The mark and the push belong in the same `if`.
  - **Hint 3:** mark `start` first; for each neighbour: if not marked then mark it, push it and add 1 to the counter.
- **Starter code:**

  ```js
  function countEnqueues(graph, start) {
    // TODO: mark on enqueue and count the pushes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Stack in Disguise

- **Difficulty:** Beginner
- **Concepts:** removing from the front, why `pop()` breaks distances
- **Problem description:** This search records distances at discovery but takes vertices with `queue.pop()`, which removes the **newest** one. On a ring it reports a distance that is too large. Write the corrected `distanceTo(graph, from, to)` returning the fewest links, or `-1`.

  ```js
  const vertex = queue.pop(); // the bug: takes the newest item
  ```

- **Input:** `graph`, an adjacency list; `from`, `to`.
- **Output:** The fewest links, or `-1`.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  distanceTo([[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]], 0, 2)
  Output: 2
  Input:  distanceTo([[1], [0], []], 0, 2)
  Output: -1
  ```

- **Explanation:** On the ring of five, 0-1-2 is two links. The `pop()` version reaches 2 the long way round (0, 4, 3, 2) and says 3.
- **Hints:**
  - **Hint 1:** Which end of the queue holds the vertex that has waited longest?
  - **Hint 2:** Use `queue[head]` and `head += 1`.
  - **Hint 3:** distance array of -1; take from the front; each newly seen neighbour gets distance[vertex] + 1; return distance[to] after the loop.
- **Starter code:**

  ```js
  function distanceTo(graph, from, to) {
    // TODO: take from the front so nearest vertices go first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Steps to the Far Corner

- **Difficulty:** Beginner
- **Concepts:** grid BFS, direction list, bounds check
- **Problem description:** A robot starts in the top-left cell of a grid and wants the bottom-right cell. A `0` is free floor and a `1` is a wall. It moves up, down, left or right. Write `stepsToCorner(grid)` returning the fewest moves, or `-1`.
- **Input:** `grid`, a non-empty array of equal-length rows of `0`/`1`.
- **Output:** A whole number, or `-1`.
- **Constraints:** `1 <= rows, cols <= 100`. If the start or the goal is a wall, the answer is `-1`.
- **Example:**

  ```text
  Input:  stepsToCorner([[0, 0, 0], [1, 1, 0], [0, 0, 0]])
  Output: 4
  Input:  stepsToCorner([[0, 1], [1, 0]])
  Output: -1
  ```

- **Explanation:** The robot goes right, right, down, down. In the second grid walls block both routes.
- **Hints:**
  - **Hint 1:** What are the vertices, and what are the neighbours of a cell?
  - **Hint 2:** Keep a grid of steps filled with `-1`; test bounds before reading the cell.
  - **Hint 3:** if start or goal is a wall return -1; steps[0][0] = 0; queue [0,0]; for each cell try the four offsets: inside, free, unvisited; set steps; queue it. Return steps of the goal.
- **Starter code:**

  ```js
  function stepsToCorner(grid) {
    // TODO: shortest path from the top-left to the bottom-right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Knight Hops on a Small Board

- **Difficulty:** Beginner
- **Concepts:** neighbours from a move list, implicit graph
- **Problem description:** A chess knight moves two squares in one direction and one square sideways (eight possible moves). On a `size` by `size` board it starts at row 0, column 0. Write `knightHops(size, target)` returning the fewest moves to reach `target` (`[row, column]`), or `-1`.
- **Input:** `size`, the board side; `target`, a `[row, column]` pair on the board.
- **Output:** A whole number, or `-1`.
- **Constraints:** `1 <= size <= 50`.
- **Example:**

  ```text
  Input:  knightHops(8, [7, 7])
  Output: 6
  Input:  knightHops(3, [1, 1])
  Output: -1
  ```

- **Explanation:** On a 3 by 3 board a knight can never land on the centre. The move list replaces the four-direction list.
- **Hints:**
  - **Hint 1:** The offsets are `(+-1, +-2)` and `(+-2, +-1)`.
  - **Hint 2:** Use a `Map` keyed by `'row,col'`, or a grid of `-1`.
  - **Hint 3:** same loop as a maze: for each of the eight offsets, check the board edges, skip visited squares, set steps plus one, queue. Stop when the target is taken.
- **Starter code:**

  ```js
  function knightHops(size, target) {
    // TODO: BFS over squares with the eight knight moves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Cells Within k Steps

- **Difficulty:** Beginner
- **Concepts:** grid BFS with a limit, counting cells
- **Problem description:** A sprinkler waters every free cell it can reach with at most `k` moves (up, down, left, right, not through walls). Write `cellsWithinSteps(grid, row, col, k)` returning how many cells are watered, counting the starting cell.
- **Input:** `grid`, rows of `0` (free) and `1` (wall); the start `row`, `col` (always free); `k`.
- **Output:** A whole number, at least 1.
- **Constraints:** `0 <= k <= 1000`; grid at most 100 by 100.
- **Example:**

  ```text
  Input:  cellsWithinSteps([[0, 0, 0], [1, 1, 0], [0, 0, 0]], 0, 0, 2)
  Output: 3
  Input:  cellsWithinSteps([[0, 0, 0], [1, 1, 0], [0, 0, 0]], 0, 0, 4)
  Output: 5
  ```

- **Explanation:** Two moves reach `(0,0)`, `(0,1)`, `(0,2)`. Four moves add `(1,2)` and `(2,2)`.
- **Hints:**
  - **Hint 1:** Do not expand a cell already at distance `k`.
  - **Hint 2:** Count a cell when it is first marked.
  - **Hint 3:** steps grid of -1; count = 1; for each cell taken with steps < k: try four neighbours; each newly marked free cell adds 1 to count and is queued.
- **Starter code:**

  ```js
  function cellsWithinSteps(grid, row, col, k) {
    // TODO: count the free cells at most k moves away
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Does One Search Reach Everyone

- **Difficulty:** Beginner
- **Concepts:** connectivity by comparing counts
- **Problem description:** A network is **connected** when every machine can reach every other. Write `isNetworkConnected(graph)` returning `true` or `false`. One search is enough.
- **Input:** `graph`, an undirected adjacency list.
- **Output:** A boolean.
- **Constraints:** `1 <= graph.length <= 1000`. One vertex alone counts as connected.
- **Example:**

  ```text
  Input:  isNetworkConnected([[1], [0, 2], [1]])
  Output: true
  Input:  isNetworkConnected([[1], [0], [3], [2]])
  Output: false
  ```

- **Explanation:** The first graph is a chain. The second is two separate pairs: a search from 0 never meets 2.
- **Hints:**
  - **Hint 1:** If you start at vertex 0, what must be true at the end?
  - **Hint 2:** Count the vertices discovered.
  - **Hint 3:** run the counting BFS from 0 and return `count === graph.length`.
- **Starter code:**

  ```js
  function isNetworkConnected(graph) {
    // TODO: compare the discovered count with the vertex count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Shortest Route Written Out

- **Difficulty:** Beginner
- **Concepts:** `parent` array, path reconstruction
- **Problem description:** Write `shortestRoute(graph, from, to)` returning a shortest route as the array of vertices from `from` to `to`, or `null` when none exists. Among equal routes, the one the search discovers first (neighbours tried in list order) is accepted.
- **Input:** `graph`, an adjacency list; `from`, `to`.
- **Output:** An array of vertices, or `null`.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  shortestRoute([[1, 2], [0, 3], [0, 3], [1, 2]], 0, 3)
  Output: [0, 1, 3]
  Input:  shortestRoute([[1], [0], []], 0, 2)
  Output: null
  ```

- **Explanation:** 3 was discovered by 1, which was discovered by 0.
- **Hints:**
  - **Hint 1:** Remember who discovered each vertex.
  - **Hint 2:** Walk from `to` back to `from` through those records, then reverse.
  - **Hint 3:** parent[next] = vertex when discovered; if `to` was never discovered return null; else from `to` follow parent until `from`, pushing each vertex, then reverse.
- **Starter code:**

  ```js
  function shortestRoute(graph, from, to) {
    // TODO: BFS with a parent array, then walk back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Closest Marked Vertex

- **Difficulty:** Beginner
- **Concepts:** stopping at the first hit, returning two facts
- **Problem description:** Some vertices are marked (for example, cities with an airport). Write `closestMarked(graph, start, marked)` returning an object `{ vertex, distance }` for the nearest marked vertex, or `null` if none can be reached. If several are equally near, return the one taken from the queue first. The start itself counts at distance 0.
- **Input:** `graph`, an adjacency list; `start`; `marked`, an array of vertices.
- **Output:** `{ vertex, distance }` or `null`.
- **Constraints:** `marked` may be empty.
- **Example:**

  ```text
  Input:  closestMarked([[1], [0, 2], [1, 3], [2]], 0, [3, 2])
  Output: { vertex: 2, distance: 2 }
  Input:  closestMarked([[1], [0]], 0, [])
  Output: null
  ```

- **Explanation:** Vertices 2 and 3 are marked; 2 is nearer. With nothing marked the search ends without a hit.
- **Hints:**
  - **Hint 1:** The first marked vertex taken from the queue is the nearest.
  - **Hint 2:** Turn `marked` into a `Set` for quick tests.
  - **Hint 3:** run the distance BFS; when a taken vertex is in the set, return it with its distance; if the queue empties, return null.
- **Starter code:**

  ```js
  function closestMarked(graph, start, marked) {
    // TODO: return { vertex, distance } for the nearest marked vertex
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Count the Neighbour Checks

- **Difficulty:** Beginner
- **Concepts:** counting operations, O(V + E)
- **Problem description:** Write `countChecks(graph, start)` that runs a BFS and returns the total number of **neighbour entries examined**, that is, how many times the inner `for` loop body runs, including the entries that turn out to be already seen. Use it to see why the cost is O(V + E).
- **Input:** `graph`, an undirected adjacency list; `start`.
- **Output:** A whole number.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  countChecks([[1, 2], [0, 3], [0, 3], [1, 2]], 0)
  Output: 8
  Input:  countChecks([[]], 0)
  Output: 0
  ```

- **Explanation:** Four vertices are taken, each with two neighbours, so 8 entries are examined, which is twice the number of edges (4).
- **Hints:**
  - **Hint 1:** Every taken vertex reads its whole neighbour list once.
  - **Hint 2:** Add `graph[vertex].length` for each vertex taken, or add 1 inside the inner loop.
  - **Hint 3:** counter = 0; in the inner loop add 1 before testing whether the neighbour was seen; return the counter.
- **Starter code:**

  ```js
  function countChecks(graph, start) {
    // TODO: count every neighbour entry examined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Zigzag Rows

- **Difficulty:** Beginner
- **Concepts:** BFS on a binary tree, levels, alternating direction
- **Problem description:** A tree is built from nodes `{ value, left, right }` (`null` for no child). Write `zigzagRows(root)` returning the values row by row, the first row left to right, the second right to left, the third left to right again, and so on. An empty tree gives `[]`.
- **Input:** `root`, a node or `null`.
- **Output:** An array of arrays of values.
- **Constraints:** Up to 1000 nodes.
- **Example:**

  ```text
  Input:  zigzagRows(3 with children 9 and 20; 20 has children 15 and 7)
  Output: [[3], [20, 9], [15, 7]]
  Input:  zigzagRows(null)
  Output: []
  ```

- **Explanation:** Row 2 is read right to left (20 then 9); row 3 returns to left to right.
- **Hints:**
  - **Hint 1:** First get the rows in plain level order.
  - **Hint 2:** Which rows (by position) need reversing?
  - **Hint 3:** process level by level with `levelSize`; collect the values of the row; if the row number is odd (count from 0), reverse the row before adding it.
- **Starter code:**

  ```js
  function zigzagRows(root) {
    // TODO: level order, reversing every second row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Fewest Operations to a Number

- **Difficulty:** Basic
- **Concepts:** state-space BFS, bounding the states
- **Problem description:** A counter shows `start`. One operation adds 1, subtracts 1, or doubles the value. Write `fewestOperations(start, target)` returning the fewest operations to show `target`. To keep the search finite, the counter must always stay between `0` and `2 * max(start, target)`.
- **Input:** `start`, `target`: whole numbers from 0 to 10000.
- **Output:** The fewest operations (always reachable).
- **Constraints:** Values outside the allowed range are never visited.
- **Example:**

  ```text
  Input:  fewestOperations(3, 10)
  Output: 3
  Input:  fewestOperations(5, 5)
  Output: 0
  ```

- **Explanation:** 3, 4, 5, 10 uses add, add, double. No two-step route exists.
- **Hints:**
  - **Hint 1:** The state is the displayed number.
  - **Hint 2:** Neighbours are `n + 1`, `n - 1`, `n * 2` inside the allowed range.
  - **Hint 3:** `Map` or `Set` of seen numbers; level by level; the first level containing `target` gives the answer.
- **Starter code:**

  ```js
  function fewestOperations(start, target) {
    // TODO: BFS over the displayed numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Spreading Mould

- **Difficulty:** Basic
- **Concepts:** multi-source BFS by levels
- **Problem description:** A fruit crate is a grid: `0` empty, `1` fresh fruit, `2` mouldy fruit. Every minute, each fresh fruit next to (up, down, left, right) a mouldy one turns mouldy. Write `minutesToSpread(grid)` returning the minutes until no fresh fruit is left, or `-1` if some fresh fruit never spoils. With no fresh fruit at the start, the answer is 0.
- **Input:** `grid`, rows of `0`, `1`, `2`.
- **Output:** A whole number, or `-1`.
- **Constraints:** At most 100 by 100.
- **Example:**

  ```text
  Input:  minutesToSpread([[2, 1, 1], [1, 1, 0], [0, 1, 1]])
  Output: 4
  Input:  minutesToSpread([[2, 1, 1], [0, 1, 1], [1, 0, 1]])
  Output: -1
  ```

- **Explanation:** In the second grid the fruit at the bottom-left has only empty neighbours.
- **Hints:**
  - **Hint 1:** Every mouldy cell starts the search at the same moment.
  - **Hint 2:** Count the fresh fruit and reduce the count as each spoils.
  - **Hint 3:** queue all `2` cells; per level (one minute) spoil the fresh neighbours; add one minute only if the level spoiled something; at the end the fresh count must be 0.
- **Starter code:**

  ```js
  function minutesToSpread(grid) {
    // TODO: multi-source BFS counting minutes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Nearest Zero for Every Cell

- **Difficulty:** Basic
- **Concepts:** multi-source BFS storing distances
- **Problem description:** A grid holds `0` and `1`. For every cell, find the distance (in up/down/left/right steps, walking through any cells) to the nearest `0`. Write `nearestZero(matrix)` returning a grid of those distances. Running one search per cell is too slow; start from the zeros instead.
- **Input:** `matrix`, rows of `0` and `1` with at least one `0`.
- **Output:** A grid of the same size.
- **Constraints:** At most 100 by 100.
- **Example:**

  ```text
  Input:  nearestZero([[0, 0, 0], [0, 1, 0], [1, 1, 1]])
  Output: [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
  Input:  nearestZero([[1, 0, 1]])
  Output: [[1, 0, 1]]
  ```

- **Explanation:** The bottom-centre cell is two steps from the nearest zero.
- **Hints:**
  - **Hint 1:** Reverse the question: start from the answer cells.
  - **Hint 2:** Queue every zero at distance 0.
  - **Hint 3:** distance grid of -1; zeros get 0 and are queued; each cell taken gives unvisited neighbours its distance plus 1.
- **Starter code:**

  ```js
  function nearestZero(matrix) {
    // TODO: start from every zero at once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Count the Friend Groups

- **Difficulty:** Basic
- **Concepts:** connected components
- **Problem description:** People are vertices and friendships are links. A **group** is a set of people connected through friends. Write `countGroups(graph)` returning the number of groups; someone with no friends is a group of one.
- **Input:** `graph`, an undirected adjacency list.
- **Output:** A whole number.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  countGroups([[1], [0], [3], [2], []])
  Output: 3
  Input:  countGroups([[1, 2], [0, 2], [0, 1]])
  Output: 1
  ```

- **Explanation:** Groups: {0,1}, {2,3} and {4}.
- **Hints:**
  - **Hint 1:** One search covers one group.
  - **Hint 2:** Loop over every vertex; start a search only from unvisited ones.
  - **Hint 3:** groups = 0; for each vertex not seen: groups plus 1, then BFS from it, marking everything reached.
- **Starter code:**

  ```js
  function countGroups(graph) {
    // TODO: count how many times a new search must start
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Split Into Two Teams

- **Difficulty:** Basic
- **Concepts:** bipartite check, colouring by level parity
- **Problem description:** Pairs of people in `graph` refuse to share a team. Write `canSplitTeams(graph)` returning `true` if everyone can be put on one of two teams so that no linked pair shares a team. The graph may have several separate pieces and has no self-links.
- **Input:** `graph`, an undirected adjacency list.
- **Output:** A boolean.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  canSplitTeams([[1, 3], [0, 2], [1, 3], [2, 0]])
  Output: true
  Input:  canSplitTeams([[1, 2], [0, 2], [0, 1]])
  Output: false
  ```

- **Explanation:** A square can alternate teams. A triangle cannot: three mutual rivals need three teams.
- **Hints:**
  - **Hint 1:** Neighbours of a vertex must get the opposite team.
  - **Hint 2:** Colour the start 0, its neighbours 1, theirs 0, and look for a clash.
  - **Hint 3:** colour array of -1; for each uncoloured vertex run BFS: an uncoloured neighbour gets `1 - colour[vertex]`; a neighbour with the same colour as `vertex` means return false.
- **Starter code:**

  ```js
  function canSplitTeams(graph) {
    // TODO: two-colour every piece of the graph
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Maze Moves as Letters

- **Difficulty:** Basic
- **Concepts:** path reconstruction on a grid
- **Problem description:** A maze is an array of strings with `S` (start), `T` (target), `#` (wall) and `.` (floor). Write `mazeMoves(maze)` returning a shortest route as a string of `U`, `R`, `D`, `L` letters, or `null` when there is none. Try directions in the order up, right, down, left, and return the first shortest route the search discovers.
- **Input:** `maze`, a non-empty array of equal-length strings with one `S` and one `T`.
- **Output:** A string of moves, or `null`.
- **Constraints:** At most 50 by 50.
- **Example:**

  ```text
  Input:  mazeMoves(['S.T'])
  Output: 'RR'
  Input:  mazeMoves(['S#T'])
  Output: null
  ```

- **Explanation:** Two steps right. With a wall between, no route exists.
- **Hints:**
  - **Hint 1:** Store, for each cell, the move that reached it.
  - **Hint 2:** Walk back from `T` using the opposite move to find the previous cell.
  - **Hint 3:** `cameBy[r][c]` holds the letter; from `T` repeatedly add the letter and step against it until you reach `S`; reverse the letters.
- **Starter code:**

  ```js
  function mazeMoves(maze) {
    // TODO: BFS recording the move into each cell, then walk back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Course Order With a Queue

- **Difficulty:** Basic
- **Concepts:** Kahn's algorithm, in-degree counts
- **Problem description:** There are `count` courses numbered `0` to `count - 1`. A pair `[a, b]` means course `a` must be finished before course `b`. Write `courseOrder(count, prerequisites)` returning an order that respects every pair, using Kahn's algorithm: queue the courses with nothing left to wait for, in increasing number, and let finished courses unlock later ones in the order the pairs are listed. Return `[]` when no valid order exists.
- **Input:** `count`; `prerequisites`, an array of `[a, b]` pairs.
- **Output:** An array of course numbers, or `[]`.
- **Constraints:** `1 <= count <= 1000`; no repeated pair.
- **Example:**

  ```text
  Input:  courseOrder(4, [[3, 2], [2, 1], [2, 0]])
  Output: [3, 2, 1, 0]
  Input:  courseOrder(3, [[0, 1], [1, 2], [2, 1]])
  Output: []
  ```

- **Explanation:** 3 unlocks 2, which unlocks 1 then 0. In the second case 1 and 2 wait on each other.
- **Hints:**
  - **Hint 1:** Count how many unfinished prerequisites each course has.
  - **Hint 2:** Courses with count 0 can be taken now.
  - **Hint 3:** build `unlocks[a]` lists and `waiting[b]` counts; queue zero-count courses; take one, subtract 1 from each unlocked course, queue it when its count hits 0; if fewer than `count` courses were taken return `[]`.
- **Starter code:**

  ```js
  function courseOrder(count, prerequisites) {
    // TODO: Kahn's algorithm
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Eight-Way Steps

- **Difficulty:** Basic
- **Concepts:** changing the neighbour list (diagonals)
- **Problem description:** A robot in a grid of `0` (free) and `1` (wall) may move one cell in any of the **eight** directions, diagonals included. Write `eightWaySteps(grid)` returning the fewest moves from the top-left to the bottom-right cell, or `-1`.
- **Input:** `grid`, rows of `0`/`1`.
- **Output:** A whole number, or `-1`.
- **Constraints:** At most 100 by 100; a wall at the start or the goal gives `-1`.
- **Example:**

  ```text
  Input:  eightWaySteps([[0, 1], [1, 0]])
  Output: 1
  Input:  eightWaySteps([[0, 0, 0], [1, 1, 0], [1, 1, 0]])
  Output: 3
  ```

- **Explanation:** The first grid is crossed diagonally. In the second, the robot goes right, then diagonally down-right, then down: three moves.
- **Hints:**
  - **Hint 1:** What changes compared with four directions?
  - **Hint 2:** Only the list of offsets: `dRow` and `dCol` each range over `-1, 0, 1` (not both 0).
  - **Hint 3:** reuse the four-direction grid search with an eight-pair offset list; keep the bounds check before reading a cell.
- **Starter code:**

  ```js
  function eightWaySteps(grid) {
    // TODO: BFS with eight directions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Rumour Spread Time

- **Difficulty:** Basic
- **Concepts:** multi-source BFS on a graph
- **Problem description:** Some people already know a rumour. Each hour everyone who knows it tells all of their friends. Write `rumourTime(graph, sources)` returning the hours until everyone knows, or `-1` if someone never hears it.
- **Input:** `graph`, an undirected adjacency list; `sources`, a non-empty array of starting people.
- **Output:** A whole number, or `-1`.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  rumourTime([[1], [0, 2], [1, 3], [2]], [0])
  Output: 3
  Input:  rumourTime([[1], [0, 2], [1, 3], [2]], [0, 3])
  Output: 1
  ```

- **Explanation:** From one end of a chain of four, the last person hears after 3 hours; from both ends, after 1.
- **Hints:**
  - **Hint 1:** All sources start at hour 0.
  - **Hint 2:** The answer is the largest distance, if everyone was reached.
  - **Hint 3:** queue every source with distance 0; BFS; if the number of vertices reached is less than the total return -1, otherwise the last distance.
- **Starter code:**

  ```js
  function rumourTime(graph, sources) {
    // TODO: multi-source BFS, return the largest distance or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Nearest Exit From the Entrance

- **Difficulty:** Basic
- **Concepts:** goal test on the border, excluding the start
- **Problem description:** A maze is an array of strings of `.` (open) and `+` (wall). You stand at `entrance` (an open cell `[row, col]`). An **exit** is any open cell on the border of the maze **other than the entrance**. Write `nearestExit(maze, entrance)` returning the fewest steps (up, down, left, right) to an exit, or `-1`.
- **Input:** `maze`; `entrance`, a `[row, col]` pair.
- **Output:** A whole number, or `-1`.
- **Constraints:** At most 100 by 100.
- **Example:**

  ```text
  Input:  nearestExit(['+.+', '...', '+.+'], [1, 1])
  Output: 1
  Input:  nearestExit(['.+'], [0, 0])
  Output: -1
  ```

- **Explanation:** The cell above the middle is a border exit one step away. In the second maze the only border cell open is the entrance itself.
- **Hints:**
  - **Hint 1:** The entrance may be on the border but never counts as an exit.
  - **Hint 2:** Test each cell as it is discovered; it is an exit if it lies on row 0, last row, column 0 or last column.
  - **Hint 3:** mark the entrance; for each newly discovered open cell check the border condition and return its steps; if the queue empties return -1.
- **Starter code:**

  ```js
  function nearestExit(maze, entrance) {
    // TODO: first border cell reached, other than the entrance
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Tasks Blocked by a Cycle

- **Difficulty:** Intermediate
- **Concepts:** Kahn's algorithm, what remains after it stops
- **Problem description:** Tasks `0` to `count - 1` have rules `[a, b]` meaning `a` must finish before `b`. Some tasks can never start because they sit in a cycle or wait on one. Write `blockedTasks(count, rules)` returning, in increasing order, every task that Kahn's algorithm can never free. An empty array means every task can run.
- **Input:** `count`; `rules`, an array of `[a, b]` pairs.
- **Output:** A sorted array of task numbers.
- **Constraints:** `1 <= count <= 1000`.
- **Example:**

  ```text
  Input:  blockedTasks(4, [[0, 1], [1, 2], [2, 1], [2, 3]])
  Output: [1, 2, 3]
  Input:  blockedTasks(3, [[0, 1]])
  Output: []
  ```

- **Explanation:** Tasks 1 and 2 wait on each other, and 3 waits on 2. Task 0 is free and unlocks nothing.
- **Hints:**
  - **Hint 1:** Which tasks does the queue free?
  - **Hint 2:** A task that was never queued still has a waiting count above 0.
  - **Hint 3:** run Kahn's algorithm; afterwards collect every task whose waiting count is still above 0, in index order.
- **Starter code:**

  ```js
  function blockedTasks(count, rules) {
    // TODO: run Kahn's algorithm and report the tasks left waiting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Possible Bipartition From Pairs

- **Difficulty:** Intermediate
- **Concepts:** building a graph from pairs, bipartite check
- **Problem description:** `n` people are numbered `1` to `n`. Each pair `[a, b]` in `dislikes` cannot share a group. Write `canSeparate(n, dislikes)` returning `true` if everyone can be placed in one of two groups with no disliked pair together.
- **Input:** `n`; `dislikes`, an array of pairs.
- **Output:** A boolean.
- **Constraints:** `1 <= n <= 2000`; pairs refer to people `1..n`.
- **Example:**

  ```text
  Input:  canSeparate(4, [[1, 2], [1, 3], [2, 4]])
  Output: true
  Input:  canSeparate(3, [[1, 2], [1, 3], [2, 3]])
  Output: false
  ```

- **Explanation:** In the first, groups {1,4} and {2,3} work. The three mutual dislikes form a triangle.
- **Hints:**
  - **Hint 1:** People are numbered from 1; arrays start at 0.
  - **Hint 2:** Build neighbour lists, then colour each piece of the graph.
  - **Hint 3:** lists of size n + 1 (index 0 unused); for every pair add both directions; run the two-colouring BFS from each uncoloured person.
- **Starter code:**

  ```js
  function canSeparate(n, dislikes) {
    // TODO: adjacency lists from the pairs, then two-colour
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Is It a Tree

- **Difficulty:** Intermediate
- **Concepts:** connectivity plus edge count
- **Problem description:** A graph with `n` vertices is a **tree** when it is connected and has no cycle. Write `isTreeGraph(n, edges)` that decides this. A useful fact: a connected graph with `n` vertices is a tree exactly when it has `n - 1` edges.
- **Input:** `n`, vertices `0..n-1`; `edges`, an array of undirected `[a, b]` pairs (no repeated pair, no self-link).
- **Output:** A boolean.
- **Constraints:** `1 <= n <= 1000`.
- **Example:**

  ```text
  Input:  isTreeGraph(4, [[0, 1], [1, 2], [2, 3]])
  Output: true
  Input:  isTreeGraph(4, [[0, 1], [1, 2], [2, 0]])
  Output: false
  ```

- **Explanation:** In the second, vertex 3 is cut off (and a cycle exists). Three edges alone are not enough; connectivity matters too.
- **Hints:**
  - **Hint 1:** Test the edge count first; what does it rule out?
  - **Hint 2:** Then check that one search reaches every vertex.
  - **Hint 3:** if edges.length !== n - 1 return false; build lists; BFS from 0; return whether all n vertices were reached.
- **Starter code:**

  ```js
  function isTreeGraph(n, edges) {
    // TODO: n - 1 edges and connected
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Clone a Network

- **Difficulty:** Intermediate
- **Concepts:** BFS that builds something, a `Map` from original to copy
- **Problem description:** A network is made of node objects `{ id, neighbours }`, where `neighbours` is an array of other node objects (links go both ways, so cycles exist). Write `cloneNetwork(start)` returning a deep copy of everything reachable from `start`: new objects with the same ids and the same links, sharing no object with the original.
- **Input:** `start`, a node object, or `null`.
- **Output:** The copy of `start`, or `null`.
- **Constraints:** Up to 100 nodes; ids are unique.
- **Example:**

  ```text
  Input:  a triangle of nodes 1, 2, 3
  Output: a new triangle: copy.id is 1, copy.neighbours has ids 2 and 3, and no copied object equals an original object
  Input:  null
  Output: null
  ```

- **Explanation:** A `Map` from each original node to its copy tells you whether a node was already copied, which also stops endless loops.
- **Hints:**
  - **Hint 1:** Create the copy of a node the moment you first see it, before filling its links.
  - **Hint 2:** The `Map` is the visited record.
  - **Hint 3:** copyOf = Map(start to new node); queue [start]; for each original taken and each neighbour: if it has no copy yet, create one and queue it; then push `copyOf.get(neighbour)` into `copyOf.get(original).neighbours`.
- **Starter code:**

  ```js
  function cloneNetwork(start) {
    // TODO: BFS with a Map from original nodes to copies
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Waves of Courses

- **Difficulty:** Intermediate
- **Concepts:** Kahn's algorithm by levels
- **Problem description:** A student may take any number of courses in a semester, but only those whose prerequisites were finished in **earlier** semesters. Write `minWaves(count, prerequisites)` returning the fewest semesters needed to finish all `count` courses, or `-1` when a cycle makes it impossible. A pair `[a, b]` means `a` before `b`.
- **Input:** `count`; `prerequisites`, an array of `[a, b]` pairs.
- **Output:** A whole number, or `-1`.
- **Constraints:** `1 <= count <= 1000`.
- **Example:**

  ```text
  Input:  minWaves(3, [[0, 2], [1, 2]])
  Output: 2
  Input:  minWaves(3, [[0, 1], [1, 2]])
  Output: 3
  ```

- **Explanation:** In the first, 0 and 1 go together, then 2. In the second the courses form a chain of three.
- **Hints:**
  - **Hint 1:** Each wave is one level of the queue.
  - **Hint 2:** Take `levelSize` before processing the wave.
  - **Hint 3:** queue the zero-count courses; while the queue is not empty: waves plus 1; process exactly the courses present now, queueing those that reach 0; count the courses taken; if fewer than `count`, return -1.
- **Starter code:**

  ```js
  function minWaves(count, prerequisites) {
    // TODO: Kahn's algorithm, counting one wave per level
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Count Shortest Routes

- **Difficulty:** Intermediate
- **Concepts:** counting along BFS levels
- **Problem description:** Several different routes can be equally short. Write `countShortestRoutes(graph, from, to)` returning how many different shortest routes lead from `from` to `to` (`0` if unreachable, `1` if they are the same vertex).
- **Input:** `graph`, an undirected adjacency list; `from`, `to`.
- **Output:** A whole number.
- **Constraints:** `1 <= graph.length <= 1000`; the answer fits in a normal JavaScript number.
- **Example:**

  ```text
  Input:  countShortestRoutes([[1, 2], [0, 3], [0, 3], [1, 2]], 0, 3)
  Output: 2
  Input:  countShortestRoutes([[1], [0], []], 0, 2)
  Output: 0
  ```

- **Explanation:** The two routes are 0-1-3 and 0-2-3.
- **Hints:**
  - **Hint 1:** A vertex's routes arrive through its neighbours one level closer.
  - **Hint 2:** Keep `ways[v]` next to `distance[v]`.
  - **Hint 3:** ways[from] = 1; for a taken vertex and a neighbour: if undiscovered set its distance and queue it; then if distance[neighbour] === distance[vertex] + 1, add ways[vertex] to ways[neighbour].
- **Starter code:**

  ```js
  function countShortestRoutes(graph, from, to) {
    // TODO: distance and ways arrays
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Gene Mutation Steps

- **Difficulty:** Intermediate
- **Concepts:** implicit graph, generated neighbours, a `Set` of valid states
- **Problem description:** A gene is a string of the letters `A`, `C`, `G`, `T`. One mutation changes exactly one letter, and every gene produced must appear in `bank` (the start gene need not). Write `minMutations(start, end, bank)` returning the fewest mutations from `start` to `end`, or `-1`.
- **Input:** `start`, `end`: genes of equal length; `bank`: an array of valid genes.
- **Output:** A whole number, or `-1`.
- **Constraints:** Gene length up to 10; `bank.length <= 100`.
- **Example:**

  ```text
  Input:  minMutations('AACCGGTT', 'AACCGGTA', ['AACCGGTA'])
  Output: 1
  Input:  minMutations('AACCGGTT', 'AACCGGTA', [])
  Output: -1
  ```

- **Explanation:** One change turns the last `T` into `A` and that gene is allowed. With an empty bank nothing is allowed.
- **Hints:**
  - **Hint 1:** A state is a gene string.
  - **Hint 2:** Generate neighbours by trying all four letters at every position and keep those in the bank.
  - **Hint 3:** `bankSet = new Set(bank)`; BFS from `start` with a `Map` of mutations; neighbours = every one-letter change that is in `bankSet` and unseen; return when `end` is taken.
- **Starter code:**

  ```js
  function minMutations(start, end, bank) {
    // TODO: BFS over genes, neighbours by single-letter changes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Word Ladder Length

- **Difficulty:** Intermediate
- **Concepts:** wildcard buckets to find neighbours quickly
- **Problem description:** Change one letter at a time to turn `beginWord` into `endWord`, where every word after the first must be in `words`. Write `ladderLength(beginWord, endWord, words)` returning the number of words in the shortest ladder, **counting both ends**, or `0` if none exists. Comparing a word with every other word is slow; group words by patterns such as `h*t` instead.
- **Input:** `beginWord`, `endWord`: lowercase words of equal length; `words`, an array of words.
- **Output:** A whole number.
- **Constraints:** `words.length <= 5000`; word length at most 10.
- **Example:**

  ```text
  Input:  ladderLength('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog'])
  Output: 5
  Input:  ladderLength('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log'])
  Output: 0
  ```

- **Explanation:** hit, hot, dot, dog, cog is five words. Without `cog` in the list the target is not allowed.
- **Hints:**
  - **Hint 1:** Two words differ by one letter exactly when they share a pattern with one `*`.
  - **Hint 2:** Map each pattern (`'h*t'`) to the words that fit it.
  - **Hint 3:** buckets: for every word and position, push the word into `bucket[pattern]`; BFS: for a taken word, each of its patterns gives neighbours from the bucket; track word counts.
- **Starter code:**

  ```js
  function ladderLength(beginWord, endWord, words) {
    // TODO: pattern buckets, then BFS
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Minimum Moves to Open the Lock

- **Difficulty:** Intermediate
- **Concepts:** state-space BFS with forbidden states
- **Problem description:** A lock has four wheels with digits `0` to `9`, starting at `'0000'`. One move turns one wheel one digit up or down (`9` up gives `0`, `0` down gives `9`). If the lock ever shows a **dead end** combination it jams. Write `openLockMoves(deadends, target)` returning the fewest moves to show `target`, or `-1`.
- **Input:** `deadends`, an array of 4-digit strings; `target`, a 4-digit string.
- **Output:** A whole number, or `-1`.
- **Constraints:** At most 10000 states exist, so the search is small.
- **Example:**

  ```text
  Input:  openLockMoves([], '0202')
  Output: 4
  Input:  openLockMoves(['0001', '0009', '0010', '0090', '0100', '0900', '1000', '9000'], '8888')
  Output: -1
  ```

- **Explanation:** Four turns reach `0202` (two on the second wheel, two on the fourth). In the second case every first move from `0000` is a dead end.
- **Hints:**
  - **Hint 1:** A state is a 4-character string with 8 neighbours.
  - **Hint 2:** Put the dead ends in a `Set` and treat them as already seen.
  - **Hint 3:** if `'0000'` is a dead end return -1; BFS with level counts; neighbours turn each of the four wheels by +1 and -1 (mod 10).
- **Starter code:**

  ```js
  function openLockMoves(deadends, target) {
    // TODO: BFS over four-digit states
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Water Jugs Steps

- **Difficulty:** Intermediate
- **Concepts:** modelling a puzzle, six moves per state
- **Problem description:** You have two jugs with capacities `capA` and `capB` litres and unlimited water. One step is one of: fill a jug, empty a jug, or pour one jug into the other until the receiver is full or the giver is empty. Write `jugSteps(capA, capB, goal)` returning the fewest steps until **one of the jugs** holds exactly `goal` litres, or `-1`.
- **Input:** `capA`, `capB`, `goal`: whole numbers, `capA` and `capB` at least 1.
- **Output:** A whole number, or `-1`.
- **Constraints:** `0 <= goal <= 100`; capacities at most 100.
- **Example:**

  ```text
  Input:  jugSteps(3, 5, 4)
  Output: 6
  Input:  jugSteps(2, 6, 5)
  Output: -1
  ```

- **Explanation:** Jugs holding 2 and 6 litres only ever hold even amounts. The classic 3 and 5 puzzle needs six steps.
- **Hints:**
  - **Hint 1:** The state is the pair `(litres in A, litres in B)`.
  - **Hint 2:** Write it as the string `'a,b'` for the `Map`.
  - **Hint 3:** from `(a, b)` the neighbours are `(capA, b)`, `(a, capB)`, `(0, b)`, `(a, 0)`, and the two pours with `moved = min(giver, room)`; stop when either amount equals `goal`.
- **Starter code:**

  ```js
  function jugSteps(capA, capB, goal) {
    // TODO: BFS over (a, b) states
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Sliding Puzzle

- **Difficulty:** Medium
- **Concepts:** board states as strings, fixed neighbour table
- **Problem description:** A board has two rows and three columns holding tiles `1` to `5` and one blank, written `0`. A move slides a tile that touches the blank into the blank. The puzzle is solved when the board reads `[[1, 2, 3], [4, 5, 0]]`. Write `slidingPuzzle(board)` returning the fewest moves, or `-1` if it cannot be solved.
- **Input:** `board`, a 2 by 3 array holding each of `0..5` once.
- **Output:** A whole number, or `-1`.
- **Constraints:** Only 720 boards exist.
- **Example:**

  ```text
  Input:  slidingPuzzle([[1, 2, 3], [4, 0, 5]])
  Output: 1
  Input:  slidingPuzzle([[1, 2, 3], [5, 4, 0]])
  Output: -1
  ```

- **Explanation:** In the first board the 5 slides left into the blank. The second board is a known unsolvable arrangement.
- **Hints:**
  - **Hint 1:** Turn the board into a six-character string such as `'123450'`.
  - **Hint 2:** The blank at position `i` can swap with a fixed list of positions (position 0 touches 1 and 3, and so on).
  - **Hint 3:** write the neighbour table for the six positions; BFS over strings; for each state find the `'0'`, swap it with each neighbour position, and stop at `'123450'`.
- **Starter code:**

  ```js
  function slidingPuzzle(board) {
    // TODO: BFS over six-character board strings
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Dice Game Fewest Rolls

- **Difficulty:** Medium
- **Concepts:** shortcuts and traps as edges
- **Problem description:** A board has squares `1` to `size`. You start on square 1 and win by landing exactly on `size`. A roll moves you 1 to 6 squares forward; rolls that would pass `size` are not allowed. If you land on a square that is a key of `jumps` you are moved at once to its value (a ladder goes up, a snake goes down); you follow only one jump per roll. Write `fewestRolls(size, jumps)` returning the fewest rolls to win, or `-1` if you can never win.
- **Input:** `size`; `jumps`, an object mapping squares to squares (no jump on squares 1 or `size`).
- **Output:** A whole number, or `-1`.
- **Constraints:** `2 <= size <= 1000`.
- **Example:**

  ```text
  Input:  fewestRolls(10, {})
  Output: 2
  Input:  fewestRolls(3, { 2: 1, 3: 1 })
  Output: -1
  ```

- **Explanation:** Without jumps, one roll cannot cover 9 squares, so two rolls (6 and 3). In the second game every landing sends you back to 1.
- **Hints:**
  - **Hint 1:** The state is the square you stand on after any jump.
  - **Hint 2:** For each roll compute `square + roll`, skip it if beyond `size`, then apply the jump if there is one.
  - **Hint 3:** seen array; level-by-level BFS from square 1; neighbours: `target = jumps[square + roll] ?? (square + roll)`; return the level count when `size` appears.
- **Starter code:**

  ```js
  function fewestRolls(size, jumps) {
    // TODO: BFS over squares, six rolls each, with jumps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: One Wall You May Break

- **Difficulty:** Medium
- **Concepts:** extra state in the vertex (cell and a used flag)
- **Problem description:** In a grid of `0` (free) and `1` (wall) you move up, down, left or right from the top-left to the bottom-right cell. You may walk through **at most one** wall cell. Write `stepsBreakingOne(grid)` returning the fewest moves, or `-1`. The start and goal cells are free.
- **Input:** `grid`, rows of `0`/`1`.
- **Output:** A whole number, or `-1`.
- **Constraints:** At most 40 by 40.
- **Example:**

  ```text
  Input:  stepsBreakingOne([[0, 1], [1, 0]])
  Output: 2
  Input:  stepsBreakingOne([[0, 1, 1], [1, 1, 1], [1, 1, 0]])
  Output: -1
  ```

- **Explanation:** In the first grid one wall is crossed on the way. In the second, every route to the corner crosses at least three walls.
- **Hints:**
  - **Hint 1:** Standing on the same cell with and without a break left is a different situation.
  - **Hint 2:** The visited record is indexed by row, column **and** breaks used (0 or 1).
  - **Hint 3:** state `[row, col, used]`; stepping into a wall needs `used === 0` and makes it 1; a free cell keeps `used`; the first time the goal is taken (with either flag) its step count is the answer.
- **Starter code:**

  ```js
  function stepsBreakingOne(grid) {
    // TODO: BFS over (row, col, used) states
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Longest Path in a Tree

- **Difficulty:** Medium
- **Concepts:** BFS twice, the farthest vertex
- **Problem description:** A tree with `n` vertices (`0` to `n - 1`) is given as `edges`, its `n - 1` undirected edges. Its **diameter** is the number of edges on the longest path between any two vertices. Write `treeDiameter(edges)`. Use this fact: the vertex farthest from any starting vertex is one end of a longest path.
- **Input:** `edges`, an array of `[a, b]` pairs of a valid tree; an empty array means one vertex.
- **Output:** A whole number.
- **Constraints:** `0 <= edges.length <= 10000`.
- **Example:**

  ```text
  Input:  treeDiameter([[0, 1], [0, 2], [0, 3]])
  Output: 2
  Input:  treeDiameter([[0, 1], [1, 2], [2, 3], [3, 4]])
  Output: 4
  ```

- **Explanation:** In the star every path between leaves goes through the centre (2 edges). The chain is one long path of 4 edges.
- **Hints:**
  - **Hint 1:** Write a helper that returns the farthest vertex and its distance.
  - **Hint 2:** Run it from vertex 0.
  - **Hint 3:** `far = farthest(0)`, then `farthest(far.vertex).distance` is the diameter; build the neighbour lists once and reuse them.
- **Starter code:**

  ```js
  function treeDiameter(edges) {
    // TODO: two BFS runs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Shortest Cycle

- **Difficulty:** Medium
- **Concepts:** BFS from every vertex, non-tree edges
- **Problem description:** Write `shortestCycle(n, edges)` returning the length (number of edges) of the shortest cycle in an undirected graph, or `-1` if it has none. The graph has no repeated pair and no self-link. Hint of the idea: run a BFS from each vertex; an edge to an already-seen vertex that is **not** the one you came from closes a cycle of length `distance[a] + distance[b] + 1` through the start.
- **Input:** `n`, vertices `0..n-1`; `edges`, undirected pairs.
- **Output:** A whole number (at least 3), or `-1`.
- **Constraints:** `1 <= n <= 300`.
- **Example:**

  ```text
  Input:  shortestCycle(4, [[0, 1], [1, 2], [2, 3], [3, 0]])
  Output: 4
  Input:  shortestCycle(3, [[0, 1], [1, 2]])
  Output: -1
  ```

- **Explanation:** The square has one cycle of 4. The chain has none.
- **Hints:**
  - **Hint 1:** Why is the parent a special neighbour?
  - **Hint 2:** Keep a `parent` array next to `distance`.
  - **Hint 3:** for each source run BFS; for a taken `v` and neighbour `w`: if undiscovered, record distance and parent; else if `w !== parent[v]`, candidate `distance[v] + distance[w] + 1`; keep the minimum over all sources.
- **Starter code:**

  ```js
  function shortestCycle(n, edges) {
    // TODO: BFS from each vertex and look for non-tree edges
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Peel the Leaves

- **Difficulty:** Medium
- **Concepts:** Kahn-style peeling by levels
- **Problem description:** In a tree, the **centre** is the vertex (or two vertices) that minimise the longest distance to any other vertex. Write `centreVertices(n, edges)` that finds them by repeatedly removing all leaves (vertices with one link) until at most two vertices remain. Return them in increasing order.
- **Input:** `n`, vertices `0..n-1`; `edges`, the `n - 1` undirected edges of a tree.
- **Output:** A sorted array of one or two vertices.
- **Constraints:** `1 <= n <= 10000`.
- **Example:**

  ```text
  Input:  centreVertices(4, [[1, 0], [1, 2], [1, 3]])
  Output: [1]
  Input:  centreVertices(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]])
  Output: [3, 4]
  ```

- **Explanation:** In the star, all leaves vanish in one round and the hub is left. In the second tree the leaves 0, 1, 2 and 5 go first, leaving the neighbours 3 and 4.
- **Hints:**
  - **Hint 1:** Remove leaves one layer at a time, like peeling an onion.
  - **Hint 2:** Track each vertex's degree; when a removed leaf lowers a neighbour's degree to 1, that neighbour is a new leaf.
  - **Hint 3:** queue all degree-1 vertices; `remaining = n`; while `remaining > 2`: `remaining -= layerSize`, process exactly that layer; whatever is left in the final layer is the answer.
- **Starter code:**

  ```js
  function centreVertices(n, edges) {
    // TODO: peel leaf layers until at most two vertices remain
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Fewest Bus Rides

- **Difficulty:** Medium
- **Concepts:** choosing the right vertices (buses, not stops)
- **Problem description:** `routes[i]` lists the stops that bus `i` visits in a loop, and you can ride it between any two of its stops. You start at stop `source` (not yet on a bus) and want to reach stop `target`. Write `fewestBuses(routes, source, target)` returning the fewest different buses you must board, or `-1`. If `source === target` the answer is 0.
- **Input:** `routes`, an array of arrays of stop numbers; `source`, `target`.
- **Output:** A whole number, or `-1`.
- **Constraints:** `routes.length <= 500`; stops are whole numbers below `1000000`.
- **Example:**

  ```text
  Input:  fewestBuses([[1, 2, 7], [3, 6, 7]], 1, 6)
  Output: 2
  Input:  fewestBuses([[1, 2], [3, 4]], 1, 4)
  Output: -1
  ```

- **Explanation:** Ride bus 0 to stop 7, change to bus 1 to stop 6. The second example has no shared stop.
- **Hints:**
  - **Hint 1:** Searching over stops is wasteful; one ride can cover many stops.
  - **Hint 2:** Make the **buses** the vertices; two buses are neighbours if they share a stop. A `Map` from stop to the buses that serve it helps.
  - **Hint 3:** `busesAt = Map(stop to bus list)`; queue every bus at `source` with rides 1; taking a bus, check whether it serves `target`; otherwise for each of its stops queue unseen buses there with rides plus 1.
- **Starter code:**

  ```js
  function fewestBuses(routes, source, target) {
    // TODO: BFS over buses
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Is the Build Order Unique

- **Difficulty:** Medium
- **Concepts:** Kahn's queue size as information
- **Problem description:** Tasks `0` to `count - 1` have rules `[a, b]` (`a` before `b`). Write `hasUniqueOrder(count, rules)` returning `true` if **exactly one** order respects all rules, and `false` if there are several orders or none (a cycle).
- **Input:** `count`; `rules`, pairs `[a, b]`.
- **Output:** A boolean.
- **Constraints:** `1 <= count <= 1000`; no repeated rule.
- **Example:**

  ```text
  Input:  hasUniqueOrder(3, [[0, 1], [1, 2]])
  Output: true
  Input:  hasUniqueOrder(3, [[0, 2], [1, 2]])
  Output: false
  ```

- **Explanation:** A chain has one order. In the second, tasks 0 and 1 can go either way round.
- **Hints:**
  - **Hint 1:** When is there a choice in Kahn's algorithm?
  - **Hint 2:** A choice exists whenever two tasks wait in the queue at the same time.
  - **Hint 3:** run Kahn; before taking each task check that exactly one task is waiting; if two or more are, return false; at the end return whether all `count` tasks were taken.
- **Starter code:**

  ```js
  function hasUniqueOrder(count, rules) {
    // TODO: Kahn's algorithm, watching the number of waiting tasks
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Fewest Walls to Break

- **Difficulty:** Medium
- **Concepts:** layers of equal cost (0-1 BFS with two queues)
- **Problem description:** In a grid of `0` (free) and `1` (wall) you move up, down, left or right from the top-left to the bottom-right cell. Entering a free cell costs 0 and entering a wall costs 1 (you break it). Write `fewestWallBreaks(grid)` returning the smallest total cost. The start and goal cells are free.
- **Input:** `grid`, rows of `0`/`1`.
- **Output:** A whole number (the goal can always be reached).
- **Constraints:** At most 100 by 100.
- **Example:**

  ```text
  Input:  fewestWallBreaks([[0, 1, 1], [1, 1, 0], [1, 1, 0]])
  Output: 2
  Input:  fewestWallBreaks([[0, 0], [0, 0]])
  Output: 0
  ```

- **Explanation:** Every route in the first grid enters at least two walls. A grid with no walls costs nothing.
- **Hints:**
  - **Hint 1:** Plain BFS counts steps; here steps cost 0 or 1.
  - **Hint 2:** Process all cells of cost `k` (spreading freely through zero-cost cells) before any of cost `k + 1`.
  - **Hint 3:** two lists, `now` and `later`; take a cell from `now`; free neighbours join `now` with the same cost; walls join `later` with cost plus 1; when `now` is empty, `later` becomes `now`. Keep the best cost per cell and skip a cell if the new cost is not better.
- **Starter code:**

  ```js
  function fewestWallBreaks(grid) {
    // TODO: spread through free cells first, walls go to the next layer
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Visit Every Vertex

- **Difficulty:** Medium
- **Concepts:** state is a vertex plus a set of visited vertices (bitmask)
- **Problem description:** `graph` is a connected undirected graph with `n` vertices. A walk may start at any vertex, move along edges and revisit vertices and edges. Write `shortestVisitAll(graph)` returning the fewest edges in a walk that visits every vertex at least once.
- **Input:** `graph`, an adjacency list.
- **Output:** A whole number.
- **Constraints:** `1 <= n <= 12`.
- **Example:**

  ```text
  Input:  shortestVisitAll([[1, 2, 3], [0], [0], [0]])
  Output: 4
  Input:  shortestVisitAll([[]])
  Output: 0
  ```

- **Explanation:** In the star, go leaf, hub, leaf, hub, leaf: 4 edges.
- **Hints:**
  - **Hint 1:** Knowing only the current vertex is not enough; you also need which vertices you have seen.
  - **Hint 2:** Store the seen vertices as bits of a number: bit `v` is 1 if `v` was visited.
  - **Hint 3:** state `(vertex, mask)`; start from every vertex with `mask = 1 << vertex` (all at distance 0); moving to `next` gives `mask | (1 << next)`; the goal mask is `(1 << n) - 1`; track visited pairs in a `Set` of `mask * n + vertex`.
- **Starter code:**

  ```js
  function shortestVisitAll(graph) {
    // TODO: BFS over (vertex, mask) states from every start
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can write the BFS loop with a head-index queue from memory.
- [ ] I mark vertices when they are queued, and I mark the start first.
- [ ] I can produce distances, levels and routes.
- [ ] I can search grids and multi-source grids safely.
- [ ] I can describe a puzzle as state, neighbours and goal.
- [ ] I can check bipartite graphs and count components.
- [ ] I can run Kahn's algorithm and detect a cycle.
- [ ] I can state O(V + E) with V and E defined.

## Solutions and Explanations

### Solution 01: Visit Order From a Start

```js
const assert = require('node:assert/strict');

function bfsOrder(graph, start) {
  const seen = new Array(graph.length).fill(false);
  seen[start] = true;
  const queue = [start];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (!seen[next]) {
        seen[next] = true;
        queue.push(next);
      }
    }
  }
  return queue;
}

assert.deepEqual(bfsOrder([[1, 2], [0, 3], [0, 3], [1, 2]], 0), [0, 1, 2, 3]);
assert.deepEqual(bfsOrder([[2, 1], [0], [0]], 0), [0, 2, 1]);
assert.deepEqual(bfsOrder([[]], 0), [0]); // additional test
assert.deepEqual(bfsOrder([[1], [0], [3], [2]], 2), [2, 3]); // other island ignored
console.log('Solution 01: all tests passed');
```

**Approach:** Mark `start`, queue it, and repeatedly take the front vertex. Each unmarked neighbour is marked at once and pushed. Because nothing is ever removed from the array (only `head` moves), the finished `queue` array is exactly the order of removal.

**Dry run:** `[[1, 2], [0, 3], [0, 3], [1, 2]]`, start 0.

| Step | vertex | queue (whole array) | head after |
|---|---|---|---|
| start | | 0 | 0 |
| 1 | 0 | 0, 1, 2 | 1 |
| 2 | 1 | 0, 1, 2, 3 | 2 |
| 3 | 2 | 0, 1, 2, 3 (3 already seen) | 3 |
| 4 | 3 | 0, 1, 2, 3 | 4 |

**Time complexity:** O(V + E), `V` vertices and `E` edges of the reachable part.

**Space complexity:** O(V) auxiliary: the `seen` array and the queue.

**Edge cases:** A lone vertex returns `[start]`; other islands never appear.

**Additional test:** `bfsOrder([[]], 0)` returns `[0]` (also asserted above).

### Solution 02: Count Reachable Vertices

```js
const assert = require('node:assert/strict');

function countReachable(graph, start) {
  const seen = new Set([start]);
  const queue = [start];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (!seen.has(next)) {
        seen.add(next);
        queue.push(next);
      }
    }
  }
  return seen.size;
}

assert.equal(countReachable([[1], [0], [3], [2]], 0), 2);
assert.equal(countReachable([[]], 0), 1);
assert.equal(countReachable([[1, 2], [0, 2], [0, 1]], 1), 3); // additional test: a triangle
console.log('Solution 02: all tests passed');
```

**Approach:** The same loop as a visit order, but with a `Set` as the visited record. After the queue empties the set holds every reachable vertex, so its `size` is the answer.

**Dry run:** `[[1], [0], [3], [2]]`, start 0.

| Step | vertex | seen after |
|---|---|---|
| start | | {0} |
| 1 | 0 | {0, 1} |
| 2 | 1 | {0, 1} (0 already seen) |

**Time complexity:** O(V + E) over the reachable part.

**Space complexity:** O(V) auxiliary.

**Edge cases:** A lone vertex gives 1 because the start counts.

**Additional test:** The triangle returns `3` (also asserted above).

### Solution 03: Can I Get There

```js
const assert = require('node:assert/strict');

function canReach(graph, from, to) {
  if (from === to) {
    return true;
  }
  const seen = new Set([from]);
  const queue = [from];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (next === to) {
        return true;
      }
      if (!seen.has(next)) {
        seen.add(next);
        queue.push(next);
      }
    }
  }
  return false;
}

assert.equal(canReach([[1], [0, 2], [1], []], 0, 2), true);
assert.equal(canReach([[1], [0, 2], [1], []], 0, 3), false);
assert.equal(canReach([[]], 0, 0), true); // additional test: same vertex
console.log('Solution 03: all tests passed');
```

**Approach:** Run the loop and compare each neighbour with `to` before anything else. If the queue empties without a match, no route exists. Checking when a vertex is seen (not when it is taken) saves one round of the loop.

**Dry run:** `[[1], [0, 2], [1], []]`, from 0 to 2.

| Step | vertex taken | neighbour checked | result |
|---|---|---|---|
| 1 | 0 | 1 | not `to`; queued |
| 2 | 1 | 0 | not `to`; already seen |
| 2 | 1 | 2 | equals `to`: return true |

**Time complexity:** O(V + E) in the worst case; it can stop much earlier.

**Space complexity:** O(V) auxiliary.

**Edge cases:** `from === to` is true without a search; an isolated target gives false.

**Additional test:** `canReach([[]], 0, 0)` is `true` (also asserted above).

### Solution 04: Within a Hop Limit

```js
const assert = require('node:assert/strict');

function reachableWithin(graph, from, to, maxHops) {
  const distance = new Array(graph.length).fill(-1);
  distance[from] = 0;
  const queue = [from];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    if (distance[vertex] === maxHops) {
      continue; // one more link would break the limit
    }
    for (const next of graph[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1;
        queue.push(next);
      }
    }
  }
  return distance[to] !== -1;
}

const chain = [[1], [0, 2], [1, 3], [2]];
assert.equal(reachableWithin(chain, 0, 3, 3), true);
assert.equal(reachableWithin(chain, 0, 3, 2), false);
assert.equal(reachableWithin(chain, 2, 2, 0), true); // additional test: zero hops to itself
assert.equal(reachableWithin(chain, 0, 1, 0), false);
console.log('Solution 04: all tests passed');
```

**Approach:** Record distances as usual, but never expand a vertex that is already at the limit. Any vertex that receives a distance is therefore within `maxHops`, so a recorded distance for `to` means success.

**Dry run:** `chain`, from 0, `maxHops` 2.

| Step | vertex | distance[vertex] | action |
|---|---|---|---|
| 1 | 0 | 0 | discover 1 (distance 1) |
| 2 | 1 | 1 | discover 2 (distance 2) |
| 3 | 2 | 2 | equals the limit: skip |

Vertex 3 never gets a distance, so the answer is `false`.

**Time complexity:** O(V + E) at most.

**Space complexity:** O(V) auxiliary.

**Edge cases:** `maxHops` 0 allows only `from` itself.

**Additional test:** `reachableWithin(chain, 2, 2, 0)` is `true` (also asserted above).

### Solution 05: Distances to Everyone

```js
const assert = require('node:assert/strict');

function distancesFrom(graph, start) {
  const distance = new Array(graph.length).fill(-1);
  distance[start] = 0;
  const queue = [start];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1;
        queue.push(next);
      }
    }
  }
  return distance;
}

assert.deepEqual(distancesFrom([[1, 2], [0, 3], [0, 3], [1, 2], []], 0), [0, 1, 1, 2, -1]);
assert.deepEqual(distancesFrom([[]], 0), [0]);
assert.deepEqual(distancesFrom([[1], [0, 2], [1]], 2), [2, 1, 0]); // additional test: other start
console.log('Solution 05: all tests passed');
```

**Approach:** `-1` means "not discovered", so one array is both the visited record and the answer. A neighbour's distance is its discoverer's plus one, and the first discovery is the shortest.

**Dry run:** `[[1, 2], [0, 3], [0, 3], [1, 2], []]`, start 0.

| Step | vertex | discovers | distance array |
|---|---|---|---|
| start | | | 0, -1, -1, -1, -1 |
| 1 | 0 | 1, 2 | 0, 1, 1, -1, -1 |
| 2 | 1 | 3 | 0, 1, 1, 2, -1 |
| 3, 4 | 2, 3 | none | 0, 1, 1, 2, -1 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary (the returned array counts as output).

**Edge cases:** Unreachable vertices stay `-1`.

**Additional test:** Starting from 2 in a three-vertex chain gives `[2, 1, 0]` (also asserted above).

### Solution 06: Farthest Reachable Distance

```js
const assert = require('node:assert/strict');

function farthestDistance(graph, start) {
  const distance = new Array(graph.length).fill(-1);
  distance[start] = 0;
  const queue = [start];
  let head = 0;
  let farthest = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    farthest = distance[vertex]; // distances never decrease along the queue
    for (const next of graph[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1;
        queue.push(next);
      }
    }
  }
  return farthest;
}

assert.equal(farthestDistance([[1, 2], [0, 3], [0, 3], [1, 2], []], 0), 2);
assert.equal(farthestDistance([[]], 0), 0);
assert.equal(farthestDistance([[1], [0, 2], [1, 3], [2]], 0), 3); // additional test: a chain
console.log('Solution 06: all tests passed');
```

**Approach:** Vertices leave the queue in non-decreasing distance order, so the distance of the **last** vertex taken is the largest. Overwriting `farthest` each time a vertex is taken leaves exactly that value.

**Dry run:** the chain `[[1], [0, 2], [1, 3], [2]]`, start 0.

| Step | vertex taken | farthest |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 2 | 2 |
| 4 | 3 | 3 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** A lone vertex returns 0; unreachable vertices are ignored because they are never taken.

**Additional test:** The four-vertex chain returns `3` (also asserted above).

### Solution 07: Levels as Lists

```js
const assert = require('node:assert/strict');

function levelsOf(graph, start) {
  const seen = new Array(graph.length).fill(false);
  seen[start] = true;
  const levels = [];
  let current = [start];
  while (current.length > 0) {
    levels.push(current);
    const nextLevel = [];
    for (const vertex of current) {
      for (const next of graph[vertex]) {
        if (!seen[next]) {
          seen[next] = true;
          nextLevel.push(next);
        }
      }
    }
    current = nextLevel;
  }
  return levels;
}

assert.deepEqual(levelsOf([[1, 2], [0, 3], [0, 3], [1, 2]], 0), [[0], [1, 2], [3]]);
assert.deepEqual(levelsOf([[]], 0), [[0]]);
assert.deepEqual(levelsOf([[1], [0, 2], [1]], 1), [[1], [0, 2]]); // additional test: start in the middle
console.log('Solution 07: all tests passed');
```

**Approach:** Each pass of the `while` loop owns one level: it records `current`, then builds the next level from the neighbours not yet seen. Two arrays replace a single queue, and each level stays separate. The loop ends when a level finds no new vertex.

**Dry run:** `[[1, 2], [0, 3], [0, 3], [1, 2]]`, start 0.

| Pass | current | nextLevel built | levels so far |
|---|---|---|---|
| 1 | 0 | 1, 2 | [0] |
| 2 | 1, 2 | 3 | [0], [1, 2] |
| 3 | 3 | (none) | [0], [1, 2], [3] |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary (the levels together hold at most V vertices).

**Edge cases:** A lone start returns one level.

**Additional test:** Starting from the middle of a three-chain gives `[[1], [0, 2]]` (also asserted above).

### Solution 08: Vertices at Exactly k Hops

```js
const assert = require('node:assert/strict');

function exactlyKHops(graph, start, k) {
  const distance = new Array(graph.length).fill(-1);
  distance[start] = 0;
  const queue = [start];
  const result = [];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    if (distance[vertex] === k) {
      result.push(vertex);
      continue; // nothing beyond distance k is needed
    }
    for (const next of graph[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1;
        queue.push(next);
      }
    }
  }
  return result.sort((a, b) => a - b);
}

const diamond = [[1, 2], [0, 3], [0, 3], [1, 2]];
assert.deepEqual(exactlyKHops(diamond, 0, 2), [3]);
assert.deepEqual(exactlyKHops(diamond, 0, 3), []);
assert.deepEqual(exactlyKHops(diamond, 0, 0), [0]); // additional test: k = 0
assert.deepEqual(exactlyKHops(diamond, 0, 1), [1, 2]);
console.log('Solution 08: all tests passed');
```

**Approach:** Take vertices in distance order and collect the ones whose distance is exactly `k`; do not expand them, because anything beyond is too far. Because discovery order depends on neighbour order, finish with a numeric sort so the answer is predictable.

**Dry run:** `diamond`, start 0, `k = 1`.

| Step | vertex | distance | action |
|---|---|---|---|
| 1 | 0 | 0 | discover 1, 2 |
| 2 | 1 | 1 | equals k: collect, do not expand |
| 3 | 2 | 1 | equals k: collect |

The result `[1, 2]` is already sorted.

**Time complexity:** O(V + E) plus O(m log m) for sorting the `m` collected vertices.

**Space complexity:** O(V) auxiliary.

**Edge cases:** `k = 0` returns `[start]`; a `k` beyond the farthest vertex returns `[]`.

**Additional test:** `exactlyKHops(diamond, 0, 0)` is `[0]` (also asserted above).

### Solution 09: Hops From an Edge List

```js
const assert = require('node:assert/strict');

function hopsFromEdges(count, edges, from, to) {
  const neighbours = Array.from({ length: count }, () => []);
  for (const [a, b] of edges) {
    neighbours[a].push(b);
    neighbours[b].push(a);
  }
  const distance = new Array(count).fill(-1);
  distance[from] = 0;
  const queue = [from];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of neighbours[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1;
        queue.push(next);
      }
    }
  }
  return distance[to];
}

assert.equal(hopsFromEdges(4, [[0, 1], [1, 2], [2, 3]], 0, 3), 3);
assert.equal(hopsFromEdges(3, [[0, 1]], 0, 2), -1);
assert.equal(hopsFromEdges(1, [], 0, 0), 0); // additional test: no edges, same person
console.log('Solution 09: all tests passed');
```

**Approach:** Convert once: every pair adds each end to the other's neighbour list (both directions, because friendship is mutual). `Array.from({ length: count }, () => [])` makes `count` separate empty lists. After that the search is the distance BFS, and `distance[to]` is `-1` exactly when no route exists.

**Dry run:** `count = 4`, edges chain, from 0.

| Step | neighbours built / vertex | distance after |
|---|---|---|
| build | 0:[1], 1:[0,2], 2:[1,3], 3:[2] | -1, -1, -1, -1 |
| start | | 0, -1, -1, -1 |
| 0, 1, 2 taken | discover 1, 2, 3 in turn | 0, 1, 2, 3 |

**Time complexity:** O(V + E): one pass to build, one to search.

**Space complexity:** O(V + E) for the adjacency list, plus O(V) for the search.

**Edge cases:** No edges and `from === to` gives 0; separate islands give -1.

**Additional test:** `hopsFromEdges(1, [], 0, 0)` is `0` (also asserted above).

### Solution 10: Trace the Queue

```js
const assert = require('node:assert/strict');

function queueTrace(graph, start) {
  const seen = new Array(graph.length).fill(false);
  seen[start] = true;
  const queue = [start];
  const trace = [];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (!seen[next]) {
        seen[next] = true;
        queue.push(next);
      }
    }
    trace.push(queue.slice(head).join(' ')); // the vertices still waiting
  }
  return trace;
}

assert.deepEqual(queueTrace([[1, 2], [0, 3], [0, 3], [1, 2]], 0), ['1 2', '2 3', '3', '']);
assert.deepEqual(queueTrace([[]], 0), ['']);
assert.deepEqual(queueTrace([[1, 2], [0], [0]], 1), ['0', '2', '']); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** Waiting vertices are exactly `queue[head]` to the end, so `queue.slice(head)` is the live queue. After taking a vertex and queueing its new neighbours, record that slice as text. This is a dry-run table produced by the program.

**Dry run:** the second test, `[[1, 2], [0], [0]]`, start 1.

| Step | vertex taken | queued | waiting afterwards |
|---|---|---|---|
| 1 | 1 | 0 | 0 |
| 2 | 0 | 2 | 2 |
| 3 | 2 | none | (empty) |

**Time complexity:** O(V * W + E), where `W` is the largest number of waiting vertices, because each trace line copies the waiting part (O(V + E) when only the search itself is counted).

**Space complexity:** O(V * W) for the trace strings, O(V) for the search.

**Edge cases:** The last line is always the empty string because the queue ends empty.

**Additional test:** Starting at 1 gives `['0', '2', '']` (also asserted above).

### Solution 11: Fix the Late Visited Mark

```js
const assert = require('node:assert/strict');

function countEnqueues(graph, start) {
  const seen = new Set([start]);
  const queue = [start];
  let pushes = 1;
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (!seen.has(next)) {
        seen.add(next); // mark in the same step as the push
        queue.push(next);
        pushes += 1;
      }
    }
  }
  return pushes;
}

assert.equal(countEnqueues([[1, 2], [0, 3], [0, 3], [1, 2]], 0), 4);
assert.equal(countEnqueues([[]], 0), 1);
assert.equal(countEnqueues([[1, 2], [0, 2], [0, 1]], 0), 3); // additional test: triangle
console.log('Solution 11: all tests passed');
```

**Approach:** The late mark lets two queued vertices both push their shared neighbour before it is taken. Marking at the moment of the push closes that gap, so each vertex is pushed exactly once.

**Dry run:** the diamond, start 0.

| Step | vertex | pushes | note |
|---|---|---|---|
| start | | 1 | 0 marked |
| 1 | 0 | 3 | 1, 2 marked and pushed |
| 2 | 1 | 4 | 3 marked and pushed |
| 3 | 2 | 4 | 3 already marked: not pushed |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** A lone vertex returns 1.

**Additional test:** The triangle returns `3` (also asserted above).

### Solution 12: Fix the Stack in Disguise

```js
const assert = require('node:assert/strict');

function distanceTo(graph, from, to) {
  const distance = new Array(graph.length).fill(-1);
  distance[from] = 0;
  const queue = [from];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head]; // the front: the vertex that has waited longest
    head += 1;
    for (const next of graph[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1;
        queue.push(next);
      }
    }
  }
  return distance[to];
}

const ring = [[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]];
assert.equal(distanceTo(ring, 0, 2), 2);
assert.equal(distanceTo([[1], [0], []], 0, 2), -1);
assert.equal(distanceTo(ring, 0, 3), 2); // additional test: the other way round
console.log('Solution 12: all tests passed');
```

**Approach:** Taking the newest item makes the structure a stack: the search dives along 0, 4, 3, 2 and records 3 for vertex 2. Taking from the front serves vertices in order of distance, so a vertex's first recorded distance is its smallest.

**Dry run:** `ring`, start 0.

| Step | vertex taken | discovers | distances (vertices 0 to 4) |
|---|---|---|---|
| start | | | 0, -1, -1, -1, -1 |
| 1 | 0 | 1, 4 | 0, 1, -1, -1, 1 |
| 2 | 1 | 2 | 0, 1, 2, -1, 1 |
| 3 | 4 | 3 | 0, 1, 2, 2, 1 |
| 4, 5 | 2, 3 | none | 0, 1, 2, 2, 1 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** Unreachable `to` stays `-1`.

**Additional test:** `distanceTo(ring, 0, 3)` is `2` (also asserted above).

### Solution 13: Steps to the Far Corner

```js
const assert = require('node:assert/strict');

function stepsToCorner(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  if (grid[0][0] === 1 || grid[rows - 1][cols - 1] === 1) {
    return -1;
  }
  const steps = grid.map((line) => new Array(cols).fill(-1));
  steps[0][0] = 0;
  const queue = [[0, 0]];
  const offsets = [[-1, 0], [0, 1], [1, 0], [0, -1]];
  let head = 0;
  while (head < queue.length) {
    const [row, col] = queue[head];
    head += 1;
    for (const [dRow, dCol] of offsets) {
      const r = row + dRow;
      const c = col + dCol;
      if (r >= 0 && r < rows && c >= 0 && c < cols && grid[r][c] === 0 && steps[r][c] === -1) {
        steps[r][c] = steps[row][col] + 1;
        queue.push([r, c]);
      }
    }
  }
  return steps[rows - 1][cols - 1];
}

assert.equal(stepsToCorner([[0, 0, 0], [1, 1, 0], [0, 0, 0]]), 4);
assert.equal(stepsToCorner([[0, 1], [1, 0]]), -1);
assert.equal(stepsToCorner([[0]]), 0); // additional test: one cell
assert.equal(stepsToCorner([[1, 0], [0, 0]]), -1);
console.log('Solution 13: all tests passed');
```

**Approach:** Each free cell is a vertex; its neighbours are the four cells around it. The bounds test comes first inside the `if`, and `&&` stops there for cells outside the grid. The corner's entry in `steps` is the answer, and stays `-1` if never reached.

**Dry run:** `[[0, 0, 0], [1, 1, 0], [0, 0, 0]]`.

| Step | cell taken | newly marked | steps |
|---|---|---|---|
| 1 | (0,0) | (0,1) | 1 |
| 2 | (0,1) | (0,2) | 2 |
| 3 | (0,2) | (1,2) | 3 |
| 4 | (1,2) | (2,2) | 4 |

**Time complexity:** O(R * C) for `R` rows and `C` columns.

**Space complexity:** O(R * C) auxiliary.

**Edge cases:** A wall at the start or goal returns -1; a 1 by 1 free grid returns 0.

**Additional test:** `[[0]]` returns `0` (also asserted above).

### Solution 14: Knight Hops on a Small Board

```js
const assert = require('node:assert/strict');

function knightHops(size, target) {
  const moves = [[1, 2], [2, 1], [2, -1], [1, -2], [-1, -2], [-2, -1], [-2, 1], [-1, 2]];
  const hops = new Map([['0,0', 0]]);
  const queue = [[0, 0]];
  for (let head = 0; head < queue.length; head += 1) {
    const [row, col] = queue[head];
    if (row === target[0] && col === target[1]) {
      return hops.get(row + ',' + col);
    }
    for (const [dRow, dCol] of moves) {
      const r = row + dRow;
      const c = col + dCol;
      const key = r + ',' + c;
      if (r >= 0 && r < size && c >= 0 && c < size && !hops.has(key)) {
        hops.set(key, hops.get(row + ',' + col) + 1);
        queue.push([r, c]);
      }
    }
  }
  return -1;
}

assert.equal(knightHops(8, [7, 7]), 6);
assert.equal(knightHops(3, [1, 1]), -1);
assert.equal(knightHops(3, [2, 1]), 1);
assert.equal(knightHops(1, [0, 0]), 0); // additional test: already there
console.log('Solution 14: all tests passed');
```

**Approach:** The board is an implicit graph: a square's neighbours are the squares one knight move away that stay on the board. A `Map` with string keys such as `'2,1'` records visited squares and their hop counts. The first time the target is taken from the queue, the hop count is the minimum.

**Dry run:** `knightHops(3, [2, 1])`.

| Step | square taken | squares marked |
|---|---|---|
| 1 | (0,0) | (1,2) at 1, (2,1) at 1 |
| 2 | (1,2) | (none new that fit) |
| 3 | (2,1) | it is the target: return 1 |

**Time complexity:** O(size^2 * 8), which is O(size^2).

**Space complexity:** O(size^2) auxiliary.

**Edge cases:** A target of `[0, 0]` returns 0; unreachable squares on tiny boards return -1.

**Additional test:** `knightHops(1, [0, 0])` is `0` (also asserted above).

### Solution 15: Cells Within k Steps

```js
const assert = require('node:assert/strict');

function cellsWithinSteps(grid, row, col, k) {
  const steps = grid.map((line) => new Array(line.length).fill(-1));
  steps[row][col] = 0;
  const queue = [[row, col]];
  const offsets = [[-1, 0], [0, 1], [1, 0], [0, -1]];
  let count = 1;
  let head = 0;
  while (head < queue.length) {
    const [r, c] = queue[head];
    head += 1;
    if (steps[r][c] === k) {
      continue; // one more move would be too many
    }
    for (const [dRow, dCol] of offsets) {
      const nr = r + dRow;
      const nc = c + dCol;
      if (nr >= 0 && nr < grid.length && nc >= 0 && nc < grid[0].length && grid[nr][nc] === 0 && steps[nr][nc] === -1) {
        steps[nr][nc] = steps[r][c] + 1;
        count += 1;
        queue.push([nr, nc]);
      }
    }
  }
  return count;
}

const yard = [[0, 0, 0], [1, 1, 0], [0, 0, 0]];
assert.equal(cellsWithinSteps(yard, 0, 0, 2), 3);
assert.equal(cellsWithinSteps(yard, 0, 0, 4), 5);
assert.equal(cellsWithinSteps(yard, 0, 0, 0), 1); // additional test: k = 0
assert.equal(cellsWithinSteps(yard, 2, 0, 9), 7);
console.log('Solution 15: all tests passed');
```

**Approach:** A grid BFS that records steps and counts a cell when it is first marked. Cells already `k` steps away are not expanded, so nothing farther is ever marked.

**Dry run:** `yard`, start `(0,0)`, `k = 2`.

| Step | cell taken | steps | newly marked | count |
|---|---|---|---|---|
| 1 | (0,0) | 0 | (0,1) | 2 |
| 2 | (0,1) | 1 | (0,2) | 3 |
| 3 | (0,2) | 2 | none: at the limit | 3 |

**Time complexity:** O(R * C).

**Space complexity:** O(R * C) auxiliary.

**Edge cases:** `k = 0` counts only the start; a large `k` counts the whole reachable island.

**Additional test:** `cellsWithinSteps(yard, 0, 0, 0)` is `1` (also asserted above).

### Solution 16: Does One Search Reach Everyone

```js
const assert = require('node:assert/strict');

function isNetworkConnected(graph) {
  const seen = new Array(graph.length).fill(false);
  seen[0] = true;
  const queue = [0];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (!seen[next]) {
        seen[next] = true;
        queue.push(next);
      }
    }
  }
  return queue.length === graph.length; // every vertex was queued once
}

assert.equal(isNetworkConnected([[1], [0, 2], [1]]), true);
assert.equal(isNetworkConnected([[1], [0], [3], [2]]), false);
assert.equal(isNetworkConnected([[]]), true); // additional test: one machine
console.log('Solution 16: all tests passed');
```

**Approach:** In an undirected graph, if one search from vertex 0 reaches every vertex, then every pair is joined through 0. Each vertex enters the queue at most once, so the final queue length is the number discovered.

**Dry run:** `[[1], [0], [3], [2]]`.

| Step | vertex | queue length |
|---|---|---|
| start | | 1 |
| 1 | 0 | 2 (1 added) |
| 2 | 1 | 2 (0 already seen) |

The queue length 2 differs from 4 vertices, so the answer is `false`.

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** A single vertex is connected; a graph with an isolated vertex is not.

**Additional test:** `isNetworkConnected([[]])` is `true` (also asserted above).

### Solution 17: Shortest Route Written Out

```js
const assert = require('node:assert/strict');

function shortestRoute(graph, from, to) {
  const parent = new Array(graph.length).fill(-1);
  const seen = new Array(graph.length).fill(false);
  seen[from] = true;
  const queue = [from];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (!seen[next]) {
        seen[next] = true;
        parent[next] = vertex;
        queue.push(next);
      }
    }
  }
  if (!seen[to]) {
    return null;
  }
  const route = [];
  for (let vertex = to; vertex !== -1; vertex = parent[vertex]) {
    route.push(vertex);
  }
  return route.reverse();
}

const diamond = [[1, 2], [0, 3], [0, 3], [1, 2]];
assert.deepEqual(shortestRoute(diamond, 0, 3), [0, 1, 3]);
assert.equal(shortestRoute([[1], [0], []], 0, 2), null);
assert.deepEqual(shortestRoute(diamond, 2, 2), [2]); // additional test: same vertex
console.log('Solution 17: all tests passed');
```

**Approach:** `parent[next]` stores who discovered `next`. Following parents from `to` leads back to `from` (which has parent `-1`) along a shortest route, because each vertex was discovered in the earliest ring. Reversing puts the route in forward order.

**Dry run:** `diamond`, from 0 to 3.

| Step | event | parent array |
|---|---|---|
| 1 | 0 discovers 1, 2 | -1, 0, 0, -1 |
| 2 | 1 discovers 3 | -1, 0, 0, 1 |
| walk back | 3, then parent 1, then parent 0 | route 3, 1, 0 |
| reverse | | 0, 1, 3 |

**Time complexity:** O(V + E) for the search, O(route length) for the walk back.

**Space complexity:** O(V) auxiliary.

**Edge cases:** `from === to` returns `[from]`; an unreachable `to` returns `null`.

**Additional test:** `shortestRoute(diamond, 2, 2)` is `[2]` (also asserted above).

### Solution 18: Closest Marked Vertex

```js
const assert = require('node:assert/strict');

function closestMarked(graph, start, marked) {
  const targets = new Set(marked);
  const distance = new Array(graph.length).fill(-1);
  distance[start] = 0;
  const queue = [start];
  let head = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    if (targets.has(vertex)) {
      return { vertex, distance: distance[vertex] };
    }
    for (const next of graph[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1;
        queue.push(next);
      }
    }
  }
  return null;
}

const line = [[1], [0, 2], [1, 3], [2]];
assert.deepEqual(closestMarked(line, 0, [3, 2]), { vertex: 2, distance: 2 });
assert.equal(closestMarked([[1], [0]], 0, []), null);
assert.deepEqual(closestMarked(line, 1, [1, 3]), { vertex: 1, distance: 0 }); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** Vertices come out of the queue nearest first, so the first one found in the `marked` set is a nearest marked vertex. A `Set` makes each membership test O(1). Returning at once means the rest of the graph is never explored.

**Dry run:** `line`, start 0, marked `{3, 2}`.

| Step | vertex taken | distance | marked? |
|---|---|---|---|
| 1 | 0 | 0 | no |
| 2 | 1 | 1 | no |
| 3 | 2 | 2 | yes: return `{ vertex: 2, distance: 2 }` |

**Time complexity:** O(V + E) worst case, often far less.

**Space complexity:** O(V) auxiliary.

**Edge cases:** The start can be marked (distance 0); no reachable marked vertex returns `null`.

**Additional test:** Start 1 with 1 marked returns distance 0 (also asserted above).

### Solution 19: Count the Neighbour Checks

```js
const assert = require('node:assert/strict');

function countChecks(graph, start) {
  const seen = new Array(graph.length).fill(false);
  seen[start] = true;
  const queue = [start];
  let head = 0;
  let checks = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      checks += 1; // one neighbour entry examined, seen or not
      if (!seen[next]) {
        seen[next] = true;
        queue.push(next);
      }
    }
  }
  return checks;
}

assert.equal(countChecks([[1, 2], [0, 3], [0, 3], [1, 2]], 0), 8);
assert.equal(countChecks([[]], 0), 0);
assert.equal(countChecks([[1], [0], [3], [2]], 0), 2); // additional test: one island only
console.log('Solution 19: all tests passed');
```

**Approach:** Each reachable vertex is taken once and reads its whole neighbour list once, so the number of checks is the sum of the reachable vertices' list lengths, which is twice the edges for an undirected graph. Adding the work of taking each vertex (V) gives O(V + E).

**Dry run:** the diamond, start 0.

| Step | vertex taken | list length | checks so far |
|---|---|---|---|
| 1 | 0 | 2 | 2 |
| 2 | 1 | 2 | 4 |
| 3 | 2 | 2 | 6 |
| 4 | 3 | 2 | 8 |

**Time complexity:** O(V + E) for the reachable part.

**Space complexity:** O(V) auxiliary.

**Edge cases:** A vertex with no neighbours contributes 0 checks; other islands are never touched.

**Additional test:** The graph of two pairs from start 0 returns `2` (also asserted above).

### Solution 20: Zigzag Rows

```js
const assert = require('node:assert/strict');

function node(value, left = null, right = null) {
  return { value, left, right };
}

function zigzagRows(root) {
  if (root === null) {
    return [];
  }
  const rows = [];
  const queue = [root];
  let head = 0;
  while (head < queue.length) {
    const levelSize = queue.length - head; // taken before any child is queued
    const row = [];
    for (let count = 0; count < levelSize; count += 1) {
      const current = queue[head];
      head += 1;
      row.push(current.value);
      if (current.left !== null) queue.push(current.left);
      if (current.right !== null) queue.push(current.right);
    }
    if (rows.length % 2 === 1) {
      row.reverse(); // odd-numbered rows run right to left
    }
    rows.push(row);
  }
  return rows;
}

const tree = node(3, node(9), node(20, node(15), node(7)));
assert.deepEqual(zigzagRows(tree), [[3], [20, 9], [15, 7]]);
assert.deepEqual(zigzagRows(null), []);
assert.deepEqual(zigzagRows(node(1, node(2, node(4)), node(3))), [[1], [3, 2], [4]]); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Ordinary level-order BFS with `levelSize` fixed before the row starts. Each finished row is reversed when its number (the count of rows already stored) is odd. Reversing a finished row does not disturb the queue, so the next row still comes out in left-to-right order.

**Dry run:** `tree`.

| Row | levelSize | values read | stored after |
|---|---|---|---|
| 0 | 1 | 3 | [3] |
| 1 | 2 | 9, 20 | [20, 9] (reversed) |
| 2 | 2 | 15, 7 | [15, 7] |

**Time complexity:** O(n) for `n` nodes (the reversals cost O(n) in total).

**Space complexity:** O(w) auxiliary for the queue, `w` the widest row, plus the output.

**Edge cases:** An empty tree returns `[]`; a single node returns `[[value]]`.

**Additional test:** A lopsided tree returns `[[1], [3, 2], [4]]` (also asserted above).

### Solution 21: Fewest Operations to a Number

```js
const assert = require('node:assert/strict');

function fewestOperations(start, target) {
  const limit = 2 * Math.max(start, target);
  const seen = new Set([start]);
  let current = [start];
  let operations = 0;
  while (current.length > 0) {
    const nextLevel = [];
    for (const value of current) {
      if (value === target) {
        return operations;
      }
      for (const next of [value + 1, value - 1, value * 2]) {
        if (next >= 0 && next <= limit && !seen.has(next)) {
          seen.add(next);
          nextLevel.push(next);
        }
      }
    }
    current = nextLevel;
    operations += 1;
  }
  return -1;
}

assert.equal(fewestOperations(3, 10), 3);
assert.equal(fewestOperations(5, 5), 0);
assert.equal(fewestOperations(4, 1), 3); // additional test: only subtraction helps
assert.equal(fewestOperations(0, 8), 4);
console.log('Solution 21: all tests passed');
```

**Approach:** The number on the display is the state; the three operations give the neighbours. A `Set` records numbers already shown, and each pass of the loop is one operation, so the first level containing `target` is the fewest.

**Dry run:** `fewestOperations(3, 10)`.

| Level | numbers in it | contains 10? |
|---|---|---|
| 0 | 3 | no |
| 1 | 4, 2, 6 | no |
| 2 | 5, 8, 1, 7, 12 | no |
| 3 | includes 10 (5 doubled) | yes: return 3 |

**Time complexity:** O(limit): at most `limit + 1` different values, three neighbours each.

**Space complexity:** O(limit) auxiliary.

**Edge cases:** `start === target` returns 0; the bound keeps the search finite.

**Additional test:** `fewestOperations(4, 1)` is `3` (also asserted above).

### Solution 22: Spreading Mould

```js
const assert = require('node:assert/strict');

function minutesToSpread(grid) {
  const offsets = [[-1, 0], [0, 1], [1, 0], [0, -1]];
  const cells = grid.map((line) => line.slice()); // work on a copy
  let current = [];
  let fresh = 0;
  for (let row = 0; row < cells.length; row += 1) {
    for (let col = 0; col < cells[0].length; col += 1) {
      if (cells[row][col] === 2) current.push([row, col]);
      if (cells[row][col] === 1) fresh += 1;
    }
  }
  let minutes = 0;
  while (current.length > 0 && fresh > 0) {
    const nextLevel = [];
    for (const [row, col] of current) {
      for (const [dRow, dCol] of offsets) {
        const r = row + dRow;
        const c = col + dCol;
        if (r >= 0 && r < cells.length && c >= 0 && c < cells[0].length && cells[r][c] === 1) {
          cells[r][c] = 2;
          fresh -= 1;
          nextLevel.push([r, c]);
        }
      }
    }
    current = nextLevel;
    minutes += 1;
  }
  return fresh === 0 ? minutes : -1;
}

assert.equal(minutesToSpread([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), 4);
assert.equal(minutesToSpread([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1);
assert.equal(minutesToSpread([[0]]), 0); // additional test: nothing fresh
assert.equal(minutesToSpread([[1]]), -1);
console.log('Solution 22: all tests passed');
```

**Approach:** All mouldy cells form the first level. Each pass of the loop is one minute: every fresh neighbour of the current level turns mouldy (marked at once so it is queued only once). Looping only while fruit remains avoids counting a final minute that spoils nothing.

**Dry run:** `[[2, 1, 1], [1, 1, 0], [0, 1, 1]]`.

| Minute | spoiled cells | fresh left |
|---|---|---|
| 0 | (start) | 6 |
| 1 | (0,1), (1,0) | 4 |
| 2 | (0,2), (1,1) | 2 |
| 3 | (2,1) | 1 |
| 4 | (2,2) | 0 |

**Time complexity:** O(R * C).

**Space complexity:** O(R * C) auxiliary (the copy and the levels).

**Edge cases:** No fresh fruit returns 0; fresh fruit with no mould returns -1.

**Additional test:** `[[1]]` returns `-1` (also asserted above).

### Solution 23: Nearest Zero for Every Cell

```js
const assert = require('node:assert/strict');

function nearestZero(matrix) {
  const rows = matrix.length;
  const cols = matrix[0].length;
  const distance = matrix.map((line) => new Array(cols).fill(-1));
  const queue = [];
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (matrix[row][col] === 0) {
        distance[row][col] = 0;
        queue.push([row, col]);
      }
    }
  }
  const offsets = [[-1, 0], [0, 1], [1, 0], [0, -1]];
  let head = 0;
  while (head < queue.length) {
    const [row, col] = queue[head];
    head += 1;
    for (const [dRow, dCol] of offsets) {
      const r = row + dRow;
      const c = col + dCol;
      if (r >= 0 && r < rows && c >= 0 && c < cols && distance[r][c] === -1) {
        distance[r][c] = distance[row][col] + 1;
        queue.push([r, c]);
      }
    }
  }
  return distance;
}

assert.deepEqual(nearestZero([[0, 0, 0], [0, 1, 0], [1, 1, 1]]), [[0, 0, 0], [0, 1, 0], [1, 2, 1]]);
assert.deepEqual(nearestZero([[1, 0, 1]]), [[1, 0, 1]]);
assert.deepEqual(nearestZero([[0]]), [[0]]); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** Instead of one search per cell, start one search from **all** zeros at once. The rings spread outwards, and each cell is reached first by its nearest zero, so the first distance written is the answer.

**Dry run:** `[[0, 0, 0], [0, 1, 0], [1, 1, 1]]`.

| Step | cells taken | newly marked |
|---|---|---|
| start | five zeros queued | |
| ring 1 | zeros next to unvisited cells | (1,1) = 1, (2,0) = 1, (2,2) = 1 |
| ring 2 | (1,1) | (2,1) = 2 |
| rest | nothing new | |

**Time complexity:** O(R * C).

**Space complexity:** O(R * C) auxiliary.

**Edge cases:** A grid of one zero returns `[[0]]`.

**Additional test:** `nearestZero([[0]])` is `[[0]]` (also asserted above).

### Solution 24: Count the Friend Groups

```js
const assert = require('node:assert/strict');

function countGroups(graph) {
  const seen = new Array(graph.length).fill(false);
  let groups = 0;
  for (let person = 0; person < graph.length; person += 1) {
    if (seen[person]) {
      continue; // already reached from an earlier search
    }
    groups += 1;
    seen[person] = true;
    const queue = [person];
    for (let head = 0; head < queue.length; head += 1) {
      for (const friend of graph[queue[head]]) {
        if (!seen[friend]) {
          seen[friend] = true;
          queue.push(friend);
        }
      }
    }
  }
  return groups;
}

assert.equal(countGroups([[1], [0], [3], [2], []]), 3);
assert.equal(countGroups([[1, 2], [0, 2], [0, 1]]), 1);
assert.equal(countGroups([[], [], []]), 3); // additional test: nobody linked
console.log('Solution 24: all tests passed');
```

**Approach:** One search reaches exactly one group. The outer loop looks for a person not yet reached; each such person starts a new group and a new search that marks the whole group.

**Dry run:** `[[1], [0], [3], [2], []]`.

| person | seen already? | groups | marked after |
|---|---|---|---|
| 0 | no | 1 | 0, 1 |
| 1 | yes | 1 | |
| 2 | no | 2 | 2, 3 |
| 4 | no | 3 | 4 |

**Time complexity:** O(V + E): every vertex and edge is handled once across all searches.

**Space complexity:** O(V) auxiliary.

**Edge cases:** Isolated people are groups of one.

**Additional test:** Three unlinked people give `3` (also asserted above).

### Solution 25: Split Into Two Teams

```js
const assert = require('node:assert/strict');

function canSplitTeams(graph) {
  const team = new Array(graph.length).fill(-1);
  for (let source = 0; source < graph.length; source += 1) {
    if (team[source] !== -1) {
      continue;
    }
    team[source] = 0;
    const queue = [source];
    for (let head = 0; head < queue.length; head += 1) {
      const person = queue[head];
      for (const rival of graph[person]) {
        if (team[rival] === -1) {
          team[rival] = 1 - team[person]; // the opposite team
          queue.push(rival);
        } else if (team[rival] === team[person]) {
          return false; // an odd cycle: a clash is unavoidable
        }
      }
    }
  }
  return true;
}

assert.equal(canSplitTeams([[1, 3], [0, 2], [1, 3], [2, 0]]), true);
assert.equal(canSplitTeams([[1, 2], [0, 2], [0, 1]]), false);
assert.equal(canSplitTeams([[1], [0], [3, 4], [2, 4], [2, 3]]), false); // additional test: bad second piece
assert.equal(canSplitTeams([[]]), true);
console.log('Solution 25: all tests passed');
```

**Approach:** Colour each person by the parity of the level they are found in: neighbours get the opposite colour. If a rival already has the **same** colour as the person, some cycle has odd length and no split exists. The outer loop restarts at uncoloured people so every separate piece is checked.

**Dry run:** the triangle `[[1, 2], [0, 2], [0, 1]]`.

| Step | person | rival | action |
|---|---|---|---|
| 1 | 0 (team 0) | 1 | colour 1 |
| 1 | 0 | 2 | colour 1 |
| 2 | 1 (team 1) | 0 | team 0, fine |
| 2 | 1 | 2 | team 1 equals team 1: return false |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** Several pieces, a single vertex (true), an odd cycle in a later piece (false).

**Additional test:** A bad second piece (a triangle) returns `false` (also asserted above).

### Solution 26: Maze Moves as Letters

```js
const assert = require('node:assert/strict');

function mazeMoves(maze) {
  const moves = [['U', -1, 0], ['R', 0, 1], ['D', 1, 0], ['L', 0, -1]];
  const rows = maze.length;
  const cols = maze[0].length;
  const cameBy = maze.map((line) => new Array(cols).fill(null)); // letter that entered the cell
  const seen = maze.map((line) => new Array(cols).fill(false));
  const queue = [];
  let target = null;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (maze[row][col] === 'S') {
        seen[row][col] = true;
        queue.push([row, col]);
      }
      if (maze[row][col] === 'T') target = [row, col];
    }
  }
  for (let head = 0; head < queue.length; head += 1) {
    const [row, col] = queue[head];
    for (const [letter, dRow, dCol] of moves) {
      const r = row + dRow;
      const c = col + dCol;
      if (r >= 0 && r < rows && c >= 0 && c < cols && maze[r][c] !== '#' && !seen[r][c]) {
        seen[r][c] = true;
        cameBy[r][c] = letter;
        queue.push([r, c]);
      }
    }
  }
  if (!seen[target[0]][target[1]]) {
    return null;
  }
  const back = { U: [1, 0], R: [0, -1], D: [-1, 0], L: [0, 1] }; // step against a move
  let [row, col] = target;
  let route = '';
  while (cameBy[row][col] !== null) {
    const letter = cameBy[row][col];
    route = letter + route;
    row += back[letter][0];
    col += back[letter][1];
  }
  return route;
}

assert.equal(mazeMoves(['S.T']), 'RR');
assert.equal(mazeMoves(['S#T']), null);
assert.equal(mazeMoves(['S.', '.T']), 'RD'); // additional test: ties follow the direction order
console.log('Solution 26: all tests passed');
```

**Approach:** Store in `cameBy` the letter of the move that first entered each cell. From `T`, read the letter, put it in front of the route, and step back against it, until a cell with no letter (`S`) is reached. Prepending builds the route in forward order without a reverse.

**Dry run:** `['S.', '.T']`.

| Step | event | cameBy |
|---|---|---|
| 1 | S discovers (0,1) by R, then (1,0) by D | (0,1) = R, (1,0) = D |
| 2 | (0,1) discovers (1,1) by D | (1,1) = D |
| walk back | at T letter D, step up to (0,1); letter R, step left to S | route `RD` |

**Time complexity:** O(R * C).

**Space complexity:** O(R * C) auxiliary.

**Edge cases:** A wall between `S` and `T` returns `null`.

**Additional test:** `mazeMoves(['S.', '.T'])` is `'RD'` (also asserted above).

### Solution 27: Course Order With a Queue

```js
const assert = require('node:assert/strict');

function courseOrder(count, prerequisites) {
  const waiting = new Array(count).fill(0); // unfinished prerequisites
  const unlocks = Array.from({ length: count }, () => []);
  for (const [before, after] of prerequisites) {
    unlocks[before].push(after);
    waiting[after] += 1;
  }
  const queue = [];
  for (let course = 0; course < count; course += 1) {
    if (waiting[course] === 0) {
      queue.push(course);
    }
  }
  for (let head = 0; head < queue.length; head += 1) {
    for (const next of unlocks[queue[head]]) {
      waiting[next] -= 1;
      if (waiting[next] === 0) {
        queue.push(next);
      }
    }
  }
  return queue.length === count ? queue : [];
}

assert.deepEqual(courseOrder(4, [[3, 2], [2, 1], [2, 0]]), [3, 2, 1, 0]);
assert.deepEqual(courseOrder(3, [[0, 1], [1, 2], [2, 1]]), []);
assert.deepEqual(courseOrder(3, []), [0, 1, 2]); // additional test: no rules
console.log('Solution 27: all tests passed');
```

**Approach:** `waiting[c]` counts unfinished prerequisites. Courses with 0 can be taken now, so they start in the queue. Taking a course reduces the count of each course it unlocks, and a course joins the queue the moment its count reaches 0. Courses in a cycle never reach 0, so the queue ends shorter than `count`.

**Dry run:** `courseOrder(4, [[3, 2], [2, 1], [2, 0]])`, waiting counts `[1, 1, 1, 0]`.

| Step | course taken | waiting after | queue |
|---|---|---|---|
| start | | 1, 1, 1, 0 | 3 |
| 1 | 3 | 1, 1, 0, 0 | 3, 2 |
| 2 | 2 | 0, 0, 0, 0 | 3, 2, 1, 0 |

**Time complexity:** O(V + E) with `V = count` and `E = prerequisites.length`.

**Space complexity:** O(V + E) auxiliary for the lists and counts.

**Edge cases:** No rules gives `0..count-1`; a cycle gives `[]`.

**Additional test:** `courseOrder(3, [])` is `[0, 1, 2]` (also asserted above).

### Solution 28: Eight-Way Steps

```js
const assert = require('node:assert/strict');

function eightWaySteps(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  if (grid[0][0] === 1 || grid[rows - 1][cols - 1] === 1) {
    return -1;
  }
  const offsets = [];
  for (let dRow = -1; dRow <= 1; dRow += 1) {
    for (let dCol = -1; dCol <= 1; dCol += 1) {
      if (dRow !== 0 || dCol !== 0) {
        offsets.push([dRow, dCol]);
      }
    }
  }
  const steps = grid.map((line) => new Array(cols).fill(-1));
  steps[0][0] = 0;
  const queue = [[0, 0]];
  for (let head = 0; head < queue.length; head += 1) {
    const [row, col] = queue[head];
    for (const [dRow, dCol] of offsets) {
      const r = row + dRow;
      const c = col + dCol;
      if (r >= 0 && r < rows && c >= 0 && c < cols && grid[r][c] === 0 && steps[r][c] === -1) {
        steps[r][c] = steps[row][col] + 1;
        queue.push([r, c]);
      }
    }
  }
  return steps[rows - 1][cols - 1];
}

assert.equal(eightWaySteps([[0, 1], [1, 0]]), 1);
assert.equal(eightWaySteps([[0, 0, 0], [1, 1, 0], [1, 1, 0]]), 3);
assert.equal(eightWaySteps([[0]]), 0); // additional test
assert.equal(eightWaySteps([[0, 1], [1, 1]]), -1);
console.log('Solution 28: all tests passed');
```

**Approach:** Only the neighbour list changes: the eight offsets come from two small loops that skip `(0, 0)`. Everything else (marking on discovery, bounds first) is the usual grid BFS.

**Dry run:** `[[0, 0, 0], [1, 1, 0], [1, 1, 0]]`.

| Step | cell taken | newly marked |
|---|---|---|
| 1 | (0,0) | (0,1) at 1 (diagonal (1,1) is a wall) |
| 2 | (0,1) | (0,2) at 2, (1,2) at 2 |
| 3 | (0,2) | none new |
| 4 | (1,2) | (2,2) at 3 |

The goal (2,2) is first marked at 3, so the function returns 3. (The diagonal from (0,0) to (1,1) is blocked by a wall.)

**Time complexity:** O(R * C * 8), so O(R * C).

**Space complexity:** O(R * C) auxiliary.

**Edge cases:** Blocked start or goal gives -1; a single free cell gives 0.

**Additional test:** `[[0]]` returns `0` (also asserted above).

### Solution 29: Rumour Spread Time

```js
const assert = require('node:assert/strict');

function rumourTime(graph, sources) {
  const hours = new Array(graph.length).fill(-1);
  const queue = [];
  for (const source of sources) {
    if (hours[source] === -1) {
      hours[source] = 0;
      queue.push(source);
    }
  }
  let head = 0;
  let latest = 0;
  while (head < queue.length) {
    const person = queue[head];
    head += 1;
    latest = hours[person];
    for (const friend of graph[person]) {
      if (hours[friend] === -1) {
        hours[friend] = hours[person] + 1;
        queue.push(friend);
      }
    }
  }
  return queue.length === graph.length ? latest : -1;
}

const chain = [[1], [0, 2], [1, 3], [2]];
assert.equal(rumourTime(chain, [0]), 3);
assert.equal(rumourTime(chain, [0, 3]), 1);
assert.equal(rumourTime([[1], [0], []], [0]), -1); // additional test: person 2 is cut off
assert.equal(rumourTime([[]], [0]), 0);
console.log('Solution 29: all tests passed');
```

**Approach:** All sources enter the queue at hour 0, so the rings spread from every source together. The last person taken has the largest distance, which is the time everyone knows. If fewer people were queued than exist, someone is cut off and the answer is -1.

**Dry run:** `chain`, sources `[0, 3]`.

| Step | person | hours set |
|---|---|---|
| start | | h[0] = 0, h[3] = 0 |
| 1 | 0 | h[1] = 1 |
| 2 | 3 | h[2] = 1 |
| 3, 4 | 1, 2 | none new; latest = 1 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** Duplicate sources are queued once; everybody a source gives 0.

**Additional test:** A cut-off person returns `-1` (also asserted above).

### Solution 30: Nearest Exit From the Entrance

```js
const assert = require('node:assert/strict');

function nearestExit(maze, entrance) {
  const rows = maze.length;
  const cols = maze[0].length;
  const steps = maze.map((line) => new Array(cols).fill(-1));
  steps[entrance[0]][entrance[1]] = 0;
  const queue = [entrance];
  const offsets = [[-1, 0], [0, 1], [1, 0], [0, -1]];
  for (let head = 0; head < queue.length; head += 1) {
    const [row, col] = queue[head];
    for (const [dRow, dCol] of offsets) {
      const r = row + dRow;
      const c = col + dCol;
      if (r >= 0 && r < rows && c >= 0 && c < cols && maze[r][c] === '.' && steps[r][c] === -1) {
        steps[r][c] = steps[row][col] + 1;
        if (r === 0 || r === rows - 1 || c === 0 || c === cols - 1) {
          return steps[r][c]; // a border cell reached for the first time (never the entrance)
        }
        queue.push([r, c]);
      }
    }
  }
  return -1;
}

assert.equal(nearestExit(['+.+', '...', '+.+'], [1, 1]), 1);
assert.equal(nearestExit(['.+'], [0, 0]), -1);
assert.equal(nearestExit(['+++.', '+...', '++++'], [1, 1]), 2); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** The entrance is marked before the search, so it is never "discovered" and cannot be returned as an exit. Every newly discovered open cell is tested against the four borders; the first one found is nearest because discovery order follows distance.

**Dry run:** `['+.+', '...', '+.+']`, entrance `[1, 1]`.

| Step | cell taken | discovers | border? |
|---|---|---|---|
| 1 | (1,1) | (0,1) at 1 | yes: return 1 |

**Time complexity:** O(R * C).

**Space complexity:** O(R * C) auxiliary.

**Edge cases:** An entrance on the border does not count; a sealed maze returns -1.

**Additional test:** Entrance `[1, 1]` in a maze whose exit is two steps away returns `2` (also asserted above).

### Solution 31: Tasks Blocked by a Cycle

```js
const assert = require('node:assert/strict');

function blockedTasks(count, rules) {
  const waiting = new Array(count).fill(0);
  const unlocks = Array.from({ length: count }, () => []);
  for (const [before, after] of rules) {
    unlocks[before].push(after);
    waiting[after] += 1;
  }
  const queue = [];
  for (let task = 0; task < count; task += 1) {
    if (waiting[task] === 0) {
      queue.push(task);
    }
  }
  for (let head = 0; head < queue.length; head += 1) {
    for (const next of unlocks[queue[head]]) {
      waiting[next] -= 1;
      if (waiting[next] === 0) {
        queue.push(next);
      }
    }
  }
  const blocked = [];
  for (let task = 0; task < count; task += 1) {
    if (waiting[task] > 0) {
      blocked.push(task); // never reached zero
    }
  }
  return blocked;
}

assert.deepEqual(blockedTasks(4, [[0, 1], [1, 2], [2, 1], [2, 3]]), [1, 2, 3]);
assert.deepEqual(blockedTasks(3, [[0, 1]]), []);
assert.deepEqual(blockedTasks(2, [[0, 1], [1, 0]]), [0, 1]); // additional test: everything blocked
console.log('Solution 31: all tests passed');
```

**Approach:** Kahn's algorithm frees a task only when all of its prerequisites are done. Tasks in a cycle, or depending on one, keep a positive waiting count forever. After the queue empties, those counts identify exactly the blocked tasks.

**Dry run:** `blockedTasks(4, [[0, 1], [1, 2], [2, 1], [2, 3]])`, waiting `[0, 2, 1, 1]`.

| Step | task taken | waiting after |
|---|---|---|
| start | | 0, 2, 1, 1 (queue: 0) |
| 1 | 0 | 0, 1, 1, 1 |
| end | queue empty | tasks 1, 2, 3 still above 0 |

**Time complexity:** O(V + E).

**Space complexity:** O(V + E) auxiliary.

**Edge cases:** No cycle returns `[]`; a task after a cycle is also blocked.

**Additional test:** Two mutually waiting tasks return `[0, 1]` (also asserted above).

### Solution 32: Possible Bipartition From Pairs

```js
const assert = require('node:assert/strict');

function canSeparate(n, dislikes) {
  const rivals = Array.from({ length: n + 1 }, () => []); // index 0 is unused
  for (const [a, b] of dislikes) {
    rivals[a].push(b);
    rivals[b].push(a);
  }
  const group = new Array(n + 1).fill(-1);
  for (let source = 1; source <= n; source += 1) {
    if (group[source] !== -1) {
      continue;
    }
    group[source] = 0;
    const queue = [source];
    for (let head = 0; head < queue.length; head += 1) {
      const person = queue[head];
      for (const rival of rivals[person]) {
        if (group[rival] === -1) {
          group[rival] = 1 - group[person];
          queue.push(rival);
        } else if (group[rival] === group[person]) {
          return false;
        }
      }
    }
  }
  return true;
}

assert.equal(canSeparate(4, [[1, 2], [1, 3], [2, 4]]), true);
assert.equal(canSeparate(3, [[1, 2], [1, 3], [2, 3]]), false);
assert.equal(canSeparate(5, []), true); // additional test: no dislikes
assert.equal(canSeparate(5, [[1, 2], [3, 4], [4, 5], [3, 5]]), false);
console.log('Solution 32: all tests passed');
```

**Approach:** Build neighbour lists (sized `n + 1` so person numbers index directly), then two-colour each piece with BFS. A rival with the same group as the person closes an odd cycle, so the answer is `false`.

**Dry run:** `canSeparate(4, [[1, 2], [1, 3], [2, 4]])`.

| Step | person | rivals | groups assigned |
|---|---|---|---|
| start | 1 | 2, 3 | 1: 0 |
| 1 | 1 | 2, 3 | 2: 1, 3: 1 |
| 2 | 2 | 1, 4 | 4: 0 |
| 3, 4 | 3, 4 | seen, no clash | true |

**Time complexity:** O(n + d), `d` the number of dislike pairs.

**Space complexity:** O(n + d) auxiliary.

**Edge cases:** No pairs is `true`; a trouble spot in a later piece still returns `false`.

**Additional test:** `canSeparate(5, [])` is `true` (also asserted above).

### Solution 33: Is It a Tree

```js
const assert = require('node:assert/strict');

function isTreeGraph(n, edges) {
  if (edges.length !== n - 1) {
    return false; // too few edges cannot connect, too many must contain a cycle
  }
  const neighbours = Array.from({ length: n }, () => []);
  for (const [a, b] of edges) {
    neighbours[a].push(b);
    neighbours[b].push(a);
  }
  const seen = new Array(n).fill(false);
  seen[0] = true;
  const queue = [0];
  for (let head = 0; head < queue.length; head += 1) {
    for (const next of neighbours[queue[head]]) {
      if (!seen[next]) {
        seen[next] = true;
        queue.push(next);
      }
    }
  }
  return queue.length === n;
}

assert.equal(isTreeGraph(4, [[0, 1], [1, 2], [2, 3]]), true);
assert.equal(isTreeGraph(4, [[0, 1], [1, 2], [2, 0]]), false);
assert.equal(isTreeGraph(1, []), true); // additional test: one vertex
assert.equal(isTreeGraph(4, [[0, 1], [2, 3]]), false);
console.log('Solution 33: all tests passed');
```

**Approach:** A tree on `n` vertices has exactly `n - 1` edges and is connected. With the right edge count, connectivity alone rules out cycles (a cycle would waste an edge and leave some vertex cut off). So: check the count, then one BFS must reach all `n` vertices.

**Dry run:** `isTreeGraph(4, [[0, 1], [1, 2], [2, 0]])`.

| Step | check | result |
|---|---|---|
| 1 | edges.length is 3, n - 1 is 3 | passes |
| 2 | BFS from 0 | reaches 0, 1, 2 |
| 3 | queue.length 3 vs n 4 | false |

**Time complexity:** O(n + e).

**Space complexity:** O(n + e) auxiliary.

**Edge cases:** One vertex with no edges is a tree; a wrong edge count returns false at once.

**Additional test:** `isTreeGraph(1, [])` is `true` (also asserted above).

### Solution 34: Clone a Network

```js
const assert = require('node:assert/strict');

function cloneNetwork(start) {
  if (start === null) {
    return null;
  }
  const copyOf = new Map([[start, { id: start.id, neighbours: [] }]]);
  const queue = [start];
  for (let head = 0; head < queue.length; head += 1) {
    const original = queue[head];
    for (const neighbour of original.neighbours) {
      if (!copyOf.has(neighbour)) {
        copyOf.set(neighbour, { id: neighbour.id, neighbours: [] });
        queue.push(neighbour);
      }
      copyOf.get(original).neighbours.push(copyOf.get(neighbour));
    }
  }
  return copyOf.get(start);
}

const one = { id: 1, neighbours: [] };
const two = { id: 2, neighbours: [] };
const three = { id: 3, neighbours: [] };
one.neighbours.push(two, three);
two.neighbours.push(one, three);
three.neighbours.push(one, two);

const copy = cloneNetwork(one);
assert.equal(copy.id, 1);
assert.deepEqual(copy.neighbours.map((node) => node.id), [2, 3]);
assert.notEqual(copy, one);
assert.notEqual(copy.neighbours[0], two);
assert.equal(copy.neighbours[0].neighbours[0], copy); // links point back to the copy
assert.equal(cloneNetwork(null), null);
console.log('Solution 34: all tests passed');
```

**Approach:** The `Map` from original to copy is both the visited record and the lookup. A copy is created the first time a node is met; every link read from an original is added to the copy as a link to the neighbour's copy. Nodes are queued once, but each link is copied once per direction.

**Dry run:** triangle 1, 2, 3 from node 1.

| Step | original taken | copies created | links added to its copy |
|---|---|---|---|
| start | | copy 1 | |
| 1 | 1 | copy 2, copy 3 | 1 to 2, 1 to 3 |
| 2 | 2 | none | 2 to 1, 2 to 3 |
| 3 | 3 | none | 3 to 1, 3 to 2 |

**Time complexity:** O(V + E).

**Space complexity:** O(V + E) for the new network (O(V) auxiliary for the `Map` and queue).

**Edge cases:** `null` returns `null`; a single node with no links is copied alone.

**Additional test:** The assertions check that the copy shares no object with the original and that links point back to copies.

### Solution 35: Waves of Courses

```js
const assert = require('node:assert/strict');

function minWaves(count, prerequisites) {
  const waiting = new Array(count).fill(0);
  const unlocks = Array.from({ length: count }, () => []);
  for (const [before, after] of prerequisites) {
    unlocks[before].push(after);
    waiting[after] += 1;
  }
  let current = [];
  for (let course = 0; course < count; course += 1) {
    if (waiting[course] === 0) {
      current.push(course);
    }
  }
  let waves = 0;
  let taken = 0;
  while (current.length > 0) {
    waves += 1;
    taken += current.length;
    const nextWave = [];
    for (const course of current) {
      for (const next of unlocks[course]) {
        waiting[next] -= 1;
        if (waiting[next] === 0) {
          nextWave.push(next);
        }
      }
    }
    current = nextWave;
  }
  return taken === count ? waves : -1;
}

assert.equal(minWaves(3, [[0, 2], [1, 2]]), 2);
assert.equal(minWaves(3, [[0, 1], [1, 2]]), 3);
assert.equal(minWaves(2, [[0, 1], [1, 0]]), -1);
assert.equal(minWaves(3, []), 1); // additional test: no rules
console.log('Solution 35: all tests passed');
```

**Approach:** Each wave is one level of Kahn's queue: the courses whose prerequisites are all in earlier waves. The number of waves is the length of the longest chain of prerequisites. If fewer than `count` courses were ever taken, a cycle blocks the rest.

**Dry run:** `minWaves(3, [[0, 2], [1, 2]])`, waiting `[0, 0, 2]`.

| Wave | current | taken so far | next wave |
|---|---|---|---|
| 1 | 0, 1 | 2 | 2 (count reached 0 after both) |
| 2 | 2 | 3 | none |

**Time complexity:** O(V + E).

**Space complexity:** O(V + E) auxiliary.

**Edge cases:** No rules gives 1; a cycle gives -1.

**Additional test:** `minWaves(3, [])` is `1` (also asserted above).

### Solution 36: Count Shortest Routes

```js
const assert = require('node:assert/strict');

function countShortestRoutes(graph, from, to) {
  const distance = new Array(graph.length).fill(-1);
  const ways = new Array(graph.length).fill(0);
  distance[from] = 0;
  ways[from] = 1;
  const queue = [from];
  for (let head = 0; head < queue.length; head += 1) {
    const vertex = queue[head];
    for (const next of graph[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1;
        queue.push(next);
      }
      if (distance[next] === distance[vertex] + 1) {
        ways[next] += ways[vertex]; // another shortest way in
      }
    }
  }
  return ways[to];
}

const diamond = [[1, 2], [0, 3], [0, 3], [1, 2]];
assert.equal(countShortestRoutes(diamond, 0, 3), 2);
assert.equal(countShortestRoutes([[1], [0], []], 0, 2), 0);
assert.equal(countShortestRoutes(diamond, 0, 0), 1); // additional test: same vertex
assert.equal(countShortestRoutes([[1, 2, 3], [0, 4], [0, 4], [0, 4], [1, 2, 3]], 0, 4), 3);
console.log('Solution 36: all tests passed');
```

**Approach:** Every shortest route to `next` arrives through a neighbour exactly one level closer. All such neighbours are taken before `next` is, so when a vertex is taken its `ways` count is final. Adding `ways[vertex]` to `ways[next]` whenever the distances differ by exactly one sums the routes.

**Dry run:** `diamond`, from 0.

| Step | vertex | neighbour | ways after |
|---|---|---|---|
| 1 | 0 | 1 | w[1] = 1 |
| 1 | 0 | 2 | w[2] = 1 |
| 2 | 1 | 3 | w[3] = 1 |
| 3 | 2 | 3 | w[3] = 2 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** Unreachable `to` has 0 ways; `from === to` has 1.

**Additional test:** `countShortestRoutes(diamond, 0, 0)` is `1` (also asserted above).

### Solution 37: Gene Mutation Steps

```js
const assert = require('node:assert/strict');

function minMutations(start, end, bank) {
  const allowed = new Set(bank);
  const mutations = new Map([[start, 0]]);
  const queue = [start];
  for (let head = 0; head < queue.length; head += 1) {
    const gene = queue[head];
    if (gene === end) {
      return mutations.get(gene);
    }
    for (let position = 0; position < gene.length; position += 1) {
      for (const letter of ['A', 'C', 'G', 'T']) {
        const next = gene.slice(0, position) + letter + gene.slice(position + 1);
        if (allowed.has(next) && !mutations.has(next)) {
          mutations.set(next, mutations.get(gene) + 1);
          queue.push(next);
        }
      }
    }
  }
  return -1;
}

assert.equal(minMutations('AACCGGTT', 'AACCGGTA', ['AACCGGTA']), 1);
assert.equal(minMutations('AACCGGTT', 'AACCGGTA', []), -1);
assert.equal(minMutations('AACCGGTT', 'AAACGGTA', ['AACCGGTA', 'AACCGCTA', 'AAACGGTA']), 2);
assert.equal(minMutations('AC', 'AC', []), 0); // additional test: already there
console.log('Solution 37: all tests passed');
```

**Approach:** The graph is implicit: a gene's neighbours are the genes one letter away that are in the bank. They are generated by replacing each position with each letter. The bank `Set` is the list of legal states and the `Map` is the visited record, so each gene is queued at most once.

**Dry run:** `minMutations('AACCGGTT', 'AAACGGTA', ['AACCGGTA', 'AACCGCTA', 'AAACGGTA'])`.

| Step | gene taken | legal neighbours marked | mutations |
|---|---|---|---|
| 1 | AACCGGTT | AACCGGTA | 1 |
| 2 | AACCGGTA | AACCGCTA, AAACGGTA | 2, 2 |
| 3 | AACCGCTA | none new | |
| 4 | AAACGGTA | it is `end`: return 2 | |

**Time complexity:** O(B * L * 4) for `B` bank words of length `L`, plus string building O(L) each: O(B * L^2).

**Space complexity:** O(B * L) auxiliary.

**Edge cases:** `start === end` returns 0 (even with an empty bank); an `end` outside the bank can never be produced, so -1.

**Additional test:** `minMutations('AC', 'AC', [])` is `0` (also asserted above).

### Solution 38: Word Ladder Length

```js
const assert = require('node:assert/strict');

function ladderLength(beginWord, endWord, words) {
  const buckets = new Map(); // pattern like 'h*t' -> words that fit it
  for (const word of words) {
    for (let position = 0; position < word.length; position += 1) {
      const pattern = word.slice(0, position) + '*' + word.slice(position + 1);
      if (!buckets.has(pattern)) {
        buckets.set(pattern, []);
      }
      buckets.get(pattern).push(word);
    }
  }
  const length = new Map([[beginWord, 1]]);
  const queue = [beginWord];
  for (let head = 0; head < queue.length; head += 1) {
    const word = queue[head];
    if (word === endWord) {
      return length.get(word);
    }
    for (let position = 0; position < word.length; position += 1) {
      const pattern = word.slice(0, position) + '*' + word.slice(position + 1);
      for (const next of buckets.get(pattern) || []) {
        if (!length.has(next)) {
          length.set(next, length.get(word) + 1);
          queue.push(next);
        }
      }
    }
  }
  return 0;
}

const list = ['hot', 'dot', 'dog', 'lot', 'log', 'cog'];
assert.equal(ladderLength('hit', 'cog', list), 5);
assert.equal(ladderLength('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log']), 0);
assert.equal(ladderLength('hit', 'hit', []), 1); // additional test: same word
console.log('Solution 38: all tests passed');
```

**Approach:** Two words differ by one letter exactly when they share a pattern with one letter replaced by `*`. The buckets give a word's neighbours directly instead of comparing it with every other word (which costs O(W) per word). The BFS then counts words in the ladder, starting from 1 for `beginWord`.

**Dry run:** `list`, from `'hit'`.

| Step | word taken | patterns used | newly marked (length) |
|---|---|---|---|
| 1 | hit | h*t, *it, hi* | hot (2), found in bucket `h*t` |
| 2 | hot | *ot, h*t, ho* | dot (3), lot (3) |
| 3 | dot, lot | d*t, do*, ... | dog (4), log (4) |
| 4 | dog, log | *og, d*g, ... | cog (5) |

**Time complexity:** O(W * L^2) for `W` words of length `L`: building patterns costs O(L) each.

**Space complexity:** O(W * L^2) for the buckets.

**Edge cases:** A missing `endWord` returns 0; `beginWord === endWord` returns 1.

**Additional test:** `ladderLength('hit', 'hit', [])` is `1` (also asserted above).

### Solution 39: Minimum Moves to Open the Lock

```js
const assert = require('node:assert/strict');

function openLockMoves(deadends, target) {
  const blocked = new Set(deadends);
  if (blocked.has('0000')) {
    return -1;
  }
  const seen = new Set(['0000']);
  let current = ['0000'];
  let moves = 0;
  while (current.length > 0) {
    const nextLevel = [];
    for (const state of current) {
      if (state === target) {
        return moves;
      }
      for (let wheel = 0; wheel < 4; wheel += 1) {
        for (const change of [1, 9]) { // +1 and -1 (as +9) modulo 10
          const digit = (Number(state[wheel]) + change) % 10;
          const next = state.slice(0, wheel) + digit + state.slice(wheel + 1);
          if (!seen.has(next) && !blocked.has(next)) {
            seen.add(next);
            nextLevel.push(next);
          }
        }
      }
    }
    current = nextLevel;
    moves += 1;
  }
  return -1;
}

assert.equal(openLockMoves([], '0202'), 4);
assert.equal(openLockMoves(['0001', '0009', '0010', '0090', '0100', '0900', '1000', '9000'], '8888'), -1);
assert.equal(openLockMoves(['8888'], '0009'), 1);
assert.equal(openLockMoves(['0000'], '0000'), -1); // additional test: jammed from the start
console.log('Solution 39: all tests passed');
```

**Approach:** A state is a four-digit string with eight neighbours (each wheel up or down). Dead ends are never queued. Processing one level per loop pass counts the moves, and the first level that contains `target` gives the fewest.

**Dry run:** `openLockMoves([], '0202')`.

| Level | states reached (examples) | contains target? |
|---|---|---|
| 0 | 0000 | no |
| 1 | 1000, 9000, 0100, ... (8 states) | no |
| 2 | 0200 (from 0100), 0020 ... | no |
| 3 | 0201, 0210 ... | no |
| 4 | includes 0202 | yes: return 4 |

**Time complexity:** O(10^4 * 8), a fixed number of states.

**Space complexity:** O(10^4) auxiliary.

**Edge cases:** A dead-end start returns -1 (even for the target `'0000'`); a start equal to the target returns 0.

**Additional test:** A jammed start returns `-1` (also asserted above).

### Solution 40: Water Jugs Steps

```js
const assert = require('node:assert/strict');

function jugSteps(capA, capB, goal) {
  const steps = new Map([['0,0', 0]]);
  const queue = [[0, 0]];
  for (let head = 0; head < queue.length; head += 1) {
    const [a, b] = queue[head];
    const taken = steps.get(a + ',' + b);
    if (a === goal || b === goal) {
      return taken;
    }
    const pourAB = Math.min(a, capB - b); // litres that move from A to B
    const pourBA = Math.min(b, capA - a);
    const options = [
      [capA, b], [a, capB], [0, b], [a, 0],
      [a - pourAB, b + pourAB], [a + pourBA, b - pourBA],
    ];
    for (const [nextA, nextB] of options) {
      const key = nextA + ',' + nextB;
      if (!steps.has(key)) {
        steps.set(key, taken + 1);
        queue.push([nextA, nextB]);
      }
    }
  }
  return -1;
}

assert.equal(jugSteps(3, 5, 4), 6);
assert.equal(jugSteps(2, 6, 5), -1);
assert.equal(jugSteps(3, 5, 0), 0); // additional test: both jugs are already empty
assert.equal(jugSteps(4, 4, 4), 1);
console.log('Solution 40: all tests passed');
```

**Approach:** The pair `(a, b)` is the state; each state has six neighbours: fill A, fill B, empty A, empty B and two pours. Pouring moves `min(giver, room in receiver)` litres. The `Map` keyed by `'a,b'` records visited pairs and their step counts. At most `(capA + 1) * (capB + 1)` states exist.

**Dry run:** `jugSteps(3, 5, 4)` (one shortest path).

| Step | (a, b) | action |
|---|---|---|
| 0 | (0, 0) | start |
| 1 | (0, 5) | fill B |
| 2 | (3, 2) | pour B into A |
| 3 | (0, 2) | empty A |
| 4 | (2, 0) | pour B into A |
| 5 | (2, 5) | fill B |
| 6 | (3, 4) | pour B into A: B holds 4 |

**Time complexity:** O(capA * capB).

**Space complexity:** O(capA * capB) auxiliary.

**Edge cases:** Goal 0 is true at the start; goals that are not multiples of the common divisor (or too big) return -1.

**Additional test:** `jugSteps(3, 5, 0)` is `0` (also asserted above).

### Solution 41: Sliding Puzzle

```js
const assert = require('node:assert/strict');

function slidingPuzzle(board) {
  const neighbours = [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]]; // positions touching each position
  const start = board[0].join('') + board[1].join('');
  const goal = '123450';
  const moves = new Map([[start, 0]]);
  const queue = [start];
  for (let head = 0; head < queue.length; head += 1) {
    const state = queue[head];
    if (state === goal) {
      return moves.get(state);
    }
    const blank = state.indexOf('0');
    for (const other of neighbours[blank]) {
      const tiles = state.split('');
      tiles[blank] = tiles[other]; // slide the tile into the blank
      tiles[other] = '0';
      const next = tiles.join('');
      if (!moves.has(next)) {
        moves.set(next, moves.get(state) + 1);
        queue.push(next);
      }
    }
  }
  return -1;
}

assert.equal(slidingPuzzle([[1, 2, 3], [4, 0, 5]]), 1);
assert.equal(slidingPuzzle([[1, 2, 3], [5, 4, 0]]), -1);
assert.equal(slidingPuzzle([[4, 1, 2], [5, 0, 3]]), 5);
assert.equal(slidingPuzzle([[1, 2, 3], [4, 5, 0]]), 0); // additional test: already solved
console.log('Solution 41: all tests passed');
```

**Approach:** A board is a six-character string, so it works as a `Map` key. The blank can swap only with the positions that touch it, listed in a fixed table. The `Map` records visited boards and their move counts; only 720 boards exist, so the search is tiny. If the goal is never taken, the board is unsolvable.

**Dry run:** `[[1, 2, 3], [4, 0, 5]]`, string `'123405'`.

| Step | state taken | blank at | neighbours swapped |
|---|---|---|---|
| 1 | 123405 | 4 | 103425, 123045, 123450 (positions 1, 3, 5), all queued at 1 move |
| 2 | 103425 | 1 | its new neighbours join at 2 moves |
| 3 | 123045, then 123450 | | 123450 equals the goal: return 1 |

**Time complexity:** O(S * k) for `S = 720` states and at most 3 neighbours, a constant.

**Space complexity:** O(S) auxiliary.

**Edge cases:** A solved board returns 0; half of all arrangements are unsolvable, giving -1.

**Additional test:** The solved board returns `0` (also asserted above).

### Solution 42: Dice Game Fewest Rolls

```js
const assert = require('node:assert/strict');

function fewestRolls(size, jumps) {
  const seen = new Array(size + 1).fill(false);
  seen[1] = true;
  let current = [1];
  let rolls = 0;
  while (current.length > 0) {
    const nextLevel = [];
    for (const square of current) {
      if (square === size) {
        return rolls;
      }
      for (let roll = 1; roll <= 6; roll += 1) {
        let landing = square + roll;
        if (landing > size) {
          continue; // not allowed to pass the end
        }
        if (jumps[landing] !== undefined) {
          landing = jumps[landing]; // ladder or snake, followed once
        }
        if (!seen[landing]) {
          seen[landing] = true;
          nextLevel.push(landing);
        }
      }
    }
    current = nextLevel;
    rolls += 1;
  }
  return -1;
}

assert.equal(fewestRolls(10, {}), 2);
assert.equal(fewestRolls(3, { 2: 1, 3: 1 }), -1);
assert.equal(fewestRolls(10, { 2: 10 }), 1); // additional test: a ladder to the end
assert.equal(fewestRolls(2, {}), 1);
console.log('Solution 42: all tests passed');
```

**Approach:** The vertices are squares and each has up to six edges, one per roll; a jump just replaces the landing square. Processing one level per loop pass counts rolls. Marking squares when queued stops the search from cycling around a snake.

**Dry run:** `fewestRolls(3, { 2: 1, 3: 1 })`.

| Level | squares | action |
|---|---|---|
| 0 | 1 | roll 1 lands on 2 and jumps to 1 (already seen); roll 2 lands on 3 and jumps to 1 |
| 1 | (none) | nothing new, the queue empties |

The loop ends and the function returns -1.

**Time complexity:** O(size * 6).

**Space complexity:** O(size) auxiliary.

**Edge cases:** A trapping snake can make winning impossible; `size` of 2 needs one roll.

**Additional test:** A ladder from 2 to 10 gives `1` (also asserted above).

### Solution 43: One Wall You May Break

```js
const assert = require('node:assert/strict');

function stepsBreakingOne(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const offsets = [[-1, 0], [0, 1], [1, 0], [0, -1]];
  const seen = new Set(['0,0,0']);
  let current = [[0, 0, 0]];
  let steps = 0;
  while (current.length > 0) {
    const nextLevel = [];
    for (const [row, col, used] of current) {
      if (row === rows - 1 && col === cols - 1) {
        return steps;
      }
      for (const [dRow, dCol] of offsets) {
        const r = row + dRow;
        const c = col + dCol;
        if (r < 0 || r >= rows || c < 0 || c >= cols) {
          continue;
        }
        const nextUsed = used + grid[r][c]; // a wall uses the one break
        const key = r + ',' + c + ',' + nextUsed;
        if (nextUsed <= 1 && !seen.has(key)) {
          seen.add(key);
          nextLevel.push([r, c, nextUsed]);
        }
      }
    }
    current = nextLevel;
    steps += 1;
  }
  return -1;
}

assert.equal(stepsBreakingOne([[0, 1], [1, 0]]), 2);
assert.equal(stepsBreakingOne([[0, 1, 1], [1, 1, 1], [1, 1, 0]]), -1);
assert.equal(stepsBreakingOne([[0, 0, 0], [1, 1, 1], [0, 0, 0]]), 4);
assert.equal(stepsBreakingOne([[0]]), 0); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** A vertex is `(row, col, used)`. Standing on a cell with the break still available differs from standing there with it spent, so both are tracked separately in the visited `Set`. Stepping into a wall adds 1 to `used`; states with `used > 1` are never created.

**Dry run:** `[[0, 1], [1, 0]]`.

| Step | states in the level |
|---|---|
| 0 | (0,0,0) |
| 1 | (0,1,1) breaking the wall, (1,0,1) breaking the wall |
| 2 | (1,1,1) from either: it is the goal, return 2 |

**Time complexity:** O(R * C * 2 * 4).

**Space complexity:** O(R * C * 2) auxiliary.

**Edge cases:** A one-cell grid returns 0; a goal behind several walls returns -1.

**Additional test:** `[[0]]` returns `0` (also asserted above).

### Solution 44: Longest Path in a Tree

```js
const assert = require('node:assert/strict');

function treeDiameter(edges) {
  const n = edges.length + 1;
  const neighbours = Array.from({ length: n }, () => []);
  for (const [a, b] of edges) {
    neighbours[a].push(b);
    neighbours[b].push(a);
  }
  function farthestFrom(source) {
    const distance = new Array(n).fill(-1);
    distance[source] = 0;
    const queue = [source];
    let last = source;
    for (let head = 0; head < queue.length; head += 1) {
      last = queue[head]; // the last vertex taken is the farthest
      for (const next of neighbours[last]) {
        if (distance[next] === -1) {
          distance[next] = distance[last] + 1;
          queue.push(next);
        }
      }
    }
    return { vertex: last, distance: distance[last] };
  }
  const oneEnd = farthestFrom(0);
  return farthestFrom(oneEnd.vertex).distance;
}

assert.equal(treeDiameter([[0, 1], [0, 2], [0, 3]]), 2);
assert.equal(treeDiameter([[0, 1], [1, 2], [2, 3], [3, 4]]), 4);
assert.equal(treeDiameter([]), 0); // additional test: one vertex
assert.equal(treeDiameter([[0, 1], [1, 2], [1, 3], [3, 4]]), 3);
console.log('Solution 44: all tests passed');
```

**Approach:** In a tree, the vertex farthest from any start is an end of some longest path. So search from vertex 0 to find that end, then search again from it; the farthest distance found is the diameter. The last vertex taken from a BFS queue is a farthest one.

**Dry run:** `[[0, 1], [1, 2], [1, 3], [3, 4]]`.

| Search | from | farthest vertex | its distance |
|---|---|---|---|
| 1 | 0 | 4 (0, 1, 3, 4) | 3 |
| 2 | 4 | 0 or 2 | 3 |

The diameter is 3.

**Time complexity:** O(n), two searches over `n - 1` edges.

**Space complexity:** O(n) auxiliary.

**Edge cases:** No edges gives 0; the first farthest vertex is not always an end of the unique longest path, but it is always an end of some longest path.

**Additional test:** The five-vertex tree returns `3` (also asserted above).

### Solution 45: Shortest Cycle

```js
const assert = require('node:assert/strict');

function shortestCycle(n, edges) {
  const neighbours = Array.from({ length: n }, () => []);
  for (const [a, b] of edges) {
    neighbours[a].push(b);
    neighbours[b].push(a);
  }
  let best = Infinity;
  for (let source = 0; source < n; source += 1) {
    const distance = new Array(n).fill(-1);
    const parent = new Array(n).fill(-1);
    distance[source] = 0;
    const queue = [source];
    for (let head = 0; head < queue.length; head += 1) {
      const vertex = queue[head];
      for (const next of neighbours[vertex]) {
        if (distance[next] === -1) {
          distance[next] = distance[vertex] + 1;
          parent[next] = vertex;
          queue.push(next);
        } else if (next !== parent[vertex]) {
          best = Math.min(best, distance[vertex] + distance[next] + 1); // an edge that closes a loop
        }
      }
    }
  }
  return best === Infinity ? -1 : best;
}

assert.equal(shortestCycle(4, [[0, 1], [1, 2], [2, 3], [3, 0]]), 4);
assert.equal(shortestCycle(3, [[0, 1], [1, 2]]), -1);
assert.equal(shortestCycle(5, [[0, 1], [1, 2], [2, 3], [3, 0], [0, 4], [4, 2]]), 4);
assert.equal(shortestCycle(3, [[0, 1], [1, 2], [2, 0]]), 3); // additional test: triangle
console.log('Solution 45: all tests passed');
```

**Approach:** From a source, BFS builds a shortest-path tree. Any edge between two discovered vertices that is not the tree edge to the parent closes a loop of length `distance[v] + distance[w] + 1`. This number can overestimate for one source, but for a source on the shortest cycle it is exact, and the minimum over all sources is the answer.

**Dry run:** the square `[[0,1],[1,2],[2,3],[3,0]]`, source 0.

| Step | vertex | neighbour | event |
|---|---|---|---|
| 1 | 0 | 1, 3 | discovered at 1 |
| 2 | 1 | 2 | discovered at 2 |
| 3 | 3 | 2 | already seen, not the parent of 3: candidate 1 + 2 + 1 = 4 |

**Time complexity:** O(V * (V + E)).

**Space complexity:** O(V + E) auxiliary.

**Edge cases:** A tree or forest returns -1; the parent edge is skipped so it is not mistaken for a cycle.

**Additional test:** A triangle returns `3` (also asserted above).

### Solution 46: Peel the Leaves

```js
const assert = require('node:assert/strict');

function centreVertices(n, edges) {
  if (n <= 2) {
    return Array.from({ length: n }, (unused, index) => index);
  }
  const neighbours = Array.from({ length: n }, () => []);
  for (const [a, b] of edges) {
    neighbours[a].push(b);
    neighbours[b].push(a);
  }
  const degree = neighbours.map((list) => list.length);
  let leaves = [];
  for (let vertex = 0; vertex < n; vertex += 1) {
    if (degree[vertex] === 1) {
      leaves.push(vertex);
    }
  }
  let remaining = n;
  while (remaining > 2) {
    remaining -= leaves.length; // peel the whole layer
    const nextLeaves = [];
    for (const leaf of leaves) {
      for (const next of neighbours[leaf]) {
        degree[next] -= 1;
        if (degree[next] === 1) {
          nextLeaves.push(next);
        }
      }
    }
    leaves = nextLeaves;
  }
  return leaves.sort((a, b) => a - b);
}

assert.deepEqual(centreVertices(4, [[1, 0], [1, 2], [1, 3]]), [1]);
assert.deepEqual(centreVertices(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]]), [3, 4]);
assert.deepEqual(centreVertices(1, []), [0]); // additional test
assert.deepEqual(centreVertices(5, [[0, 1], [1, 2], [2, 3], [3, 4]]), [2]);
console.log('Solution 46: all tests passed');
```

**Approach:** Peeling leaves shrinks a tree from the outside while keeping its middle. Like Kahn's algorithm, it works in layers: remove every current leaf, lower the neighbours' degrees, and a neighbour whose degree drops to 1 becomes a leaf of the next layer. When at most two vertices remain, they are the centre. The last layer that was not removed is the answer.

**Dry run:** `centreVertices(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]])`.

| Round | leaves | remaining after | next leaves |
|---|---|---|---|
| start | 0, 1, 2, 5 | 6 | |
| 1 | peel 0, 1, 2, 5 | 2 | 3's degree 4 to 1 (leaf), 4's degree 2 to 1 (leaf): 3, 4 |
| end | `remaining` is 2 | | answer [3, 4] |

**Time complexity:** O(n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** `n` of 1 or 2 returns all vertices.

**Additional test:** `centreVertices(1, [])` is `[0]` (also asserted above).

### Solution 47: Fewest Bus Rides

```js
const assert = require('node:assert/strict');

function fewestBuses(routes, source, target) {
  if (source === target) {
    return 0;
  }
  const busesAt = new Map(); // stop -> buses that serve it
  routes.forEach((stops, bus) => {
    for (const stop of stops) {
      if (!busesAt.has(stop)) {
        busesAt.set(stop, []);
      }
      busesAt.get(stop).push(bus);
    }
  });
  const rides = new Map();
  const queue = [];
  for (const bus of busesAt.get(source) || []) {
    rides.set(bus, 1);
    queue.push(bus);
  }
  const doneStops = new Set([source]);
  for (let head = 0; head < queue.length; head += 1) {
    const bus = queue[head];
    for (const stop of routes[bus]) {
      if (stop === target) {
        return rides.get(bus);
      }
      if (doneStops.has(stop)) {
        continue; // every bus here was queued already
      }
      doneStops.add(stop);
      for (const other of busesAt.get(stop)) {
        if (!rides.has(other)) {
          rides.set(other, rides.get(bus) + 1);
          queue.push(other);
        }
      }
    }
  }
  return -1;
}

assert.equal(fewestBuses([[1, 2, 7], [3, 6, 7]], 1, 6), 2);
assert.equal(fewestBuses([[1, 2], [3, 4]], 1, 4), -1);
assert.equal(fewestBuses([[1, 2]], 5, 5), 0); // additional test: already there
assert.equal(fewestBuses([[1, 2, 3]], 1, 3), 1);
console.log('Solution 47: all tests passed');
```

**Approach:** One ride covers many stops, so the buses are the vertices and the answer counts buses. Boarding any bus at `source` costs 1. Taking a bus, we look at each of its stops: if it is `target` we are done, otherwise every other bus serving that stop becomes reachable with one more ride. The `doneStops` set avoids re-scanning a stop's bus list.

**Dry run:** `fewestBuses([[1, 2, 7], [3, 6, 7]], 1, 6)`.

| Step | bus taken | stop looked at | event |
|---|---|---|---|
| start | | | bus 0 queued, rides 1 |
| 1 | 0 | 1, 2 | no new buses |
| 1 | 0 | 7 | bus 1 queued, rides 2 |
| 2 | 1 | 3 | not target |
| 2 | 1 | 6 | target: return 2 |

**Time complexity:** O(total number of stops over all routes), as each stop's bus list is read once.

**Space complexity:** O(total stops) auxiliary.

**Edge cases:** `source === target` is 0; no shared stops returns -1.

**Additional test:** `fewestBuses([[1, 2]], 5, 5)` is `0` (also asserted above).

### Solution 48: Is the Build Order Unique

```js
const assert = require('node:assert/strict');

function hasUniqueOrder(count, rules) {
  const waiting = new Array(count).fill(0);
  const unlocks = Array.from({ length: count }, () => []);
  for (const [before, after] of rules) {
    unlocks[before].push(after);
    waiting[after] += 1;
  }
  const queue = [];
  for (let task = 0; task < count; task += 1) {
    if (waiting[task] === 0) {
      queue.push(task);
    }
  }
  let head = 0;
  while (head < queue.length) {
    if (queue.length - head > 1) {
      return false; // two tasks are free: either could go first
    }
    const task = queue[head];
    head += 1;
    for (const next of unlocks[task]) {
      waiting[next] -= 1;
      if (waiting[next] === 0) {
        queue.push(next);
      }
    }
  }
  return queue.length === count; // false when a cycle left tasks behind
}

assert.equal(hasUniqueOrder(3, [[0, 1], [1, 2]]), true);
assert.equal(hasUniqueOrder(3, [[0, 2], [1, 2]]), false);
assert.equal(hasUniqueOrder(2, [[0, 1], [1, 0]]), false);
assert.equal(hasUniqueOrder(1, []), true); // additional test: a single task
console.log('Solution 48: all tests passed');
```

**Approach:** Every time Kahn's algorithm has two or more tasks ready, it could choose either, which produces different valid orders. So the order is unique exactly when the queue holds one task at each step and every task is eventually taken.

**Dry run:** `hasUniqueOrder(3, [[0, 2], [1, 2]])`, waiting `[0, 0, 2]`.

| Step | queue before taking | decision |
|---|---|---|
| 1 | 0, 1 (two waiting) | choice exists: return false |

**Time complexity:** O(V + E).

**Space complexity:** O(V + E) auxiliary.

**Edge cases:** A cycle returns false (fewer tasks taken); one task is unique.

**Additional test:** `hasUniqueOrder(1, [])` is `true` (also asserted above).

### Solution 49: Fewest Walls to Break

```js
const assert = require('node:assert/strict');

function fewestWallBreaks(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const offsets = [[-1, 0], [0, 1], [1, 0], [0, -1]];
  const cost = grid.map((line) => new Array(cols).fill(Infinity));
  cost[0][0] = 0;
  let now = [[0, 0]]; // cells reached at the current cost
  let level = 0;
  while (now.length > 0) {
    const later = []; // cells that need one more break
    for (let head = 0; head < now.length; head += 1) {
      const [row, col] = now[head];
      if (cost[row][col] !== level) {
        continue; // reached more cheaply earlier
      }
      for (const [dRow, dCol] of offsets) {
        const r = row + dRow;
        const c = col + dCol;
        if (r < 0 || r >= rows || c < 0 || c >= cols) {
          continue;
        }
        const newCost = level + grid[r][c];
        if (newCost < cost[r][c]) {
          cost[r][c] = newCost;
          (grid[r][c] === 0 ? now : later).push([r, c]); // free cells keep spreading now
        }
      }
    }
    now = later;
    level += 1;
  }
  return cost[rows - 1][cols - 1];
}

assert.equal(fewestWallBreaks([[0, 1, 1], [1, 1, 0], [1, 1, 0]]), 2);
assert.equal(fewestWallBreaks([[0, 0], [0, 0]]), 0);
assert.equal(fewestWallBreaks([[0]]), 0); // additional test
assert.equal(fewestWallBreaks([[0, 1, 0], [0, 1, 0], [0, 1, 0]]), 1);
console.log('Solution 49: all tests passed');
```

**Approach:** Moves cost 0 or 1, so plain BFS levels are not enough. Keep two lists: `now` for cost `level` and `later` for `level + 1`. Free neighbours are appended to `now` (the same cost), so the loop keeps spreading through free floor; walls go to `later`. Only when `now` is exhausted does `later` become the next level. The cost array makes sure a cell is improved only by a cheaper route.

**Dry run:** `[[0, 1, 1], [1, 1, 0], [1, 1, 0]]`.

| Level | cells in `now` | notes |
|---|---|---|
| 0 | (0,0) | walls (0,1) and (1,0) go to `later` with cost 1 |
| 1 | (0,1), (1,0) | their wall neighbours (0,2), (1,1), (2,0) go to `later` with cost 2 |
| 2 | (0,2), (1,1), (2,0) | free (1,2) joins `now` at cost 2, then (2,2) at cost 2 |

The goal cost is 2.

**Time complexity:** O(R * C): each cell enters a list at most twice (its cost can drop once at most).

**Space complexity:** O(R * C) auxiliary.

**Edge cases:** A wall-free grid returns 0; a single cell returns 0.

**Additional test:** `[[0]]` returns `0` (also asserted above).

### Solution 50: Visit Every Vertex

```js
const assert = require('node:assert/strict');

function shortestVisitAll(graph) {
  const n = graph.length;
  const everything = (1 << n) - 1;
  const seen = new Set();
  let current = [];
  for (let vertex = 0; vertex < n; vertex += 1) {
    const mask = 1 << vertex; // bit `vertex` is 1: visited
    seen.add(mask * n + vertex);
    current.push([vertex, mask]);
  }
  let edgesWalked = 0;
  while (current.length > 0) {
    const nextLevel = [];
    for (const [vertex, mask] of current) {
      if (mask === everything) {
        return edgesWalked;
      }
      for (const next of graph[vertex]) {
        const nextMask = mask | (1 << next);
        const key = nextMask * n + next;
        if (!seen.has(key)) {
          seen.add(key);
          nextLevel.push([next, nextMask]);
        }
      }
    }
    current = nextLevel;
    edgesWalked += 1;
  }
  return -1;
}

assert.equal(shortestVisitAll([[1, 2, 3], [0], [0], [0]]), 4);
assert.equal(shortestVisitAll([[]]), 0);
assert.equal(shortestVisitAll([[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]]), 4);
assert.equal(shortestVisitAll([[1], [0, 2], [1]]), 2); // additional test: a path
console.log('Solution 50: all tests passed');
```

**Approach:** The walk's future depends on where you are **and** what you have seen, so the state is `(vertex, mask)`, with bit `v` of the mask set once `v` was visited. All starting vertices enter at distance 0 (multi-source). Moving to `next` sets its bit. The first level containing the full mask gives the fewest edges. There are at most `n * 2^n` states.

**Dry run:** `shortestVisitAll([[1], [0, 2], [1]])` (a path 0-1-2).

| Level | states `(vertex, mask in binary)` |
|---|---|
| 0 | (0, 001), (1, 010), (2, 100) |
| 1 | (1, 011), (0, 011), (2, 110), (1, 110) |
| 2 | (2, 111) from (1, 011): the mask is full, return 2 |

**Time complexity:** O(n * 2^n * n) for the states and their edges.

**Space complexity:** O(n * 2^n) auxiliary.

**Edge cases:** One vertex returns 0; revisiting vertices is allowed, which is why the mask is part of the state.

**Additional test:** The path of three vertices returns `2` (also asserted above).

