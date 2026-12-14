# Depth-First Search (DFS): 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Breadth-First Search (BFS)](../10-breadth-first-search/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Write recursive DFS with a visited set on adjacency lists, grids and trees, and explain why the mark comes first.
- Count components and regions with an outer loop, and compute region sizes by returning numbers from the walk.
- Convert DFS to an explicit stack, including a version that stamps exit times, for graphs too deep for recursion.
- Detect cycles in directed graphs (colours) and undirected graphs (parent), and build a topological order from finishing order.
- List or count routes with choose and un-choose, and answer tree questions by passing state down and returning answers up.
- Use entry and exit times, and choose between DFS and BFS.

## The concept in brief

**Depth-first search** follows one path as far as it goes, then returns to the nearest vertex that still has an unvisited neighbour. A **visited set** is the chalk that prevents circling. With recursion the **call stack** holds the current path.

```text
visit(vertex):
    mark vertex visited          // work on entering (preorder)
    for each neighbour not visited: visit(neighbour)
    // work on leaving (postorder)
```

| Question | Extra idea |
|---|---|
| components, islands, flood fill | outer loop over all vertices or cells |
| route exists / count / list | return a boolean or number; copy the path when listing |
| directed cycle | colours: only a gray neighbour is a cycle |
| undirected cycle | a visited neighbour that is not the parent |
| topological order | reverse of the finishing order |
| tree and subtree values | pass state down, return answers up |
| very deep input | explicit stack |

## Syntax and important rules

Graphs are adjacency lists (`graph[v]` lists the neighbours of `v`, vertices `0..n-1`), grids are arrays of rows (arrays of numbers, or strings), and tree nodes are `{ value, left, right }`. Visiting a vertex is O(1) plus its edges, so DFS takes **O(V + E)** time, or **O(R × C)** on a grid, and O(V) auxiliary space for the visited set and the stack depth.

1. Mark on entry, before the neighbour loop.
2. On a grid, test the bounds first, then the cell.
3. Unless a problem says otherwise, do not change the caller's input; use a `seen` structure or copy first.
4. Visit neighbours in the order the lists give them; expected outputs rely on that order.
5. Constraints tell you whether recursion depth is safe. Problems 39 and 40 are the exceptions that need an explicit stack.

## Worked examples

### Worked Example 1: Total of a Reachable Group

**Task.** Each machine `v` holds `values[v]` units of storage. Machines are linked by an undirected adjacency list. Return the total storage of all machines that can be reached from `start` (including it).

**By hand.** `graph = [[1], [0, 2], [1], []]`, `values = [5, 1, 4, 100]`, `start = 0`. Machines 0, 1, 2 are linked: `5 + 1 + 4 = 10`. Machine 3 is alone and not counted.

**Pseudocode.**

```text
visit(v): mark v; total = values[v]; for each unvisited neighbour: total += visit(neighbour); return total
```

```js
function reachableTotal(graph, values, start) {
  const visited = new Set();

  function visit(vertex) {
    visited.add(vertex);
    let total = values[vertex];
    for (const next of graph[vertex]) {
      if (!visited.has(next)) {
        total += visit(next);
      }
    }
    return total;
  }

  return visit(start);
}

console.log(reachableTotal([[1], [0, 2], [1], []], [5, 1, 4, 100], 0));
console.log(reachableTotal([[1], [0, 2], [1], []], [5, 1, 4, 100], 3));
```

```output
10
100
```

Each call returns the storage of the part of the group it discovers, so no vertex is counted twice. From machine 3 nothing else is reachable.

### Worked Example 2: The Walk Log

**Task.** Return the log of a DFS from `start` as strings: `'enter v'` when a vertex is entered and `'leave v'` when it is finished.

**By hand.** For `[[1, 2], [0], [0]]` from 0: enter 0, enter 1 (its only neighbour 0 is seen), leave 1, enter 2, leave 2, leave 0.

**Pseudocode.**

```text
visit(v): mark v; log "enter v"; recurse into unvisited neighbours; log "leave v"
```

```js
function walkLog(graph, start) {
  const visited = new Set();
  const log = [];

  function visit(vertex) {
    visited.add(vertex);
    log.push('enter ' + vertex);
    for (const next of graph[vertex]) {
      if (!visited.has(next)) {
        visit(next);
      }
    }
    log.push('leave ' + vertex);
  }

  visit(start);
  return log;
}

console.log(walkLog([[1, 2], [0], [0]], 0).join(', '));
```

```output
enter 0, enter 1, leave 1, enter 2, leave 2, leave 0
```

The `enter` lines come before the recursion (preorder work) and the `leave` lines after it (postorder work). The pairs nest like brackets.

## How to use this file

1. Read the statement and the `Example` block. Write the base case and the visited rule as a comment.
2. Draw the graph, grid or tree for the example and walk it by hand.
3. Open hints one at a time. Hint 3 gives the idea, never the finished code.
4. Write your code in a separate file and test it on the examples.
5. Compare with the solution: the dry run, the complexity and the edge cases.

Difficulty bands: 1 to 20 are **Beginner**, 21 to 30 **Basic**, 31 to 40 **Intermediate**, 41 to 50 **Medium**.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Depth-First Visit Order | Beginner | recursive DFS with a visited set |
| 2 | Is There a Route | Beginner | path existence with early exit |
| 3 | Count Reachable Machines | Beginner | counting what one walk reaches |
| 4 | Explicit Stack Order | Beginner | stack, reversed pushes, mark on pop |
| 5 | Count the Islands | Beginner | outer loop and flood fill on a grid |
| 6 | Paint the Region | Beginner | flood fill that changes a copy |
| 7 | Area of One Island | Beginner | returning sizes from the walk |
| 8 | Stamp the Entry Times | Beginner | a clock ticking on entry |
| 9 | Count the Visit Calls | Beginner | predicting the cost O(V + E) |
| 10 | Count the Components | Beginner | counting walks started |
| 11 | Label Each Component | Beginner | writing a label during the walk |
| 12 | Largest Island Area | Beginner | best size over all islands |
| 13 | Is the Network Connected | Beginner | one walk reaches everything |
| 14 | Fix the Same-Colour Loop | Beginner | flood fill that never ends |
| 15 | Maze Exit Exists | Beginner | grid path existence with walls |
| 16 | List Every Route | Beginner | path enumeration with a copy |
| 17 | Count Good Nodes | Beginner | state passed down a tree |
| 18 | Sum of Root-to-Leaf Numbers | Beginner | digits built along a path |
| 19 | Deepest Leaves Sum | Beginner | depth as a parameter, best depth so far |
| 20 | Subtree Sizes | Beginner | one answer per node, postorder |
| 21 | Provinces from a Matrix | Basic | components on an adjacency matrix |
| 22 | Cycle in an Undirected Graph | Basic | the parent rule |
| 23 | Cycle in a Directed Graph | Basic | three colours |
| 24 | Ancestor by Entry and Exit Times | Basic | nesting of time spans |
| 25 | Course Order | Basic | topological order from finishing order |
| 26 | Enclosed Land Cells | Basic | flooding from the border |
| 27 | Path to a Value | Basic | returning the path found, with un-choose |
| 28 | Is It a Valid Tree | Basic | connected and no cycle |
| 29 | Count Colour Regions | Basic | components with a same-letter rule |
| 30 | Root the Tree | Basic | parent array from an edge list |
| 31 | Clone a Graph | Intermediate | a map from old nodes to copies |
| 32 | Eventually Safe Nodes | Intermediate | colours on a cycle-feeding graph |
| 33 | Cells That Drain to Both Edges | Intermediate | DFS from the borders inwards |
| 34 | Count Distinct Island Shapes | Intermediate | shape signature from relative moves |
| 35 | Count Sub-Islands | Intermediate | one walk with a flag on two grids |
| 36 | Return the Cycle | Intermediate | slicing the current path |
| 37 | Find the Extra Cable | Intermediate | a route check before adding an edge |
| 38 | Longest Same-Value Path | Intermediate | chains returned up, answer in an outer variable |
| 39 | Finish Order Without Recursion | Intermediate | explicit stack with a next-slot counter |
| 40 | Subtree Sizes on a Deep Tree | Intermediate | reversed preorder replaces postorder |
| 41 | Alien Alphabet Order | Medium | building a graph, then topological sort |
| 42 | Use Every Ticket Once | Medium | Eulerian path by postorder |
| 43 | Largest Island After One Flip | Medium | labelling islands, then combining |
| 44 | Count Paths With a Target Sum | Medium | running prefix counts with undo |
| 45 | Exchange Rate Queries | Medium | DFS over a weighted graph |
| 46 | Sum of Distances in a Tree | Medium | two passes, re-rooting |
| 47 | Longest Cycle in a Successor Graph | Medium | step stamps on one path |
| 48 | Stones That Can Be Removed | Medium | components of an implicit graph |
| 49 | Place Cameras in a Tree | Medium | three states returned up |
| 50 | Design a DFS Toolkit | Medium | a class with order, cycles, topological order |

## Problems

### Problem 01: Depth-First Visit Order

- **Difficulty:** Beginner
- **Concepts:** recursive DFS, visited set, preorder
- **Problem description:** Write `visitOrder(graph, start)` that returns the vertices reached from `start` in the order a recursive DFS enters them. Try each vertex's neighbours in the order of its list.
- **Input:** `graph`, an adjacency list; `start`, a vertex.
- **Output:** An array of vertices.
- **Constraints:** `1 <= graph.length <= 1000`; the graph is undirected and may have cycles.
- **Example:**

  ```text
  Input:  visitOrder([[1, 2], [0, 3], [0], [1]], 0)
  Output: [0, 1, 3, 2]
  Input:  visitOrder([[]], 0)
  Output: [0]
  ```

- **Explanation:** From 0 go to 1, then to 3. Vertex 3 has no new neighbour, so we back up to 0 and take its second neighbour, 2.
- **Hints:**
  - **Hint 1:** What stops the walk from going 0, 1, 0, 1 forever?
  - **Hint 2:** Record a vertex and mark it as the first thing `visit` does.
  - **Hint 3:** `visit(v)`: add `v` to `visited` and to `order`; for each neighbour not in `visited`, call `visit(neighbour)`. Call `visit(start)`.
- **Starter code:**

  ```js
  function visitOrder(graph, start) {
    // TODO: recursive DFS that records vertices in entry order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Is There a Route

- **Difficulty:** Beginner
- **Concepts:** path existence, directed graph, early exit
- **Problem description:** A one-way street map is a directed adjacency list. Write `isRoutePossible(graph, start, goal)` that says whether you can drive from `start` to `goal` following the arrows. A place is always reachable from itself.
- **Input:** `graph`, directed adjacency list; `start` and `goal`, vertices.
- **Output:** `true` or `false`.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  isRoutePossible([[1], [2], [], [0]], 0, 2)
  Output: true
  Input:  isRoutePossible([[1], [2], [], [0]], 0, 3)
  Output: false
  ```

- **Explanation:** 0 leads to 1 and 1 leads to 2. Vertex 3 points to 0, but nothing points to 3, so it cannot be reached from 0.
- **Hints:**
  - **Hint 1:** What should the walk do when it stands on `goal`?
  - **Hint 2:** A recursive call that finds the goal must tell the caller, so make `visit` return a boolean.
  - **Hint 3:** `visit(v)`: if `v === goal` return `true`; mark `v`; for each unvisited neighbour, if `visit(neighbour)` is `true` return `true`; at the end return `false`.
- **Starter code:**

  ```js
  function isRoutePossible(graph, start, goal) {
    // TODO: DFS that returns true as soon as the goal is reached
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Count Reachable Machines

- **Difficulty:** Beginner
- **Concepts:** size of the visited set, directed reachability
- **Problem description:** A message is sent from machine `start` along directed links. Write `countReachable(graph, start)` that returns how many machines receive it, counting the sender.
- **Input:** `graph`, directed adjacency list; `start`, a vertex.
- **Output:** A whole number, at least 1.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  countReachable([[1], [2], [], [0]], 0)
  Output: 3
  Input:  countReachable([[1], [2], [], [0]], 2)
  Output: 1
  ```

- **Explanation:** From 0 the message reaches 0, 1 and 2. From 2 it goes nowhere.
- **Hints:**
  - **Hint 1:** Every vertex entered once is one machine reached.
  - **Hint 2:** The visited set already knows how many vertices were entered.
  - **Hint 3:** Run the walk of Problem 01 without recording the order and return `visited.size`.
- **Starter code:**

  ```js
  function countReachable(graph, start) {
    // TODO: walk from start and count the vertices entered
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Explicit Stack Order

- **Difficulty:** Beginner
- **Concepts:** explicit stack, mark on pop, neighbour order
- **Problem description:** Recursion can be replaced by an array used as a stack. Write `stackOrder(graph, start)` that returns the DFS entry order **without recursion**, and gives exactly the same order as the recursive version (neighbours tried in list order).
- **Input:** `graph`, undirected adjacency list; `start`, a vertex.
- **Output:** An array of vertices.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  stackOrder([[2, 1], [0, 3], [0], [1]], 0)
  Output: [0, 2, 1, 3]
  Input:  stackOrder([[]], 0)
  Output: [0]
  ```

- **Explanation:** 0's list starts with 2, so 2 is entered first. It has no new neighbour, so 1 comes next, then 3.
- **Hints:**
  - **Hint 1:** The last item pushed is the first popped. Which neighbour must be pushed last so that it is popped first?
  - **Hint 2:** A vertex can be pushed several times before it is popped, so check `visited` when you pop.
  - **Hint 3:** `stack = [start]`; while not empty: pop `v`; if visited, `continue`; mark and record `v`; push the neighbours of `v` from the last to the first.
