# Depth-First Search (DFS)

> **Phase 7 · Topic 11 of 16 · Level 3 · Estimated time: 12 hours**
> **Prerequisites:** [Breadth-First Search (BFS)](../../07-problem-solving-patterns/10-breadth-first-search/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Imagine walking through a cave with a piece of chalk. At every fork you pick a tunnel, mark the fork as visited, and keep walking. When you reach a dead end, or a tunnel that only leads to marked forks, you walk back to the last fork that still has an unmarked tunnel and try that one. You never need a map. You only need chalk and the memory of the way back.

That is **depth-first search (DFS)**: go as deep as possible along one path, then back up and try the next option. Programs use it everywhere:

- **Maps and images.** "How many separate islands are on this map?" and the paint-bucket tool of a drawing program (**flood fill**) both explore a region cell by cell.
- **Dependencies.** A build tool must compile files in an order where every file comes after the files it needs. It also has to report "these files need each other in a circle". Both answers come from DFS.
- **Networks.** "Can a message get from machine A to machine B?" and "which machines are cut off from the rest?" are reachability questions.
- **Trees.** The total size of a folder, the height of a tree and the best path through a tree are all computed by DFS: ask the children, then combine their answers.

In DSA, DFS is the second great graph walk next to BFS. BFS spreads outward in rings, so it finds the *shortest* route. DFS dives, so it is the natural tool for "does something exist", "list everything", "is there a cycle", "what is the order" and "what is the size of each piece". It is also the engine under backtracking, which you met earlier, and the base for the two dynamic-programming topics that follow.

## B. Prerequisites

- Graph vocabulary (vertex, edge, neighbour, directed, adjacency list, cycle): [Graph Fundamentals](../../05-data-structures/10-graph-fundamentals/lesson.md).
- Tree nodes with `left` and `right`, and recursion over a tree: [Trees and Binary Trees](../../05-data-structures/07-trees-and-binary-trees/lesson.md).
- Stack operations `push` and `pop`: [Stacks](../../05-data-structures/04-stacks/lesson.md).
- `Set` for "have I seen this?": [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- Grids as arrays of rows, and checking the bounds: [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- The call stack, base cases and why very deep recursion fails: [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).
- Choose, explore, un-choose, which is DFS on a tree of decisions: [Recursion and Backtracking](../../07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md).
- The visited-set idea and the queue-based walk: [Breadth-First Search](../../07-problem-solving-patterns/10-breadth-first-search/lesson.md).

## C. Explanation from zero

### C.1 The mental model: the call stack is your thread

Take the cave again, now as a graph: forks are **vertices**, tunnels are **edges**. DFS keeps two pieces of memory.

1. **The chalk marks**: a set of vertices already **visited**. Without chalk you would walk around a loop forever.
2. **The way back**: the path from the start to where you are standing now. When you finish with a vertex you return to the previous one on that path.

With recursion, the second piece is free. Each call `visit(vertex)` lives on the **call stack**, and returning from the call is "walking back to the last fork". The call stack at any moment *is* the current path.

```text
visit(vertex):
    mark vertex as visited
    for each neighbour of vertex:
        if the neighbour is not visited:
            visit(neighbour)
```

Four lines. Everything else in this lesson is this skeleton plus one extra idea: *do something when you enter a vertex* (preorder work), *do something when you leave it* (postorder work), or *return an answer from each call*.

### C.2 One walk covers one piece

A single `visit(start)` reaches exactly the vertices that can be reached from `start`. In an undirected graph that is the **connected component** of `start`: the piece you can walk around without leaving. To cover a graph that may have several pieces, add an outer loop:

```text
for each vertex in the graph:
    if the vertex is not visited:
        count one more piece (component)
        visit(vertex)
```

The number of times the outer loop starts a fresh walk is the number of components. That is how islands are counted: each island is a component of land cells, and cells are neighbours when they touch up, down, left or right.

### C.3 Words we will use

- **Visited set.** Chalk marks. For vertices `0..n-1` a boolean array also works. For a grid, a grid of booleans.
- **Preorder / postorder.** Work done on entering a vertex (before its neighbours) or on leaving it (after all neighbours are done).
- **Entry time and exit time.** A counter ticks up every time we enter or leave a vertex. The numbers recorded are the vertex's entry and exit times. The walk of `u` happens entirely inside the time span `[entry[u], exit[u]]`, so if the span of `v` lies inside the span of `u`, then `v` was reached while `u` was still open, which means `u` is an ancestor of `v` in the walk.
- **Colours (states).** Three states per vertex: *white* (not seen), *gray* (entered, not left, so it is on the current path), *black* (finished). Gray is the whole trick behind cycle detection in directed graphs.
- **Topological order.** For a directed graph without cycles: a list of all vertices where every edge `a -> b` has `a` before `b`. Think of "put on socks before shoes".
- **DAG.** A directed acyclic graph, the kind of graph that has a topological order.
- **Flood fill.** DFS on a grid that visits (and often changes) every cell of one region.
- **Recursion depth limit.** The call stack has a fixed size. About ten thousand nested calls is often safe in JavaScript, and a chain of a hundred thousand is not. Section D.3 shows the explicit-stack remedy.

### C.4 DFS or BFS?

Both visit each vertex once, in O(V + E) time. They differ in the order and in what they remember.

| Question | Better tool | Why |
|---|---|---|
| Shortest route in an unweighted graph, fewest steps | BFS | rings guarantee the first arrival is the closest |
| Is there any route, list all routes, count regions | DFS | a dive is shorter to write and needs no queue |
| Cycle detection, topological order, entry/exit times | DFS | they depend on "still open" and "just finished" |
| Tree questions answered from the children | DFS | the answer of a node is built from the answers below |
| Very wide graph, shallow | DFS uses little stack | BFS queue holds a whole ring |
| Very deep graph, thin | BFS or explicit-stack DFS | recursive DFS may overflow |

DFS does **not** find shortest routes: the first route it finds can be very long.

## D. Syntax and rules

No new syntax is needed. We use functions that call themselves, arrays, `Set` and `for...of`. The graphs in this topic are adjacency lists: `graph[v]` is the array of neighbours of vertex `v`, and vertices are `0..n-1`. For undirected graphs every edge appears in both lists. Trees use nodes of the shape `{ value, left, right }` (or a `children` array).

### D.1 Template 1: recursive DFS with a visited set

```js
function dfs(graph, start) {
  const visited = new Set();

  function visit(vertex) {
    visited.add(vertex);                       // mark when entering
    // preorder work goes here
    for (const next of graph[vertex]) {
      if (!visited.has(next)) {
        visit(next);
      }
    }
    // postorder work goes here
  }

  visit(start);
  return visited;
}
```

### D.2 Template 2: grids and flood fill

A grid cell `(row, col)` has up to four neighbours. Guard the bounds **first**, then the cell's content, then mark, then recurse.

```js
function floodFill(grid, row, col) {
  if (row < 0 || row >= grid.length || col < 0 || col >= grid[0].length) {
    return;                                    // 1. outside the grid
  }
  if (grid[row][col] !== 'land') {
    return;                                    // 2. wrong kind, or already visited
  }
  grid[row][col] = 'seen';                     // 3. mark (changing the grid doubles as chalk)
  floodFill(grid, row + 1, col);
  floodFill(grid, row - 1, col);
  floodFill(grid, row, col + 1);
  floodFill(grid, row, col - 1);
}
```

Changing the caller's grid is a side effect. Either say so in the problem, copy the grid first, or keep a separate `seen` grid (Example 2 does).

### D.3 Template 3: explicit stack

Recursion is replaced by an array used as a stack. The simplest version marks vertices when they are **popped**:

```js
function dfsWithStack(graph, start) {
  const visited = new Set();
  const stack = [start];
  while (stack.length > 0) {
    const vertex = stack.pop();
    if (visited.has(vertex)) {
      continue;                                // pushed twice; the first pop won
    }
    visited.add(vertex);
    for (let slot = graph[vertex].length - 1; slot >= 0; slot -= 1) {
      stack.push(graph[vertex][slot]);         // reversed, so the first neighbour pops first
    }
  }
  return visited;
}
```

This visits vertices in the same order as the recursive version. When the exact entry *and exit* times matter, keep a "next neighbour" counter per vertex instead (Example 4).

### D.4 Template 4: cycles and order with colours

```text
state[v] is WHITE, GRAY or BLACK
visit(v):
    state[v] = GRAY
    for each neighbour w of v:
        if state[w] is GRAY:  a cycle exists (w is still open: we came back to it)
        if state[w] is WHITE: visit(w)
    state[v] = BLACK
    append v to finishOrder          // topological order is finishOrder reversed
```

In an **undirected** graph the rule differs: an edge to a visited vertex is a cycle unless that vertex is the **parent** (the one we just came from), because every undirected edge can be walked back.

### D.5 Template 5: DFS that returns an answer (trees and subtrees)

```js
function height(node) {
  if (node === null) {
    return -1;                                  // base case
  }
  return 1 + Math.max(height(node.left), height(node.right));  // combine children answers
}
```

For path questions, pass information **down** as parameters (`depth`, running sum, largest value so far) and pass answers **up** as return values.

### D.6 Template 6: listing all routes

```text
explore(vertex, path):
    path.push(vertex)
    if vertex is the goal: record a COPY of path
    else for each neighbour not already on path: explore(neighbour, path)
    path.pop()                       // un-choose, so other routes can reuse the vertex
```

This is backtracking: the visited mark is removed on the way out, because a route is allowed to use a vertex that a *different* route used.

### D.7 Rules of the pattern, with reasons

1. **Mark before recursing**, never after the loop. Otherwise a cycle sends you round forever.
2. **Check the guard at the top of the call or just before the call, consistently.** Mixed styles cause double-counting.
3. **Use an outer loop** when the graph may be disconnected and the question covers every piece.
4. **Pass state down, return answers up.** Shared outer variables are fine for counters; shared arrays need a copy when recorded.
5. **Choose the colour system for directed cycles.** A plain visited set reports a false cycle for a diamond (`a -> b`, `a -> c`, `b -> d`, `c -> d`).
6. **Complexity.** With adjacency lists: time O(V + E), because each vertex is entered once and each edge looked at once (twice if undirected). A grid with `R` rows and `C` columns: O(R × C). Auxiliary space O(V) for the visited set plus the stack depth, which is up to V in the worst case (a long chain). Route listing is exponential in the worst case.
7. **Know the depth limit.** Recursion is fine for hundreds or a few thousand levels. For chains of ten thousand or more, use Template 3.

## E. Code examples

### Example 1: DFS order and "is there a route"

**The problem in words.** A small network has seven machines `0..6`. Print the order in which DFS from machine 0 visits machines, and tell whether a message can travel from 0 to 4 and from 0 to 6.

**The plan.**

```text
graph as an adjacency list
dfsOrder: visit(vertex) marks it, records it, then recurses into unvisited neighbours
hasRoute: same walk, but return true as soon as the goal is reached; return false when the loop ends
```

**The code and its verified output.**

```js
function dfsOrder(graph, start) {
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

function hasRoute(graph, start, goal) {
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

const graph = [[1, 2], [0, 3], [0, 3, 4], [1, 2], [2], [6], [5]];
console.log('order from 0:', dfsOrder(graph, 0).join(' '));
console.log('route 0 to 4:', hasRoute(graph, 0, 4));
console.log('route 0 to 6:', hasRoute(graph, 0, 6));
```

```output
order from 0: 0 1 3 2 4
route 0 to 4: true
route 0 to 6: false
```

**Line by line.**

1. `function dfsOrder(graph, start) {` takes the adjacency list and the starting vertex.
2. `const visited = new Set();` is the chalk.
3. `const order = [];` collects vertices in the order they are entered.
4. `function visit(vertex) {` is the recursive walk; being inside `dfsOrder` it can use `visited` and `order` without passing them.
5. `visited.add(vertex); order.push(vertex);` marks the vertex and records it on entry, before looking at neighbours.
6. `for (const next of graph[vertex]) {` goes through the neighbours in list order.
7. `if (!visited.has(next)) { visit(next); }` dives into each neighbour that is not yet marked. A neighbour reached earlier through another path is skipped.
8. `visit(start); return order;` starts the walk and returns the record.
9. In `hasRoute`, `if (vertex === goal) { return true; }` is the success base case.
10. `if (!visited.has(next) && visit(next)) { return true; }` passes a `true` found deep down straight back up, so the walk stops early.
11. `return false;` runs only when every neighbour has been tried without success.
12. Machines 5 and 6 are in a different component, so no route reaches them.

### Example 2: Counting islands on a grid

**The problem in words.** A map is a list of strings. `#` is land and `.` is water. Count the islands: groups of land cells that touch up, down, left or right. Diagonals do not count as touching.

**The plan.**

```text
seen = grid of false values
islands = 0
for each cell: if it is land and not seen: islands += 1, explore(cell)
explore(row, col): leave if outside, or not land, or seen; mark seen; explore four neighbours
```

**The code and its verified output.**

```js
function countIslands(map) {
  const rows = map.length;
  const cols = rows === 0 ? 0 : map[0].length;
  const seen = map.map((line) => line.split('').map(() => false));
  const moves = [[1, 0], [-1, 0], [0, 1], [0, -1]];

  function explore(row, col) {
    if (row < 0 || row >= rows || col < 0 || col >= cols) {
      return;
    }
    if (seen[row][col] || map[row][col] !== '#') {
      return;
    }
    seen[row][col] = true;
    for (const move of moves) {
      explore(row + move[0], col + move[1]);
    }
  }

  let islands = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (map[row][col] === '#' && !seen[row][col]) {
        islands += 1;
        explore(row, col);
      }
    }
  }
  return islands;
}

const sea = ['##..#', '#...#', '..#..', '...##'];
console.log('islands:', countIslands(sea));
console.log('empty map:', countIslands([]));
```

```output
islands: 4
empty map: 0
```

**Line by line.**

1. `const rows = map.length;` and the next line read the size; an empty map has no first row, so `cols` is 0.
2. `const seen = map.map(...)` builds a grid of `false` with the same shape. The caller's map is never changed.
3. `const moves = [[1, 0], ...]` lists the four steps as row and column changes: down, up, right, left.
4. The first `if` in `explore` rejects cells outside the grid. It comes first, so `map[row][col]` is never read out of bounds.
5. The second `if` rejects water and cells already seen.
6. `seen[row][col] = true;` marks the cell before exploring on.
7. The `for` loop calls `explore` on the four neighbours.
8. The outer double loop looks at every cell. A land cell not yet seen is the first cell found of a new island, so it counts one and floods the whole island.
9. The map has the islands `{(0,0),(0,1),(1,0)}`, `{(0,4),(1,4)}`, `{(2,2)}` and `{(3,3),(3,4)}`: four.

### Example 3: Colours: cycle detection and topological order

**The problem in words.** Tasks `0..3` have prerequisites: `0` before `1` and `2`, and both before `3`. Produce a valid order, or report a cycle. A second graph has the circle `0 -> 1 -> 2 -> 0`.

**The plan.**

```text
colour every vertex white
visit(v): gray; for each neighbour: gray means cycle, white means visit; then black and record v
the reverse of the recording order is a topological order
```

**The code and its verified output.**

```js
function analyseDirected(graphOfTasks) {
  const WHITE = 0;
  const GRAY = 1;
  const BLACK = 2;
  const color = graphOfTasks.map(() => WHITE);
  const finishOrder = [];
  let hasCycle = false;

  function visit(vertex) {
    color[vertex] = GRAY;
    for (const next of graphOfTasks[vertex]) {
      if (color[next] === GRAY) {
        hasCycle = true;
      } else if (color[next] === WHITE) {
        visit(next);
      }
    }
    color[vertex] = BLACK;
    finishOrder.push(vertex);
  }

  for (let vertex = 0; vertex < graphOfTasks.length; vertex += 1) {
    if (color[vertex] === WHITE) {
      visit(vertex);
    }
  }
  return { hasCycle, order: hasCycle ? null : finishOrder.reverse() };
}

const tasks = [[1, 2], [3], [3], []];
const loop = [[1], [2], [0]];
console.log('tasks:', JSON.stringify(analyseDirected(tasks)));
console.log('loop:', JSON.stringify(analyseDirected(loop)));
```

```output
tasks: {"hasCycle":false,"order":[0,2,1,3]}
loop: {"hasCycle":true,"order":null}
```

**Line by line.**

1. The three constants name the states, so the code reads like the idea.
2. `const color = graphOfTasks.map(() => WHITE);` starts everyone unseen.
3. `color[vertex] = GRAY;` the vertex joins the current path.
4. `if (color[next] === GRAY)` means the neighbour is still open: following the edge goes back to a vertex on the path, which is a cycle.
5. `else if (color[next] === WHITE)` dives into unseen neighbours. A black neighbour is finished, so reaching it again (the diamond `0 -> 1 -> 3`, `0 -> 2 -> 3`) is harmless and ignored.
6. `color[vertex] = BLACK; finishOrder.push(vertex);` leaves the vertex and records it after everything it depends on is recorded.
7. The outer loop starts a walk from every white vertex, so disconnected parts are covered.
8. `finishOrder.reverse()` turns "finished last" into "do first". For `tasks` the finish order is `3 1 2 0`, so the answer is `0 2 1 3`.
9. For `loop`, vertex 2 sees vertex 0 gray and reports the cycle.

### Example 4: An explicit stack, entry and exit times, and the depth limit

**The problem in words.** Record entry and exit times for every vertex reached from 0 in the Example 1 network, without recursion. Then show why the stack version matters: run both versions on a chain of 200,000 vertices.

**The plan.**

```text
nextSlot[v] = how many neighbours of v have been tried so far
stack holds the current path; the top is where we stand
loop: look at the top vertex
    if it has an untried neighbour: take it; if unseen, stamp its entry time and push it
    otherwise: stamp its exit time and pop it
```

**The code and its verified output.**

```js
function timesWithStack(adjacency, start) {
  const entry = adjacency.map(() => -1);
  const exit = adjacency.map(() => -1);
  const nextSlot = adjacency.map(() => 0);
  const stack = [start];
  let clock = 0;
  entry[start] = clock;
  clock += 1;

  while (stack.length > 0) {
    const vertex = stack[stack.length - 1];
    if (nextSlot[vertex] < adjacency[vertex].length) {
      const next = adjacency[vertex][nextSlot[vertex]];
      nextSlot[vertex] += 1;
      if (entry[next] === -1) {
        entry[next] = clock;
        clock += 1;
        stack.push(next);
      }
    } else {
      exit[vertex] = clock;
      clock += 1;
      stack.pop();
    }
  }
  return { entry, exit };
}

const network = [[1, 2], [0, 3], [0, 3, 4], [1, 2], [2], [6], [5]];
const small = timesWithStack(network, 0);
console.log('entry:', small.entry.join(' '));
console.log('exit: ', small.exit.join(' '));

const chainLength = 200000;
const chain = [];
for (let vertex = 0; vertex < chainLength; vertex += 1) {
  chain.push(vertex + 1 < chainLength ? [vertex + 1] : []);
}
function countByRecursion(adjacency, start) {
  const visited = new Set();
  function visit(vertex) {
    visited.add(vertex);
    for (const next of adjacency[vertex]) {
      if (!visited.has(next)) {
        visit(next);
      }
    }
  }
  visit(start);
  return visited.size;
}

let recursiveResult = 'finished';
try {
  countByRecursion(chain, 0);
} catch (error) {
  recursiveResult = error.name;
}
console.log('recursive on a 200000 chain:', recursiveResult);
console.log('stack version, last exit time:', timesWithStack(chain, 0).exit[0]);
```

```output
entry: 0 1 3 2 4 -1 -1
exit:  9 8 6 7 5 -1 -1
recursive on a 200000 chain: RangeError
stack version, last exit time: 399999
```

**Line by line.**

1. `entry` and `exit` start at `-1`, which means "never reached".
2. `nextSlot` remembers per vertex which neighbour to try next. This replaces the position that a recursive call remembers by itself.
3. `const stack = [start];` and the clock lines record the entry of the start vertex.
4. `const vertex = stack[stack.length - 1];` only looks at the top; it does not remove it.
5. `if (nextSlot[vertex] < adjacency[vertex].length)` there is still a neighbour to try. Taking it advances the slot.
6. `if (entry[next] === -1)` an unseen neighbour is entered: stamp, tick, push. A seen one is skipped.
7. `else { exit[vertex] = clock; ... stack.pop(); }` all neighbours are tried, so stamp the exit and return to the previous vertex.
8. Machine 0 is entered at time 0 and left at time 9, and every other reached machine's span sits inside it: the nesting rule from C.3. Machines 5 and 6 keep `-1`.
9. On the 200,000 chain the recursive version needs 200,000 nested calls and throws `RangeError` ("Maximum call stack size exceeded"). The stack version keeps its path in an ordinary array, which can grow far larger, and it finishes: 200,000 entries plus 200,000 exits is time `399999` at the last tick.

## F. Manual dry runs

### Dry run 1: `dfsOrder(graph, 0)` on the Example 1 network

The column "path" is the call stack: the vertices whose `visit` has started and not finished.

| Step | Event | path (call stack) | order so far |
|---|---|---|---|
| 1 | enter 0 | 0 | 0 |
| 2 | neighbour 1 of 0 is new, enter 1 | 0 1 | 0 1 |
| 3 | 1's neighbours: 0 seen, 3 new, enter 3 | 0 1 3 | 0 1 3 |
| 4 | 3's neighbours: 1 seen, 2 new, enter 2 | 0 1 3 2 | 0 1 3 2 |
| 5 | 2's neighbours: 0 seen, 3 seen, 4 new, enter 4 | 0 1 3 2 4 | 0 1 3 2 4 |
| 6 | 4's only neighbour 2 is seen; leave 4, then 2, 3, 1 | 0 | unchanged |
| 7 | 0's second neighbour 2 is seen; leave 0 | (empty) | 0 1 3 2 4 |

The walk went four levels deep before it ever tried 0's second neighbour. That is what "depth first" means.

### Dry run 2: colours on `loop = [[1], [2], [0]]`

| Step | Action | color of 0, 1, 2 | Note |
|---|---|---|---|
| 1 | visit 0 | gray, white, white | neighbour 1 is white |
| 2 | visit 1 | gray, gray, white | neighbour 2 is white |
| 3 | visit 2 | gray, gray, gray | neighbour 0 is **gray** |
| 4 | `hasCycle = true` | gray, gray, gray | the path 0, 1, 2 leads back to 0 |
| 5 | leave 2, 1, 0 | black, black, black | finishOrder is 2 1 0, discarded |

### Dry run 3: entry and exit times on a path `0 - 1 - 2` (undirected, so `[[1], [0, 2], [1]]`)

| Step | stack | top | action | clock after | entry / exit |
|---|---|---|---|---|---|
| 1 | 0 | 0 | start, entry[0] = 0 | 1 | e0=0 |
| 2 | 0 | 0 | neighbour 1 new: entry[1] = 1, push | 2 | e1=1 |
| 3 | 0 1 | 1 | neighbour 0 seen, skip | 2 | |
| 4 | 0 1 | 1 | neighbour 2 new: entry[2] = 2, push | 3 | e2=2 |
| 5 | 0 1 2 | 2 | neighbour 1 seen, skip | 3 | |
| 6 | 0 1 2 | 2 | no neighbours left: exit[2] = 3, pop | 4 | x2=3 |
| 7 | 0 1 | 1 | no neighbours left: exit[1] = 4, pop | 5 | x1=4 |
| 8 | 0 | 0 | no neighbours left: exit[0] = 5, pop | 6 | x0=5 |

The spans are `[0,5]`, `[1,4]`, `[2,3]`, nested like brackets.

## G. Common mistakes

### Mistake 1: No visited set (or marking too late)

**What you will see:** the program never finishes, or throws `RangeError: Maximum call stack size exceeded`, on any graph that has a cycle. Every undirected edge is a two-vertex cycle, so every undirected graph is affected.

**Why:** the walk goes `0 -> 1 -> 0 -> 1 -> ...` forever. Marking *after* the neighbour loop is the same bug, because the marking is never reached.

**Fix:** mark at the top of `visit`, before looking at neighbours.

### Mistake 2: Reading the grid before checking the bounds

**What you will see:**

```text
TypeError: Cannot read properties of undefined (reading '0')
```

**Why:** `grid[row][col]` with `row = -1` reads `grid[-1]`, which is `undefined`, and indexing `undefined` throws. (With `col = -1` there is no crash; you get `undefined` and silently wrong behaviour.)

**Fix:** test `row < 0 || row >= rows || col < 0 || col >= cols` first, then the cell.

### Mistake 3: Using one visited set for directed cycle detection

**What you will see:** a graph such as `a -> b, a -> c, b -> d, c -> d` is reported as cyclic.

**Why:** `d` is reached twice, and a plain "seen before" cannot tell *seen on another branch, now finished* from *still open on my path*.

**Fix:** use the three colours. Only a **gray** neighbour is a cycle.

### Mistake 4: Forgetting the parent in an undirected cycle check

**What you will see:** every undirected graph with an edge reports a cycle.

**Why:** from `1` the neighbour `0` is already visited, but it is just the edge we arrived by.

**Fix:** pass `parent` into `visit` and treat a visited neighbour as a cycle only when `next !== parent`. (With duplicate parallel edges between the same two vertices, count edges instead; the problems say when.)

### Mistake 5: Recording the shared path instead of a copy

**What you will see:** the list of all routes contains the same (usually empty) array many times.

**Why:** `results.push(path)` stores a reference, and `path.pop()` keeps changing the same array.

**Fix:** `results.push([...path])`.

### Mistake 6: Starting from only one vertex

**What you will see:** a component count of 1 or an order that misses vertices on disconnected graphs.

**Why:** one `visit` reaches one piece.

**Fix:** wrap the call in the outer loop of C.2.

### Mistake 7: Ignoring the recursion depth

**What you will see:** correct answers on small tests and `RangeError` on a long chain (or a huge, all-land grid) in a big test.

**Why:** the depth of the call stack equals the length of the current path, which can be as large as the number of vertices.

**Fix:** use an explicit stack (Template 3 or Example 4), or confirm the constraints keep the depth small.

## H. Guided exercises

### Guided exercise 1: Predict the order

For `graph = [[2, 1], [0, 3], [0], [1]]`, what does `dfsOrder(graph, 0)` return? Write the call stack at each step before you check.

<details><summary>Check your answer</summary>

`[0, 2, 1, 3]`. From 0 the first neighbour is 2, which has only neighbour 0 (seen), so 2 is a dead end and the walk returns to 0. The next neighbour of 0 is 1, whose unseen neighbour is 3. The order of the neighbour lists matters: if the list of 0 were `[1, 2]` the answer would be `[0, 1, 3, 2]`.

</details>

### Guided exercise 2: Count the cells of one region

Fill in the missing line so that `regionSize(grid, row, col)` returns the number of `'x'` cells connected to `(row, col)`, without changing the grid. It uses `seen` like Example 2.

```js
function regionSize(grid, startRow, startCol) {
  const seen = grid.map((line) => line.split('').map(() => false));
  function explore(row, col) {
    if (row < 0 || row >= grid.length || col < 0 || col >= grid[0].length) {
      return 0;
    }
    if (seen[row][col] || grid[row][col] !== 'x') {
      return 0;
    }
    seen[row][col] = true;
    // TODO: return 1 for this cell plus the sizes found in the four neighbours
  }
  return explore(startRow, startCol);
}
```

<details><summary>Check your answer</summary>

```js
return 1 + explore(row + 1, col) + explore(row - 1, col) + explore(row, col + 1) + explore(row, col - 1);
```

Each call returns the size of the part of the region it discovers; the cell itself counts 1. Because the cell was marked first, two neighbours cannot both count the same cell.

</details>

### Guided exercise 3: DFS or BFS, and which colour?

(a) Find the fewest corridors between two rooms. (b) Decide whether a course list has a circular prerequisite. (c) Count the separate lakes in a satellite picture.

<details><summary>Check your answer</summary>

(a) BFS: fewest steps means shortest path in an unweighted graph. (b) DFS with colours: a gray neighbour reveals the circle. (c) Either works; DFS flood fill with an outer loop is the shortest to write.

</details>

### Guided exercise 4: A tree answer from the children

A binary tree node is `{ value, left, right }` and `null` is the empty tree. What does this return for the tree whose root has value 5, left child 3 and right child 4 (both leaves)?

```js
function mystery(node) {
  if (node === null) {
    return 0;
  }
  return node.value + Math.max(mystery(node.left), mystery(node.right));
}
```

<details><summary>Check your answer</summary>

`9`. The leaves return 3 and 4, the root returns `5 + max(3, 4) = 9`. It is the largest sum along a downward path from the root.

</details>

## I. Practice problems

Open [problems.md](./problems.md). Suggested pacing: attempt problems 1 to 10 (basic walks, islands, flood fill), then re-read sections C.2 and G. Do 11 to 20 (components, grids, tree values passed down and up). Then 21 to 30 (cycles, topological order, entry and exit times). Problems 31 to 40 combine these ideas. Problems 41 to 50 are the harder applications. Write the visited rule and the base case as a comment before you code each one.

## J. Mastery checklist

- [ ] I can write recursive DFS with a visited set from memory and explain why the mark comes before the recursive calls.
- [ ] I can count components on a graph and on a grid with an outer loop.
- [ ] I can write flood fill with the bounds check first, and say what happens if the new colour equals the old one.
- [ ] I can convert recursive DFS into one with an explicit stack and say when I must.
- [ ] I can detect a cycle in a directed graph with three colours and in an undirected graph with a parent.
- [ ] I can produce a topological order from the finishing order and recognise when none exists.
- [ ] I can compute entry and exit times and use them to test whether one vertex is an ancestor of another.
- [ ] I can list all routes with choose and un-choose, copying each recorded path.
- [ ] I can pass state down and return answers up in a tree DFS.
- [ ] I can decide between DFS and BFS for a new problem and justify the choice.

## K. Revision

### Recap

Depth-first search follows one path as far as it goes, then backs up to the nearest vertex with an unexplored neighbour. A visited set stops it from circling, and the call stack (or an explicit stack) holds the current path. One walk covers one component, so an outer loop covers a whole graph. Extra work on entering or leaving a vertex gives order, entry and exit times, colours for cycle detection and a topological order. DFS is O(V + E) and does not find shortest paths.

### Rules to remember

- Mark a vertex when you enter it, before you look at its neighbours.
- One walk reaches one component; use an outer loop to cover everything.
- On grids, test the bounds first, then the cell.
- Directed cycle: gray neighbour. Undirected cycle: visited neighbour that is not the parent.
- Topological order is the reverse of the finishing order, and only exists without cycles.
- Pass state down as parameters; return answers up.
- When listing routes, copy the path when recording and un-choose on the way out.
- Very deep graphs need an explicit stack.
- For shortest paths in unweighted graphs, use BFS.

### Self-test

1. Why must a vertex be marked before its neighbours are explored?

<details><summary>Answer</summary>

Otherwise a neighbour that leads back to the vertex would enter it again before it is marked, and a graph with a cycle (any undirected edge is one) would be walked forever or until the call stack overflows.

</details>

2. How many times does `visit` run its neighbour loop for one vertex, and what is the total time for an adjacency list?

<details><summary>Answer</summary>

Once per vertex. Across the whole walk each vertex is entered once and each edge is examined once (twice if the graph is undirected), so the time is O(V + E).

</details>

3. In a directed graph, why does reaching a black vertex not mean a cycle, but reaching a gray one does?

<details><summary>Answer</summary>

A black vertex is finished: every path from it was explored and none came back to the current path. A gray vertex is still open, so it is on the current path, and the edge to it closes a loop.

</details>

4. If the entry/exit span of `v` is `[4, 7]` and of `u` is `[2, 11]`, what do you know?

<details><summary>Answer</summary>

The span of `v` is inside the span of `u`, so `v` was entered while `u` was still open: `u` is an ancestor of `v` in the DFS walk.

</details>

5. A graph has a single chain of 100,000 vertices. Why can recursive DFS fail, and what is the remedy?

<details><summary>Answer</summary>

The recursion depth reaches 100,000, more than the call stack allows, so `RangeError` is thrown. The remedy is an explicit stack in an array, which lives on the heap and can grow much larger.

</details>

**Previous:** [Breadth-First Search (BFS)](../10-breadth-first-search/lesson.md) · **Next:** [Dynamic Programming: Memoization (Top-Down)](../12-dp-memoization/lesson.md)
