# Breadth-First Search (BFS)

> **Phase 7 · Topic 10 of 16 · Level 3 · Estimated time: 12 hours**
> **Prerequisites:** [Greedy Algorithms](../../07-problem-solving-patterns/09-greedy-algorithms/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Drop a pebble into a pond. A ring spreads outwards: the water one step from the pebble moves first, then the water two steps away, then three. Nothing far away moves before everything nearer has moved. **Breadth-first search (BFS)** explores data in exactly that way, one ring at a time, and that single property makes it the standard tool whenever a question says **fewest steps**.

You meet it everywhere:

- **Maps and games:** the fewest moves through a maze, the fewest knight hops across a chessboard, the fewest turns to open a combination lock.
- **Networks:** "how many introductions separate me from this person?", the fewest flight changes, how long a rumour or a software update takes to reach every computer.
- **Spreading:** a fire, mould on fruit, or a flood moving across a grid from several starting points at once.
- **Ordering work:** a build tool that must compile each library after the ones it needs.
- **Interviews:** word ladders, rotting oranges, sliding puzzles, "is this group splittable into two teams?".

Earlier topics gave you the parts. The queues lesson gave you first-in-first-out waiting lines, the trees lesson read a tree row by row, and the graph lesson stored graphs. This topic turns those parts into one reusable pattern: put the start in a queue, then keep taking the front item and queueing its unvisited neighbours.

## B. Prerequisites

- Queues, `enqueue`, `dequeue`, and the moving `head` index that avoids slow `shift()`: [Queues and Deques](../../05-data-structures/05-queues-and-deques/lesson.md).
- Level-order reading of a tree: [Trees and Binary Trees](../../05-data-structures/07-trees-and-binary-trees/lesson.md).
- Vertices, edges, adjacency lists, and the words connected, path and degree: [Graph Fundamentals](../../05-data-structures/10-graph-fundamentals/lesson.md).
- `Map` and `Set` for "have I seen this?": [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- Grids as arrays of rows, and row/column indexes: [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- Counting work as O(n): [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md), and tracing code in tables: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### C.1 Fewest steps means nearest first

Imagine a building where rooms connect through doors. You stand in room A and want the fewest doors to reach room F. One method is to try routes at random. A better one is to ask: "which rooms are exactly 1 door away? Which are exactly 2 doors away?" and stop the moment F shows up. The first ring that contains F tells you the answer, because every nearer ring was already checked and did not contain it.

Three words for this lesson. A **graph** is things (**vertices**) joined by links (**edges**). A **path** is a walk along edges, and its **length** counts the edges. In an **unweighted** graph every edge counts as one step, which is the only kind of graph BFS measures correctly. The **distance** from `start` to `x` is the length of the shortest path.

### C.2 The queue keeps the rings in order

A queue serves whoever arrived first. Watch what happens if we use one as the to-do list of a search:

1. Put `start` in the queue, at distance 0.
2. Take the front vertex. Its neighbours are one step further than it. Put the ones you have not seen before at the **back**.
3. Repeat until the queue is empty.

The start is alone in the queue. After it leaves, its neighbours (distance 1) wait in line. They are served before anything behind them, and their new neighbours (distance 2) join **behind** all of the distance-1 vertices. The queue always holds a block of distance `d` followed by a block of distance `d + 1`, never worse. Vertices therefore leave the queue in non-decreasing order of distance, which is why the first time you reach a vertex is also the shortest way to it. A stack, which serves the newest first, would dive down one route and lose that guarantee.

### C.3 Visited: never queue the same place twice

A graph can have cycles, so you could walk around one forever. The cure is a record of places already **discovered**: a `Set`, a `Map`, or an array filled with `-1`. A vertex is marked **when it joins the queue**, not when it leaves. The difference matters: if two queued vertices share a neighbour, marking late would put that neighbour in the queue twice, and later logic (counts, distances) would be wrong or slow. Marking at queue time also lets the mark carry the answer: store the distance there, and one array is both the "visited" record and the result.

### C.4 Distances, levels and routes

- **Distance by labelling.** When `vertex` discovers `next`, set `distance[next] = distance[vertex] + 1`.
- **Distance by levels.** Alternatively process the queue one level at a time: before the inner loop, remember `levelSize = queue length`, handle exactly that many items, then add one to a `level` counter. Use this when the answer is "how many rounds" (minutes, days, moves) or when you need each level as a group.
- **The route itself.** Remember who discovered each vertex in a `parent` array. To print the route to `target`, follow parents back to `start`, then reverse. Without `parent`, you know only the length.

### C.5 Graphs you never build

Many BFS problems come without a graph. A grid is a graph whose vertices are cells and whose neighbours are the cells above, below, left and right. A combination lock is a graph whose vertices are the **states** (`'0000'`, `'0001'`, ...) and whose edges are one wheel turn. A word ladder is a graph of words that differ in one letter. The graph is **implicit**: you never store it, you only write a function that answers "from this state, which states can I reach in one move?". The BFS loop does not change at all, and that is the main insight of the topic:

> To use BFS, decide three things: what is a **state**, what are its **neighbours**, and what is the **goal**.

### C.6 Many starts at once (multi-source BFS)

A fire starts in three places. How long until the whole yard burns? Do not run BFS three times. Put **all** fire cells in the queue at distance 0 before the loop begins. The rings now spread from every source together, and each cell is reached by whichever fire is nearest. One BFS, O(V + E), solves it. The same trick finds, for every cell, the distance to its nearest hospital.

### C.7 Two more jobs for the same loop

**Connected components.** Run BFS from vertex 0, then from the next vertex that is still unvisited, and so on. The number of times you start a new search is the number of groups.

**Bipartite check.** A graph is **bipartite** if its vertices can be coloured with two colours so that every edge joins different colours (think: split people into two teams so that no friends-who-dislike-each-other pair shares a team). BFS gives a natural colouring: colour by the parity of the level. If any edge joins two vertices of the same colour, the graph has an **odd cycle** and cannot be two-coloured.

**Kahn's algorithm (topological order).** Tasks have prerequisites. Count for each task how many prerequisites are unfinished (its **in-degree**). Put every task with count 0 in a queue. Take one, and for each task it unlocks, subtract 1 from the count; when a count reaches 0, queue that task. The order in which tasks leave the queue is a valid schedule. If fewer tasks left the queue than exist, some tasks wait on each other in a cycle.

### C.8 Cost

Every vertex enters the queue at most once and leaves once. Each vertex's neighbour list is read once, so every edge is looked at once (twice if undirected). With `V` vertices and `E` edges that is **O(V + E)** time. The queue, the visited record and the parent array hold up to `V` items: **O(V)** auxiliary space. On a grid with `R` rows and `C` columns, `V = R * C` and each cell has at most four neighbours, so the time is O(R * C). On an implicit graph, `V` is the number of reachable states, which can be huge, so you also need a cap on the state space or a good reason it is small.

## D. Syntax and rules

There is no new syntax. The templates use arrays, `for...of`, `Map`/`Set`, and the head-index queue from the queues lesson.

### Template 1: distances (and parents) from one start

```text
distance = array of -1; parent = array of -1
queue = [start]; head = 0; distance[start] = 0
while head < queue.length:
    vertex = queue[head]; head += 1
    for next of neighbours(vertex):
        if distance[next] == -1:
            distance[next] = distance[vertex] + 1; parent[next] = vertex
            queue.push(next)
```

### Template 2: one level at a time

```text
level = 0
while queue is not empty:
    levelSize = queue length          // take the count BEFORE adding more
    repeat levelSize times: take front, queue its new neighbours
    level += 1
```

### Template 3: grid neighbours

```js
const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]]; // up, right, down, left

function inside(grid, row, col) {
  return row >= 0 && row < grid.length && col >= 0 && col < grid[0].length;
}
```

Check the bounds **before** you read `grid[row][col]`, because `grid[-1]` is `undefined` and reading a column of it throws an error.

### Template 4: multi-source start

```text
for every source: distance[source] = 0; queue.push(source)
then run the same loop
```

### Template 5: implicit graph

```js
function shortestMoves(startState, isGoal, neighboursOf) {
  const moves = new Map([[startState, 0]]); // visited and distance together
  const queue = [startState];
  for (let head = 0; head < queue.length; head += 1) {
    const state = queue[head];
    if (isGoal(state)) {
      return moves.get(state);
    }
    for (const next of neighboursOf(state)) {
      if (!moves.has(next)) {
        moves.set(next, moves.get(state) + 1);
        queue.push(next);
      }
    }
  }
  return -1; // the goal cannot be reached
}
```

States must be comparable by `Map`, so write each state as a string or number (`'0123'`, `'2,3'`), never as an array: two different arrays holding the same numbers are different keys.

### Rules, with reasons

1. **Mark visited when you enqueue.** Otherwise a vertex can be queued many times.
2. **Mark the start before the loop.** Otherwise the first neighbour may queue it again.
3. **Use a head index (or a real queue), not `shift()` in big loops.** `shift()` slides every remaining item, so a large search turns quadratic.
4. **First arrival is shortest**, but only when every edge costs one step. With different costs you need Dijkstra's algorithm (a later topic).
5. **Take `levelSize` before the inner loop** when counting rounds.
6. **Test the goal when you take a state out** (or when you discover it, if you also store the distance). Both are correct; pick one and keep it.
7. **Say what `V` and `E` mean** in every complexity answer.

## E. Code examples

### Example 1: Distances and a route in a network

**Problem.** Eight computers are linked as in the adjacency list below (`graph[v]` lists the neighbours of `v`). Find the fewest hops from computer 0 to every computer, and the route to computer 5. Computers 6 and 7 are a separate pair.

**Plan.** Template 1: an array `distance` filled with `-1` doubles as "visited". `parent` records who discovered each computer. To read a route, walk the parents from the target back to the start, then reverse.

```js
function bfsDistances(graph, start) {
  const distance = new Array(graph.length).fill(-1);
  const parent = new Array(graph.length).fill(-1);
  const queue = [start];
  let head = 0;
  distance[start] = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1;
        parent[next] = vertex;
        queue.push(next);
      }
    }
  }
  return { distance, parent };
}

function routeTo(parent, start, target) {
  const route = [];
  for (let vertex = target; vertex !== -1; vertex = parent[vertex]) {
    route.push(vertex);
  }
  route.reverse();
  return route[0] === start ? route : null;
}

const network = [[1, 2], [0, 3], [0, 3, 4], [1, 2, 5], [2, 5], [3, 4], [7], [6]];
const found = bfsDistances(network, 0);
console.log('distances:', found.distance.join(' '));
console.log('route to 5:', routeTo(found.parent, 0, 5).join(' -> '));
console.log('route to 7:', routeTo(found.parent, 0, 7));
```

```output
distances: 0 1 1 2 2 3 -1 -1
route to 5: 0 -> 1 -> 3 -> 5
route to 7: null
```

**Line by line.**

1. `distance` and `parent` start as `-1`, meaning "not discovered".
2. `queue = [start]` and `head = 0`: the front of the line is `queue[head]`.
3. `distance[start] = 0` marks the start before the loop (rule 2).
4. `while (head < queue.length)` runs while people are waiting.
5. Taking `queue[head]` and then `head += 1` dequeues without moving any item.
6. `distance[next] === -1` is the visited test; the same line later writes the distance and parent and queues `next`.
7. `routeTo` starts at `target` and follows `parent` until it reaches `-1` (the start has no parent). After `reverse()`, the first item must be `start`; if the target was never discovered, the route is just `[7]`, which does not begin at the start, so we return `null`.
8. Computers 6 and 7 stay at `-1`: no edge leads to them from 0's component.

### Example 2: Fewest steps through a maze

**Problem.** A maze is an array of strings: `S` start, `T` target, `#` wall, `.` open floor. You may step up, right, down or left. Return the fewest steps from `S` to `T`, or `-1`.

**Plan.** Each cell is a vertex. Keep a grid of steps filled with `-1`. Find `S`, queue it, and for each cell removed try the four directions with a bounds check, a wall check and a visited check.

```js
const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

function mazeSteps(maze) {
  const rows = maze.length;
  const cols = maze[0].length;
  const steps = maze.map((line) => new Array(cols).fill(-1));
  const queue = [];
  let head = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (maze[row][col] === 'S') {
        steps[row][col] = 0;
        queue.push([row, col]);
      }
    }
  }
  while (head < queue.length) {
    const [row, col] = queue[head];
    head += 1;
    if (maze[row][col] === 'T') {
      return steps[row][col];
    }
    for (const [dRow, dCol] of DIRECTIONS) {
      const nextRow = row + dRow;
      const nextCol = col + dCol;
      const inside = nextRow >= 0 && nextRow < rows && nextCol >= 0 && nextCol < cols;
      if (inside && maze[nextRow][nextCol] !== '#' && steps[nextRow][nextCol] === -1) {
        steps[nextRow][nextCol] = steps[row][col] + 1;
        queue.push([nextRow, nextCol]);
      }
    }
  }
  return -1;
}

console.log(mazeSteps(['S.#....', '.##.##.', '...#...', '.#...#T']));
console.log(mazeSteps(['S#T']));
```

```output
11
-1
```

**Line by line.**

1. `DIRECTIONS` lists the four neighbour offsets, so one loop replaces four copies of the same code.
2. `steps` is a grid of `-1`; it is both the visited record and the distance.
3. The nested loops find `S` and queue its `[row, col]` pair.
4. `const [row, col] = queue[head]` unpacks the pair at the front.
5. Returning when `T` is removed is safe: the first arrival is the shortest.
6. `inside` is computed before any `maze[nextRow][nextCol]` read, and `&&` stops at the first false part.
7. In `'S#T'` the wall blocks the only route, the queue empties, and `-1` is returned.

### Example 3: Fire from several sources, minute by minute

**Problem.** A yard is an array of strings with `F` (fire), `.` (grass), `#` (wall). Each minute fire spreads to the four neighbouring grass cells. How many minutes until all grass has burnt? Return `-1` if some grass is unreachable.

**Plan.** Multi-source BFS with levels (Templates 4 and 2). Every `F` starts in the first level. Each loop pass handles exactly one level, that is, one minute.

```js
const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

function minutesToBurn(yard) {
  const burnt = yard.map((line) => line.split('').map((cell) => cell === 'F'));
  let current = [];
  let grass = 0;
  for (let row = 0; row < yard.length; row += 1) {
    for (let col = 0; col < yard[0].length; col += 1) {
      if (yard[row][col] === 'F') current.push([row, col]);
      if (yard[row][col] === '.') grass += 1;
    }
  }
  let minutes = 0;
  while (current.length > 0 && grass > 0) {
    const nextLevel = [];
    for (const [row, col] of current) {
      for (const [dRow, dCol] of DIRECTIONS) {
        const r = row + dRow;
        const c = col + dCol;
        if (r >= 0 && r < yard.length && c >= 0 && c < yard[0].length && yard[r][c] === '.' && !burnt[r][c]) {
          burnt[r][c] = true;
          grass -= 1;
          nextLevel.push([r, c]);
        }
      }
    }
    current = nextLevel;
    minutes += 1;
  }
  return grass === 0 ? minutes : -1;
}

console.log(minutesToBurn(['F..#', '.#..', '...F']));
console.log(minutesToBurn(['F#.']));
console.log(minutesToBurn(['FF']));
```

```output
2
-1
0
```

**Line by line.**

1. `burnt` marks fire cells as visited from the start.
2. The scanning loops collect every source into `current` and count the grass cells that still need burning.
3. `grass > 0` ends the loop as soon as everything has burnt, so no extra minute is counted.
4. `nextLevel` collects what this minute ignites. Using two arrays replaces the "take `levelSize` first" bookkeeping of Template 2 and has the same effect.
5. Setting `burnt[r][c]` at discovery time keeps a cell from joining the queue twice.
6. After the minute, `current = nextLevel` and `minutes += 1`.
7. `['F#.']` ends with the queue empty and grass left, so `-1`; `['FF']` has no grass, so 0.

### Example 4: States that are not places (a lock)

**Problem.** A lock has two wheels, each showing 0 to 9, starting at `'00'`. One move turns one wheel one step up or down (9 wraps to 0 and 0 to 9). Some combinations are blocked. Return the fewest moves to reach `target`, or `-1`.

**Plan.** Template 5. A state is a two-character string. Its neighbours are the four strings one wheel turn away that are not blocked. The `Map` holds visited states and their move counts.

```js
function lockTurns(target, blocked) {
  const wheelNeighbours = (state) => {
    const result = [];
    for (let wheel = 0; wheel < 2; wheel += 1) {
      for (const change of [1, 9]) {
        const digits = state.split('');
        digits[wheel] = String((Number(digits[wheel]) + change) % 10);
        result.push(digits.join(''));
      }
    }
    return result;
  };
  if (blocked.includes('00')) return -1;
  const turns = new Map([['00', 0]]);
  const queue = ['00'];
  let head = 0;
  while (head < queue.length) {
    const state = queue[head];
    head += 1;
    if (state === target) return turns.get(state);
    for (const next of wheelNeighbours(state)) {
      if (!turns.has(next) && !blocked.includes(next)) {
        turns.set(next, turns.get(state) + 1);
        queue.push(next);
      }
    }
  }
  return -1;
}

console.log(lockTurns('23', []));
console.log(lockTurns('11', ['01', '10']));
console.log(lockTurns('11', ['01', '10', '09', '90']));
```

```output
5
6
-1
```

**Line by line.**

1. `wheelNeighbours` is the whole "graph": for each wheel, `+1` and `+9` (which is `-1` modulo 10) give four neighbour strings.
2. A blocked start means no move can begin, so `-1` at once.
3. `turns` is both visited set and distance table.
4. `'00'` to `'23'` needs 2 + 3 = 5 turns because the wheels move independently.
5. With `'01'` and `'10'` blocked, the direct ways out of the corner toward `'11'` are shut and the search finds a detour of 6.
6. Also blocking `'09'` and `'90'` seals the start in: the queue empties and the answer is `-1`.

## F. Manual dry runs

### Dry run 1: The queue in Example 1

Graph `[[1, 2], [0, 3], [0, 3, 4], [1, 2, 5], [2, 5], [3, 4], ...]`, start 0. The queue column shows the waiting vertices after each step.

| Step | vertex taken | neighbours | newly discovered | queue after | distances set |
|---|---|---|---|---|---|
| start | | | 0 | 0 | d[0] = 0 |
| 1 | 0 | 1, 2 | 1, 2 | 1, 2 | d[1] = 1, d[2] = 1 |
| 2 | 1 | 0, 3 | 3 | 2, 3 | d[3] = 2 |
| 3 | 2 | 0, 3, 4 | 4 | 3, 4 | d[4] = 2 |
| 4 | 3 | 1, 2, 5 | 5 | 4, 5 | d[5] = 3 |
| 5 | 4 | 2, 5 | none | 5 | |
| 6 | 5 | 3, 4 | none | (empty) | |

Vertex 3 was reachable from both 1 and 2, but it joined the queue once, when 1 found it first. Vertex 5's parent is 3, so the route reads `0 -> 1 -> 3 -> 5`. Every vertex left the queue in distance order: 0, 1, 1, 2, 2, 3.

### Dry run 2: Kahn's algorithm

Four tasks, rules `[0,1] [0,2] [1,3] [2,3]` (task 0 before 1 and 2; both before 3). The waiting counts start as `[0, 1, 1, 2]`.

| Step | task taken | tasks it unlocks | waiting counts after | queue after |
|---|---|---|---|---|
| start | | | 0, 1, 1, 2 | 0 |
| 1 | 0 | 1, 2 | 0, 0, 0, 2 | 1, 2 |
| 2 | 1 | 3 | 0, 0, 0, 1 | 2 |
| 3 | 2 | 3 | 0, 0, 0, 0 | 3 |
| 4 | 3 | none | 0, 0, 0, 0 | (empty) |

Task 3 joined the queue only when its count dropped to 0, after **both** of its prerequisites were done. Four tasks left the queue, so there is no cycle. With the rules `[0,1] [1,0]` the start counts are `[1, 1]`, nothing enters the queue, zero tasks leave, and `null` signals a cycle.

## G. Common mistakes

### Mistake 1: Marking visited when you take the vertex out

**What you will see:** correct answers on small graphs, but a vertex appears several times in the queue and the search does far more work than it should (on a dense graph or a big grid it can seem to hang).

**Why:** two vertices at the same level can both see the same neighbour before that neighbour is taken from the queue. If the mark is made on removal, both queue it.

**Fix:** mark (and store the distance) in the same line that pushes to the queue.

```js
// wrong: the check happens, but the mark comes only after the vertex is removed
// if (!seen.has(next)) queue.push(next);
// right: mark on discovery
// if (!seen.has(next)) { seen.add(next); queue.push(next); }
```

### Mistake 2: Forgetting to mark the start

**What you will see:** the start appears twice in the output or in a count, and distances through the start are off by a loop.

**Why:** the first neighbour sees the start as "not visited" and queues it again.

**Fix:** set `distance[start] = 0` (or `seen.add(start)`) before the loop begins.

### Mistake 3: Removing from the wrong end

**What you will see:** the search still finds a path, but not the shortest one, and `distance` values can be too large.

**Why:** `pop()` takes the newest item, which makes the structure a stack. The guarantee "nearest first" disappears. The opposite slip, using `shift()` correctly but in a huge search, gives right answers that are slow.

**Fix:** take from the front with `queue[head]` then `head += 1`.

### Mistake 4: Reading `queue.length` after the level has started growing

**What you will see:** levels are merged, so a "minutes" or "rounds" count comes out too small.

**Why:** in `for (let i = 0; i < queue.length; ...)` the length changes while you add new vertices, so the loop swallows the next level too.

**Fix:** write `const levelSize = queue.length - head;` (or `current.length`) **before** the inner loop and loop `levelSize` times.

### Mistake 5: Checking a grid cell before checking the bounds

**What you will see:** `TypeError: Cannot read properties of undefined` on cells at the edge.

**Why:** `grid[-1]` is `undefined`, and `undefined[col]` throws.

**Fix:** put the bounds test first and join it with `&&`, so the read never happens for a cell outside the grid.

### Mistake 6: Using BFS when steps cost different amounts

**What you will see:** BFS reports the route with the fewest edges, which is not always the cheapest: one road of length 100 counts as one step, while two roads of length 1 count as two steps but cost far less.

**Why:** BFS counts steps, not distances or prices.

**Fix:** use BFS only for equal-cost steps. Weighted shortest paths need Dijkstra's algorithm, taught later.

### Mistake 7: Searching only from vertex 0

**What you will see:** components, bipartite checks or "can everyone be reached?" give wrong answers on graphs in separate pieces.

**Why:** one BFS reaches only one component.

**Fix:** loop over every vertex and start a new search from each one that is still unvisited.

## H. Guided exercises

### Guided exercise 1: Predict the distances

Graph: `[[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]]` (a ring of five). Start at 0. Write the distance array and the order in which vertices leave the queue.

<details><summary>Check your answer</summary>

0 is taken first and discovers 1 and 4 (distance 1). Vertex 1 discovers 2 (distance 2); vertex 4 discovers 3 (distance 2). Vertices 2 and 3 find nothing new. Distances: `[0, 1, 2, 2, 1]`. Leaving order: 0, 1, 4, 2, 3.

</details>

### Guided exercise 2: Fill in the level counter

Complete the blanks so the function returns how many rounds it takes to reach every vertex reachable from `start`.

```js
function roundsToReachAll(graph, start) {
  const seen = new Set([start]);
  let current = [start];
  let rounds = 0;
  while (current.length > 0) {
    const nextLevel = [];
    for (const vertex of current) {
      for (const next of graph[vertex]) {
        // BLANK 1: skip if seen, otherwise mark and queue into nextLevel
      }
    }
    // BLANK 2: move on only if nextLevel found someone
  }
  return rounds;
}
```

<details><summary>Check your answer</summary>

Blank 1: `if (!seen.has(next)) { seen.add(next); nextLevel.push(next); }`.
Blank 2: `if (nextLevel.length > 0) { rounds += 1; } current = nextLevel;`. The last level adds no new round because nothing lies beyond it. For a single vertex the answer is 0.

</details>

### Guided exercise 3: Name the state, neighbours and goal

A frog sits on a number line at position 3 and wants to reach 10. One jump moves it `+1` or doubles its position. Name the state, the neighbours, the goal, and find the fewest jumps.

<details><summary>Check your answer</summary>

State: the frog's position. Neighbours of `p`: `p + 1` and `p * 2`. Goal: position 10. Ring 0: 3. Ring 1: 4, 6. Ring 2: 5, 8, 7, 12. Ring 3 includes 10 (from 5 by doubling). The answer is 3 jumps: 3, 4, 5, 10.

</details>

### Guided exercise 4: Run Kahn by hand

Tasks 0 to 3, rules `[2,0] [2,1] [1,0] [3,2]` (the first task must come first). Write the order Kahn's algorithm produces if lower task numbers join the queue first.

<details><summary>Check your answer</summary>

Waiting counts: task 0 waits on 2 and 1 (count 2), task 1 on 2 (1), task 2 on 3 (1), task 3 on none (0). Queue: 3. Taking 3 unlocks 2 (count 0, queued). Taking 2 reduces 0 to 1 and 1 to 0, so 1 is queued. Taking 1 reduces 0 to 0, so 0 is queued. Order: 3, 2, 1, 0.

</details>

## I. Practice problems

Open [problems.md](./problems.md). Problems 1 to 20 practise the loop itself (order, distance, levels, routes, grids, bugs). Problems 21 to 30 add multi-source search, components, bipartite checks and the first topological orders. Problems 31 to 40 build state-space searches and counting. Problems 41 to 50 are interview-style challenges. Suggested pacing: do 1 to 10, then re-read sections C.3 and G; do 11 to 20, then re-read C.5 and C.6; continue in blocks of ten, and for each problem say the state, the neighbours and the goal before writing code.

## J. Mastery checklist

- [ ] I can write the BFS loop with a head-index queue and a visited record from memory.
- [ ] I can explain why a vertex is marked when it is queued and not when it is removed.
- [ ] I can compute the distance to every vertex and rebuild a route with a `parent` array.
- [ ] I can process a queue level by level and say what `levelSize` protects.
- [ ] I can search a grid with a direction list and a bounds check written in the right order.
- [ ] I can start a multi-source BFS by queueing every source first.
- [ ] I can describe a puzzle as state, neighbours and goal, and search it with a `Map`.
- [ ] I can decide whether a graph is bipartite, and count connected components, with BFS.
- [ ] I can run Kahn's algorithm and say what it means when fewer tasks leave the queue than exist.
- [ ] I can state the O(V + E) time and O(V) auxiliary space and say what V and E are.

## K. Revision

### Recap

Breadth-first search explores in rings: a queue serves vertices in order of distance, a visited record marked at queue time prevents repeats, and the first arrival at a vertex is its shortest path when every step costs one. Distances, levels and parents turn the same loop into lengths, rounds and routes. Grids and puzzles are implicit graphs described by a neighbour function. Queueing all sources first gives multi-source BFS. Components, two-colouring and Kahn's algorithm are the same loop with a different question. The cost is O(V + E) time and O(V) auxiliary space.

### Rules to remember

- Mark visited when you enqueue, and mark the start before the loop.
- Take from the front (`queue[head]`, `head += 1`), never `pop()`.
- First arrival is shortest only when all steps cost the same.
- Take the level size before the inner loop when counting rounds.
- Grid code: directions list, bounds check first.
- Multi-source: queue every source with distance 0 before the loop.
- Implicit graph: state, neighbours, goal; use a `Map` or `Set` with string keys.
- Bipartite: colour by parity, check every component. Kahn: queue count-0 tasks, compare the finished count with the total.
- Complexity: O(V + E) time, O(V) auxiliary space; on a grid O(R * C).

### Self-test

1. Why does BFS find shortest paths in an unweighted graph?

<details><summary>Answer</summary>

The queue always holds a block of vertices at distance `d` followed by a block at `d + 1`. Vertices leave in non-decreasing distance order, so the first time a vertex is discovered it comes from the nearest possible parent, and no shorter path exists.

</details>

2. What goes wrong if you mark a vertex visited when you remove it from the queue?

<details><summary>Answer</summary>

Several vertices can discover the same neighbour before it is removed, so it is queued several times. Results stay roughly right on small inputs, but work grows and counts or distance bookkeeping can go wrong.

</details>

3. How does multi-source BFS differ from running BFS once per source?

<details><summary>Answer</summary>

All sources go into the queue at distance 0 before the loop starts. The rings spread from all of them together, each vertex gets the distance to its nearest source, and the total cost stays O(V + E) instead of one search per source.

</details>

4. A grid has 200 rows and 300 columns. What is the time of BFS over it?

<details><summary>Answer</summary>

There are `V = 200 * 300 = 60,000` cells and each has at most four neighbours, so `E` is at most about `4V`. The time is O(R * C), roughly a few hundred thousand steps, with O(R * C) auxiliary space for the distances and the queue.

</details>

5. In Kahn's algorithm, what does it mean when fewer tasks leave the queue than there are tasks?

<details><summary>Answer</summary>

Some tasks never reached a waiting count of 0 because they wait on each other in a cycle. No valid order exists, so the algorithm reports failure instead of an order.

</details>

**Previous:** [Greedy Algorithms](../09-greedy-algorithms/lesson.md) · **Next:** [Depth-First Search (DFS)](../11-depth-first-search/lesson.md)