- **Starter code:**

  ```js
  function stackOrder(graph, start) {
    // TODO: iterative DFS, same order as the recursive version
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Count the Islands

- **Difficulty:** Beginner
- **Concepts:** grid DFS, outer loop, bounds check
- **Problem description:** A map is a grid of `1` (land) and `0` (water). An **island** is a group of land cells connected up, down, left or right. Write `countIslands(grid)` that returns the number of islands without changing `grid`.
- **Input:** `grid`, a list of rows of `0` and `1`.
- **Output:** The number of islands.
- **Constraints:** `0 <= rows, columns <= 50`; all rows have the same length. An empty grid has 0 islands.
- **Example:**

  ```text
  Input:  countIslands([[1, 1, 0], [0, 1, 0], [0, 0, 1]])
  Output: 2
  Input:  countIslands([[0, 0]])
  Output: 0
  ```

- **Explanation:** The three connected cells in the top left are one island. The cell at the bottom right touches them only diagonally, so it is another island.
- **Hints:**
  - **Hint 1:** What marks the first cell of an island you have not counted yet?
  - **Hint 2:** Flood the whole island when you find it, so its other cells are not counted again.
  - **Hint 3:** `seen` grid of `false`. For every cell: if land and not seen, `count += 1` and `explore(cell)`. `explore`: return if outside, water or seen; mark seen; explore four neighbours.
- **Starter code:**

  ```js
  function countIslands(grid) {
    // TODO: count groups of connected land cells
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Paint the Region

- **Difficulty:** Beginner
- **Concepts:** flood fill, copying a grid
- **Problem description:** Like the paint-bucket tool: write `paintRegion(grid, row, col, newColor)` that returns a **new** grid in which every cell connected to `(row, col)` (up, down, left, right) that has the same colour as that cell is changed to `newColor`. The original grid must stay unchanged.
- **Input:** `grid`, rows of numbers; `row`, `col`, a valid cell; `newColor`, a number different from the colour at `(row, col)`.
- **Output:** A new grid.
- **Constraints:** `1 <= rows, columns <= 50`.
- **Example:**

  ```text
  Input:  paintRegion([[1, 1, 0], [1, 0, 0], [1, 1, 1]], 0, 0, 5)
  Output: [[5, 5, 0], [5, 0, 0], [5, 5, 5]]
  Input:  paintRegion([[2]], 0, 0, 9)
  Output: [[9]]
  ```

- **Explanation:** All the `1` cells connect to `(0, 0)`, so they all become 5. The zeros are a different colour and stay.
- **Hints:**
  - **Hint 1:** Remember the colour you are replacing before you change anything.
  - **Hint 2:** Copy every row first (`row.slice()`), then paint the copy.
  - **Hint 3:** `fill(r, c)`: return if outside or `copy[r][c] !== oldColor`; set `copy[r][c] = newColor`; fill the four neighbours. The new colour is not the old one, so painted cells fail the colour test.
- **Starter code:**

  ```js
  function paintRegion(grid, row, col, newColor) {
    // TODO: return a painted copy of the grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Area of One Island

- **Difficulty:** Beginner
- **Concepts:** returning a size from the walk, grid DFS
- **Problem description:** Write `islandArea(grid, row, col)` that returns the number of land (`1`) cells in the island containing `(row, col)`. If that cell is water, return 0. Do not change `grid`.
- **Input:** `grid`, rows of `0` and `1`; `row` and `col`, a valid cell.
- **Output:** A whole number.
- **Constraints:** `1 <= rows, columns <= 50`.
- **Example:**

  ```text
  Input:  islandArea([[1, 1, 0], [0, 1, 0], [0, 0, 1]], 0, 0)
  Output: 3
  Input:  islandArea([[1, 1, 0], [0, 1, 0], [0, 0, 1]], 0, 2)
  Output: 0
  ```

- **Explanation:** Cells `(0,0)`, `(0,1)`, `(1,1)` form the island. Cell `(0,2)` is water.
- **Hints:**
  - **Hint 1:** Each call can report how many cells it discovered.
  - **Hint 2:** A call that returns early (outside, water, seen) discovers 0 cells.
  - **Hint 3:** `explore` returns `1 +` the sum of the four neighbour calls after marking its cell.
- **Starter code:**

  ```js
  function islandArea(grid, row, col) {
    // TODO: return the size of the island that contains (row, col)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Stamp the Entry Times

- **Difficulty:** Beginner
- **Concepts:** entry time, a counter that ticks on entry
- **Problem description:** Write `entryTimes(graph, start)` that gives each vertex the position at which DFS entered it: the start gets 0, the next vertex entered gets 1, and so on. Vertices that are not reached get `-1`.
- **Input:** `graph`, undirected adjacency list; `start`, a vertex.
- **Output:** An array `times` where `times[v]` is the entry number of `v`.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  entryTimes([[2, 1], [0], [0, 3], [2]], 0)
  Output: [0, 3, 1, 2]
  Input:  entryTimes([[], [0]], 0)
  Output: [0, -1]
  ```

- **Explanation:** The order of entry is 0, 2, 3, 1. So vertex 0 has time 0, vertex 2 has 1, vertex 3 has 2 and vertex 1 has 3.
- **Hints:**
  - **Hint 1:** Start with an array of `-1`. A vertex with `-1` has not been entered.
  - **Hint 2:** Keep a counter outside `visit`; use it as the stamp and increase it.
  - **Hint 3:** `visit(v)`: `times[v] = clock; clock += 1;` then recurse into neighbours whose time is still `-1`.
- **Starter code:**

  ```js
  function entryTimes(graph, start) {
    // TODO: stamp each reached vertex with its entry number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Count the Visit Calls

- **Difficulty:** Beginner
- **Concepts:** cost of DFS, O(V + E), predict then implement
- **Problem description:** This `visit` checks for a visited vertex **at the top** of the call: `visit(v)` returns at once if `v` is visited, otherwise it marks `v` and calls `visit` on **every** neighbour. Write `countVisitCalls(graph, start)` that runs it and returns the total number of calls, including the first. Before coding, predict the count for the example: it is one call for the start plus one call per edge listed in the reached vertices.
- **Input:** `graph`, undirected adjacency list; `start`, a vertex.
- **Output:** The number of `visit` calls.
- **Constraints:** `1 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  countVisitCalls([[1, 2], [0, 2], [0, 1]], 0)
  Output: 7
  Input:  countVisitCalls([[]], 0)
  Output: 1
  ```

- **Explanation:** The triangle lists 6 neighbours in total (each vertex lists two). Calls = 1 (start) + 6 = 7.
- **Hints:**
  - **Hint 1:** Increase a counter at the very top of `visit`, before the visited check.
  - **Hint 2:** Calls on already visited vertices still count.
  - **Hint 3:** `visit(v)`: `calls += 1`; if visited, return; mark; for every neighbour call `visit(neighbour)` without a check.
- **Starter code:**

  ```js
  function countVisitCalls(graph, start) {
    // TODO: count every call, including those that return at once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Count the Components

- **Difficulty:** Beginner
- **Concepts:** connected components, outer loop
- **Problem description:** A group of computers is linked in an undirected graph. A **component** is a set of computers that can reach each other. Write `countComponents(graph)` that returns the number of components. A graph with no vertices has 0.
- **Input:** `graph`, undirected adjacency list.
- **Output:** The number of components.
- **Constraints:** `0 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  countComponents([[1], [0], [3], [2], []])
  Output: 3
  Input:  countComponents([])
  Output: 0
  ```

- **Explanation:** Vertices 0 and 1 are linked, 2 and 3 are linked, and 4 is alone: three groups.
- **Hints:**
  - **Hint 1:** One walk visits exactly one component.
  - **Hint 2:** Loop over all vertices; start a walk from each one that is not visited.
  - **Hint 3:** `count = 0`; for every `v`: if not visited, `count += 1` and `visit(v)`.
- **Starter code:**

  ```js
  function countComponents(graph) {
    // TODO: count how many walks have to be started
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Label Each Component

- **Difficulty:** Beginner
- **Concepts:** component labels, writing during the walk
- **Problem description:** Write `componentLabels(graph)` that gives every vertex of an undirected graph the number of its component. Number the components `0, 1, 2, ...` in the order of their smallest vertex.
- **Input:** `graph`, undirected adjacency list.
- **Output:** An array `labels` with `labels[v]` the component number of `v`.
- **Constraints:** `0 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  componentLabels([[1], [0], [3], [2], []])
  Output: [0, 0, 1, 1, 2]
  Input:  componentLabels([])
  Output: []
  ```

- **Explanation:** Vertices 0 and 1 share component 0, vertices 2 and 3 share 1, and vertex 4 is alone as component 2.
- **Hints:**
  - **Hint 1:** The outer loop of Problem 10 already knows which component number is being explored.
  - **Hint 2:** Pass that number to the walk and store it where you would have added to the visited set.
  - **Hint 3:** `labels` starts as all `-1`. For each `v` with label `-1`: `visit(v, nextLabel)` writes `nextLabel` on every vertex it enters; then `nextLabel += 1`.
- **Starter code:**

  ```js
  function componentLabels(graph) {
    // TODO: label every vertex with its component number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Largest Island Area

- **Difficulty:** Beginner
- **Concepts:** best over all islands, area by returning
- **Problem description:** Write `largestIslandArea(grid)` that returns the number of cells in the biggest island of a grid of `1` (land) and `0` (water). Cells connect up, down, left and right. If there is no land, return 0.
- **Input:** `grid`, rows of `0` and `1`.
- **Output:** The largest island size.
- **Constraints:** `0 <= rows, columns <= 50`.
- **Example:**

  ```text
  Input:  largestIslandArea([[1, 1, 0, 1], [0, 1, 0, 1], [0, 0, 0, 1], [1, 0, 0, 1]])
  Output: 4
  Input:  largestIslandArea([[0, 0]])
  Output: 0
  ```

- **Explanation:** The left island has 3 cells, the right column is one island of 4 cells.
- **Hints:**
  - **Hint 1:** Combine Problem 05 (finding each island) with Problem 07 (its area).
  - **Hint 2:** Keep a variable `best` and compare each island's area with it.
  - **Hint 3:** For each unseen land cell: `area = explore(row, col)`; `best = Math.max(best, area)`.
- **Starter code:**

  ```js
  function largestIslandArea(grid) {
    // TODO: return the size of the largest island
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Is the Network Connected

- **Difficulty:** Beginner
- **Concepts:** connectivity, one walk
- **Problem description:** A network is **connected** when every machine can reach every other one. Write `isConnected(graph)` for an undirected graph. A network with no machines counts as connected.
- **Input:** `graph`, undirected adjacency list.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  isConnected([[1], [0, 2], [1]])
  Output: true
  Input:  isConnected([[1], [0], []])
  Output: false
  ```

- **Explanation:** In the second graph vertex 2 has no links, so one walk from 0 cannot reach it.
- **Hints:**
  - **Hint 1:** Do you need to count the components, or only know whether there is more than one?
  - **Hint 2:** In an undirected graph, if one walk reaches everything, any vertex reaches any other.
  - **Hint 3:** If there are no vertices return `true`. Walk from vertex 0 and compare the number of visited vertices with `graph.length`.
- **Starter code:**

  ```js
  function isConnected(graph) {
    // TODO: walk from vertex 0 and compare the count reached
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fix the Same-Colour Loop

- **Difficulty:** Beginner
- **Concepts:** flood fill pitfall, visited mark, in-place change
- **Problem description:** This paint-bucket function changes the grid in place and returns it, but it never finishes (and throws `RangeError` in Node) when `newColor` equals the colour already at the cell. Fix `fillInPlace` so that this case returns the grid unchanged, and every other case works as before.
- **Input:** `grid`, rows of numbers; a valid cell `(row, col)`; `newColor`, any number.
- **Output:** The same grid object, painted.
- **Constraints:** `1 <= rows, columns <= 50`.
- **Example:**

  ```text
  Input:  fillInPlace([[1, 1], [0, 1]], 0, 0, 1)
  Output: [[1, 1], [0, 1]]
  Input:  fillInPlace([[1, 1], [0, 1]], 0, 0, 4)
  Output: [[4, 4], [0, 4]]
  ```

- **Explanation:** Painting 1 with 1 changes nothing, yet each painted cell still matches the old colour, so the neighbours keep calling each other forever.
- **Hints:**
  - **Hint 1:** Painting is the visited mark. When does painting fail to mark a cell?
  - **Hint 2:** If the new colour equals the old colour, the work is already done.
  - **Hint 3:** After reading `oldColor`, add a check: if `oldColor === newColor`, return `grid` at once.
- **Starter code:**

  ```js
  function fillInPlace(grid, row, col, newColor) {
    const oldColor = grid[row][col];
    // TODO: add the missing guard here
    function paint(r, c) {
      if (r < 0 || r >= grid.length || c < 0 || c >= grid[0].length) {
        return;
      }
      if (grid[r][c] !== oldColor) {
        return;
      }
      grid[r][c] = newColor;
      paint(r + 1, c);
      paint(r - 1, c);
      paint(r, c + 1);
      paint(r, c - 1);
    }
    paint(row, col);
    return grid;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Maze Exit Exists

- **Difficulty:** Beginner
- **Concepts:** grid path existence, walls, finding a start cell
- **Problem description:** A maze is a list of strings: `S` is the start, `E` the exit, `.` an open cell and `#` a wall. You may move up, down, left and right through non-wall cells. Write `canEscape(maze)` that says whether the exit can be reached from the start. The maze contains exactly one `S` and one `E`.
- **Input:** `maze`, a list of equal-length strings.
- **Output:** `true` or `false`.
- **Constraints:** `1 <= rows, columns <= 50`.
- **Example:**

  ```text
  Input:  canEscape(['S.#', '..#', '#.E'])
  Output: true
  Input:  canEscape(['S#E'])
  Output: false
  ```

- **Explanation:** In the first maze go down, down, then right. In the second a wall stands between `S` and `E`.
- **Hints:**
  - **Hint 1:** First find where `S` is with two loops.
  - **Hint 2:** The walk is a grid DFS where walls count as "do not enter" and `E` means success.
  - **Hint 3:** `explore(r, c)`: false if outside, wall or seen; mark; true if cell is `E`; otherwise return true if any of the four neighbours returns true.
- **Starter code:**

  ```js
  function canEscape(maze) {
    // TODO: find S, then DFS until E is found
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: List Every Route

- **Difficulty:** Beginner
- **Concepts:** path enumeration, directed acyclic graph, copying the path
- **Problem description:** A project plan is a directed graph **without cycles**. Write `allRoutes(graph, start, goal)` that returns every route from `start` to `goal`, each as an array of vertices. Try neighbours in list order and record routes in the order DFS finds them.
- **Input:** `graph`, directed adjacency list without cycles; `start`, `goal`.
- **Output:** An array of routes. A route from `start` to itself is `[start]`.
- **Constraints:** `1 <= graph.length <= 12`.
- **Example:**

  ```text
  Input:  allRoutes([[1, 2], [3], [3], []], 0, 3)
  Output: [[0, 1, 3], [0, 2, 3]]
  Input:  allRoutes([[1], []], 1, 0)
  Output: []
  ```

- **Explanation:** There are two ways from 0 to 3: through 1 or through 2. In the second example 0 cannot be reached from 1.
- **Hints:**
  - **Hint 1:** Keep the current route in an array; add a vertex on entering and remove it on leaving.
  - **Hint 2:** No visited set is needed, because the graph has no cycles and different routes may share vertices.
  - **Hint 3:** `explore(v)`: push `v`; if `v === goal` record `[...path]`, else explore each neighbour; then `path.pop()`.
- **Starter code:**

  ```js
  function allRoutes(graph, start, goal) {
    // TODO: list every route using push and pop on a shared path
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Count Good Nodes

- **Difficulty:** Beginner
- **Concepts:** state passed down a tree
- **Problem description:** In a binary tree, a node is **good** if no node on the path from the root to it has a bigger value. The root is always good. Write `countGoodNodes(root)`. A node is `{ value, left, right }` and an empty tree is `null`.
- **Input:** `root`, a node or `null`.
- **Output:** The number of good nodes.
- **Constraints:** At most 1000 nodes.
- **Example:**

  ```text
  Input:  countGoodNodes(tree 3 with left 1 (child 3) and right 4 (children 1 and 5))
  Output: 4
  Input:  countGoodNodes(null)
  Output: 0
  ```

- **Explanation:** The good nodes are 3 (root), the left-left 3, 4, and 5. The nodes 1 and 1 each have a bigger ancestor.
- **Hints:**
  - **Hint 1:** What must each node know about its ancestors?
  - **Hint 2:** Only the largest value on the path matters, and it can be passed as a parameter.
  - **Hint 3:** `visit(node, biggest)`: if null return 0; `good = node.value >= biggest ? 1 : 0`; pass `Math.max(biggest, node.value)` to both children.
- **Starter code:**

  ```js
  function countGoodNodes(root) {
    // TODO: pass the largest value seen on the path down the tree
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Sum of Root-to-Leaf Numbers

- **Difficulty:** Beginner
- **Concepts:** value built along a path, leaves
- **Problem description:** Each node of a binary tree holds a digit from 0 to 9. Every path from the root to a leaf reads as a number (root digit first). Write `sumRootToLeafNumbers(root)` that returns the sum of all those numbers. An empty tree gives 0.
- **Input:** `root`, a node `{ value, left, right }` or `null`.
- **Output:** A whole number.
- **Constraints:** At most 100 nodes; depth at most 9.
- **Example:**

  ```text
  Input:  sumRootToLeafNumbers(root 1 with children 2 and 3)
  Output: 25
  Input:  sumRootToLeafNumbers(root 4 with left 9 (children 5 and 1) and right 0)
  Output: 1026
  ```

- **Explanation:** First tree: `12 + 13 = 25`. Second: `495 + 491 + 40 = 1026`.
- **Hints:**
  - **Hint 1:** Going down one level turns `number` into `number * 10 + digit`.
  - **Hint 2:** Add the number only at a leaf (both children `null`), not at a node with one child.
  - **Hint 3:** `visit(node, soFar)`: null gives 0; `now = soFar * 10 + node.value`; leaf returns `now`; else return `visit(left, now) + visit(right, now)`.
- **Starter code:**

  ```js
  function sumRootToLeafNumbers(root) {
    // TODO: build the number while walking down, add it at each leaf
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Deepest Leaves Sum

- **Difficulty:** Beginner
- **Concepts:** depth as a parameter, resetting a best-so-far
- **Problem description:** Write `deepestLeavesSum(root)` that returns the sum of the values of the leaves that lie on the deepest level of a binary tree. The root has depth 0. An empty tree gives 0. Use DFS, not a queue.
- **Input:** `root`, a node `{ value, left, right }` or `null`.
- **Output:** A number.
- **Constraints:** At most 1000 nodes.
- **Example:**

  ```text
  Input:  deepestLeavesSum(1 -> left 2 (left 4 (left 7), right 5), right 3 (right 6 (right 8)))
  Output: 15
  Input:  deepestLeavesSum(null)
  Output: 0
  ```

- **Explanation:** The deepest level is depth 3. It holds the leaves 7 and 8: `7 + 8 = 15`.
- **Hints:**
  - **Hint 1:** Pass the depth down. Which two numbers must be kept outside the recursion?
  - **Hint 2:** When you meet a depth bigger than the best so far, throw the old sum away.
  - **Hint 3:** `visit(node, depth)`: if `depth > bestDepth` set `bestDepth = depth`, `sum = 0`; if `depth === bestDepth` add `node.value`; then visit the children with `depth + 1`. Any node at the deepest depth is a leaf.
- **Starter code:**

  ```js
  function deepestLeavesSum(root) {
    // TODO: track the deepest depth and the sum at that depth
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Subtree Sizes

- **Difficulty:** Beginner
- **Concepts:** an answer for every node, postorder combine
- **Problem description:** A company is a tree rooted at employee 0. `children[v]` lists the employees directly under `v`. Write `subtreeSizes(children)` that returns for every employee the number of people in their team, counting themselves.
- **Input:** `children`, an array of arrays describing a tree rooted at vertex 0.
- **Output:** An array `sizes` with `sizes[v]` the size of `v`'s subtree.
- **Constraints:** `1 <= children.length <= 1000`; the input is a valid tree.
- **Example:**

  ```text
  Input:  subtreeSizes([[1, 2], [3], [], []])
  Output: [4, 2, 1, 1]
  Input:  subtreeSizes([[]])
  Output: [1]
  ```

- **Explanation:** Vertex 0 has the whole tree (4). Vertex 1 has itself and 3 (2). Vertices 2 and 3 are leaves.
- **Hints:**
  - **Hint 1:** A node's size is 1 plus the sizes of its children.
  - **Hint 2:** A tree has no cycles and the walk only goes downwards, so no visited set is needed.
  - **Hint 3:** `visit(v)`: `size = 1`; for each child add `visit(child)`; store `sizes[v] = size`; return `size`.
- **Starter code:**

  ```js
  function subtreeSizes(children) {
    // TODO: fill sizes[v] after all children of v are done
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Provinces from a Matrix

- **Difficulty:** Basic
- **Concepts:** components, adjacency matrix
- **Problem description:** `linked[i][j]` is `1` when city `i` and city `j` are directly connected, and `0` otherwise (`linked[i][i]` is always `1`, and the matrix is symmetric). A **province** is a group of cities connected directly or through other cities. Write `countProvinces(linked)`.
- **Input:** `linked`, an `n` by `n` matrix of `0` and `1`.
- **Output:** The number of provinces.
- **Constraints:** `0 <= n <= 200`.
- **Example:**

  ```text
  Input:  countProvinces([[1, 1, 0], [1, 1, 0], [0, 0, 1]])
  Output: 2
  Input:  countProvinces([[1, 0], [0, 1]])
  Output: 2
  ```

- **Explanation:** Cities 0 and 1 form a province; city 2 is alone. In the second example nothing is linked.
- **Hints:**
  - **Hint 1:** A row of the matrix lists the neighbours of a city: the columns that hold a `1`.
  - **Hint 2:** The loop over neighbours becomes a loop over all columns with a check for `1`.
  - **Hint 3:** `visit(city)`: mark; for each `other` from 0 to n-1, if `linked[city][other] === 1` and not visited, `visit(other)`. Count the walks started from the outer loop.
- **Starter code:**

  ```js
  function countProvinces(linked) {
    // TODO: components, reading neighbours from matrix rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Cycle in an Undirected Graph

- **Difficulty:** Basic
- **Concepts:** undirected cycle, parent rule
- **Problem description:** Write `hasCycleUndirected(graph)` that says whether an undirected graph contains a cycle (a closed loop of at least three different vertices). The graph is simple: no self-loops and no repeated edges. It may have several components.
- **Input:** `graph`, undirected adjacency list.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  hasCycleUndirected([[1, 2], [0, 2], [0, 1]])
  Output: true
  Input:  hasCycleUndirected([[1], [0, 2], [1]])
  Output: false
  ```

- **Explanation:** The triangle is a cycle. A path of three vertices has none.
- **Hints:**
  - **Hint 1:** Every undirected edge can be walked back along. Why does that make "visited neighbour" too strong a test?
  - **Hint 2:** Remember the vertex you came from.
  - **Hint 3:** `visit(v, parent)`: mark `v`; for each neighbour `w`: if `w === parent` skip; if `w` visited return `true`; else if `visit(w, v)` return `true`. Start a walk from every unvisited vertex with parent `-1`.
- **Starter code:**

  ```js
  function hasCycleUndirected(graph) {
    // TODO: DFS with a parent parameter, from every unvisited vertex
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Cycle in a Directed Graph

- **Difficulty:** Basic
- **Concepts:** colours, directed cycle
- **Problem description:** Write `hasCycleDirected(graph)` that says whether a directed graph has a cycle: a route of arrows that leads back to its starting vertex. A self-loop (`v` points to `v`) is a cycle.
- **Input:** `graph`, directed adjacency list.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  hasCycleDirected([[1, 2], [3], [3], []])
  Output: false
  Input:  hasCycleDirected([[1], [2], [0]])
  Output: true
  ```

- **Explanation:** In the first graph vertex 3 is reached twice (a diamond), but no arrow leads back. In the second, 0 to 1 to 2 and back to 0.
- **Hints:**
  - **Hint 1:** Why would a plain visited set report the diamond as a cycle?
  - **Hint 2:** Track three states: not seen, on the current path, finished.
  - **Hint 3:** `state[v] = 1` on entry, `2` on exit. A neighbour in state 1 means a cycle; state 0 means recurse; state 2 is ignored. Start from every vertex in state 0.
- **Starter code:**

  ```js
  function hasCycleDirected(graph) {
    // TODO: three states per vertex
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Ancestor by Entry and Exit Times

- **Difficulty:** Basic
- **Concepts:** entry and exit times, nested spans
- **Problem description:** A family tree is rooted at person 0, with `children[v]` listing the children of `v`. Write `ancestorQueries(children, queries)`. Each query `[a, b]` asks whether `a` is a **proper** ancestor of `b` (above `b`, and `a !== b`). Answer all queries after **one** DFS, by comparing entry and exit times.
- **Input:** `children`, a tree rooted at 0; `queries`, a list of `[a, b]` pairs.
- **Output:** An array of booleans, one per query.
- **Constraints:** `1 <= children.length <= 1000`.
- **Example:**

  ```text
  Input:  ancestorQueries([[1, 2], [3], [], []], [[0, 3], [1, 3], [2, 3], [3, 1]])
  Output: [true, true, false, false]
  ```

- **Explanation:** 0 and 1 are above 3. Person 2 is a sibling branch. Person 3 is below 1, not above.
- **Hints:**
  - **Hint 1:** Tick a clock on entering and on leaving each vertex.
  - **Hint 2:** The walk of `b` lies entirely inside the walk of an ancestor.
  - **Hint 3:** `a` is a proper ancestor of `b` when `a !== b`, `entry[a] < entry[b]` and `exit[b] < exit[a]`.
- **Starter code:**

  ```js
  function ancestorQueries(children, queries) {
    // TODO: stamp entry and exit times once, then compare spans
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Course Order

- **Difficulty:** Basic
- **Concepts:** topological order, reverse finishing order
- **Problem description:** There are `courseCount` courses numbered from 0. Each pair `[course, needed]` says that `needed` must be taken before `course`. Write `courseOrder(courseCount, prerequisites)` that returns a valid order using DFS: start walks from courses `0, 1, 2, ...` in that order, follow arrows (from `needed` to `course`) in the order the pairs appear, and return the **reverse of the finishing order**. If the requirements form a cycle, return `[]`.
- **Input:** `courseCount`, a whole number; `prerequisites`, a list of pairs.
- **Output:** An array of all courses in order, or `[]`.
- **Constraints:** `0 <= courseCount <= 1000`.
- **Example:**

  ```text
  Input:  courseOrder(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
  Output: [0, 2, 1, 3]
  Input:  courseOrder(2, [[0, 1], [1, 0]])
  Output: []
  ```

- **Explanation:** Course 0 comes first and 3 last. The finishing order is 3, 1, 2, 0, reversed to 0, 2, 1, 3. The second input is a cycle.
- **Hints:**
  - **Hint 1:** Build the arrows `needed -> course` as an adjacency list first.
  - **Hint 2:** Record a vertex after its neighbours are all done, and combine with the colour check of Problem 23.
  - **Hint 3:** On a gray neighbour set `cycle = true`. After all walks, return `cycle ? [] : finish.reverse()`.
- **Starter code:**

  ```js
  function courseOrder(courseCount, prerequisites) {
    // TODO: adjacency list, DFS with colours, reversed finishing order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Enclosed Land Cells

- **Difficulty:** Basic
- **Concepts:** flooding from the border, complement counting
- **Problem description:** In a grid of `1` (land) and `0` (water), a land cell is **enclosed** if no route of land cells (up, down, left, right) leads from it to a cell on the border of the grid. Write `countEnclosed(grid)`.
- **Input:** `grid`, rows of `0` and `1`.
- **Output:** The number of enclosed land cells.
- **Constraints:** `0 <= rows, columns <= 50`.
- **Example:**

  ```text
  Input:  countEnclosed([[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]])
  Output: 3
  Input:  countEnclosed([[1, 1], [1, 1]])
  Output: 0
  ```

- **Explanation:** The cell `(1,0)` is on the border. The three cells `(1,2)`, `(2,1)`, `(2,2)` are connected to each other but not to the border.
- **Hints:**
  - **Hint 1:** Which cells are easy to recognise as "not enclosed"?
  - **Hint 2:** Start walks only from land on the border, and mark everything they reach.
  - **Hint 3:** Flood from every border land cell. Then count the land cells that were not marked.
- **Starter code:**

  ```js
  function countEnclosed(grid) {
    // TODO: flood from the border, then count the unmarked land
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Path to a Value

- **Difficulty:** Basic
- **Concepts:** returning a path, find one and stop
- **Problem description:** Write `pathToValue(root, target)` that returns the values on the path from the root down to the node holding `target`, as an array that starts at the root. If the target is not in the tree, return `[]`. All values are different. A node is `{ value, left, right }`.
- **Input:** `root`, a node or `null`; `target`, a number.
- **Output:** An array of values.
- **Constraints:** At most 1000 nodes.
- **Example:**

  ```text
  Input:  pathToValue(tree, 5)  where tree is 1 with left 2 (children 4, 5) and right 3
  Output: [1, 2, 5]
  Input:  pathToValue(tree, 9)
  Output: []
  ```

- **Explanation:** Going from 1 to 2 to 5 reaches the target. There is no 9.
- **Hints:**
  - **Hint 1:** Keep the current path in an array; push on entering a node.
  - **Hint 2:** If the node is the target, stop and tell the callers. Otherwise try both sides, and take the node off the path if neither side found it.
  - **Hint 3:** `find(node)` returns a boolean: null is `false`; push; if value is the target return `true`; if `find(left) || find(right)` return `true`; pop; return `false`. Read `path` at the end.
- **Starter code:**

  ```js
  function pathToValue(root, target) {
    // TODO: build the path while descending; undo when a branch fails
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Is It a Valid Tree

- **Difficulty:** Basic
- **Concepts:** tree = connected without cycles, edge counting
- **Problem description:** A **tree** is a connected undirected graph with no cycles. Write `isValidTree(vertexCount, edges)` for vertices `0..vertexCount-1` and a list of undirected edges `[a, b]`. Use DFS to test connectivity.
- **Input:** `vertexCount`, a whole number; `edges`, a list of pairs.
- **Output:** `true` or `false`.
- **Constraints:** `1 <= vertexCount <= 1000`; no repeated edges and no self-loops.
- **Example:**

  ```text
  Input:  isValidTree(4, [[0, 1], [1, 2], [1, 3]])
  Output: true
  Input:  isValidTree(3, [[0, 1], [1, 2], [2, 0]])
  Output: false
  ```

- **Explanation:** The first graph is connected and has 3 edges for 4 vertices. The triangle has a cycle (3 edges for 3 vertices).
- **Hints:**
  - **Hint 1:** A tree on `n` vertices has exactly `n - 1` edges.
  - **Hint 2:** Connected plus `n - 1` edges rules out a cycle; fewer edges can never connect `n` vertices.
  - **Hint 3:** If `edges.length !== vertexCount - 1` return `false`. Build the adjacency list, walk from 0, and compare the visited count with `vertexCount`.
- **Starter code:**

  ```js
  function isValidTree(vertexCount, edges) {
    // TODO: check the edge count, then check connectivity with DFS
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Count Colour Regions

- **Difficulty:** Basic
- **Concepts:** components with a same-letter rule
- **Problem description:** A quilt is a list of equal-length strings; each letter is a colour. A **region** is a group of cells with the same letter connected up, down, left or right. Write `countRegions(quilt)` that returns the number of regions of all colours together.
- **Input:** `quilt`, a list of strings.
- **Output:** The number of regions.
- **Constraints:** `0 <= rows, columns <= 50`.
- **Example:**

  ```text
  Input:  countRegions(['AAB', 'ABA', 'BAA'])
  Output: 5
  Input:  countRegions(['ZZ'])
  Output: 1
  ```

- **Explanation:** There are two regions of `A` (`(0,0)-(0,1)` and `(1,2)-(2,2)-(2,1)`) and three single-cell regions of `B`.
- **Hints:**
  - **Hint 1:** Island counting is the special case with two colours where only land counts.
  - **Hint 2:** The walk may only enter a neighbour with the same letter as the cell it started from.
  - **Hint 3:** Pass the `letter` to `explore(row, col, letter)`; return if outside, seen, or `quilt[row][col] !== letter`. Count each unseen cell that starts a walk.
- **Starter code:**

  ```js
  function countRegions(quilt) {
    // TODO: count same-letter regions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Root the Tree

- **Difficulty:** Basic
- **Concepts:** parent array, orienting an undirected tree
- **Problem description:** A network of `vertexCount` machines forms a tree given as undirected edges. Write `parentsFrom(vertexCount, edges, root)` that returns an array in which `parents[v]` is the vertex just before `v` on the way from `root`, and `parents[root]` is `-1`.
- **Input:** `vertexCount`; `edges`, pairs `[a, b]`; `root`, a vertex.
- **Output:** The parent array.
- **Constraints:** `1 <= vertexCount <= 1000`; the edges really form a tree.
- **Example:**

  ```text
  Input:  parentsFrom(4, [[0, 1], [1, 2], [1, 3]], 1)
  Output: [1, -1, 1, 1]
  Input:  parentsFrom(4, [[0, 1], [1, 2], [1, 3]], 0)
  Output: [-1, 0, 1, 1]
  ```

- **Explanation:** With root 1, vertices 0, 2 and 3 all hang directly under 1. With root 0 the chain is 0, 1, then 2 and 3 under 1.
- **Hints:**
  - **Hint 1:** Build the adjacency list in both directions first.
  - **Hint 2:** The parent of a vertex is the vertex whose list led to it.
  - **Hint 3:** `visit(v, from)`: `parents[v] = from`; for each neighbour that is not `from`, `visit(neighbour, v)`. Call `visit(root, -1)`.
- **Starter code:**

  ```js
  function parentsFrom(vertexCount, edges, root) {
    // TODO: build the lists, then DFS that records where each vertex came from
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Clone a Graph

- **Difficulty:** Intermediate
- **Concepts:** deep copy, a map from old nodes to copies, cycles
- **Problem description:** A network is made of node objects `{ label, neighbors }`, where `neighbors` is an array of other node objects (an undirected graph, so links appear on both ends). Write `cloneGraph(start)` that returns a **deep copy** of everything reachable from `start`: new node objects with the same labels and the same links, sharing no object with the original. If `start` is `null`, return `null`.
- **Input:** `start`, a node object or `null`.
- **Output:** The copy of `start`.
- **Constraints:** At most 100 nodes; labels are different; the graph is connected through `start`.
- **Example:**

  ```text
  Input:  cloneGraph(a), where a(1) - b(2) - c(3) - a form a triangle
  Output: a new node with label 1 whose neighbors are new nodes 2 and 3 (and those link back)
  Input:  cloneGraph(null)
  Output: null
  ```

- **Explanation:** Copying a node means copying its neighbours, which copy their neighbours, which lead back to the first node. The map prevents copying a node twice.
- **Hints:**
  - **Hint 1:** What would go wrong if you copied a neighbour every time you met it?
  - **Hint 2:** Keep a `Map` from each original node to its copy.
  - **Hint 3:** `copyOf(node)`: if the map has `node`, return its copy; else create `{ label, neighbors: [] }`, store it in the map **before** the neighbour loop, then push `copyOf(neighbour)` for each neighbour.
- **Starter code:**

  ```js
  function cloneGraph(start) {
    // TODO: DFS with a Map from original nodes to their copies
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Eventually Safe Nodes

- **Difficulty:** Intermediate
- **Concepts:** colours, cycle-feeding vertices
- **Problem description:** In a directed graph, a vertex is **safe** when every route starting there ends at a vertex with no outgoing arrows, with no way of going round a cycle forever. Write `safeVertices(graph)` that returns all safe vertices in increasing order.
- **Input:** `graph`, directed adjacency list.
- **Output:** A sorted array of the safe vertices.
- **Constraints:** `0 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  safeVertices([[1, 2], [2, 3], [5], [0], [5], [], []])
  Output: [2, 4, 5, 6]
  Input:  safeVertices([[0]])
  Output: []
  ```

- **Explanation:** Vertices 0, 1 and 3 reach the cycle 0, 1, 3 and are unsafe. Vertex 2 leads to 5, which leads nowhere; 4 leads to 5; 5 and 6 end at once.
- **Hints:**
  - **Hint 1:** A vertex is unsafe if it lies on a cycle or can reach one.
  - **Hint 2:** Give each vertex a state: unseen, in progress (or known unsafe), or known safe.
  - **Hint 3:** `isSafe(v)`: if `v` is not unseen return `state[v] === safe`; mark in progress; if any neighbour is not safe return `false`; otherwise mark safe, return `true`. A vertex left in progress stays unsafe.
- **Starter code:**

  ```js
  function safeVertices(graph) {
    // TODO: DFS with three states; collect vertices whose final state is safe
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Cells That Drain to Both Edges

- **Difficulty:** Intermediate
- **Concepts:** DFS from the borders inwards, reversing the direction of travel
- **Problem description:** `heights` is a grid of land heights. Rain on a cell flows to a neighbouring cell (up, down, left, right) of **equal or lower** height. The **north-west sea** touches the top row and left column; the **south-east sea** touches the bottom row and right column. Write `drainsToBoth(heights)` that lists every cell from which water can reach **both** seas, as `[row, col]` pairs in row-by-row order.
- **Input:** `heights`, a grid of numbers.
- **Output:** A list of `[row, col]` pairs.
- **Constraints:** `0 <= rows, columns <= 30`.
- **Example:**

  ```text
  Input:  drainsToBoth([[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]])
  Output: [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
  Input:  drainsToBoth([[7]])
  Output: [[0, 0]]
  ```

- **Explanation:** A single cell touches both seas. In the first grid, for example, the cell `(2,2)` with height 5 can flow down-left to the north-west sea and right to the south-east sea.
- **Hints:**
  - **Hint 1:** Instead of asking "where does each cell's water go", ask "which cells can water reach the sea from".
  - **Hint 2:** Walk **uphill** from the sea edges: a neighbour is allowed when its height is **at least** the current one.
  - **Hint 3:** Two `reach` grids. Flood from the top row and left column into `northWest`; from the bottom row and right column into `southEast`. The answer is every cell marked in both.
- **Starter code:**

  ```js
  function drainsToBoth(heights) {
    // TODO: two flood passes that move to equal or higher neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Count Distinct Island Shapes

- **Difficulty:** Intermediate
- **Concepts:** shape signature, recording moves and backtracking steps
- **Problem description:** Two islands have the **same shape** if one can be moved (not rotated or flipped) to lie exactly on the other. Write `countDistinctShapes(grid)` for a grid of `1` (land) and `0` (water) that returns the number of different island shapes.
- **Input:** `grid`, rows of `0` and `1`.
- **Output:** The number of distinct shapes.
- **Constraints:** `0 <= rows, columns <= 50`.
- **Example:**

  ```text
  Input:  countDistinctShapes([[1, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 1], [0, 0, 1, 0]])
  Output: 1
  Input:  countDistinctShapes([[1, 0, 1], [1, 0, 1], [0, 0, 0], [1, 1, 0]])
  Output: 2
  ```

- **Explanation:** In the first grid both islands are the same corner of three cells. In the second, two vertical pairs share a shape and the horizontal pair is different.
- **Hints:**
  - **Hint 1:** Find a text that is the same for islands of the same shape, wherever they sit.
  - **Hint 2:** Record the direction taken at every step from the island's first cell.
  - **Hint 3:** `explore` appends a letter for each move (`D`, `U`, `R`, `L`) before it recurses, and appends a marker such as `B` after the recursion returns, so that shapes with different branching differ. Count the distinct texts in a `Set`.
- **Starter code:**

  ```js
  function countDistinctShapes(grid) {
    // TODO: build a signature string per island and count the different ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Count Sub-Islands

- **Difficulty:** Intermediate
- **Concepts:** one walk over two grids, a flag that is kept while the flood finishes
- **Problem description:** Two maps of the same size, `mapA` and `mapB`, use `1` for land. An island of `mapB` is a **sub-island** if every one of its cells is also land in `mapA`. Write `countSubIslands(mapA, mapB)`.
- **Input:** `mapA`, `mapB`, grids of `0` and `1` with equal size.
- **Output:** The number of islands of `mapB` that are sub-islands.
- **Constraints:** `0 <= rows, columns <= 50`.
- **Example:**

  ```text
  Input:  countSubIslands([[1, 1, 1, 0, 0], [0, 1, 1, 1, 1], [0, 0, 0, 0, 0], [1, 0, 0, 0, 0], [1, 1, 0, 1, 1]],
                          [[1, 1, 1, 0, 0], [0, 0, 1, 1, 1], [0, 1, 0, 0, 0], [1, 0, 1, 1, 0], [0, 1, 0, 1, 0]])
  Output: 3
  Input:  countSubIslands([[1]], [[1]])
  Output: 1
  ```

- **Explanation:** Three islands of `mapB` lie entirely on land of `mapA`; the others have at least one cell over water.
- **Hints:**
  - **Hint 1:** Walk the islands of `mapB` only.
  - **Hint 2:** When you find a cell that is water in `mapA`, the island fails, but you still have to flood the rest of it.
  - **Hint 3:** `explore` returns a boolean: start with `ok = mapA[r][c] === 1`, call all four neighbours (do not stop early) and combine with `&&` only **after** the calls have run.
- **Starter code:**

  ```js
  function countSubIslands(mapA, mapB) {
    // TODO: flood each island of mapB and remember whether any cell was water in mapA
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Return the Cycle

- **Difficulty:** Intermediate
- **Concepts:** the current path as a list, slicing out a cycle
- **Problem description:** Write `findCycle(graph)` for a directed graph. If it has a cycle, return the vertices of one cycle in the order of the arrows (so the last vertex points back to the first). Use DFS from vertices `0, 1, 2, ...` and neighbours in list order, and return the cycle found **first**, starting at the vertex where the loop closes. If there is no cycle, return `[]`.
- **Input:** `graph`, directed adjacency list.
- **Output:** An array of vertices, or `[]`.
- **Constraints:** `0 <= graph.length <= 1000`.
- **Example:**

  ```text
  Input:  findCycle([[1], [2], [3], [1]])
  Output: [1, 2, 3]
  Input:  findCycle([[1], []])
  Output: []
  ```

- **Explanation:** The walk goes 0, 1, 2, 3, and then 3 points to 1, which is still on the path. The part of the path from 1 onwards is the cycle.
- **Hints:**
  - **Hint 1:** Keep the current path in an array (vertices entered but not left).
  - **Hint 2:** Which neighbour tells you a cycle exists, and where in the path does the cycle begin?
  - **Hint 3:** When a neighbour is on the path, return `path.slice(positionOfNeighbourInPath)`. Return that up through the callers; `null` means nothing found yet.
- **Starter code:**

  ```js
  function findCycle(graph) {
    // TODO: DFS with a path array; slice it when an on-path vertex is met again
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Find the Extra Cable

- **Difficulty:** Intermediate
- **Concepts:** route check before adding an edge, undirected cycle
- **Problem description:** Machines are connected by cables one at a time, in the order of `cables`. Each cable is `[a, b]`. Write `findExtraCable(cables)` that returns the **first** cable that connects two machines which were already connected by the earlier cables (so it is not needed). If every cable is needed, return `[]`.
- **Input:** `cables`, a list of pairs of machine numbers.
- **Output:** The first redundant cable, or `[]`.
- **Constraints:** `0 <= cables.length <= 200`; machine numbers are positive whole numbers.
- **Example:**

  ```text
  Input:  findExtraCable([[1, 2], [1, 3], [2, 3]])
  Output: [2, 3]
  Input:  findExtraCable([[1, 2], [2, 3]])
  Output: []
  ```

- **Explanation:** After cables 1-2 and 1-3, machines 2 and 3 are already connected through 1, so the third cable adds nothing.
- **Hints:**
  - **Hint 1:** Before adding a cable, ask whether its two ends are already joined.
  - **Hint 2:** That is a path-existence question on the graph built so far.
  - **Hint 3:** For each cable: DFS from `a` looking for `b` in the current adjacency lists (a `Map` from machine to neighbours). If found, return the cable; otherwise add it in both directions.
- **Starter code:**

  ```js
  function findExtraCable(cables) {
    // TODO: for each cable, test whether its ends are already connected
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Longest Same-Value Path

- **Difficulty:** Intermediate
- **Concepts:** chains returned upward, answer kept in an outer variable
- **Problem description:** Write `longestSameValuePath(root)` for a binary tree. A path joins two nodes through their parent-child links and may turn at a node; return the number of **edges** in the longest path in which **every node has the same value**. An empty tree and a single node give 0.
- **Input:** `root`, a node `{ value, left, right }` or `null`.
- **Output:** The number of edges.
- **Constraints:** At most 1000 nodes.
- **Example:**

  ```text
  Input:  longestSameValuePath(5 -> left 4 (children 1, 1), right 5 (right child 5))
  Output: 2
  Input:  longestSameValuePath(1 -> left 4 (children 4, 4), right 5 (right child 5))
  Output: 2
  ```

- **Explanation:** In the first tree the chain `5, 5, 5` down the right side has 2 edges. In the second, `4, 4, 4` turns at the middle node (left child 4, parent 4, right child 4).
- **Hints:**
  - **Hint 1:** For each node, what is the longest same-value chain that goes **down** from it?
  - **Hint 2:** A chain from a child extends the node's chain only when the child has the same value.
  - **Hint 3:** `down(node)` returns `1 +` child's chain for each side whose child has an equal value (else 0). The best path **through** this node is `leftChain + rightChain`; update `best` with it, and return the larger of the two chains.
- **Starter code:**

  ```js
  function longestSameValuePath(root) {
    // TODO: return the downward chain length; keep the best turning path outside
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Finish Order Without Recursion

- **Difficulty:** Intermediate
- **Concepts:** explicit stack, next-slot counter, postorder, recursion depth
- **Problem description:** Write `finishOrder(graph, start)` that returns the order in which vertices **finish** (the order in which a recursive DFS would leave them) for a directed graph, from `start`, **without recursion**. It must work on a chain of 100,000 vertices.
- **Input:** `graph`, directed adjacency list; `start`.
- **Output:** An array of the vertices reached, in finishing order.
- **Constraints:** `1 <= graph.length <= 200000`.
- **Example:**

  ```text
  Input:  finishOrder([[1, 2], [3], [3], []], 0)
  Output: [3, 1, 2, 0]
  Input:  finishOrder([[]], 0)
  Output: [0]
  ```

- **Explanation:** 0 goes to 1, then 3. Vertex 3 finishes first, then 1, then 2 (its neighbour 3 is done), then 0.
- **Hints:**
  - **Hint 1:** A vertex finishes after all its neighbours are used up. How can the stack tell?
  - **Hint 2:** Remember per vertex which neighbour to try next, so a vertex can stay on the stack while its neighbours are explored.
  - **Hint 3:** Look at the top `v`. If `nextSlot[v]` is within its list, take that neighbour, advance the slot, and push it if unvisited. Otherwise pop `v` and append it to the result.
- **Starter code:**

  ```js
  function finishOrder(graph, start) {
    // TODO: iterative DFS with a stack and a next-slot counter per vertex
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Subtree Sizes on a Deep Tree

- **Difficulty:** Intermediate
- **Concepts:** preorder with a stack, reversed order as a postorder substitute
- **Problem description:** Problem 20 asked for subtree sizes with recursion. Now the tree may be a chain of 100,000 vertices, which overflows the call stack. Write `deepSubtreeSizes(children)` for a tree rooted at 0, with `children[v]` the children of `v`, without recursion.
- **Input:** `children`, a tree rooted at 0.
- **Output:** An array `sizes` with `sizes[v]` the number of vertices in the subtree of `v`.
- **Constraints:** `1 <= children.length <= 200000`.
- **Example:**

  ```text
  Input:  deepSubtreeSizes([[1, 2], [3], [], []])
  Output: [4, 2, 1, 1]
  Input:  deepSubtreeSizes([[1], [2], []])
  Output: [3, 2, 1]
  ```

- **Explanation:** Vertex 0 owns all four vertices; vertex 1 owns itself and 3.
- **Hints:**
  - **Hint 1:** In a preorder list, every vertex appears after its parent.
  - **Hint 2:** So reading the list backwards meets every child before its parent.
  - **Hint 3:** Pop from a stack to build the preorder list. Set every size to 1, then go through the list from the end and add `sizes[v]` to the parent of `v` (or, loop over `children[v]` and add each child's size to `sizes[v]`).
- **Starter code:**

  ```js
  function deepSubtreeSizes(children) {
    // TODO: stack-based preorder, then accumulate in reverse
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Alien Alphabet Order

- **Difficulty:** Medium
- **Concepts:** building a graph from data, topological order, invalid input
- **Problem description:** An alien dictionary lists words in alphabetical order for an unknown alphabet. Write `alienOrder(words)` that returns a string with every letter that occurs, in an order consistent with the dictionary. Use this procedure so the answer is unique: compare each neighbouring pair of words and, at the first position where they differ, add an arrow `letterOfFirstWord -> letterOfSecondWord`; start DFS walks from letters in order of first appearance in the word list, follow arrows in the order they were added, and return the reverse finishing order. Return `''` if the list is contradictory: a cycle of arrows, or a longer word listed before its own prefix (`'abc'` before `'ab'`).
- **Input:** `words`, a list of lowercase words.
- **Output:** A string of letters, or `''`.
- **Constraints:** `0 <= words.length <= 100`; each word has 1 to 20 letters.
- **Example:**

  ```text
  Input:  alienOrder(['wrt', 'wrf', 'er', 'ett', 'rftt'])
  Output: 'wertf'
  Input:  alienOrder(['z', 'x', 'z'])
  Output: ''
  ```

- **Explanation:** The pairs give `t -> f`, `w -> e`, `r -> t`, `e -> r`. The walk from `w` goes `w, e, r, t, f`, which finishes in the reverse order, so the answer is `wertf`. In the second example `z` before `x` and `x` before `z` contradict.
- **Hints:**
  - **Hint 1:** Only the first differing letters of two neighbouring words tell you something.
  - **Hint 2:** Collect the letters first, then the arrows, then apply the topological-order method of Problem 25.
  - **Hint 3:** If `second` is a proper prefix of `first`, return `''`. Otherwise add the arrow once. Run the colour DFS; a gray neighbour means `''`.
- **Starter code:**

  ```js
  function alienOrder(words) {
    // TODO: letters, arrows from neighbouring words, then DFS with colours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Use Every Ticket Once

- **Difficulty:** Medium
- **Concepts:** Eulerian path, postorder insertion, sorted choices
- **Problem description:** A traveller holds flight tickets `[from, to]` and must use **every ticket exactly once**, starting at `'JFK'`. Write `rebuildItinerary(tickets)` that returns the airports in the order visited. When several itineraries exist, return the one that is smallest when compared airport by airport as text. A valid itinerary always exists.
- **Input:** `tickets`, a list of `[from, to]` pairs of airport codes.
- **Output:** An array of airport codes of length `tickets.length + 1`.
- **Constraints:** `1 <= tickets.length <= 300`.
- **Example:**

  ```text
  Input:  rebuildItinerary([['MUC', 'LHR'], ['JFK', 'MUC'], ['SFO', 'SJC'], ['LHR', 'SFO']])
  Output: ['JFK', 'MUC', 'LHR', 'SFO', 'SJC']
  Input:  rebuildItinerary([['JFK', 'SFO'], ['JFK', 'ATL'], ['SFO', 'ATL'], ['ATL', 'JFK'], ['ATL', 'SFO']])
  Output: ['JFK', 'ATL', 'JFK', 'SFO', 'ATL', 'SFO']
  ```

- **Explanation:** In the second example, going to `ATL` first (alphabetically smaller than `SFO`) is allowed because the tickets can still be completed: `JFK, ATL, JFK, SFO, ATL, SFO`.
- **Hints:**
  - **Hint 1:** Sort each airport's destinations so the smallest is tried first.
  - **Hint 2:** A greedy walk can get stuck at an airport with no way out while tickets remain. That dead end must be the **end** of the trip.
  - **Hint 3:** `visit(a)`: while `a` has unused destinations, remove the smallest and `visit` it; after the loop, append `a` to `route`. The answer is `route` reversed.
- **Starter code:**

  ```js
  function rebuildItinerary(tickets) {
    // TODO: sorted destination lists; DFS that appends an airport when it is stuck
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Largest Island After One Flip

- **Difficulty:** Medium
- **Concepts:** labelling components, combining neighbours without double counting
- **Problem description:** In a grid of `1` (land) and `0` (water) you may change **at most one** water cell into land. Write `largestAfterFlip(grid)` that returns the size of the largest island you can then have (cells connect up, down, left, right). If the grid has no water, return its number of cells.
- **Input:** `grid`, rows of `0` and `1`.
- **Output:** The largest possible island size.
- **Constraints:** `1 <= rows, columns <= 40`.
- **Example:**

  ```text
  Input:  largestAfterFlip([[1, 0], [0, 1]])
  Output: 3
  Input:  largestAfterFlip([[1, 1], [1, 1]])
  Output: 4
  ```

- **Explanation:** Flipping `(0,1)` joins the two single cells through it: 1 + 1 + 1 = 3. The second grid has no water to flip.
- **Hints:**
  - **Hint 1:** Flipping a cell merges the islands that touch it.
  - **Hint 2:** Give each island an id and a size first, so that each water cell can look up its neighbours' islands.
  - **Hint 3:** Flood each island, writing an id (2, 3, ...) in a copy and storing `sizes[id]`. For every water cell, add the sizes of the **distinct** ids among its four neighbours (use a `Set`), plus 1, and keep the maximum.
- **Starter code:**

  ```js
  function largestAfterFlip(grid) {
    // TODO: label and measure islands, then try every water cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Count Paths With a Target Sum

- **Difficulty:** Medium
- **Concepts:** DFS with state and undo, prefix counts on a path
- **Problem description:** A **downward path** in a binary tree starts at any node and moves only to children. Write `countPathsWithSum(root, target)` that returns how many downward paths have node values adding up to `target`. Paths need not start at the root or end at a leaf. Values can be negative.
- **Input:** `root`, a node `{ value, left, right }` or `null`; `target`, a number.
- **Output:** The number of such paths.
- **Constraints:** At most 1000 nodes.
- **Example:**

  ```text
  Input:  countPathsWithSum(10 -> left 5 (left 3 (3, -2), right 2 (right 1)), right -3 (right 11)), 8)
  Output: 3
  Input:  countPathsWithSum(null, 0)
  Output: 0
  ```

- **Explanation:** The paths are `5, 3`, `5, 2, 1` and `-3, 11`.
- **Hints:**
  - **Hint 1:** A path from an ancestor to the current node is the difference of two running totals taken along the way down.
  - **Hint 2:** Remember how many times each running total occurred on the way from the root to here.
  - **Hint 3:** Keep a `Map` of totals, starting with `0 -> 1`. At each node: `running += value`; add `counts.get(running - target)` to the answer; record `running`; visit the children; then **remove** this node's `running` from the map before returning.
- **Starter code:**

  ```js
  function countPathsWithSum(root, target) {
    // TODO: running totals with a map that is undone when leaving a node
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Exchange Rate Queries

- **Difficulty:** Medium
- **Concepts:** weighted graph, DFS multiplying along a path
- **Problem description:** Some exchange rates are known: `equations[i] = [a, b]` and `values[i]` mean `a / b = values[i]` (one `a` is worth `values[i]` of `b`). Write `answerQueries(equations, values, queries)` that answers each query `[x, y]` with `x / y`, or `-1` if it cannot be worked out. A currency known to the equations compared with itself is `1`; an unknown currency gives `-1`.
- **Input:** `equations`, `values`, `queries` as described.
- **Output:** An array of numbers, one per query.
- **Constraints:** `0 <= equations.length <= 20`; all rates are positive; the answers are exact in floating point for the tests.
- **Example:**

  ```text
  Input:  answerQueries([['a', 'b'], ['b', 'c']], [2, 3], [['a', 'c'], ['b', 'a'], ['a', 'e'], ['a', 'a']])
  Output: [6, 0.5, -1, 1]
  ```

- **Explanation:** `a/c = (a/b)(b/c) = 2 × 3 = 6`. `b/a` is the inverse of 2. `e` is unknown. `a/a` is 1.
- **Hints:**
  - **Hint 1:** Each currency is a vertex; each equation is an edge in both directions.
  - **Hint 2:** The edge `a -> b` has weight `a/b`, and `b -> a` has weight `1 / (a/b)`.
  - **Hint 3:** `walk(from, to, product)` returns the product when `from === to`; otherwise try each unvisited neighbour with `product * weight`. A query with an unknown currency returns `-1` before walking.
- **Starter code:**

  ```js
  function answerQueries(equations, values, queries) {
    // TODO: build a Map of weighted edges; DFS multiplying weights per query
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Sum of Distances in a Tree

- **Difficulty:** Medium
- **Concepts:** two DFS passes, re-rooting
- **Problem description:** A network of `n` machines forms a tree, given as undirected edges. For every machine, the **distance sum** is the sum of the number of cables on the path to every other machine. Write `sumOfDistances(n, edges)` that returns all `n` distance sums, faster than running a walk from every machine.
- **Input:** `n`, the number of machines; `edges`, the `n - 1` pairs.
- **Output:** An array of `n` numbers.
- **Constraints:** `1 <= n <= 3000`.
- **Example:**

  ```text
  Input:  sumOfDistances(6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]])
  Output: [8, 12, 6, 10, 10, 10]
  Input:  sumOfDistances(1, [])
  Output: [0]
  ```

- **Explanation:** From machine 0 the distances are 1, 1, 2, 2, 2 (sum 8). From machine 2 they are 2, 1, 1, 1, 1 (sum 6).
- **Hints:**
  - **Hint 1:** First compute, for root 0, the size of each subtree and the sum of distances to the vertices below each vertex.
  - **Hint 2:** Moving the root from a vertex to its child brings the child's whole subtree one step closer and every other vertex one step farther.
  - **Hint 3:** `answer[child] = answer[parent] - size[child] + (n - size[child])`. A second DFS from the root applies this down the tree, starting with `answer[0] = down[0]`.
- **Starter code:**

  ```js
  function sumOfDistances(n, edges) {
    // TODO: pass 1: sizes and downward sums; pass 2: re-root from parent to child
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Longest Cycle in a Successor Graph

- **Difficulty:** Medium
- **Concepts:** DFS along a single path, step stamps, cycle length
- **Problem description:** Every vertex `v` has at most one outgoing arrow: `next[v]` is its target, or `-1` for none. Write `longestCycle(next)` that returns the number of vertices in the longest cycle, or `-1` if the graph has no cycle. Do it in O(n) time.
- **Input:** `next`, an array of targets or `-1`.
- **Output:** The longest cycle length, or `-1`.
- **Constraints:** `1 <= next.length <= 100000`; a vertex may point to itself, which is a cycle of length 1.
- **Example:**

  ```text
  Input:  longestCycle([3, 3, 4, 2, 3])
  Output: 3
  Input:  longestCycle([2, -1, 3, 1])
  Output: -1
  ```

- **Explanation:** In the first graph `2 -> 4 -> 3 -> 2` is a cycle of three. The second graph is a chain that ends at vertex 1.
- **Hints:**
  - **Hint 1:** From any vertex there is only one way to go, so the walk is a single path.
  - **Hint 2:** Stamp every new vertex with a running step number. Meeting a vertex stamped **in this same walk** closes a cycle.
  - **Hint 3:** For each unstamped `s`: `walkStart = clock`; follow `next` while the vertex is not `-1` and unstamped, stamping with `clock` and incrementing. If it stops on a stamped vertex `v` with `stamp[v] >= walkStart`, the cycle length is `clock - stamp[v]`.
- **Starter code:**

  ```js
  function longestCycle(next) {
    // TODO: walk each unvisited start, stamping steps, and measure cycles
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Stones That Can Be Removed

- **Difficulty:** Medium
- **Concepts:** components of an implicit graph, counting
- **Problem description:** Stones lie at distinct grid points `[row, col]`. A stone can be removed if another stone remains in the same row or the same column. Write `removableStones(stones)` that returns the largest number of stones that can be removed.
- **Input:** `stones`, a list of `[row, col]` pairs.
- **Output:** The maximum number of removals.
- **Constraints:** `0 <= stones.length <= 1000`.
- **Example:**

  ```text
  Input:  removableStones([[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]])
  Output: 5
  Input:  removableStones([[0, 0]])
  Output: 0
  ```

- **Explanation:** All six stones are linked through shared rows and columns, so five can go and one stays.
- **Hints:**
  - **Hint 1:** Treat each stone as a vertex; two stones are linked when they share a row or a column.
  - **Hint 2:** In a linked group you can always remove stones until one is left.
  - **Hint 3:** Answer = number of stones - number of groups. Count groups with the outer-loop component walk; neighbours of stone `i` are the stones `j` with the same `row` or `col` (check all pairs).
- **Starter code:**

  ```js
  function removableStones(stones) {
    // TODO: count components of stones that share a row or column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Place Cameras in a Tree

- **Difficulty:** Medium
- **Concepts:** three states returned upward, greedy postorder
- **Problem description:** A camera on a binary-tree node watches that node, its parent and its children. Write `minCameras(root)` that returns the fewest cameras that watch every node.
- **Input:** `root`, a node `{ value, left, right }` or `null`.
- **Output:** The minimum number of cameras.
- **Constraints:** At most 1000 nodes.
- **Example:**

  ```text
  Input:  minCameras(chain of 4 nodes: a -> b -> c -> d, each the left child of the previous)
  Output: 2
  Input:  minCameras(null)
  Output: 0
  ```

- **Explanation:** One camera cannot watch a chain of four: it reaches only three consecutive nodes. Two do.
- **Hints:**
  - **Hint 1:** Cameras on leaves waste coverage; a leaf's parent is a better spot.
  - **Hint 2:** Let each call report one of three states for its node: not watched, has a camera, or watched without a camera.
  - **Hint 3:** An empty child counts as "watched". If any child is "not watched": add a camera here, return "has camera". Else if any child has a camera: return "watched". Else return "not watched". After the root call, add one more camera if the root is "not watched".
- **Starter code:**

  ```js
  function minCameras(root) {
    // TODO: postorder DFS returning one of three states per node
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a DFS Toolkit

- **Difficulty:** Medium
- **Concepts:** class design, reusing the same walk for different questions
- **Problem description:** Write a class `DfsToolkit` for a directed graph with vertices `0..n-1`. `new DfsToolkit(n)` starts with no arrows. Methods: `addEdge(from, to)`; `order(start)` (the DFS entry order); `canReach(from, to)` (boolean); `hasCycle()`; `topologicalOrder()` (reverse finishing order with walks started from `0, 1, ...`, or `null` if there is a cycle); and `times(start)` (an object `{ entry, exit }` of arrays, with `-1` for vertices not reached; the clock ticks on both entry and exit).
- **Input:** As above.
- **Output:** As above.
- **Constraints:** `1 <= n <= 1000`.
- **Example:**

  ```text
  Input:  edges 0->1, 0->2, 1->3, 2->3 added to new DfsToolkit(4)
          order(0)            -> [0, 1, 3, 2]
          topologicalOrder()  -> [0, 2, 1, 3]
          times(0)            -> { entry: [0, 1, 5, 2], exit: [7, 4, 6, 3] }
  Input:  then addEdge(3, 0)
          hasCycle()          -> true
          topologicalOrder()  -> null
  ```

- **Explanation:** Entry times follow the entry order; exit times count the vertices as they are left. After the arrow `3 -> 0` the graph has a cycle, so there is no topological order.
- **Hints:**
  - **Hint 1:** Store the adjacency list in the constructor and keep the walk code in small private-style helper methods.
  - **Hint 2:** Several questions are one walk with different work on entry or exit.
  - **Hint 3:** Write `order` and `times` as recursive walks. `canReach` is `order(from).includes(to)`-style logic with early exit. `hasCycle` and `topologicalOrder` share a three-colour walk that records a cycle flag and the finishing order.
- **Starter code:**

  ```js
  class DfsToolkit {
    constructor(vertexCount) {
      // TODO: create an empty adjacency list
    }

    addEdge(from, to) {
      // TODO: record the arrow
    }

    order(start) {
      // TODO: DFS entry order from start
    }

    canReach(from, to) {
      // TODO: boolean
    }

    hasCycle() {
      // TODO: boolean
    }

    topologicalOrder() {
      // TODO: array, or null when there is a cycle
    }

    times(start) {
      // TODO: { entry, exit }
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

- [ ] I can write recursive DFS with a visited set without looking.
- [ ] I can count components on a graph and on a grid.
- [ ] I can write flood fill with correct guards in the correct order.
- [ ] I can turn recursion into an explicit stack.
- [ ] I can detect cycles in directed and undirected graphs.
- [ ] I can produce a topological order and say when none exists.
- [ ] I can compute and use entry and exit times.
- [ ] I can pass state down and return answers up in a tree.
- [ ] I can say when DFS is the wrong tool (shortest paths).

## Solutions and Explanations

### Solution 01: Depth-First Visit Order

```js
const assert = require('node:assert/strict');

function visitOrder(graph, start) {
  const visited = new Set();
  const order = [];

  function visit(vertex) {
    visited.add(vertex);
    order.push(vertex);
    for (const next of graph[vertex]) {
      if (!visited.has(next)) {
        visit(next);
      }
    }
  }

  visit(start);
  return order;
}

assert.deepEqual(visitOrder([[1, 2], [0, 3], [0], [1]], 0), [0, 1, 3, 2]);
assert.deepEqual(visitOrder([[]], 0), [0]);
assert.deepEqual(visitOrder([[1], [0], []], 0), [0, 1]); // additional test: unreachable vertex 2
console.log('Solution 01: all tests passed');
```

**Approach:** Mark and record the vertex when it is entered, then dive into each neighbour that is not yet marked. The mark is what stops 0, 1, 0, 1 forever.

**Dry run (graph `[[1, 2], [0, 3], [0], [1]]`):**

| Call | order after entering | neighbours checked |
|---|---|---|
| `visit(0)` | 0 | 1 new |
| `visit(1)` | 0 1 | 0 seen, 3 new |
| `visit(3)` | 0 1 3 | 1 seen |
| back in `visit(0)` | 0 1 3 | 2 new |
| `visit(2)` | 0 1 3 2 | 0 seen |

**Time complexity:** O(V + E), where V is the number of vertices and E the number of edges: each vertex is entered once and each list entry is read once.

**Space complexity:** O(V) auxiliary: the visited set, the order, and a call stack up to V deep.

**Edge cases:** A lone vertex returns `[start]`; unreachable vertices never appear.

**Additional test:** `visitOrder([[1], [0], []], 0)` returns `[0, 1]`.

### Solution 02: Is There a Route

```js
const assert = require('node:assert/strict');

function isRoutePossible(graph, start, goal) {
  const visited = new Set();

  function visit(vertex) {
    if (vertex === goal) {
      return true;
    }
    visited.add(vertex);
    for (const next of graph[vertex]) {
      if (!visited.has(next) && visit(next)) {
        return true;
      }
    }
    return false;
  }

  return visit(start);
}

const streets = [[1], [2], [], [0]];
assert.equal(isRoutePossible(streets, 0, 2), true);
assert.equal(isRoutePossible(streets, 0, 3), false);
assert.equal(isRoutePossible(streets, 3, 3), true); // additional test: start is the goal
console.log('Solution 02: all tests passed');
```

**Approach:** The walk returns `true` when it stands on the goal, and every caller passes a `true` straight up, so the search stops early. `false` is returned only after all neighbours failed. A vertex marked visited is never tried again, which also makes loops safe.

**Dry run (route 0 to 2):**

| Call | check | result |
|---|---|---|
| `visit(0)` | not goal, mark, neighbour 1 new | calls `visit(1)` |
| `visit(1)` | not goal, mark, neighbour 2 new | calls `visit(2)` |
| `visit(2)` | equals goal | returns `true` |
| back in `visit(1)` | `true` received | returns `true` |
| back in `visit(0)` | `true` received | returns `true` |

**Time complexity:** O(V + E) worst case (n = vertices plus edges); often less because of the early exit.

**Space complexity:** O(V) auxiliary: visited set and recursion depth.

**Edge cases:** `start === goal` is `true` immediately; a goal that only points *to* the start is unreachable in a directed graph.

**Additional test:** `isRoutePossible(streets, 3, 3)` is `true`.

### Solution 03: Count Reachable Machines

```js
const assert = require('node:assert/strict');

function countReachable(graph, start) {
  const visited = new Set();

  function visit(vertex) {
    visited.add(vertex);
    for (const next of graph[vertex]) {
      if (!visited.has(next)) {
        visit(next);
      }
    }
  }

  visit(start);
  return visited.size;
}

const links = [[1], [2], [], [0]];
assert.equal(countReachable(links, 0), 3);
assert.equal(countReachable(links, 2), 1);
assert.equal(countReachable(links, 3), 4); // additional test: 3 leads to 0, 1, 2
console.log('Solution 03: all tests passed');
```

**Approach:** The visited set contains exactly the vertices that were entered, so its size is the answer. No separate counter is needed.

**Dry run (start 3):**

| Step | visited |
|---|---|
| enter 3 | {3} |
| neighbour 0 | {3, 0} |
| neighbour 1 | {3, 0, 1} |
| neighbour 2 | {3, 0, 1, 2} |
| return `size` | 4 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** A vertex with no outgoing links gives 1.

**Additional test:** `countReachable(links, 3)` is `4`.

### Solution 04: Explicit Stack Order

```js
const assert = require('node:assert/strict');

function stackOrder(graph, start) {
  const visited = new Set();
  const order = [];
  const stack = [start];

  while (stack.length > 0) {
    const vertex = stack.pop();
    if (visited.has(vertex)) {
      continue;
    }
    visited.add(vertex);
    order.push(vertex);
    for (let slot = graph[vertex].length - 1; slot >= 0; slot -= 1) {
      stack.push(graph[vertex][slot]);
    }
  }
  return order;
}

assert.deepEqual(stackOrder([[2, 1], [0, 3], [0], [1]], 0), [0, 2, 1, 3]);
assert.deepEqual(stackOrder([[]], 0), [0]);
assert.deepEqual(stackOrder([[1, 2], [0, 3], [0], [1]], 0), [0, 1, 3, 2]); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** The stack replaces the call stack. Neighbours are pushed from last to first, so the first neighbour is on top and is popped next. A vertex can sit on the stack twice (pushed by two different neighbours), so the visited check happens when it is **popped**: only the first pop counts.

**Dry run (graph `[[2, 1], [0, 3], [0], [1]]`):**

| Step | popped | stack after pushes (top at right) | order |
|---|---|---|---|
| 1 | 0 | 1 2 | 0 |
| 2 | 2 | 1 0 | 0 2 |
| 3 | 0 (seen, skip) | 1 | 0 2 |
| 4 | 1 | 3 0 | 0 2 1 |
| 5 | 0 (skip), then 3 | (empty) | 0 2 1 3 |

**Time complexity:** O(V + E): every list entry is pushed once.

**Space complexity:** O(V + E) auxiliary in the worst case, because duplicates can be on the stack.

**Edge cases:** Isolated start gives `[start]`; stale duplicates are skipped by the visited check.

**Additional test:** the list order `[1, 2]` gives `[0, 1, 3, 2]`.

### Solution 05: Count the Islands

```js
const assert = require('node:assert/strict');

function countIslands(grid) {
  const rows = grid.length;
  const cols = rows === 0 ? 0 : grid[0].length;
  const seen = grid.map((line) => line.map(() => false));

  function explore(row, col) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return;
    }
    if (grid[row][col] !== 1 || seen[row][col]) {
      return;
    }
    seen[row][col] = true;
    explore(row + 1, col);
    explore(row - 1, col);
    explore(row, col + 1);
    explore(row, col - 1);
  }

  let islands = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (grid[row][col] === 1 && !seen[row][col]) {
        islands += 1;
        explore(row, col);
      }
    }
  }
  return islands;
}

assert.equal(countIslands([[1, 1, 0], [0, 1, 0], [0, 0, 1]]), 2);
assert.equal(countIslands([[0, 0]]), 0);
assert.equal(countIslands([]), 0);
assert.equal(countIslands([[1, 0, 1], [0, 0, 0], [1, 0, 1]]), 4); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** The double loop finds the first unseen land cell of each island, counts it, and floods the island so its other cells never count again. The bounds are tested before the cell is read.

**Dry run (grid `[[1,1,0],[0,1,0],[0,0,1]]`):**

| Step | cell | action | islands |
|---|---|---|---|
| 1 | (0,0) | land, unseen: count, flood (0,0), (0,1), (1,1) | 1 |
| 2 | (0,1), (0,2) | seen or water | 1 |
| 3 | (1,0), (1,1), (1,2) | water or seen | 1 |
| 4 | (2,2) | land, unseen: count, flood | 2 |

**Time complexity:** O(R × C), where R and C are the rows and columns: each cell is marked once and examined a constant number of times.

**Space complexity:** O(R × C) auxiliary for `seen` and the recursion.

**Edge cases:** An empty grid has `cols = 0` and the loops never run; diagonal land does not connect.

**Additional test:** four corner cells give 4.

### Solution 06: Paint the Region

```js
const assert = require('node:assert/strict');

function paintRegion(grid, row, col, newColor) {
  const copy = grid.map((line) => line.slice());
  const oldColor = copy[row][col];

  function fill(r, c) {
    if (r < 0 || r >= copy.length || c < 0 || c >= copy[0].length) {
      return;
    }
    if (copy[r][c] !== oldColor) {
      return;
    }
    copy[r][c] = newColor;
    fill(r + 1, c);
    fill(r - 1, c);
    fill(r, c + 1);
    fill(r, c - 1);
  }

  fill(row, col);
  return copy;
}

const original = [[1, 1, 0], [1, 0, 0], [1, 1, 1]];
assert.deepEqual(paintRegion(original, 0, 0, 5), [[5, 5, 0], [5, 0, 0], [5, 5, 5]]);
assert.deepEqual(paintRegion([[2]], 0, 0, 9), [[9]]);
assert.deepEqual(original, [[1, 1, 0], [1, 0, 0], [1, 1, 1]]); // original unchanged
assert.deepEqual(paintRegion(original, 1, 1, 7), [[1, 1, 7], [1, 7, 7], [1, 1, 1]]); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** Copy each row so the caller's grid is safe, remember the colour being replaced, and spread through cells of that colour. Painting a cell with `newColor` is the visited mark: a painted cell no longer has `oldColor`, which only works because `newColor` is different from `oldColor` (Problem 14 removes that promise).

**Dry run (paint (0,0) with 5):**

| Step | cell | action |
|---|---|---|
| 1 | (0,0) | colour 1 = old: paint 5 |
| 2 | (1,0), (2,0), (2,1), (2,2) | all 1: paint 5, one after another |
| 3 | (0,1) | 1: paint 5 |
| 4 | (0,2), (1,1), (1,2) | 0 differs: stop |

**Time complexity:** O(R × C) for the copy and the fill.

**Space complexity:** O(R × C) for the copy, and the recursion can be that deep.

**Edge cases:** A one-cell grid; a region that is the whole grid.

**Additional test:** painting the zero region at (1,1) with 7 gives `[[1,1,7],[1,7,7],[1,1,1]]`.

### Solution 07: Area of One Island

```js
const assert = require('node:assert/strict');

function islandArea(grid, row, col) {
  const seen = grid.map((line) => line.map(() => false));

  function explore(r, c) {
    if (r < 0 || r >= grid.length || c < 0 || c >= grid[0].length) {
      return 0;
    }
    if (grid[r][c] !== 1 || seen[r][c]) {
      return 0;
    }
    seen[r][c] = true;
    return 1 + explore(r + 1, c) + explore(r - 1, c) + explore(r, c + 1) + explore(r, c - 1);
  }

  return explore(row, col);
}

const map = [[1, 1, 0], [0, 1, 0], [0, 0, 1]];
assert.equal(islandArea(map, 0, 0), 3);
assert.equal(islandArea(map, 0, 2), 0);
assert.equal(islandArea(map, 2, 2), 1);
assert.equal(islandArea([[1, 1], [1, 1]], 1, 0), 4); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** Each call returns how many new land cells it discovered: 0 when it returns early, otherwise 1 for itself plus what its four neighbours discover. Because the cell is marked before the neighbours run, no cell is counted twice.

**Dry run (start (0,0)):**

| Call | returns |
|---|---|
| `explore(0,0)` | 1 + calls on neighbours |
| `explore(1,0)` | water: 0 |
| `explore(0,1)` | 1 + calls; its neighbour (1,1) returns 1 |
| `explore(1,1)` | 1 (all its other neighbours are water or seen) |
| total | 1 + 0 + (1 + 1) = 3 |

**Time complexity:** O(R × C).

**Space complexity:** O(R × C) auxiliary.

**Edge cases:** A water start returns 0; a full grid returns R × C.

**Additional test:** a 2 by 2 block of land has area `4`.

### Solution 08: Stamp the Entry Times

```js
const assert = require('node:assert/strict');

function entryTimes(graph, start) {
  const times = graph.map(() => -1);
  let clock = 0;

  function visit(vertex) {
    times[vertex] = clock;
    clock += 1;
    for (const next of graph[vertex]) {
      if (times[next] === -1) {
        visit(next);
      }
    }
  }

  visit(start);
  return times;
}

assert.deepEqual(entryTimes([[2, 1], [0], [0, 3], [2]], 0), [0, 3, 1, 2]);
assert.deepEqual(entryTimes([[], [0]], 0), [0, -1]);
assert.deepEqual(entryTimes([[1], [0, 2], [1]], 2), [2, 1, 0]); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** The `times` array doubles as the visited set: `-1` means not yet entered. The counter `clock` lives outside `visit`, so every call sees and increases the same number.

**Dry run (graph `[[2, 1], [0], [0, 3], [2]]`):**

| Call | times[v] set | clock after |
|---|---|---|
| `visit(0)` | times[0] = 0 | 1 |
| `visit(2)` | times[2] = 1 | 2 |
| `visit(3)` | times[3] = 2 | 3 |
| back in 2, then 0: `visit(1)` | times[1] = 3 | 4 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary (times array, recursion depth).

**Edge cases:** Vertices that cannot be reached keep `-1`.

**Additional test:** from the end of a path, `[[1],[0,2],[1]]` from 2 gives `[2, 1, 0]`.

### Solution 09: Count the Visit Calls

```js
const assert = require('node:assert/strict');

function countVisitCalls(graph, start) {
  const visited = new Set();
  let calls = 0;

  function visit(vertex) {
    calls += 1;
    if (visited.has(vertex)) {
      return;
    }
    visited.add(vertex);
    for (const next of graph[vertex]) {
      visit(next);
    }
  }

  visit(start);
  return calls;
}

assert.equal(countVisitCalls([[1, 2], [0, 2], [0, 1]], 0), 7);
assert.equal(countVisitCalls([[]], 0), 1);
assert.equal(countVisitCalls([[1], [0], [3], [2]], 0), 3); // additional test: 1 + 2 list entries
console.log('Solution 09: all tests passed');
```

**Approach:** Every list entry of a reached vertex causes exactly one call, whether or not it returns at once. So the total is `1 + (sum of the list lengths of the reached vertices)`. That sum is 2E for an undirected graph, which is why the cost of DFS is O(V + E).

**Dry run (triangle from 0):**

| Call | calls so far | action |
|---|---|---|
| `visit(0)` | 1 | marks 0, calls 1 and 2 |
| `visit(1)` | 2 | marks 1, calls 0 and 2 |
| `visit(0)` | 3 | seen, returns |
| `visit(2)` | 4 | marks 2, calls 0 and 1 |
| `visit(0)`, `visit(1)` | 5, 6 | seen, return |
| `visit(2)` (from 0's list) | 7 | seen, returns |

**Time complexity:** O(V + E) calls, each O(1) apart from the loop.

**Space complexity:** O(V) auxiliary.

**Edge cases:** A lone vertex gives 1; unreached components add nothing.

**Additional test:** the pair `0-1` gives `3` calls.

### Solution 10: Count the Components

```js
const assert = require('node:assert/strict');

function countComponents(graph) {
  const visited = new Set();

  function visit(vertex) {
    visited.add(vertex);
    for (const next of graph[vertex]) {
      if (!visited.has(next)) {
        visit(next);
      }
    }
  }

  let components = 0;
  for (let vertex = 0; vertex < graph.length; vertex += 1) {
    if (!visited.has(vertex)) {
      components += 1;
      visit(vertex);
    }
  }
  return components;
}

assert.equal(countComponents([[1], [0], [3], [2], []]), 3);
assert.equal(countComponents([]), 0);
assert.equal(countComponents([[1, 2], [0, 2], [0, 1]]), 1); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** One walk marks one whole component. The outer loop starts a new walk only from a vertex that no earlier walk reached; each such start is one more component.

**Dry run (graph `[[1],[0],[3],[2],[]]`):**

| vertex | visited before | action | components |
|---|---|---|---|
| 0 | {} | start, marks 0 and 1 | 1 |
| 1 | {0,1} | skip | 1 |
| 2 | {0,1} | start, marks 2 and 3 | 2 |
| 3 | {0,1,2,3} | skip | 2 |
| 4 | {0,1,2,3} | start, marks 4 | 3 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** No vertices gives 0; every vertex alone gives V.

**Additional test:** a triangle is `1` component.

### Solution 11: Label Each Component

```js
const assert = require('node:assert/strict');

function componentLabels(graph) {
  const labels = graph.map(() => -1);

  function visit(vertex, label) {
    labels[vertex] = label;
    for (const next of graph[vertex]) {
      if (labels[next] === -1) {
        visit(next, label);
      }
    }
  }

  let nextLabel = 0;
  for (let vertex = 0; vertex < graph.length; vertex += 1) {
    if (labels[vertex] === -1) {
      visit(vertex, nextLabel);
      nextLabel += 1;
    }
  }
  return labels;
}

assert.deepEqual(componentLabels([[1], [0], [3], [2], []]), [0, 0, 1, 1, 2]);
assert.deepEqual(componentLabels([]), []);
assert.deepEqual(componentLabels([[2], [], [0]]), [0, 1, 0]); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** The `labels` array is both the answer and the visited record: `-1` means not yet reached. Each walk writes its own label on every vertex it enters, and the label number only grows when the outer loop starts a new walk.

**Dry run (graph `[[1],[0],[3],[2],[]]`):**

| vertex | labels before | action | nextLabel after |
|---|---|---|---|
| 0 | -1 -1 -1 -1 -1 | visit(0, 0) labels 0 and 1 | 1 |
| 1 | 0 0 -1 -1 -1 | already labelled | 1 |
| 2 | 0 0 -1 -1 -1 | visit(2, 1) labels 2 and 3 | 2 |
| 4 | 0 0 1 1 -1 | visit(4, 2) | 3 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary beyond the output (recursion depth).

**Edge cases:** An empty graph returns `[]`; vertices 0 and 2 can share a label even when vertex 1 sits between them.

**Additional test:** `componentLabels([[2], [], [0]])` is `[0, 1, 0]`.

### Solution 12: Largest Island Area

```js
const assert = require('node:assert/strict');

function largestIslandArea(grid) {
  const rows = grid.length;
  const cols = rows === 0 ? 0 : grid[0].length;
  const seen = grid.map((line) => line.map(() => false));

  function explore(row, col) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return 0;
    }
    if (grid[row][col] !== 1 || seen[row][col]) {
      return 0;
    }
    seen[row][col] = true;
    return 1 + explore(row + 1, col) + explore(row - 1, col) + explore(row, col + 1) + explore(row, col - 1);
  }

  let best = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      best = Math.max(best, explore(row, col));
    }
  }
  return best;
}

assert.equal(largestIslandArea([[1, 1, 0, 1], [0, 1, 0, 1], [0, 0, 0, 1], [1, 0, 0, 1]]), 4);
assert.equal(largestIslandArea([[0, 0]]), 0);
assert.equal(largestIslandArea([]), 0);
assert.equal(largestIslandArea([[1, 0], [0, 1]]), 1); // additional test: diagonal cells
console.log('Solution 12: all tests passed');
```

**Approach:** `explore` returns the area it discovers and returns 0 for water and for seen cells. So calling it from every cell is safe: only the first call into an island returns a positive area, and `Math.max` keeps the biggest.

**Dry run (first example):**

| cell | explore returns | best |
|---|---|---|
| (0,0) | 3 (cells (0,0), (0,1), (1,1)) | 3 |
| (0,1), (1,1) | 0 (already seen) | 3 |
| (0,3) | 4 (the right column) | 4 |
| (3,0) | 1 | 4 |

**Time complexity:** O(R × C).

**Space complexity:** O(R × C) auxiliary.

**Edge cases:** No land gives 0; an empty grid gives 0.

**Additional test:** diagonal cells are separate islands, so the answer is `1`.

### Solution 13: Is the Network Connected

```js
const assert = require('node:assert/strict');

function isConnected(graph) {
  if (graph.length === 0) {
    return true;
  }
  const visited = new Set();

  function visit(vertex) {
    visited.add(vertex);
    for (const next of graph[vertex]) {
      if (!visited.has(next)) {
        visit(next);
      }
    }
  }

  visit(0);
  return visited.size === graph.length;
}

assert.equal(isConnected([[1], [0, 2], [1]]), true);
assert.equal(isConnected([[1], [0], []]), false);
assert.equal(isConnected([]), true);
assert.equal(isConnected([[]]), true); // additional test: one machine
console.log('Solution 13: all tests passed');
```

**Approach:** In an undirected graph, if a walk from vertex 0 reaches every vertex, then every vertex can reach 0 and therefore each other. So one walk and one comparison of counts is enough; there is no need to count components.

**Dry run (graph `[[1],[0],[]]`):**

| Step | visited |
|---|---|
| visit 0 | {0} |
| visit 1 (neighbour of 0) | {0, 1} |
| neighbour 0 of 1 is seen | {0, 1} |
| compare `2 === 3` | false |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** No vertices is `true` by the statement; a single vertex is `true`.

**Additional test:** `isConnected([[]])` is `true`.

### Solution 14: Fix the Same-Colour Loop

```js
const assert = require('node:assert/strict');

function fillInPlace(grid, row, col, newColor) {
  const oldColor = grid[row][col];
  if (oldColor === newColor) {
    return grid; // painting would not change the colour, so the visited mark would never appear
  }
  function paint(r, c) {
    if (r < 0 || r >= grid.length || c < 0 || c >= grid[0].length) {
      return;
    }
    if (grid[r][c] !== oldColor) {
      return;
    }
    grid[r][c] = newColor;
    paint(r + 1, c);
    paint(r - 1, c);
    paint(r, c + 1);
    paint(r, c - 1);
  }
  paint(row, col);
  return grid;
}

assert.deepEqual(fillInPlace([[1, 1], [0, 1]], 0, 0, 1), [[1, 1], [0, 1]]);
assert.deepEqual(fillInPlace([[1, 1], [0, 1]], 0, 0, 4), [[4, 4], [0, 4]]);
const same = [[3]];
assert.equal(fillInPlace(same, 0, 0, 3), same); // additional test: same object returned
console.log('Solution 14: all tests passed');
```

**Approach:** The function uses the painted colour as the visited mark: a painted cell stops matching `oldColor`. When `newColor === oldColor` the mark never appears, so each cell keeps matching and the four neighbours call each other forever. The fix is one guard: if there is nothing to change, return at once.

**Dry run (call with `newColor` 1 on `[[1,1],[0,1]]`):**

| Step | action |
|---|---|
| read | oldColor = 1, newColor = 1 |
| guard | equal, so return the grid |
| without the guard | paint(0,0) sets 1, calls paint(1,0) = 0 stops, paint(0,1) sets 1, calls paint(0,0), which still equals the old colour, and so on without end |

**Time complexity:** O(R × C) with the guard (R rows, C columns); each cell is painted once.

**Space complexity:** O(R × C) auxiliary for the recursion in the worst case.

**Edge cases:** Same colour returns the same object; a one-cell grid.

**Additional test:** the returned value `===` the input object when the colour is unchanged.

### Solution 15: Maze Exit Exists

```js
const assert = require('node:assert/strict');

function canEscape(maze) {
  const rows = maze.length;
  const cols = maze[0].length;
  const seen = maze.map((line) => line.split('').map(() => false));

  function explore(row, col) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return false;
    }
    if (maze[row][col] === '#' || seen[row][col]) {
      return false;
    }
    if (maze[row][col] === 'E') {
      return true;
    }
    seen[row][col] = true;
    return explore(row + 1, col) || explore(row - 1, col) || explore(row, col + 1) || explore(row, col - 1);
  }

  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (maze[row][col] === 'S') {
        return explore(row, col);
      }
    }
  }
  return false;
}

assert.equal(canEscape(['S.#', '..#', '#.E']), true);
assert.equal(canEscape(['S#E']), false);
assert.equal(canEscape(['SE']), true);
assert.equal(canEscape(['S.#.', '##.E']), false); // additional test: only a diagonal gap
console.log('Solution 15: all tests passed');
```

**Approach:** Find `S`, then run a grid DFS where a wall, the outside and seen cells return `false`, `E` returns `true`, and an open cell returns `true` if any neighbour does. `||` stops at the first success, so the search ends early.

**Dry run (maze `['S.#', '..#', '#.E']`):**

| Call | cell | result |
|---|---|---|
| explore(0,0) | `S`, mark | tries down first |
| explore(1,0) | `.`, mark | down (2,0) is a wall, then up is seen, then right |
| explore(1,1) | `.`, mark | down |
| explore(2,1) | `.`, mark | right |
| explore(2,2) | `E` | returns `true`, passed up all the way |

**Time complexity:** O(R × C).

**Space complexity:** O(R × C) auxiliary.

**Edge cases:** `S` next to `E`; an exit behind a diagonal-only gap is unreachable.

**Additional test:** `['S.#.', '##.E']` is `false`.

### Solution 16: List Every Route

```js
const assert = require('node:assert/strict');

function allRoutes(graph, start, goal) {
  const routes = [];
  const path = [];

  function explore(vertex) {
    path.push(vertex);
    if (vertex === goal) {
      routes.push([...path]);
    } else {
      for (const next of graph[vertex]) {
        explore(next);
      }
    }
    path.pop();
  }

  explore(start);
  return routes;
}

assert.deepEqual(allRoutes([[1, 2], [3], [3], []], 0, 3), [[0, 1, 3], [0, 2, 3]]);
assert.deepEqual(allRoutes([[1], []], 1, 0), []);
assert.deepEqual(allRoutes([[1], []], 0, 0), [[0]]);
assert.deepEqual(allRoutes([[1, 2], [2], []], 0, 2), [[0, 1, 2], [0, 2]]); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** The shared `path` is the current route. A vertex is pushed on entering and popped on leaving, so a different route can use it again. At the goal a **copy** is recorded, because `path` keeps changing. The graph has no cycles, so no visited set is needed.

**Dry run (graph `[[1,2],[3],[3],[]]`, goal 3):**

| Step | path | action |
|---|---|---|
| explore(0) | 0 | try 1 |
| explore(1) | 0 1 | try 3 |
| explore(3) | 0 1 3 | goal: record [0,1,3], pop |
| pop 1, try 2 | 0 2 | then 3 |
| explore(3) | 0 2 3 | goal: record [0,2,3], pop |

**Time complexity:** O(number of routes × route length) at best; the number of routes can be exponential in V.

**Space complexity:** O(V) auxiliary for `path`; the output is extra.

**Edge cases:** A goal that cannot be reached gives `[]`; start equal to goal gives `[[start]]`.

**Additional test:** a graph with a direct edge and a longer way returns both.

### Solution 17: Count Good Nodes

```js
const assert = require('node:assert/strict');

function node(value, left = null, right = null) {
  return { value, left, right };
}

function countGoodNodes(root) {
  function visit(current, biggest) {
    if (current === null) {
      return 0;
    }
    const good = current.value >= biggest ? 1 : 0;
    const newBiggest = Math.max(biggest, current.value);
    return good + visit(current.left, newBiggest) + visit(current.right, newBiggest);
  }
  if (root === null) {
    return 0;
  }
  return visit(root, root.value);
}

const tree = node(3, node(1, node(3)), node(4, node(1), node(5)));
assert.equal(countGoodNodes(tree), 4);
assert.equal(countGoodNodes(null), 0);
assert.equal(countGoodNodes(node(2)), 1);
assert.equal(countGoodNodes(node(5, node(3, node(2)))), 1); // additional test: decreasing chain
console.log('Solution 17: all tests passed');
```

**Approach:** Each node needs only one fact about its ancestors: the largest value on the way down. It is passed as a parameter, so each branch has its own copy. A node is good when it is at least as large as that value; then the value handed to the children is updated.

**Dry run (the example tree):**

| Node | biggest passed in | good? | biggest passed on |
|---|---|---|---|
| 3 (root) | 3 | yes (3 >= 3) | 3 |
| 1 | 3 | no | 3 |
| 3 (under 1) | 3 | yes | 3 |
| 4 | 3 | yes | 4 |
| 1 (under 4) | 4 | no | 4 |
| 5 | 4 | yes | 5 |

**Time complexity:** O(n), where n is the number of nodes: each is visited once.

**Space complexity:** O(h) auxiliary, where h is the tree height (recursion depth).

**Edge cases:** An empty tree gives 0; equal values count as good.

**Additional test:** a decreasing chain has only the root good.

### Solution 18: Sum of Root-to-Leaf Numbers

```js
const assert = require('node:assert/strict');

function node(value, left = null, right = null) {
  return { value, left, right };
}

function sumRootToLeafNumbers(root) {
  function visit(current, soFar) {
    if (current === null) {
      return 0;
    }
    const now = soFar * 10 + current.value;
    if (current.left === null && current.right === null) {
      return now;
    }
    return visit(current.left, now) + visit(current.right, now);
  }
  return visit(root, 0);
}

assert.equal(sumRootToLeafNumbers(node(1, node(2), node(3))), 25);
assert.equal(sumRootToLeafNumbers(node(4, node(9, node(5), node(1)), node(0))), 1026);
assert.equal(sumRootToLeafNumbers(null), 0);
assert.equal(sumRootToLeafNumbers(node(7, node(0))), 70); // additional test: one-child node
console.log('Solution 18: all tests passed');
```

**Approach:** Walking down one level appends a digit: `soFar * 10 + value`. The finished number is added only at a leaf. A node with one child is not a leaf, so the missing side must return 0 instead of counting the number twice.

**Dry run (tree 4 with left 9 (5, 1) and right 0):**

| Node | soFar in | now | returns |
|---|---|---|---|
| 4 | 0 | 4 | sum of both sides |
| 9 | 4 | 49 | sum of both sides |
| 5 (leaf) | 49 | 495 | 495 |
| 1 (leaf) | 49 | 491 | 491 |
| 0 (leaf) | 4 | 40 | 40; total 1026 |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(h) auxiliary (h = height).

**Edge cases:** Empty tree is 0; a node with one child continues only on the side that exists.

**Additional test:** `7` with left child `0` gives `70`.

### Solution 19: Deepest Leaves Sum

```js
const assert = require('node:assert/strict');

function node(value, left = null, right = null) {
  return { value, left, right };
}

function deepestLeavesSum(root) {
  let bestDepth = -1;
  let sum = 0;

  function visit(current, depth) {
    if (current === null) {
      return;
    }
    if (depth > bestDepth) {
      bestDepth = depth;
      sum = 0;
    }
    if (depth === bestDepth) {
      sum += current.value;
    }
    visit(current.left, depth + 1);
    visit(current.right, depth + 1);
  }

  visit(root, 0);
  return sum;
}

const tree = node(1, node(2, node(4, node(7)), node(5)), node(3, null, node(6, null, node(8))));
assert.equal(deepestLeavesSum(tree), 15);
assert.equal(deepestLeavesSum(null), 0);
assert.equal(deepestLeavesSum(node(9)), 9);
assert.equal(deepestLeavesSum(node(1, node(2), node(3))), 5); // additional test: both leaves
console.log('Solution 19: all tests passed');
```

**Approach:** Depth is passed down. Two outer variables remember the deepest depth seen so far and the sum of the values at that depth. Meeting a deeper node resets the sum; meeting a node at the best depth adds to it. A node at the deepest level can have no children, so it is a leaf.

**Dry run (the example tree):**

| Node | depth | bestDepth after | sum after |
|---|---|---|---|
| 1 | 0 | 0 | 1 |
| 2 | 1 | 1 | 2 |
| 4 | 2 | 2 | 4 |
| 7 | 3 | 3 | 7 |
| 5 | 2 | 3 | 7 (depth 2 is not the best) |
| 8 (via 3, 6) | 3 | 3 | 15 |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(h) auxiliary (h = height).

**Edge cases:** Empty tree gives 0; a single node gives its value.

**Additional test:** two leaves at the same depth are both added: `5`.

### Solution 20: Subtree Sizes

```js
const assert = require('node:assert/strict');

function subtreeSizes(children) {
  const sizes = children.map(() => 0);

  function visit(vertex) {
    let size = 1;
    for (const child of children[vertex]) {
      size += visit(child);
    }
    sizes[vertex] = size;
    return size;
  }

  visit(0);
  return sizes;
}

assert.deepEqual(subtreeSizes([[1, 2], [3], [], []]), [4, 2, 1, 1]);
assert.deepEqual(subtreeSizes([[]]), [1]);
assert.deepEqual(subtreeSizes([[1], [2], [3], []]), [4, 3, 2, 1]); // additional test: a chain
console.log('Solution 20: all tests passed');
```

**Approach:** The answer for a vertex is built from its children's answers, so it is stored after the loop over the children (postorder). A tree has no cycles and the walk only goes down, so nothing needs to be marked.

**Dry run (`[[1,2],[3],[],[]]`):**

| Call | size computation | stored |
|---|---|---|
| visit(0) | starts at 1, visits 1 | |
| visit(1) | 1 + visit(3) | |
| visit(3) | leaf: 1 | sizes[3] = 1 |
| back in 1 | 1 + 1 = 2 | sizes[1] = 2 |
| visit(2) | leaf: 1 | sizes[2] = 1 |
| back in 0 | 1 + 2 + 1 = 4 | sizes[0] = 4 |

**Time complexity:** O(n), where n is the number of vertices.

**Space complexity:** O(h) auxiliary beyond the output (h = height).

**Edge cases:** A single vertex gives `[1]`; a chain gives `n, n-1, ..., 1`.

**Additional test:** a chain of four gives `[4, 3, 2, 1]`.

### Solution 21: Provinces from a Matrix

```js
const assert = require('node:assert/strict');

function countProvinces(linked) {
  const size = linked.length;
  const visited = new Set();

  function visit(city) {
    visited.add(city);
    for (let other = 0; other < size; other += 1) {
      if (linked[city][other] === 1 && !visited.has(other)) {
        visit(other);
      }
    }
  }

  let provinces = 0;
  for (let city = 0; city < size; city += 1) {
    if (!visited.has(city)) {
      provinces += 1;
      visit(city);
    }
  }
  return provinces;
}

assert.equal(countProvinces([[1, 1, 0], [1, 1, 0], [0, 0, 1]]), 2);
assert.equal(countProvinces([[1, 0], [0, 1]]), 2);
assert.equal(countProvinces([]), 0);
assert.equal(countProvinces([[1, 0, 1], [0, 1, 0], [1, 0, 1]]), 2); // additional test: 0 and 2 linked
console.log('Solution 21: all tests passed');
```

**Approach:** Same component count as before, except that the neighbours of a city are the columns holding `1` in its row. Scanning a whole row costs `n` per city.

**Dry run (matrix `[[1,1,0],[1,1,0],[0,0,1]]`):**

| city | action | provinces |
|---|---|---|
| 0 | not visited: start; row 0 gives city 1 | 1 |
| 1 | row 1 gives 0 (seen) | 1 |
| 1, 0 | already visited in the outer loop | 1 |
| 2 | not visited: start, row 2 has only itself | 2 |

**Time complexity:** O(n²), where n is the number of cities: every row is scanned once.

**Space complexity:** O(n) auxiliary.

**Edge cases:** An empty matrix gives 0; the diagonal `1` links a city to itself and is skipped because it is already visited.

**Additional test:** cities 0 and 2 linked, 1 alone: `2`.

### Solution 22: Cycle in an Undirected Graph

```js
const assert = require('node:assert/strict');

function hasCycleUndirected(graph) {
  const visited = new Set();

  function visit(vertex, parent) {
    visited.add(vertex);
    for (const next of graph[vertex]) {
      if (next === parent) {
        continue;
      }
      if (visited.has(next) || visit(next, vertex)) {
        return true;
      }
    }
    return false;
  }

  for (let vertex = 0; vertex < graph.length; vertex += 1) {
    if (!visited.has(vertex) && visit(vertex, -1)) {
      return true;
    }
  }
  return false;
}

assert.equal(hasCycleUndirected([[1, 2], [0, 2], [0, 1]]), true);
assert.equal(hasCycleUndirected([[1], [0, 2], [1]]), false);
assert.equal(hasCycleUndirected([]), false);
assert.equal(hasCycleUndirected([[1], [0], [3, 4], [2, 4], [2, 3]]), true); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** An undirected edge can always be walked back, so the edge to the **parent** is not a cycle and is skipped. Any other neighbour that is already visited was reached by a different route, so together the two routes form a loop. The outer loop covers every component.

**Dry run (triangle `[[1,2],[0,2],[0,1]]`):**

| Call | neighbour | action |
|---|---|---|
| visit(0, -1) | 1 | new: visit(1, 0) |
| visit(1, 0) | 0 | parent, skip |
| visit(1, 0) | 2 | new: visit(2, 1) |
| visit(2, 1) | 0 | not the parent and visited: cycle, `true` |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** Empty graph is `false`; a cycle in a later component is found by the outer loop. With repeated edges between two vertices the parent rule would miss the cycle, which is why the problem forbids them.

**Additional test:** a path component plus a triangle component gives `true`.

### Solution 23: Cycle in a Directed Graph

```js
const assert = require('node:assert/strict');

function hasCycleDirected(graph) {
  const NOT_SEEN = 0;
  const ON_PATH = 1;
  const FINISHED = 2;
  const state = graph.map(() => NOT_SEEN);

  function visit(vertex) {
    state[vertex] = ON_PATH;
    for (const next of graph[vertex]) {
      if (state[next] === ON_PATH) {
        return true;
      }
      if (state[next] === NOT_SEEN && visit(next)) {
        return true;
      }
    }
    state[vertex] = FINISHED;
    return false;
  }

  for (let vertex = 0; vertex < graph.length; vertex += 1) {
    if (state[vertex] === NOT_SEEN && visit(vertex)) {
      return true;
    }
  }
  return false;
}

assert.equal(hasCycleDirected([[1, 2], [3], [3], []]), false);
assert.equal(hasCycleDirected([[1], [2], [0]]), true);
assert.equal(hasCycleDirected([[0]]), true);
assert.equal(hasCycleDirected([[1], []]), false); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** A vertex is "on the path" from entry to exit. An arrow to a vertex that is on the path closes a loop. An arrow to a finished vertex is harmless: everything after it was explored and none of it came back (the diamond).

**Dry run (diamond `[[1,2],[3],[3],[]]`):**

| Step | state of 0, 1, 2, 3 | note |
|---|---|---|
| visit 0 | P, N, N, N | N = not seen, P = on path |
| visit 1, then 3 | P, P, N, P | 3 has no arrows |
| finish 3, 1 | P, F, N, F | F = finished |
| visit 2: arrow to 3 | P, F, P, F | 3 is finished: ignored |
| finish 2, 0 | F, F, F, F | no cycle: `false` |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** A self-loop sees its own vertex on the path: `true`; an empty graph is `false`.

**Additional test:** a single arrow `0 -> 1` is `false`.

### Solution 24: Ancestor by Entry and Exit Times

```js
const assert = require('node:assert/strict');

function ancestorQueries(children, queries) {
  const entry = children.map(() => 0);
  const exit = children.map(() => 0);
  let clock = 0;

  function visit(vertex) {
    entry[vertex] = clock;
    clock += 1;
    for (const child of children[vertex]) {
      visit(child);
    }
    exit[vertex] = clock;
    clock += 1;
  }

  visit(0);
  return queries.map((query) => {
    const a = query[0];
    const b = query[1];
    return a !== b && entry[a] < entry[b] && exit[b] < exit[a];
  });
}

const family = [[1, 2], [3], [], []];
assert.deepEqual(ancestorQueries(family, [[0, 3], [1, 3], [2, 3], [3, 1]]), [true, true, false, false]);
assert.deepEqual(ancestorQueries([[]], [[0, 0]]), [false]);
assert.deepEqual(ancestorQueries(family, [[0, 2], [2, 0]]), [true, false]); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** Time ticks on entering and on leaving. The whole visit of a descendant happens while its ancestor is open, so the descendant's span lies inside the ancestor's span. One DFS gives all spans; each query is then two comparisons.

**Dry run (`[[1,2],[3],[],[]]`):**

| Step | clock | entry / exit set |
|---|---|---|
| enter 0 | 0 | entry[0] = 0 |
| enter 1, enter 3 | 1, 2 | entry[1] = 1, entry[3] = 2 |
| leave 3, leave 1 | 3, 4 | exit[3] = 3, exit[1] = 4 |
| enter 2, leave 2 | 5, 6 | entry[2] = 5, exit[2] = 6 |
| leave 0 | 7 | exit[0] = 7; query (1,3): 1 < 2 and 3 < 4 is true |

**Time complexity:** O(n + q), where n is the number of vertices and q the number of queries.

**Space complexity:** O(n) auxiliary beyond the answers.

**Edge cases:** `a === b` is false by the "proper" rule; siblings' spans do not nest.

**Additional test:** `[0, 2]` is `true`, `[2, 0]` is `false`.

### Solution 25: Course Order

```js
const assert = require('node:assert/strict');

function courseOrder(courseCount, prerequisites) {
  const unlocks = [];
  for (let course = 0; course < courseCount; course += 1) {
    unlocks.push([]);
  }
  for (const pair of prerequisites) {
    unlocks[pair[1]].push(pair[0]);
  }

  const state = unlocks.map(() => 0);
  const finish = [];
  let cycle = false;

  function visit(course) {
    state[course] = 1;
    for (const next of unlocks[course]) {
      if (state[next] === 1) {
        cycle = true;
      } else if (state[next] === 0) {
        visit(next);
      }
    }
    state[course] = 2;
    finish.push(course);
  }

  for (let course = 0; course < courseCount; course += 1) {
    if (state[course] === 0) {
      visit(course);
    }
  }
  return cycle ? [] : finish.reverse();
}

assert.deepEqual(courseOrder(4, [[1, 0], [2, 0], [3, 1], [3, 2]]), [0, 2, 1, 3]);
assert.deepEqual(courseOrder(2, [[0, 1], [1, 0]]), []);
assert.deepEqual(courseOrder(0, []), []);
assert.deepEqual(courseOrder(3, []), [2, 1, 0]); // additional test: no requirements
console.log('Solution 25: all tests passed');
```

**Approach:** Arrows go from a needed course to the course it unlocks. A vertex is recorded when it is finished, which is after everything that depends on it. So the finishing order lists dependants first, and its reverse lists prerequisites first. A gray neighbour means a requirement cycle.

**Dry run (4 courses, edges 0→1, 0→2, 1→3, 2→3):**

| Step | finish list so far |
|---|---|
| visit 0, 1, 3: finish 3 | 3 |
| finish 1 | 3 1 |
| visit 2 (3 is black): finish 2 | 3 1 2 |
| finish 0 | 3 1 2 0 |
| reverse | 0 2 1 3 |

**Time complexity:** O(V + E), where V is the number of courses and E the number of pairs.

**Space complexity:** O(V + E) for the lists plus the stack depth.

**Edge cases:** With no pairs every order is valid; this walk gives `[2, 1, 0]`. Zero courses give `[]`, which is also the answer for "no valid order" (the statement allows this).

**Additional test:** three unrelated courses give `[2, 1, 0]`.

### Solution 26: Enclosed Land Cells

```js
const assert = require('node:assert/strict');

function countEnclosed(grid) {
  const rows = grid.length;
  const cols = rows === 0 ? 0 : grid[0].length;
  const reached = grid.map((line) => line.map(() => false));

  function flood(row, col) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return;
    }
    if (grid[row][col] !== 1 || reached[row][col]) {
      return;
    }
    reached[row][col] = true;
    flood(row + 1, col);
    flood(row - 1, col);
    flood(row, col + 1);
    flood(row, col - 1);
  }

  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      const onBorder = row === 0 || row === rows - 1 || col === 0 || col === cols - 1;
      if (onBorder) {
        flood(row, col);
      }
    }
  }

  let enclosed = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (grid[row][col] === 1 && !reached[row][col]) {
        enclosed += 1;
      }
    }
  }
  return enclosed;
}

assert.equal(countEnclosed([[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]), 3);
assert.equal(countEnclosed([[1, 1], [1, 1]]), 0);
assert.equal(countEnclosed([]), 0);
assert.equal(countEnclosed([[0, 0, 0], [0, 1, 0], [0, 0, 0]]), 1); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** It is easier to find the cells that are *not* enclosed: those reachable from border land. Flood from every border cell, then count land cells that no flood reached.

**Dry run (first example):**

| Step | result |
|---|---|
| border cells scanned | only `(1,0)` is land: flood marks it |
| `(1,0)` neighbours | `(0,0)`, `(2,0)`, `(1,1)` are water: stop |
| count pass | land cells: `(1,0)` reached; `(1,2)`, `(2,1)`, `(2,2)` not reached |
| enclosed | 3 |

**Time complexity:** O(R × C).

**Space complexity:** O(R × C) auxiliary.

**Edge cases:** A grid with no interior (one row or column) has no enclosed cells; an empty grid gives 0.

**Additional test:** one land cell in the middle of water is `1`.

### Solution 27: Path to a Value

```js
const assert = require('node:assert/strict');

function node(value, left = null, right = null) {
  return { value, left, right };
}

function pathToValue(root, target) {
  const path = [];

  function find(current) {
    if (current === null) {
      return false;
    }
    path.push(current.value);
    if (current.value === target) {
      return true;
    }
    if (find(current.left) || find(current.right)) {
      return true;
    }
    path.pop();
    return false;
  }

  return find(root) ? path : [];
}

const tree = node(1, node(2, node(4), node(5)), node(3));
assert.deepEqual(pathToValue(tree, 5), [1, 2, 5]);
assert.deepEqual(pathToValue(tree, 9), []);
assert.deepEqual(pathToValue(null, 1), []);
assert.deepEqual(pathToValue(tree, 3), [1, 3]); // additional test: after exploring the left side
console.log('Solution 27: all tests passed');
```

**Approach:** `path` always holds the route from the root to the current node. When a node is the target, `true` travels up and the path is kept as it stands. If neither side finds the target, the node is removed from the path (un-choose) before returning `false`, so dead branches leave no trace.

**Dry run (target 3):**

| Step | path | note |
|---|---|---|
| find(1) | 1 | not target |
| find(2) | 1 2 | children 4, 5 fail: pop each |
| back at 2 | 1 | neither side found it: pop 2 |
| find(3) | 1 3 | target: `true`, path stays `[1, 3]` |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(h) auxiliary (h = height), plus the returned path.

**Edge cases:** Empty tree and missing target give `[]`; target at the root gives `[root value]`.

**Additional test:** target 3 on the same tree, found after the left side fails.

### Solution 28: Is It a Valid Tree

```js
const assert = require('node:assert/strict');

function isValidTree(vertexCount, edges) {
  if (edges.length !== vertexCount - 1) {
    return false;
  }
  const graph = [];
  for (let vertex = 0; vertex < vertexCount; vertex += 1) {
    graph.push([]);
  }
  for (const edge of edges) {
    graph[edge[0]].push(edge[1]);
    graph[edge[1]].push(edge[0]);
  }

  const visited = new Set();
  function visit(vertex) {
    visited.add(vertex);
    for (const next of graph[vertex]) {
      if (!visited.has(next)) {
        visit(next);
      }
    }
  }

  visit(0);
  return visited.size === vertexCount;
}

assert.equal(isValidTree(4, [[0, 1], [1, 2], [1, 3]]), true);
assert.equal(isValidTree(3, [[0, 1], [1, 2], [2, 0]]), false);
assert.equal(isValidTree(1, []), true);
assert.equal(isValidTree(4, [[0, 1], [2, 3]]), false); // additional test: too few edges
assert.equal(isValidTree(4, [[0, 1], [1, 2], [2, 0]]), false); // cycle plus an isolated vertex
console.log('Solution 28: all tests passed');
```

**Approach:** A tree on `n` vertices has exactly `n - 1` edges. With that many edges, being connected also rules out a cycle (a cycle would waste an edge and leave some vertex unreachable). So check the count, then check that one walk from 0 reaches all vertices.

**Dry run (`isValidTree(4, [[0,1],[2,3]])`):**

| Step | result |
|---|---|
| edge count | 2 edges, but 3 are needed: return `false` immediately |

**Dry run (`isValidTree(4, [[0,1],[1,2],[2,0]])`):**

| Step | result |
|---|---|
| edge count | 3 equals 4 - 1: continue |
| walk from 0 | visits 0, 1, 2 |
| compare | 3 is not 4: `false` (vertex 3 is cut off) |

**Time complexity:** O(V + E), where V is `vertexCount` and E the number of edges.

**Space complexity:** O(V + E) auxiliary for the adjacency list.

**Edge cases:** One vertex with no edges is a tree; a cycle with an isolated vertex has the right edge count but is disconnected.

**Additional test:** `isValidTree(4, [[0, 1], [2, 3]])` is `false`.

### Solution 29: Count Colour Regions

```js
const assert = require('node:assert/strict');

function countRegions(quilt) {
  const rows = quilt.length;
  const cols = rows === 0 ? 0 : quilt[0].length;
  const seen = quilt.map((line) => line.split('').map(() => false));

  function explore(row, col, letter) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return;
    }
    if (seen[row][col] || quilt[row][col] !== letter) {
      return;
    }
    seen[row][col] = true;
    explore(row + 1, col, letter);
    explore(row - 1, col, letter);
    explore(row, col + 1, letter);
    explore(row, col - 1, letter);
  }

  let regions = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (!seen[row][col]) {
        regions += 1;
        explore(row, col, quilt[row][col]);
      }
    }
  }
  return regions;
}

assert.equal(countRegions(['AAB', 'ABA', 'BAA']), 5);
assert.equal(countRegions(['ZZ']), 1);
assert.equal(countRegions([]), 0);
assert.equal(countRegions(['AB', 'BA']), 4); // additional test: a checkerboard
console.log('Solution 29: all tests passed');
```

**Approach:** The island count with one change: the walk carries the letter it started from and refuses to enter a cell with a different letter. Every unseen cell starts exactly one new region, since all cells of earlier regions are already marked.

**Dry run (`['AAB', 'ABA', 'BAA']`):**

| Cell | action | regions |
|---|---|---|
| (0,0) | start A: marks (0,0), (0,1), (1,0) | 1 |
| (0,2) | start B: marks (0,2) only | 2 |
| (1,1) | start B: single cell | 3 |
| (1,2) | start A: marks (1,2), (2,2), (2,1) | 4 |
| (2,0) | start B: single cell | 5 |

The other cells are skipped because an earlier walk already marked them.

**Time complexity:** O(R × C).

**Space complexity:** O(R × C) auxiliary.

**Edge cases:** Empty quilt gives 0; a one-colour quilt gives 1.

**Additional test:** a 2 by 2 checkerboard has 4 regions.

### Solution 30: Root the Tree

```js
const assert = require('node:assert/strict');

function parentsFrom(vertexCount, edges, root) {
  const graph = [];
  for (let vertex = 0; vertex < vertexCount; vertex += 1) {
    graph.push([]);
  }
  for (const edge of edges) {
    graph[edge[0]].push(edge[1]);
    graph[edge[1]].push(edge[0]);
  }

  const parents = graph.map(() => -1);

  function visit(vertex, from) {
    parents[vertex] = from;
    for (const next of graph[vertex]) {
      if (next !== from) {
        visit(next, vertex);
      }
    }
  }

  visit(root, -1);
  return parents;
}

assert.deepEqual(parentsFrom(4, [[0, 1], [1, 2], [1, 3]], 1), [1, -1, 1, 1]);
assert.deepEqual(parentsFrom(4, [[0, 1], [1, 2], [1, 3]], 0), [-1, 0, 1, 1]);
assert.deepEqual(parentsFrom(1, [], 0), [-1]);
assert.deepEqual(parentsFrom(3, [[0, 1], [1, 2]], 2), [1, 2, -1]); // additional test: root at an end
console.log('Solution 30: all tests passed');
```

**Approach:** In a tree there is only one route between two vertices, so the vertex a walk came from is that vertex's parent. Skipping the neighbour `from` replaces a visited set, because the only already-seen neighbour in a tree is the one you came from.

**Dry run (root 1, edges 0-1, 1-2, 1-3):**

| Call | parents set | neighbours |
|---|---|---|
| visit(1, -1) | parents[1] = -1 | 0, 2, 3 |
| visit(0, 1) | parents[0] = 1 | only 1 (the parent): skip |
| visit(2, 1) | parents[2] = 1 | only 1: skip |
| visit(3, 1) | parents[3] = 1 | only 1: skip |

**Time complexity:** O(V + E), which is O(V) for a tree.

**Space complexity:** O(V) auxiliary.

**Edge cases:** A single vertex returns `[-1]`; changing the root changes every parent along the way.

**Additional test:** rooting the path `0-1-2` at 2 gives `[1, 2, -1]`.

### Solution 31: Clone a Graph

```js
const assert = require('node:assert/strict');

function cloneGraph(start) {
  if (start === null) {
    return null;
  }
  const copies = new Map();

  function copyOf(original) {
    if (copies.has(original)) {
      return copies.get(original);
    }
    const copy = { label: original.label, neighbors: [] };
    copies.set(original, copy);
    for (const neighbor of original.neighbors) {
      copy.neighbors.push(copyOf(neighbor));
    }
    return copy;
  }

  return copyOf(start);
}

const a = { label: 1, neighbors: [] };
const b = { label: 2, neighbors: [] };
const c = { label: 3, neighbors: [] };
a.neighbors.push(b, c);
b.neighbors.push(a, c);
c.neighbors.push(a, b);

const copyA = cloneGraph(a);
assert.equal(copyA.label, 1);
assert.deepEqual(copyA.neighbors.map((node) => node.label), [2, 3]);
assert.notEqual(copyA, a);
assert.notEqual(copyA.neighbors[0], b);
assert.equal(copyA.neighbors[0].neighbors[0], copyA); // the copy links back to the copy
assert.equal(cloneGraph(null), null);
const lone = { label: 7, neighbors: [] }; // additional test: one node
assert.deepEqual(cloneGraph(lone), { label: 7, neighbors: [] });
console.log('Solution 31: all tests passed');
```

**Approach:** The map answers "have I already copied this node?". The copy is stored in the map **before** its neighbours are copied, so when the walk comes back round a cycle it finds the existing copy instead of starting another one. The map is the visited set and the result lookup in one.

**Dry run (triangle 1, 2, 3):**

| Call | action | map size |
|---|---|---|
| copyOf(1) | create copy 1, store, copy neighbour 2 | 1 |
| copyOf(2) | create copy 2, store; neighbour 1 is in the map, reuse; neighbour 3 | 2 |
| copyOf(3) | create copy 3, store; neighbours 1 and 2 reused | 3 |
| back in 2, then 1 | neighbour 3 reused | 3 |

**Time complexity:** O(V + E), where V is the number of nodes and E the number of links.

**Space complexity:** O(V) auxiliary for the map and recursion; the copy itself is output.

**Edge cases:** `null` returns `null`; a node with no neighbours is copied alone.

**Additional test:** a single node is cloned as an equal but separate object.

### Solution 32: Eventually Safe Nodes

```js
const assert = require('node:assert/strict');

function safeVertices(graph) {
  const UNSEEN = 0;
  const UNSAFE = 1; // in progress, or known to lead to a cycle
  const SAFE = 2;
  const state = graph.map(() => UNSEEN);

  function isSafe(vertex) {
    if (state[vertex] !== UNSEEN) {
      return state[vertex] === SAFE;
    }
    state[vertex] = UNSAFE;
    for (const next of graph[vertex]) {
      if (!isSafe(next)) {
        return false;
      }
    }
    state[vertex] = SAFE;
    return true;
  }

  const result = [];
  for (let vertex = 0; vertex < graph.length; vertex += 1) {
    if (isSafe(vertex)) {
      result.push(vertex);
    }
  }
  return result;
}

assert.deepEqual(safeVertices([[1, 2], [2, 3], [5], [0], [5], [], []]), [2, 4, 5, 6]);
assert.deepEqual(safeVertices([[0]]), []);
assert.deepEqual(safeVertices([]), []);
assert.deepEqual(safeVertices([[1], [2], [3], []]), [0, 1, 2, 3]); // additional test: a chain
console.log('Solution 32: all tests passed');
```

**Approach:** Three states: unseen, unsafe (in progress or known to reach a cycle) and safe. A vertex is safe only if all its neighbours are. A vertex that is still "in progress" when we meet it again closes a cycle, and it simply stays unsafe: no vertex is ever reset, so a cycle poisons every vertex that reaches it.

**Dry run (`[[1,2],[2,3],[5],[0],[5],[],[]]`):**

| Step | state change |
|---|---|
| isSafe(0): mark 0 unsafe, go to 1, then 2, then 5 | 5 has no arrows: safe |
| back in 2 | 2 safe |
| in 1: neighbour 3 → neighbour 0 | 0 is unsafe (in progress): 3 returns false, 1 returns false |
| 0 returns false | 0, 1, 3 stay unsafe |
| vertices 2, 4, 5, 6 | answered from state, or computed quickly: safe |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** A self-loop is unsafe; an empty graph returns `[]`.

**Additional test:** a chain with no cycle makes every vertex safe.

### Solution 33: Cells That Drain to Both Edges

```js
const assert = require('node:assert/strict');

function drainsToBoth(heights) {
  const rows = heights.length;
  const cols = rows === 0 ? 0 : heights[0].length;
  const moves = [[1, 0], [-1, 0], [0, 1], [0, -1]];

  function floodFrom(starts) {
    const reached = heights.map((line) => line.map(() => false));
    function climb(row, col) {
      reached[row][col] = true;
      for (const move of moves) {
        const nextRow = row + move[0];
        const nextCol = col + move[1];
        const inside = nextRow >= 0 && nextRow < rows && nextCol >= 0 && nextCol < cols;
        if (inside && !reached[nextRow][nextCol] && heights[nextRow][nextCol] >= heights[row][col]) {
          climb(nextRow, nextCol);
        }
      }
    }
    for (const cell of starts) {
      if (!reached[cell[0]][cell[1]]) {
        climb(cell[0], cell[1]);
      }
    }
    return reached;
  }

  const northWestStarts = [];
  const southEastStarts = [];
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (row === 0 || col === 0) {
        northWestStarts.push([row, col]);
      }
      if (row === rows - 1 || col === cols - 1) {
        southEastStarts.push([row, col]);
      }
    }
  }
  const northWest = floodFrom(northWestStarts);
  const southEast = floodFrom(southEastStarts);

  const both = [];
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (northWest[row][col] && southEast[row][col]) {
        both.push([row, col]);
      }
    }
  }
  return both;
}

const heights = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]];
assert.deepEqual(drainsToBoth(heights), [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]);
assert.deepEqual(drainsToBoth([[7]]), [[0, 0]]);
assert.deepEqual(drainsToBoth([]), []);
assert.deepEqual(drainsToBoth([[1, 1], [1, 1]]), [[0, 0], [0, 1], [1, 0], [1, 1]]); // additional test: flat land
console.log('Solution 33: all tests passed');
```

**Approach:** Asking from every cell "can water get to the sea" repeats a lot of work. Reverse the question: start at the sea edge and walk **uphill** (to neighbours that are at least as high), because water could flow downhill along the same route. Two floods, one per sea; the answer is the cells marked in both.

**Dry run (a flat 2 by 2 grid):**

| Step | result |
|---|---|
| north-west starts | top row and left column: all four cells |
| flood | every cell is marked (equal heights allow the move) |
| south-east starts | bottom row and right column: all four cells again |
| intersection | all four cells, in row order |

**Time complexity:** O(R × C), where R and C are the rows and columns: each flood marks a cell once.

**Space complexity:** O(R × C) auxiliary for the two marker grids and the recursion.

**Edge cases:** A one-cell grid touches both seas; an empty grid gives `[]`.

**Additional test:** flat land lets all cells reach both seas.

### Solution 34: Count Distinct Island Shapes

```js
const assert = require('node:assert/strict');

function countDistinctShapes(grid) {
  const rows = grid.length;
  const cols = rows === 0 ? 0 : grid[0].length;
  const seen = grid.map((line) => line.map(() => false));
  const shapes = new Set();
  let signature = '';

  function explore(row, col, move) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return;
    }
    if (grid[row][col] !== 1 || seen[row][col]) {
      return;
    }
    seen[row][col] = true;
    signature += move;
    explore(row + 1, col, 'D');
    explore(row - 1, col, 'U');
    explore(row, col + 1, 'R');
    explore(row, col - 1, 'L');
    signature += 'B'; // stepping back, so different branching gives a different text
  }

  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (grid[row][col] === 1 && !seen[row][col]) {
        signature = '';
        explore(row, col, 'S');
        shapes.add(signature);
      }
    }
  }
  return shapes.size;
}

assert.equal(countDistinctShapes([[1, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 1], [0, 0, 1, 0]]), 1);
assert.equal(countDistinctShapes([[1, 0, 1], [1, 0, 1], [0, 0, 0], [1, 1, 0]]), 2);
assert.equal(countDistinctShapes([]), 0);
assert.equal(countDistinctShapes([[1, 0, 1]]), 1); // additional test: two single cells
console.log('Solution 34: all tests passed');
```

**Approach:** Every island is found from its first cell in reading order, and the walk always tries the four directions in the same order. So the text of moves (with `B` for "step back") is the same for islands of the same shape and different for different shapes. A `Set` counts the different texts.

**Dry run (`[[1,0,1],[1,0,1],[0,0,0],[1,1,0]]`):**

| Island starts at | signature | set size |
|---|---|---|
| (0,0): down to (1,0), back, back | `S` `D` `B` `B` = `SDBB` | 1 |
| (0,2): down to (1,2), back, back | `SDBB` (same) | 1 |
| (3,0): right to (3,1), back, back | `SRBB` | 2 |

**Time complexity:** O(R × C) to walk, plus the cost of building and hashing the texts (their total length is O(R × C)).

**Space complexity:** O(R × C) auxiliary.

**Edge cases:** An empty grid gives 0; the same shape in different places counts once; a rotated shape counts as different by the statement.

**Additional test:** two single-cell islands are one shape.

### Solution 35: Count Sub-Islands

```js
const assert = require('node:assert/strict');

function countSubIslands(mapA, mapB) {
  const rows = mapB.length;
  const cols = rows === 0 ? 0 : mapB[0].length;
  const seen = mapB.map((line) => line.map(() => false));

  function explore(row, col) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return true;
    }
    if (mapB[row][col] !== 1 || seen[row][col]) {
      return true;
    }
    seen[row][col] = true;
    let inside = mapA[row][col] === 1;
    const down = explore(row + 1, col);
    const up = explore(row - 1, col);
    const right = explore(row, col + 1);
    const left = explore(row, col - 1);
    inside = inside && down && up && right && left;
    return inside;
  }

  let count = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (mapB[row][col] === 1 && !seen[row][col] && explore(row, col)) {
        count += 1;
      }
    }
  }
  return count;
}

const mapA = [[1, 1, 1, 0, 0], [0, 1, 1, 1, 1], [0, 0, 0, 0, 0], [1, 0, 0, 0, 0], [1, 1, 0, 1, 1]];
const mapB = [[1, 1, 1, 0, 0], [0, 0, 1, 1, 1], [0, 1, 0, 0, 0], [1, 0, 1, 1, 0], [0, 1, 0, 1, 0]];
assert.equal(countSubIslands(mapA, mapB), 3);
assert.equal(countSubIslands([[1]], [[1]]), 1);
assert.equal(countSubIslands([[0]], [[1]]), 0);
assert.equal(countSubIslands([[1, 0]], [[1, 1]]), 0); // additional test: one cell over water
console.log('Solution 35: all tests passed');
```

**Approach:** The walk floods an island of `mapB` and returns whether all its cells are land in `mapA`. The four neighbour calls are stored in variables **before** they are combined with `&&`: writing `a && explore(...)` directly would skip the later calls once a `false` appears, and the rest of the island would stay unmarked and be counted again as a new island. Cells that are outside or not part of the island return `true` so they never spoil the answer.

**Dry run (`countSubIslands([[1, 0]], [[1, 1]])`):**

| Call | action | returns |
|---|---|---|
| explore(0,0) | marks; A is 1, so `inside` is true; neighbour (0,1) next | |
| explore(0,1) | marks; A is 0, so `inside` is false; neighbours return true | false |
| back in (0,0) | `true && false` (right result) | false |
| count | stays 0 | 0 |

**Time complexity:** O(R × C).

**Space complexity:** O(R × C) auxiliary.

**Edge cases:** Islands of `mapB` that match nothing in `mapA` give 0; no island in `mapB` gives 0.

**Additional test:** `[[1, 0]]` over `[[1, 1]]` gives `0`.

### Solution 36: Return the Cycle

```js
const assert = require('node:assert/strict');

function findCycle(graph) {
  const NOT_SEEN = 0;
  const ON_PATH = 1;
  const FINISHED = 2;
  const state = graph.map(() => NOT_SEEN);
  const path = [];

  function visit(vertex) {
    state[vertex] = ON_PATH;
    path.push(vertex);
    for (const next of graph[vertex]) {
      if (state[next] === ON_PATH) {
        return path.slice(path.indexOf(next));
      }
      if (state[next] === NOT_SEEN) {
        const found = visit(next);
        if (found !== null) {
          return found;
        }
      }
    }
    path.pop();
    state[vertex] = FINISHED;
    return null;
  }

  for (let vertex = 0; vertex < graph.length; vertex += 1) {
    if (state[vertex] === NOT_SEEN) {
      const found = visit(vertex);
      if (found !== null) {
        return found;
      }
    }
  }
  return [];
}

assert.deepEqual(findCycle([[1], [2], [3], [1]]), [1, 2, 3]);
assert.deepEqual(findCycle([[1], []]), []);
assert.deepEqual(findCycle([[0]]), [0]);
assert.deepEqual(findCycle([[1], [2], [0]]), [0, 1, 2]); // additional test: the whole graph
console.log('Solution 36: all tests passed');
```

**Approach:** `path` holds the vertices entered and not yet left. An arrow to a vertex that is on the path closes a loop, and the loop is the part of the path from that vertex onward. The found cycle is returned up through every call; `null` means nothing found yet, and a vertex is taken off the path only when it is finished without success.

**Dry run (`[[1],[2],[3],[1]]`):**

| Step | path | note |
|---|---|---|
| visit 0, 1, 2, 3 | 0 1 2 3 | each pushed on entry |
| at 3: neighbour 1 is on the path | 0 1 2 3 | `indexOf(1)` is 1 |
| return `path.slice(1)` | | `[1, 2, 3]` goes up to the caller |

**Time complexity:** O(V + E) (the `indexOf` on the path runs once, when a cycle is found, costing O(V)).

**Space complexity:** O(V) auxiliary.

**Edge cases:** A self-loop returns `[v]`; an acyclic graph returns `[]`.

**Additional test:** a three-vertex ring starting at 0 returns `[0, 1, 2]`.

### Solution 37: Find the Extra Cable

```js
const assert = require('node:assert/strict');

function findExtraCable(cables) {
  const links = new Map();

  function connected(from, to) {
    const visited = new Set();
    function visit(machine) {
      if (machine === to) {
        return true;
      }
      visited.add(machine);
      for (const next of links.get(machine) || []) {
        if (!visited.has(next) && visit(next)) {
          return true;
        }
      }
      return false;
    }
    return visit(from);
  }

  function addLink(from, to) {
    if (!links.has(from)) {
      links.set(from, []);
    }
    links.get(from).push(to);
  }

  for (const cable of cables) {
    if (connected(cable[0], cable[1])) {
      return cable;
    }
    addLink(cable[0], cable[1]);
    addLink(cable[1], cable[0]);
  }
  return [];
}

assert.deepEqual(findExtraCable([[1, 2], [1, 3], [2, 3]]), [2, 3]);
assert.deepEqual(findExtraCable([[1, 2], [2, 3]]), []);
assert.deepEqual(findExtraCable([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]), [1, 4]);
assert.deepEqual(findExtraCable([]), []); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** A new cable is redundant exactly when its two ends are already connected by earlier cables. Path existence answers that, so each cable gets a DFS before it is added. The first cable for which the DFS succeeds is returned. (A union-find structure would be faster; this is the DFS version.)

**Dry run (`[[1,2],[1,3],[2,3]]`):**

| Cable | connected? | action |
|---|---|---|
| [1,2] | no links yet: no | add 1-2 |
| [1,3] | from 1 reach 2 only: no | add 1-3 |
| [2,3] | 2 to 1 to 3: yes | return `[2, 3]` |

**Time complexity:** O(E × (V + E)) worst case, where E is the number of cables and V the number of machines: one DFS per cable.

**Space complexity:** O(V + E) auxiliary.

**Edge cases:** No cables or no redundant cable gives `[]`; machine numbers need not be consecutive, which is why a `Map` is used.

**Additional test:** `findExtraCable([])` is `[]`.

### Solution 38: Longest Same-Value Path

```js
const assert = require('node:assert/strict');

function node(value, left = null, right = null) {
  return { value, left, right };
}

function longestSameValuePath(root) {
  let best = 0;

  function down(current) {
    if (current === null) {
      return 0;
    }
    const leftDown = down(current.left);
    const rightDown = down(current.right);
    const leftChain = current.left !== null && current.left.value === current.value ? leftDown + 1 : 0;
    const rightChain = current.right !== null && current.right.value === current.value ? rightDown + 1 : 0;
    best = Math.max(best, leftChain + rightChain);
    return Math.max(leftChain, rightChain);
  }

  down(root);
  return best;
}

const first = node(5, node(4, node(1), node(1)), node(5, null, node(5)));
const second = node(1, node(4, node(4), node(4)), node(5, null, node(5)));
assert.equal(longestSameValuePath(first), 2);
assert.equal(longestSameValuePath(second), 2);
assert.equal(longestSameValuePath(null), 0);
assert.equal(longestSameValuePath(node(3)), 0);
assert.equal(longestSameValuePath(node(2, node(2, node(2, node(2))))), 3); // additional test: a chain
console.log('Solution 38: all tests passed');
```

**Approach:** `down(node)` returns the longest same-value chain going **down** from the node. A child's chain extends the node's own only if the child has the same value. The best path that turns at a node uses one chain on each side, so `leftChain + rightChain` is checked against `best`, while only the longer chain is returned to the parent (a path cannot fork upward).

**Dry run (second tree: 1, left 4 with children 4 and 4, right 5 with right child 5):**

| Node | leftChain | rightChain | best after | returns |
|---|---|---|---|---|
| left-left 4 (leaf) | 0 | 0 | 0 | 0 |
| left-right 4 (leaf) | 0 | 0 | 0 | 0 |
| middle 4 | 1 (child 4 is equal, 0 + 1) | 1 | 2 | 1 |
| lower 5 (leaf) | 0 | 0 | 2 | 0 |
| upper 5 | 0 | 1 | 2 | 1 |
| root 1 | 0 (child 4 differs) | 0 | 2 | 0 |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(h) auxiliary (h = height).

**Edge cases:** Empty tree and single node give 0; a chain of four equal nodes has 3 edges.

**Additional test:** a chain of four nodes with value 2 gives `3`.

### Solution 39: Finish Order Without Recursion

```js
const assert = require('node:assert/strict');

function finishOrder(graph, start) {
  const entered = new Set([start]);
  const nextSlot = graph.map(() => 0);
  const stack = [start];
  const order = [];

  while (stack.length > 0) {
    const vertex = stack[stack.length - 1];
    if (nextSlot[vertex] < graph[vertex].length) {
      const next = graph[vertex][nextSlot[vertex]];
      nextSlot[vertex] += 1;
      if (!entered.has(next)) {
        entered.add(next);
        stack.push(next);
      }
    } else {
      stack.pop();
      order.push(vertex);
    }
  }
  return order;
}

assert.deepEqual(finishOrder([[1, 2], [3], [3], []], 0), [3, 1, 2, 0]);
assert.deepEqual(finishOrder([[]], 0), [0]);
const length = 100000;
const chain = [];
for (let vertex = 0; vertex < length; vertex += 1) {
  chain.push(vertex + 1 < length ? [vertex + 1] : []);
}
const deep = finishOrder(chain, 0);
assert.equal(deep.length, length);
assert.equal(deep[0], length - 1); // additional test: the far end finishes first
assert.equal(deep[length - 1], 0);
console.log('Solution 39: all tests passed');
```

**Approach:** The stack holds the current path, and `nextSlot[v]` remembers how many neighbours of `v` have been tried, which is the information a recursive call keeps for free. A vertex stays on the stack until all its neighbours are used up; then it finishes and leaves. The stack is an ordinary array on the heap, so 100,000 levels are no problem.

**Dry run (`[[1,2],[3],[3],[]]`):**

| Step | stack (top at right) | action | order |
|---|---|---|---|
| 1 | 0 | slot 0 → neighbour 1, new: push | |
| 2 | 0 1 | neighbour 3, new: push | |
| 3 | 0 1 3 | no neighbours: pop, finish 3 | 3 |
| 4 | 0 1 | no neighbours left: pop, finish 1 | 3 1 |
| 5 | 0 | neighbour 2, new: push; 2 tries 3 (entered), then finishes | 3 1 2 |
| 6 | 0 | no neighbours left: pop, finish 0 | 3 1 2 0 |

**Time complexity:** O(V + E).

**Space complexity:** O(V) auxiliary.

**Edge cases:** A lone vertex returns `[start]`; unreachable vertices are not listed.

**Additional test:** on the 100,000 chain the far end finishes first and the start last.

### Solution 40: Subtree Sizes on a Deep Tree

```js
const assert = require('node:assert/strict');

function deepSubtreeSizes(children) {
  const preorder = [];
  const stack = [0];
  while (stack.length > 0) {
    const vertex = stack.pop();
    preorder.push(vertex);
    for (const child of children[vertex]) {
      stack.push(child);
    }
  }

  const sizes = children.map(() => 1);
  for (let index = preorder.length - 1; index >= 0; index -= 1) {
    const vertex = preorder[index];
    for (const child of children[vertex]) {
      sizes[vertex] += sizes[child];
    }
  }
  return sizes;
}

assert.deepEqual(deepSubtreeSizes([[1, 2], [3], [], []]), [4, 2, 1, 1]);
assert.deepEqual(deepSubtreeSizes([[1], [2], []]), [3, 2, 1]);
assert.deepEqual(deepSubtreeSizes([[]]), [1]);
const length = 100000;
const chain = [];
for (let vertex = 0; vertex < length; vertex += 1) {
  chain.push(vertex + 1 < length ? [vertex + 1] : []);
}
const sizes = deepSubtreeSizes(chain); // additional test: a very deep chain
assert.equal(sizes[0], length);
assert.equal(sizes[length - 1], 1);
console.log('Solution 40: all tests passed');
```

**Approach:** Popping from a stack and pushing the children lists a preorder, in which every vertex appears after its parent. Going through that list **backwards** reaches every child before its parent, which is what a postorder needs. Each vertex then adds its children's finished sizes to its own 1.

**Dry run (`[[1,2],[3],[],[]]`):**

| Phase | detail | result |
|---|---|---|
| stack walk | pop 0, push 1, 2; pop 2; pop 1, push 3; pop 3 | preorder 0 2 1 3 |
| backwards: 3 | no children | sizes[3] = 1 |
| backwards: 1 | child 3 | sizes[1] = 2 |
| backwards: 2 | no children | sizes[2] = 1 |
| backwards: 0 | children 1 and 2 | sizes[0] = 1 + 2 + 1 = 4 |

**Time complexity:** O(n), where n is the number of vertices.

**Space complexity:** O(n) auxiliary for the preorder list and the stack.

**Edge cases:** A single vertex gives `[1]`; the 100,000 chain would overflow a recursive version.

**Additional test:** the chain gives `sizes[0] === 100000`.

### Solution 41: Alien Alphabet Order

```js
const assert = require('node:assert/strict');

function alienOrder(words) {
  const arrows = new Map();
  for (const word of words) {
    for (const letter of word) {
      if (!arrows.has(letter)) {
        arrows.set(letter, []);
      }
    }
  }
  for (let index = 0; index + 1 < words.length; index += 1) {
    const first = words[index];
    const second = words[index + 1];
    if (first.length > second.length && first.startsWith(second)) {
      return '';
    }
    for (let at = 0; at < Math.min(first.length, second.length); at += 1) {
      if (first[at] !== second[at]) {
        if (!arrows.get(first[at]).includes(second[at])) {
          arrows.get(first[at]).push(second[at]);
        }
        break;
      }
    }
  }

  const state = new Map();
  const finished = [];
  let cycle = false;
  function visit(letter) {
    state.set(letter, 1);
    for (const next of arrows.get(letter)) {
      if (state.get(next) === 1) {
        cycle = true;
      } else if (!state.has(next)) {
        visit(next);
      }
    }
    state.set(letter, 2);
    finished.push(letter);
  }
  for (const letter of arrows.keys()) {
    if (!state.has(letter)) {
      visit(letter);
    }
  }
  return cycle ? '' : finished.reverse().join('');
}

assert.equal(alienOrder(['wrt', 'wrf', 'er', 'ett', 'rftt']), 'wertf');
assert.equal(alienOrder(['z', 'x', 'z']), '');
assert.equal(alienOrder(['abc', 'ab']), '');
assert.equal(alienOrder(['z']), 'z'); // additional test: one word, no arrows
assert.equal(alienOrder([]), '');
console.log('Solution 41: all tests passed');
```

**Approach:** Each pair of neighbouring words gives at most one fact: at the first differing position, the letter of the first word comes earlier. Those arrows form a graph, and a topological order of its letters is the answer. A longer word before its own prefix is a contradiction on its own. `Map` keeps keys in first-appearance order, which fixes the start order of the walks.

**Dry run (`['wrt','wrf','er','ett','rftt']`):**

| Step | result |
|---|---|
| letters in order | w, r, t, f, e |
| arrows | t→f, w→e, r→t, e→r |
| walk from w | w gray; e gray; r gray; t gray; f finished |
| finishing order | f, t, r, e, w |
| reversed | w, e, r, t, f: `'wertf'` |

**Time complexity:** O(C) where C is the total number of characters in all words (letters are at most 26, so the graph part is constant).

**Space complexity:** O(1) auxiliary for 26 letters, apart from the input.

**Edge cases:** Empty list gives `''`; prefix error; a cycle such as `z, x, z`.

**Additional test:** `['z']` gives `'z'`.

### Solution 42: Use Every Ticket Once

```js
const assert = require('node:assert/strict');

function rebuildItinerary(tickets) {
  const flights = new Map();
  for (const ticket of tickets) {
    if (!flights.has(ticket[0])) {
      flights.set(ticket[0], []);
    }
    flights.get(ticket[0]).push(ticket[1]);
  }
  for (const destinations of flights.values()) {
    destinations.sort();
  }

  const route = [];
  function visit(airport) {
    const destinations = flights.get(airport) || [];
    while (destinations.length > 0) {
      const next = destinations.shift();
      visit(next);
    }
    route.push(airport);
  }

  visit('JFK');
  return route.reverse();
}

assert.deepEqual(
  rebuildItinerary([['MUC', 'LHR'], ['JFK', 'MUC'], ['SFO', 'SJC'], ['LHR', 'SFO']]),
  ['JFK', 'MUC', 'LHR', 'SFO', 'SJC']
);
assert.deepEqual(
  rebuildItinerary([['JFK', 'SFO'], ['JFK', 'ATL'], ['SFO', 'ATL'], ['ATL', 'JFK'], ['ATL', 'SFO']]),
  ['JFK', 'ATL', 'JFK', 'SFO', 'ATL', 'SFO']
);
assert.deepEqual(rebuildItinerary([['JFK', 'AAA']]), ['JFK', 'AAA']); // additional test
console.log('Solution 42: all tests passed');
```

**Approach:** Every ticket is used once, so tickets are removed as they are taken (no visited set). The walk always takes the smallest unused destination. A vertex is added to `route` only when it has no unused tickets left (postorder), so a dead end lands at the end of the trip and the loops that were skipped are spliced in before it. The route is built backwards, hence the reverse. This is Hierholzer's idea for Eulerian paths.

**Dry run (second example):**

| Step | action | route (built backwards) |
|---|---|---|
| visit JFK | takes ATL (smaller than SFO) | |
| visit ATL | takes JFK | |
| visit JFK | takes SFO; visit SFO takes ATL; visit ATL takes SFO; visit SFO: no tickets | SFO |
| unwind | ATL has none left, then SFO, then JFK, then ATL, then JFK | SFO ATL SFO JFK ATL JFK |
| reverse | | JFK ATL JFK SFO ATL SFO |

**Time complexity:** O(E log E), where E is the number of tickets: sorting dominates, and `shift` costs O(length) so small inputs only.

**Space complexity:** O(E) auxiliary.

**Edge cases:** A single ticket; airports that are only destinations have no list, so `|| []` is needed.

**Additional test:** `[['JFK', 'AAA']]` gives `['JFK', 'AAA']`.

### Solution 43: Largest Island After One Flip

```js
const assert = require('node:assert/strict');

function largestAfterFlip(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const labelled = grid.map((line) => line.slice());
  const sizes = [0, 0]; // ids start at 2 so they never clash with 0 and 1

  function flood(row, col, id) {
    if (row < 0 || row >= rows || col < 0 || col >= cols || labelled[row][col] !== 1) {
      return 0;
    }
    labelled[row][col] = id;
    return 1 + flood(row + 1, col, id) + flood(row - 1, col, id) + flood(row, col + 1, id) + flood(row, col - 1, id);
  }

  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (labelled[row][col] === 1) {
        sizes.push(flood(row, col, sizes.length));
      }
    }
  }

  const moves = [[1, 0], [-1, 0], [0, 1], [0, -1]];
  let best = 0;
  let sawWater = false;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (labelled[row][col] === 0) {
        sawWater = true;
        const touching = new Set();
        for (const move of moves) {
          const r = row + move[0];
          const c = col + move[1];
          if (r >= 0 && r < rows && c >= 0 && c < cols && labelled[r][c] >= 2) {
            touching.add(labelled[r][c]);
          }
        }
        let total = 1;
        for (const id of touching) {
          total += sizes[id];
        }
        best = Math.max(best, total);
      }
    }
  }
  return sawWater ? best : rows * cols;
}

assert.equal(largestAfterFlip([[1, 0], [0, 1]]), 3);
assert.equal(largestAfterFlip([[1, 1], [1, 1]]), 4);
assert.equal(largestAfterFlip([[0]]), 1);
assert.equal(largestAfterFlip([[1, 1, 0], [0, 0, 0], [0, 1, 1]]), 5); // additional test: joins two islands
console.log('Solution 43: all tests passed');
```

**Approach:** Pass 1 floods each island, writes its id into a copy and stores its size under that id. Pass 2 tries every water cell: the island created by flipping it is the cell itself plus every **different** island next to it. A `Set` of ids stops one island, touching the cell on two sides, from being counted twice.

**Dry run (`[[1,0],[0,1]]`):**

| Step | result |
|---|---|
| flood (0,0) | id 2, size 1 |
| flood (1,1) | id 3, size 1 |
| water (0,1) | touches ids 2 (left) and 3 (below): 1 + 1 + 1 = 3 |
| water (1,0) | touches ids 2 and 3: 3 |
| best | 3 |

**Time complexity:** O(R × C), where R and C are the rows and columns.

**Space complexity:** O(R × C) auxiliary for the labelled copy and recursion.

**Edge cases:** No water returns R × C; all water returns 1.

**Additional test:** flipping the middle cell can join two islands of size 2 into 5.

### Solution 44: Count Paths With a Target Sum

```js
const assert = require('node:assert/strict');

function node(value, left = null, right = null) {
  return { value, left, right };
}

function countPathsWithSum(root, target) {
  const seenTotals = new Map([[0, 1]]);
  let paths = 0;

  function visit(current, running) {
    if (current === null) {
      return;
    }
    const total = running + current.value;
    paths += seenTotals.get(total - target) || 0;
    seenTotals.set(total, (seenTotals.get(total) || 0) + 1);
    visit(current.left, total);
    visit(current.right, total);
    seenTotals.set(total, seenTotals.get(total) - 1);
  }

  visit(root, 0);
  return paths;
}

const tree = node(10, node(5, node(3, node(3), node(-2)), node(2, null, node(1))), node(-3, null, node(11)));
assert.equal(countPathsWithSum(tree, 8), 3);
assert.equal(countPathsWithSum(null, 0), 0);
assert.equal(countPathsWithSum(node(5), 5), 1);
assert.equal(countPathsWithSum(node(1, node(-1, node(1))), 0), 2); // additional test: 1,-1 and -1,1
console.log('Solution 44: all tests passed');
```

**Approach:** `total` is the sum from the root down to the current node. A downward path that ends here and starts just below some ancestor has sum `total - (that ancestor's total)`. So the number of paths ending here with the target sum is the number of earlier totals on the **current root-to-node path** equal to `total - target`. The map holds the totals on the current path; the node's total is removed on the way out (undo), so other branches never see it. The starting `0` counts paths that start at the root.

**Dry run (path 10, 5, 3 with target 8):**

| Node | total | lookup `total - 8` | paths so far |
|---|---|---|---|
| 10 | 10 | 2: absent | 0 |
| 5 | 15 | 7: absent | 0 |
| 3 | 18 | 10: present once (path `5, 3`) | 1 |
| 3 (its child) | 21 | 13: absent | 1 |
| -2 | 16 | 8: absent | 1 |

The remaining nodes add the paths `5, 2, 1` and `-3, 11`, for a total of 3.

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(h) auxiliary (h = height): the map holds at most one entry per node on the current path.

**Edge cases:** An empty tree gives 0; negative values are fine because totals, not pruning, decide.

**Additional test:** `1, -1, 1` with target 0 has two paths.

### Solution 45: Exchange Rate Queries

```js
const assert = require('node:assert/strict');

function answerQueries(equations, values, queries) {
  const rates = new Map();
  function addRate(from, to, rate) {
    if (!rates.has(from)) {
      rates.set(from, []);
    }
    rates.get(from).push([to, rate]);
  }
  for (let index = 0; index < equations.length; index += 1) {
    addRate(equations[index][0], equations[index][1], values[index]);
    addRate(equations[index][1], equations[index][0], 1 / values[index]);
  }

  function answer(from, to) {
    if (!rates.has(from) || !rates.has(to)) {
      return -1;
    }
    const visited = new Set();
    function walk(current, product) {
      if (current === to) {
        return product;
      }
      visited.add(current);
      for (const edge of rates.get(current)) {
        if (!visited.has(edge[0])) {
          const found = walk(edge[0], product * edge[1]);
          if (found !== -1) {
            return found;
          }
        }
      }
      return -1;
    }
    return walk(from, 1);
  }

  return queries.map((query) => answer(query[0], query[1]));
}

const equations = [['a', 'b'], ['b', 'c']];
assert.deepEqual(answerQueries(equations, [2, 3], [['a', 'c'], ['b', 'a'], ['a', 'e'], ['a', 'a']]), [6, 0.5, -1, 1]);
assert.deepEqual(answerQueries([], [], [['x', 'x']]), [-1]);
assert.deepEqual(answerQueries(equations, [2, 3], [['c', 'a']]), [1 / 6]); // additional test: inverse chain
console.log('Solution 45: all tests passed');
```

**Approach:** Currencies are vertices; an equation `a / b = v` gives the edge `a -> b` with weight `v` and `b -> a` with weight `1 / v`. A DFS from `x` multiplies the weights along the way; the product on reaching `y` is `x / y`. Because every route between two currencies multiplies to the same value in consistent data, the first route found is enough.

**Dry run (query `a / c`):**

| Call | product | action |
|---|---|---|
| walk(a, 1) | 1 | edge to b, weight 2 |
| walk(b, 2) | 2 | edges to a (visited) and c, weight 3 |
| walk(c, 6) | 6 | `c === to`: return 6 |

**Time complexity:** O(Q × (V + E)), where Q is the number of queries and V, E count currencies and equations.

**Space complexity:** O(V + E) auxiliary.

**Edge cases:** Unknown currency gives `-1`, even for `x / x`; known `x / x` gives 1 immediately.

**Additional test:** `c / a` is `1 / 6`, the product `(1/3) × (1/2)`.

### Solution 46: Sum of Distances in a Tree

```js
const assert = require('node:assert/strict');

function sumOfDistances(n, edges) {
  const graph = [];
  for (let vertex = 0; vertex < n; vertex += 1) {
    graph.push([]);
  }
  for (const edge of edges) {
    graph[edge[0]].push(edge[1]);
    graph[edge[1]].push(edge[0]);
  }

  const size = graph.map(() => 1);
  const down = graph.map(() => 0); // sum of distances to vertices in its own subtree

  function measure(vertex, parent) {
    for (const child of graph[vertex]) {
      if (child !== parent) {
        measure(child, vertex);
        size[vertex] += size[child];
        down[vertex] += down[child] + size[child];
      }
    }
  }

  const answer = graph.map(() => 0);
  function reroot(vertex, parent) {
    for (const child of graph[vertex]) {
      if (child !== parent) {
        answer[child] = answer[vertex] - size[child] + (n - size[child]);
        reroot(child, vertex);
      }
    }
  }

  measure(0, -1);
  answer[0] = down[0];
  reroot(0, -1);
  return answer;
}

assert.deepEqual(sumOfDistances(6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]]), [8, 12, 6, 10, 10, 10]);
assert.deepEqual(sumOfDistances(1, []), [0]);
assert.deepEqual(sumOfDistances(2, [[0, 1]]), [1, 1]);
assert.deepEqual(sumOfDistances(3, [[0, 1], [1, 2]]), [3, 2, 3]); // additional test: a path
console.log('Solution 46: all tests passed');
```

**Approach:** Pass 1 (postorder) computes each subtree's size and the sum of distances from a vertex to everything below it. That gives the answer for the root. Pass 2 (preorder) moves the root one edge at a time: going from a vertex to its child, the `size[child]` vertices in the child's subtree get 1 closer and the other `n - size[child]` vertices get 1 farther, so `answer[child] = answer[vertex] - size[child] + (n - size[child])`.

**Dry run (the example, root 0):**

| Step | values |
|---|---|
| sizes | 1: 1, 3: 1, 4: 1, 5: 1, 2: 4, 0: 6 |
| downward sums | down[2] = 3 × (0 + 1) = 3, down[0] = (0 + 1) + (3 + 4) = 8 |
| answer[0] | 8 |
| answer[1] | 8 - 1 + 5 = 12 |
| answer[2] | 8 - 4 + 2 = 6; then answer[3] = 6 - 1 + 5 = 10 |

**Time complexity:** O(n) for two passes over the tree, where n is the number of vertices; a walk from every vertex would be O(n²).

**Space complexity:** O(n) auxiliary.

**Edge cases:** One vertex gives `[0]`; the recursion depth is at most n, which the constraints keep small.

**Additional test:** a path of three vertices gives `[3, 2, 3]`.

### Solution 47: Longest Cycle in a Successor Graph

```js
const assert = require('node:assert/strict');

function longestCycle(next) {
  const stamp = next.map(() => -1);
  let clock = 0;
  let longest = -1;

  for (let start = 0; start < next.length; start += 1) {
    if (stamp[start] !== -1) {
      continue;
    }
    const walkStart = clock;
    let vertex = start;
    while (vertex !== -1 && stamp[vertex] === -1) {
      stamp[vertex] = clock;
      clock += 1;
      vertex = next[vertex];
    }
    if (vertex !== -1 && stamp[vertex] >= walkStart) {
      longest = Math.max(longest, clock - stamp[vertex]);
    }
  }
  return longest;
}

assert.equal(longestCycle([3, 3, 4, 2, 3]), 3);
assert.equal(longestCycle([2, -1, 3, 1]), -1);
assert.equal(longestCycle([0]), 1);
assert.equal(longestCycle([1, 0, 3, 2, 3]), 2); // additional test: a pair and a tail
console.log('Solution 47: all tests passed');
```

**Approach:** With one outgoing arrow per vertex, a DFS is a single walk with no branching. Every vertex is stamped with a running step number. When the walk stops on a vertex that already has a stamp, there are two cases: the stamp is from an **earlier** walk (stamp below `walkStart`), so nothing new, or from **this** walk, so the vertices stamped since then form a cycle of length `clock - stamp[vertex]`.

**Dry run (`[3,3,4,2,3]`):**

| Walk | vertices stamped (stamp) | stops at | cycle |
|---|---|---|---|
| from 0 (walkStart 0) | 0 (0), 3 (1), 2 (2), 4 (3) | 3, stamp 1 >= 0 | clock 4 - 1 = 3 |
| from 1 (walkStart 4) | 1 (4) | 3, stamp 1 < 4 | none |
| result | | | 3 |

**Time complexity:** O(n), where n is the number of vertices: each is stamped once.

**Space complexity:** O(n) auxiliary for the stamps.

**Edge cases:** `-1` ends a walk without a cycle; a self-loop has length 1; no loops anywhere gives -1.

**Additional test:** two vertices pointing at each other, plus a tail, gives `2`.

### Solution 48: Stones That Can Be Removed

```js
const assert = require('node:assert/strict');

function removableStones(stones) {
  const visited = new Set();

  function visit(index) {
    visited.add(index);
    for (let other = 0; other < stones.length; other += 1) {
      const sameRow = stones[other][0] === stones[index][0];
      const sameCol = stones[other][1] === stones[index][1];
      if ((sameRow || sameCol) && !visited.has(other)) {
        visit(other);
      }
    }
  }

  let groups = 0;
  for (let index = 0; index < stones.length; index += 1) {
    if (!visited.has(index)) {
      groups += 1;
      visit(index);
    }
  }
  return stones.length - groups;
}

assert.equal(removableStones([[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]]), 5);
assert.equal(removableStones([[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]]), 3);
assert.equal(removableStones([[0, 0]]), 0);
assert.equal(removableStones([]), 0); // additional test
console.log('Solution 48: all tests passed');
```

**Approach:** Stones are vertices; two are linked when they share a row or a column. Inside one linked group stones can be removed one after another, always taking one that still has a neighbour, until a single stone is left. So each group keeps exactly one stone and the answer is `stones - groups`.

**Dry run (`[[0,0],[0,2],[1,1],[2,0],[2,2]]`):**

| Step | action |
|---|---|
| visit stone 0 `[0,0]` | links to `[0,2]` (row 0) and `[2,0]` (column 0) |
| from `[0,2]` | links to `[2,2]` (column 2) |
| group 1 | stones 0, 1, 3, 4 |
| stone 2 `[1,1]` | shares nothing: group 2 |
| answer | 5 - 2 = 3 |

**Time complexity:** O(n²), where n is the number of stones: each stone's neighbours are found by scanning all stones.

**Space complexity:** O(n) auxiliary.

**Edge cases:** No stones gives 0; stones with no company cannot be removed.

**Additional test:** `removableStones([])` is `0`.

### Solution 49: Place Cameras in a Tree

```js
const assert = require('node:assert/strict');

function node(value, left = null, right = null) {
  return { value, left, right };
}

function minCameras(root) {
  const NOT_WATCHED = 0;
  const HAS_CAMERA = 1;
  const WATCHED = 2;
  let cameras = 0;

  function visit(current) {
    if (current === null) {
      return WATCHED;
    }
    const left = visit(current.left);
    const right = visit(current.right);
    if (left === NOT_WATCHED || right === NOT_WATCHED) {
      cameras += 1;
      return HAS_CAMERA;
    }
    if (left === HAS_CAMERA || right === HAS_CAMERA) {
      return WATCHED;
    }
    return NOT_WATCHED;
  }

  if (visit(root) === NOT_WATCHED) {
    cameras += 1;
  }
  return cameras;
}

const chain = node(0, node(0, node(0, node(0))));
const bushy = node(0, node(0, node(0), node(0)));
assert.equal(minCameras(chain), 2);
assert.equal(minCameras(null), 0);
assert.equal(minCameras(bushy), 1);
assert.equal(minCameras(node(0)), 1); // additional test: a single node
console.log('Solution 49: all tests passed');
```

**Approach:** Each call reports the state of its node to its parent, and the decision is made bottom-up. A child that is not watched forces a camera at its parent (the only node besides itself that can watch it, and the parent is the better choice). A child with a camera watches the node. Otherwise the node is not watched yet and waits for its own parent. Empty children count as watched so they never force a camera. The root has no parent, so it may need a camera itself.

**Dry run (chain of 4: a, b, c, d from the top):**

| Node | children states | decision | cameras |
|---|---|---|---|
| d (leaf) | watched, watched | not watched | 0 |
| c | d not watched | camera at c | 1 |
| b | c has camera | watched | 1 |
| a (root) | b watched | not watched: root needs one | 2 |

**Time complexity:** O(n), where n is the number of nodes.

**Space complexity:** O(h) auxiliary (h = height).

**Edge cases:** Empty tree needs 0; a single node needs 1.

**Additional test:** a single node needs `1`.

### Solution 50: Design a DFS Toolkit

```js
const assert = require('node:assert/strict');

class DfsToolkit {
  constructor(vertexCount) {
    this.graph = [];
    for (let vertex = 0; vertex < vertexCount; vertex += 1) {
      this.graph.push([]);
    }
  }

  addEdge(from, to) {
    this.graph[from].push(to);
  }

  order(start) {
    const visited = new Set();
    const entered = [];
    const visit = (vertex) => {
      visited.add(vertex);
      entered.push(vertex);
      for (const next of this.graph[vertex]) {
        if (!visited.has(next)) {
          visit(next);
        }
      }
    };
    visit(start);
    return entered;
  }

  canReach(from, to) {
    const visited = new Set();
    const visit = (vertex) => {
      if (vertex === to) {
        return true;
      }
      visited.add(vertex);
      for (const next of this.graph[vertex]) {
        if (!visited.has(next) && visit(next)) {
          return true;
        }
      }
      return false;
    };
    return visit(from);
  }

  analyse() {
    const state = this.graph.map(() => 0);
    const finished = [];
    let cycle = false;
    const visit = (vertex) => {
      state[vertex] = 1;
      for (const next of this.graph[vertex]) {
        if (state[next] === 1) {
          cycle = true;
        } else if (state[next] === 0) {
          visit(next);
        }
      }
      state[vertex] = 2;
      finished.push(vertex);
    };
    for (let vertex = 0; vertex < this.graph.length; vertex += 1) {
      if (state[vertex] === 0) {
        visit(vertex);
      }
    }
    return { cycle, finished };
  }

  hasCycle() {
    return this.analyse().cycle;
  }

  topologicalOrder() {
    const result = this.analyse();
    return result.cycle ? null : result.finished.reverse();
  }

  times(start) {
    const entry = this.graph.map(() => -1);
    const exit = this.graph.map(() => -1);
    let clock = 0;
    const visit = (vertex) => {
      entry[vertex] = clock;
      clock += 1;
      for (const next of this.graph[vertex]) {
        if (entry[next] === -1) {
          visit(next);
        }
      }
      exit[vertex] = clock;
      clock += 1;
    };
    visit(start);
    return { entry, exit };
  }
}

const toolkit = new DfsToolkit(4);
toolkit.addEdge(0, 1);
toolkit.addEdge(0, 2);
toolkit.addEdge(1, 3);
toolkit.addEdge(2, 3);
assert.deepEqual(toolkit.order(0), [0, 1, 3, 2]);
assert.equal(toolkit.canReach(0, 3), true);
assert.equal(toolkit.canReach(3, 0), false);
assert.equal(toolkit.hasCycle(), false);
assert.deepEqual(toolkit.topologicalOrder(), [0, 2, 1, 3]);
assert.deepEqual(toolkit.times(0), { entry: [0, 1, 5, 2], exit: [7, 4, 6, 3] });
toolkit.addEdge(3, 0);
assert.equal(toolkit.hasCycle(), true);
assert.equal(toolkit.topologicalOrder(), null);
assert.deepEqual(new DfsToolkit(2).times(1), { entry: [-1, 0], exit: [-1, 1] }); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** The class stores one adjacency list and keeps each question as a small walk. Arrow functions inside the methods keep `this` pointing at the toolkit. Three questions share one three-colour walk (`analyse`), which records the cycle flag and the finishing order; the topological order is its reverse, and is only offered when there is no cycle.

**Dry run (`toolkit.times(0)` on the diamond):**

| Event | clock | entry / exit set |
|---|---|---|
| enter 0, 1, 3 | 0, 1, 2 | entry[0] = 0, entry[1] = 1, entry[3] = 2 |
| leave 3, leave 1 | 3, 4 | exit[3] = 3, exit[1] = 4 |
| enter 2 (3 is seen), leave 2 | 5, 6 | entry[2] = 5, exit[2] = 6 |
| leave 0 | 7 | exit[0] = 7 |

**Time complexity:** O(V + E) for each method call, where V is `vertexCount` and E the number of arrows added; `addEdge` is O(1).

**Space complexity:** O(V + E) for the stored graph; each method uses O(V) auxiliary.

**Edge cases:** A vertex that is not reached keeps `-1` in `times`; a cyclic graph returns `null` from `topologicalOrder`.

**Additional test:** `new DfsToolkit(2).times(1)` gives `{ entry: [-1, 0], exit: [-1, 1] }`.

