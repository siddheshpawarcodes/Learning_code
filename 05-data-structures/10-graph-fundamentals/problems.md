# Graph Fundamentals: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Heaps and Priority Queues](../09-heaps-and-priority-queues/lesson.md) and everything before it. Read the [Graph Fundamentals lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Describe a graph with vertices, edges, direction, weight, degree, path, cycle and connectivity, and recognise a tree, a complete graph, a star, a regular graph and a bipartite graph.
- Store a graph as an **edge list**, an **adjacency list** and an **adjacency matrix**, and convert between any two of them.
- Answer direct questions in each shape: neighbours, does an edge exist, degrees (in and out), edge count and density.
- Write and extend a `Graph` class (a `Map` of `Map`s) for undirected, directed and weighted graphs.
- Build graphs from edge lists, text, grids, binary trees and heap arrays.
- Build special graphs on purpose (complete, star, circulant, complete bipartite) and check regular graphs and two-colourings.
- Use matrix multiplication to count walks and triangles.
- Compare the cost of the three shapes and choose one for a given job.

## The concept in brief

A graph is a set of **vertices** (things) joined by **edges** (connections). Edges may be **undirected** (two-way), **directed** (one-way arrows) or **weighted** (each carries a number). The **degree** of a vertex counts the edges touching it, a **path** is a route that never repeats a vertex, a **cycle** is a path that returns to its start, and a graph is **connected** when a path joins every pair of vertices.

Three shapes store the same graph, shown here for the triangle 0-1-2 with a tail 2-3:

```text
edge list [[0,1],[0,2],[1,2],[2,3]]   adjacency list           adjacency matrix
(plus: 4 vertices)                    0: [1, 2]                    0 1 2 3
                                      1: [0, 2]                0 [ 0 1 1 0 ]
   0 ----- 1                          2: [0, 1, 3]             1 [ 1 0 1 0 ]
    \     /                           3: [2]                   2 [ 1 1 0 1 ]
      \ /                                                      3 [ 0 0 1 0 ]
       2 ----- 3
```

The edge list is simplest and needs the vertex count, the matrix answers "is there an edge?" in one read but spends V² cells, and the adjacency list spends about V + E entries and lists a vertex's neighbours at once. Walking a graph (BFS and DFS) comes in Phase 7: no problem here asks you to walk one.

## Syntax and important rules

```text
edges = [[0, 1], [0, 2]]           edge list: [from, to] or [from, to, weight]
adjacency[a]                       the array of a's neighbours
matrix[a][b]                       1 (or the weight) if there is an edge a -> b, else 0
new Array(n).fill(0)               a row of n zeros: make a NEW one per matrix row
graph.addEdge(a, b, weight)        the Graph class: undirected unless created with new Graph(true)
```

Rules that prevent most bugs:

1. **Plain-array problems number the vertices 0 to V-1.** `Graph` problems may use any labels.
2. **An undirected edge is two stored entries** (`a -> b` and `b -> a`). Write both, and halve totals to count edges.
3. **An edge list needs the vertex count**, because a vertex with no edge appears in no pair.
4. **Every matrix row is its own array.** Never `new Array(n).fill(new Array(n).fill(0))`.
5. **Check that a vertex exists** before reading its entry: a missing vertex gives `undefined`.
6. **Say "out-degree" or "in-degree"** for directed graphs. `graph.degree(v)` is the out-degree.
7. **Never mutate your input** unless the problem asks you to. Build and return a new structure.

## Worked examples

### Worked Example 1: Roads between two groups

**Restate the task.** An undirected graph is given as an edge list, and `groupVertices` names some of its vertices (the "group"). Return how many edges join a vertex **inside** the group to a vertex **outside** it.

**Inputs and outputs.** Input: `edges` (pairs `[a, b]`) and `groupVertices` (an array of vertices). Output: a whole number, 0 or more.

**Solve it by hand first.** Take edges `0-1, 1-2, 2-3, 3-0, 1-3` and the group `{0, 1}`. Edge 0-1 has both ends inside: no. Edge 1-2 has one end inside (1): yes, count 1. Edge 2-3 has both ends outside: no. Edge 3-0 has one end inside: count 2. Edge 1-3: count 3. The answer is `3`. An empty edge list gives `0`.

**Pseudocode.**

```text
inside = set of the group's vertices
count = 0
for each edge [a, b]:
    if (a is inside) is different from (b is inside): count = count + 1
return count
```

**Code, with its verified output.**

```js
function countCrossingEdges(edges, groupVertices) {
  const inside = new Set(groupVertices);
  let count = 0;
  for (const [from, to] of edges) {
    if (inside.has(from) !== inside.has(to)) {
      count += 1; // exactly one end is inside the group
    }
  }
  return count;
}

console.log(countCrossingEdges([[0, 1], [1, 2], [2, 3], [3, 0], [1, 3]], [0, 1]));
console.log(countCrossingEdges([[0, 1], [1, 2]], [0, 1, 2]));
console.log(countCrossingEdges([], [4]));
```

```output
3
0
0
```

**Test.** The three lines cover a typical case, a group that holds every vertex (no edge can cross) and the empty graph. **Cost.** One pass over the E edges: O(E) time; the Set costs O(G) space for a group of G vertices.

### Worked Example 2: Add a vertex to a matrix

**Restate the task.** Given a V × V adjacency matrix, return a new (V+1) × (V+1) matrix that keeps every old edge and adds one new vertex, numbered V, with no edges. The old matrix must not change.

**Inputs and outputs.** Input: `matrix`, possibly empty (`[]`, a graph with no vertices). Output: the bigger matrix.

**Solve it by hand first.** For `[[0, 1], [1, 0]]` every old row gets one extra `0` on the right (the new vertex is nobody's neighbour), and a new bottom row of three zeros is added: `[[0, 1, 0], [1, 0, 0], [0, 0, 0]]`. For `[]` the answer is a single `0`.

**Pseudocode.**

```text
bigger = empty list
for each old row: push a copy of the row followed by one 0
push a new row of V + 1 zeros
return bigger
```

**Code, with its verified output.**

```js
function addVertexToMatrix(matrix) {
  const size = matrix.length;
  const bigger = [];
  for (const row of matrix) {
    bigger.push([...row, 0]); // a copy of the old row, plus a cell for the new vertex
  }
  bigger.push(new Array(size + 1).fill(0)); // the new vertex's own row
  return bigger;
}

const original = [[0, 1], [1, 0]];
console.log(JSON.stringify(addVertexToMatrix(original)));
console.log(JSON.stringify(original));
console.log(JSON.stringify(addVertexToMatrix([])));
```

```output
[[0,1,0],[1,0,0],[0,0,0]]
[[0,1],[1,0]]
[[0]]
```

**Test.** A 2 × 2 matrix, a check that the original is untouched, and the empty graph. **Cost.** O(V²) time and space, because every cell is copied. An adjacency list gets a new vertex by pushing one empty list: O(1). This is the "add a vertex" row of the cost table in the lesson.

## How to use this file

1. **Set up once.** Create a practice file such as `practice.js`. Problems about plain arrays need nothing else. For every problem that mentions `Graph`, paste this **helper kit** at the top of your file. It is the class from the lesson: a `Map` from each vertex to a `Map` of its neighbours and weights.

   ```js
   const assert = require('node:assert/strict');

   class Graph {
     constructor(isDirected = false) {
       this.isDirected = isDirected;
       this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
     }

     addVertex(vertex) {
       if (!this.adjacency.has(vertex)) {
         this.adjacency.set(vertex, new Map());
       }
     }

     addEdge(from, to, weight = 1) {
       if (from === to) {
         throw new Error('self-loops are not allowed: ' + from);
       }
       this.addVertex(from);
       this.addVertex(to);
       this.adjacency.get(from).set(to, weight);
       if (!this.isDirected) {
         this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
       }
     }

     hasVertex(vertex) {
       return this.adjacency.has(vertex);
     }

     hasEdge(from, to) {
       return this.hasVertex(from) && this.adjacency.get(from).has(to);
     }

     weight(from, to) {
       return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
     }

     neighbors(vertex) {
       return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
     }

     degree(vertex) {
       // for a directed graph this is the out-degree (arrows leaving the vertex)
       return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
     }

     inDegree(vertex) {
       let count = 0;
       for (const neighborMap of this.adjacency.values()) {
         if (neighborMap.has(vertex)) {
           count += 1;
         }
       }
       return count;
     }

     vertices() {
       return [...this.adjacency.keys()];
     }

     vertexCount() {
       return this.adjacency.size;
     }

     edgeCount() {
       let entries = 0;
       for (const neighborMap of this.adjacency.values()) {
         entries += neighborMap.size;
       }
       return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
     }
   }
   ```

2. **Reading the notation.** `0-1` means an undirected edge, `0->1` means an arrow, and `0-1(5)` means an undirected edge of weight 5. An adjacency list is written `0: [1, 2]`. When a problem shows a `Graph`, the matching test builds it with `addEdge` calls.
3. **Draw first.** Sketch the example graph on paper, then the empty graph, a single vertex and a graph with an isolated vertex. Most graph bugs are visible on paper before they are visible in code.
4. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode.
5. **Test the edge cases yourself:** no vertices, one vertex, an isolated vertex, a directed edge asked backwards, a vertex that is not in the graph.
6. **Compare with the solution** only after you have a passing version. Each solution is a complete program that runs on its own, with a dry run and its complexity. In complexity lines **V** is the number of vertices and **E** the number of edges.
7. **Several problems extend the `Graph` class.** In problems 22, 23, 26, 27 and 50 the starter shows the class with the method you must write marked `TODO`.
8. **Traversals are not needed.** If you already know BFS or DFS, do not use them here; these problems only build, convert and question graphs directly.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add small variations and reasoning). Problems 21-30 are Basic, 31-40 Intermediate and 41-50 Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Count Vertices and Edges | Beginner | reading an edge list, distinct vertices with a Set |
| 2 | Neighbours of a Vertex | Beginner | reading an adjacency list, bounds guard, copying |
| 3 | Edge Check in a Matrix | Beginner | one-read edge lookup, direction matters |
| 4 | Edge Check in an Edge List | Beginner | scanning pairs, directed versus undirected |
| 5 | Degrees from an Adjacency List | Beginner | degree as list length |
| 6 | Degrees from an Edge List | Beginner | counting both ends of every edge |
| 7 | Out-Degree and In-Degree from a Matrix | Beginner | row sums and column sums |
| 8 | Edges from Degrees | Beginner | the handshake rule |
| 9 | Edge List to Matrix | Beginner | filling a fresh matrix, directed flag |
| 10 | Matrix to Edge List | Beginner | scanning cells, upper triangle only |
| 11 | Edge List to Adjacency List | Beginner | building lists, pushing both ends |
| 12 | Adjacency List to Edge List | Beginner | listing each undirected edge once |
| 13 | Adjacency List to Matrix | Beginner | list to grid conversion |
| 14 | Matrix to Adjacency List | Beginner | grid to list conversion |
| 15 | Weighted Edge List to Matrix | Beginner | storing weights, zero for no edge |
| 16 | Find the Isolated Vertices | Beginner | degree 0, vertices that break connectivity |
| 17 | Busiest Vertex | Beginner | maximum degree with a tie rule |
| 18 | Valid Undirected Matrix | Beginner | symmetry, empty diagonal, 0/1 cells |
| 19 | Is This a Path? | Beginner | the path definition |
| 20 | Cost of a Route | Beginner | adding weights along a route |
| 21 | Is This a Cycle? | Basic | the cycle definition |
| 22 | Add Edges to a Graph | Basic | `addEdge` storing both directions |
| 23 | Fix the Doubled Edge Count | Basic | `edgeCount` for undirected graphs |
| 24 | Could It Be Connected? | Basic | necessary conditions for connectivity |
| 25 | Total Road Length | Basic | summing weights, each edge once |
| 26 | Remove an Edge | Basic | `removeEdge` for both kinds of graph |
| 27 | Remove a Vertex | Basic | `removeVertex` and incoming arrows |
| 28 | Parse a Road Map | Basic | building a graph from text |
| 29 | Density of a Graph | Basic | density formula and small graphs |
| 30 | Sources and Sinks | Basic | in-degree 0 and out-degree 0 |
| 31 | Transpose a Directed Graph | Intermediate | reversing every arrow |
| 32 | Graph to Matrix | Intermediate | labels to matrix positions |
| 33 | Forget the Directions | Intermediate | making an undirected version, choosing a weight rule |
| 34 | Grid to Graph | Intermediate | cells as vertices, boundary checks |
| 35 | Dead Ends in a Maze | Intermediate | degree 1 on a grid graph |
| 36 | Build a Complete Graph | Intermediate | every pair, n(n-1)/2 edges |
| 37 | Build a Star Graph | Intermediate | one hub, many leaves |
| 38 | Is It a Regular Graph? | Intermediate | all degrees equal |
| 39 | Check a Two-Colouring | Intermediate | bipartite check of a given colouring |
| 40 | Clean an Edge List | Intermediate | loops and duplicates, optimizing with a Set |
| 41 | Count Walks of Length Two | Medium | matrix multiplication |
| 42 | Count the Triangles | Medium | closed walks of length three |
| 43 | Friend Suggestions | Medium | neighbours of neighbours, counting mutual friends |
| 44 | Binary Tree to Graph | Medium | a tree is a graph |
| 45 | Array Heap as a Graph | Medium | parent index formula, V-1 edges |
| 46 | Count the Probes | Medium | the cost of an edge check in each shape |
| 47 | Build a Circulant Graph | Medium | regular graphs with wrap-around |
| 48 | Can These Degrees Form a Graph? | Medium | degree sequences |
| 49 | Bipartite by Construction | Medium | complete bipartite graph |
| 50 | Design a Graph Class | Medium | a full class with edges, degrees and conversions |

## Problems

### Problem 01: Count Vertices and Edges

- **Difficulty:** Beginner
- **Concepts:** edge list, `Set`, distinct vertices
- **Problem description:** A graph arrives as an edge list: an array of `[a, b]` pairs. Count how many **distinct vertices** appear in the pairs and how many **edges** the list holds. Notice what the list cannot tell you: a vertex that is in no pair is invisible, which is why graphs usually travel with a vertex count as well.
- **Input:** `edges`: an array of two-item arrays whose items are numbers or strings.
- **Output:** An object `{ vertices, edges }` holding two whole numbers.
- **Constraints:** `0 <= edges.length <= 1000`. No pair repeats and no pair joins a vertex to itself.
- **Example:**

  ```text
  Input:  describeEdgeList([[0, 1], [1, 2], [0, 2]])
  Output: { vertices: 3, edges: 3 }
  Input:  describeEdgeList([])
  Output: { vertices: 0, edges: 0 }
  ```

- **Explanation:** The three pairs mention the vertices 0, 1 and 2, each counted once however often it appears, so there are three vertices and three edges. With no pairs there is nothing to count.
- **Hints:**
  - **Hint 1:** A `Set` keeps each value only once.
  - **Hint 2:** Both ends of every pair are vertices.
  - **Hint 3:** Add `from` and `to` of every pair to a Set. The answer is the Set's size together with the number of pairs.
- **Starter code:**

  ```js
  function describeEdgeList(edges) {
    // TODO: return { vertices, edges }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Neighbours of a Vertex

- **Difficulty:** Beginner
- **Concepts:** adjacency list, bounds guard, copying an array
- **Problem description:** A graph is stored as an adjacency list: `adjacency[v]` is the array of the neighbours of vertex `v`. Return the neighbours of a vertex as a **new** array, so that the caller can change the result without damaging the graph. A vertex number outside the graph has no neighbours: return an empty array.
- **Input:** `adjacency`: an array of arrays of vertex numbers. `vertex`: an integer, possibly negative or too large.
- **Output:** A new array holding the neighbours in the stored order.
- **Constraints:** `0 <= adjacency.length <= 100`.
- **Example:**

  ```text
  Input:  neighborsOf([[1, 2], [0], [0]], 0)
  Output: [1, 2]
  Input:  neighborsOf([[1, 2], [0], [0]], 3)
  Output: []
  ```

- **Explanation:** Vertex 0 is joined to 1 and 2. Vertex 3 does not exist in a graph of three vertices, and `adjacency[3]` would be `undefined`, so we answer with an empty array instead.
- **Hints:**
  - **Hint 1:** What does `adjacency[3]` give when the array has only three entries?
  - **Hint 2:** Check `vertex` against `0` and `adjacency.length` first.
  - **Hint 3:** If the vertex is outside `0 .. length - 1`, return `[]`; otherwise return a copy of `adjacency[vertex]` (spread it into a new array).
- **Starter code:**

  ```js
  function neighborsOf(adjacency, vertex) {
    // TODO: return a new array with the neighbours of vertex, or [] if it does not exist
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Edge Check in a Matrix

- **Difficulty:** Beginner
- **Concepts:** adjacency matrix, edge existence, direction
- **Problem description:** In an adjacency matrix `matrix[from][to]` is `1` when there is an edge from `from` to `to`, and `0` otherwise. Return whether the edge exists. In a **directed** graph the matrix is not symmetric, so the order of `from` and `to` matters. Vertices outside the matrix have no edges.
- **Input:** `matrix`: a square array of `0`s and `1`s. `from` and `to`: integers.
- **Output:** `true` when the edge exists, otherwise `false`.
- **Constraints:** `0 <= matrix.length <= 100`. The numbers `from` and `to` may be negative or too large.
- **Example:**

  ```text
  matrix = [[0, 1, 0],
            [0, 0, 1],
            [0, 0, 0]]
  Input:  matrixHasEdge(matrix, 0, 1)    Output: true
  Input:  matrixHasEdge(matrix, 1, 0)    Output: false
  Input:  matrixHasEdge(matrix, 2, 5)    Output: false
  ```

- **Explanation:** The arrow `0 -> 1` is stored in row 0, column 1. Asking for `1 -> 0` reads row 1, column 0, which holds `0`. Vertex 5 does not exist.
- **Hints:**
  - **Hint 1:** Which cell stores the edge from `from` to `to`?
  - **Hint 2:** Reading a row that does not exist gives `undefined`, and `undefined[to]` crashes. Guard both numbers.
  - **Hint 3:** If `from` or `to` is below `0` or at least `matrix.length`, return `false`; otherwise compare `matrix[from][to]` with `1`.
- **Starter code:**

  ```js
  function matrixHasEdge(matrix, from, to) {
    // TODO: return true if matrix[from][to] is an edge, false otherwise (also for missing vertices)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Edge Check in an Edge List

- **Difficulty:** Beginner
- **Concepts:** edge list scan, directed versus undirected
- **Problem description:** An edge list is only a list of pairs, so asking "does this edge exist?" means looking at the pairs one by one. In a **directed** graph the pair `[a, b]` is the arrow `a -> b` and nothing else. In an **undirected** graph `[a, b]` also stands for `b -> a`. Return whether the edge from `from` to `to` exists.
- **Input:** `edges`: array of `[a, b]` pairs. `from`, `to`: vertex labels. `isDirected`: a boolean.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= edges.length <= 1000`.
- **Example:**

  ```text
  edges = [[0, 1], [1, 2]]
  Input:  edgeListHasEdge(edges, 2, 1, false)    Output: true
  Input:  edgeListHasEdge(edges, 2, 1, true)     Output: false
  Input:  edgeListHasEdge(edges, 0, 2, false)    Output: false
  ```

- **Explanation:** The pair `[1, 2]` matches `2, 1` only when order may be ignored (undirected). The pair `[0, 2]` is not in the list in either order.
- **Hints:**
  - **Hint 1:** You have to look at the pairs; there is no direct lookup.
  - **Hint 2:** A pair can match in the given order, or in the reversed order when the graph is undirected.
  - **Hint 3:** Loop over the pairs and return `true` at the first match. If the loop ends, return `false`.
- **Starter code:**

  ```js
  function edgeListHasEdge(edges, from, to, isDirected) {
    // TODO: scan the pairs and return whether the edge from -> to exists
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Degrees from an Adjacency List

- **Difficulty:** Beginner
- **Concepts:** degree, list length, building an array in a loop
- **Problem description:** The **degree** of a vertex is the number of edges touching it, which in an adjacency list is the number of neighbours stored for it. Return an array whose item `v` is the degree of vertex `v`. For a **directed** graph the same lengths are the out-degrees.
- **Input:** `adjacency`: an array of arrays of vertex numbers.
- **Output:** An array of whole numbers with the same length as `adjacency`.
- **Constraints:** `0 <= adjacency.length <= 100`.
- **Example:**

  ```text
  Input:  degreesFromList([[1, 2], [0, 2], [0, 1, 3], [2], []])
  Output: [2, 2, 3, 1, 0]
  Input:  degreesFromList([[1, 2], [2], []])      (directed: out-degrees)
  Output: [2, 1, 0]
  ```

- **Explanation:** Vertex 2 lists three neighbours (0, 1 and 3), so its degree is 3. Vertex 4 lists none, so it is isolated with degree 0.
- **Hints:**
  - **Hint 1:** What property of an array tells you how many items it holds?
  - **Hint 2:** Build a new array while you walk over the lists.
  - **Hint 3:** For every list in `adjacency`, push its `length` onto a result array and return the result.
- **Starter code:**

  ```js
  function degreesFromList(adjacency) {
    // TODO: return the degree (list length) of every vertex
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Degrees from an Edge List

- **Difficulty:** Beginner
- **Concepts:** edge list, degree, counting both ends of an edge
- **Problem description:** An edge list holds no per-vertex information, so degrees must be counted. Every undirected edge `[a, b]` touches two vertices and adds one to the degree of **each**. Return the degree of every vertex, including vertices that appear in no pair (their degree is `0`).
- **Input:** `vertexCount`: the number of vertices, numbered `0` to `vertexCount - 1`. `edges`: an array of `[a, b]` pairs of an undirected graph.
- **Output:** An array of length `vertexCount` holding the degrees.
- **Constraints:** `0 <= vertexCount <= 100`. Every label is in range, no pair repeats and no pair joins a vertex to itself.
- **Example:**

  ```text
  Input:  degreesFromEdges(5, [[0, 1], [0, 2], [1, 2], [2, 3]])
  Output: [2, 2, 3, 1, 0]
  Input:  degreesFromEdges(3, [])
  Output: [0, 0, 0]
  ```

- **Explanation:** Vertex 2 is in the pairs `[0, 2]`, `[1, 2]` and `[2, 3]`, so its degree is 3. Vertex 4 is in none, which is why the vertex count has to be given.
- **Hints:**
  - **Hint 1:** Start with one counter per vertex.
  - **Hint 2:** Each pair raises two counters.
  - **Hint 3:** Make an array of `vertexCount` zeros. For every pair add `1` at both its positions. Return the array.
- **Starter code:**

  ```js
  function degreesFromEdges(vertexCount, edges) {
    // TODO: return the degree of every vertex 0 .. vertexCount - 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Out-Degree and In-Degree from a Matrix

- **Difficulty:** Beginner
- **Concepts:** adjacency matrix, row sums, column sums, directed graph
- **Problem description:** In a directed graph the **out-degree** of a vertex counts the arrows leaving it, and the **in-degree** counts the arrows arriving. In an adjacency matrix the arrows leaving vertex `v` are the `1`s in **row** `v`, and the arrows arriving are the `1`s in **column** `v`. Return both lists of degrees.
- **Input:** `matrix`: a square array of `0`s and `1`s for a directed graph with an all-zero diagonal.
- **Output:** An object `{ outgoing, incoming }`, each an array with one number per vertex.
- **Constraints:** `0 <= matrix.length <= 100`.
- **Example:**

  ```text
  matrix = [[0, 1, 1],
            [0, 0, 1],
            [0, 0, 0]]
  Input:  degreesFromMatrix(matrix)
  Output: { outgoing: [2, 1, 0], incoming: [0, 1, 2] }
  ```

- **Explanation:** Row 0 holds two `1`s, so vertex 0 has two arrows leaving. Column 2 holds two `1`s (from rows 0 and 1), so vertex 2 has two arrows arriving.
- **Hints:**
  - **Hint 1:** Which direction does a row describe, and which does a column describe?
  - **Hint 2:** One pass over all cells can update both lists.
  - **Hint 3:** For every `row` and `column`, add the cell value to `outgoing[row]` and to `incoming[column]`.
- **Starter code:**

  ```js
  function degreesFromMatrix(matrix) {
    // TODO: return { outgoing, incoming }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Edges from Degrees

- **Difficulty:** Beginner
- **Concepts:** handshake rule, validation with an error
- **Problem description:** In an undirected graph every edge has two ends, so the degrees of all vertices add up to exactly twice the number of edges (the **handshake rule**). Given the degrees, return the number of edges. If the sum of the degrees is odd, no undirected graph can have those degrees: throw a `RangeError`.
- **Input:** `degrees`: an array of non-negative whole numbers.
- **Output:** The number of edges.
- **Constraints:** `0 <= degrees.length <= 1000`.
- **Example:**

  ```text
  Input:  edgesFromDegrees([2, 2, 3, 1, 0])
  Output: 4
  Input:  edgesFromDegrees([1, 1, 1])
  Output: throws RangeError (the sum 3 is odd)
  ```

- **Explanation:** `2 + 2 + 3 + 1 + 0 = 8`, and `8 / 2 = 4`. For `[1, 1, 1]` the sum is 3: three edge-ends cannot be paired up.
- **Hints:**
  - **Hint 1:** Add all the degrees. Each edge was counted how many times?
  - **Hint 2:** An odd total cannot be split into pairs of ends.
  - **Hint 3:** Sum the array; if `total % 2 !== 0` throw `new RangeError(...)`, otherwise return `total / 2`.
- **Starter code:**

  ```js
  function edgesFromDegrees(degrees) {
    // TODO: return the edge count, or throw a RangeError when the degree sum is odd
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Edge List to Matrix

- **Difficulty:** Beginner
- **Concepts:** adjacency matrix, fresh rows, directed flag
- **Problem description:** Convert an edge list into an adjacency matrix with `vertexCount` rows and columns. For an edge `[a, b]` set `matrix[a][b]` to `1`; in an **undirected** graph also set `matrix[b][a]`. All other cells are `0`. Build every row as its own array.
- **Input:** `vertexCount`: number of vertices. `edges`: array of `[a, b]` pairs. `isDirected`: a boolean.
- **Output:** A `vertexCount` by `vertexCount` array of arrays of `0`s and `1`s.
- **Constraints:** `0 <= vertexCount <= 100`. Labels are in range, no pair repeats, no pair joins a vertex to itself.
- **Example:**

  ```text
  Input:  edgesToMatrix(3, [[0, 1], [1, 2]], false)
  Output: [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
  Input:  edgesToMatrix(3, [[0, 1], [1, 2]], true)
  Output: [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
  ```

- **Explanation:** With directions, only the cells `[0][1]` and `[1][2]` are set. Without directions, their mirror cells `[1][0]` and `[2][1]` are set too, so the matrix is symmetric.
- **Hints:**
  - **Hint 1:** What does a graph with no edges look like as a matrix?
  - **Hint 2:** Do not use one array for every row: `fill` with an array shares it.
  - **Hint 3:** Push `new Array(vertexCount).fill(0)` once per row. Then for each pair set `[from][to]`, and `[to][from]` too when `isDirected` is false.
- **Starter code:**

  ```js
  function edgesToMatrix(vertexCount, edges, isDirected) {
    // TODO: return the adjacency matrix
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Matrix to Edge List

- **Difficulty:** Beginner
- **Concepts:** scanning a matrix, upper triangle, listing each edge once
- **Problem description:** Convert an adjacency matrix into an edge list. For a **directed** graph every `1` at row `from`, column `to` is the edge `[from, to]`; scan row by row. For an **undirected** graph the matrix is symmetric, so each edge appears twice: read only the cells **above** the diagonal (`to > from`) and list each edge once.
- **Input:** `matrix`: a square array of `0`s and `1`s with an all-zero diagonal; symmetric when undirected. `isDirected`: a boolean.
- **Output:** An array of `[from, to]` pairs in row-by-row order.
- **Constraints:** `0 <= matrix.length <= 100`.
- **Example:**

  ```text
  Input:  matrixToEdges([[0, 1, 1], [1, 0, 0], [1, 0, 0]], false)
  Output: [[0, 1], [0, 2]]
  Input:  matrixToEdges([[0, 1, 0], [0, 0, 1], [1, 0, 0]], true)
  Output: [[0, 1], [1, 2], [2, 0]]
  ```

- **Explanation:** In the undirected matrix the cells `[1][0]` and `[2][0]` repeat edges that were already read above the diagonal. In the directed matrix every `1` is its own arrow, including `2 -> 0`.
- **Hints:**
  - **Hint 1:** Where does the second copy of an undirected edge live?
  - **Hint 2:** The starting column of the inner loop can depend on `isDirected`.
  - **Hint 3:** For each `from`, start `to` at `0` when directed and at `from + 1` when undirected. Whenever `matrix[from][to]` is `1`, push `[from, to]`.
- **Starter code:**

  ```js
  function matrixToEdges(matrix, isDirected) {
    // TODO: return the edge list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Edge List to Adjacency List

- **Difficulty:** Beginner
- **Concepts:** adjacency list, building lists, undirected edges stored twice
- **Problem description:** Convert an undirected edge list into an adjacency list: `adjacency[v]` must hold the neighbours of `v`. An edge `[a, b]` means `b` is a neighbour of `a` **and** `a` is a neighbour of `b`. Keep each neighbour list in the order in which the edges mention them. Every vertex gets its own list, even if it has no edges.
- **Input:** `vertexCount`: the number of vertices, numbered `0` to `vertexCount - 1`. `edges`: array of `[a, b]` pairs.
- **Output:** An array of `vertexCount` arrays.
- **Constraints:** `0 <= vertexCount <= 100`. Labels are in range, no pair repeats, no pair joins a vertex to itself.
- **Example:**

  ```text
  Input:  edgesToAdjacencyList(4, [[0, 1], [0, 2], [2, 3]])
  Output: [[1, 2], [0], [0, 3], [2]]
  Input:  edgesToAdjacencyList(3, [])
  Output: [[], [], []]
  ```

- **Explanation:** The first pair puts 1 in the list of 0 and 0 in the list of 1. The second pair puts 2 after 1 in the list of 0. Vertex 3 hears about 2 through the last pair.
- **Hints:**
  - **Hint 1:** Create all the lists before reading the edges.
  - **Hint 2:** Each list must be a separate array. `new Array(n).fill([])` would make one shared list.
  - **Hint 3:** Push `[]` onto a result `vertexCount` times. For each pair `[a, b]` push `b` onto `result[a]` and `a` onto `result[b]`.
- **Starter code:**

  ```js
  function edgesToAdjacencyList(vertexCount, edges) {
    // TODO: return the adjacency list of the undirected graph
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Adjacency List to Edge List

- **Difficulty:** Beginner
- **Concepts:** edge list, listing each undirected edge once
- **Problem description:** Convert the adjacency list of an **undirected** graph into an edge list. Every edge appears in two neighbour lists (once at each end), but it must be listed once. List an edge as `[from, to]` only when `to > from`. Go through the vertices in order, and through each list in its stored order.
- **Input:** `adjacency`: the adjacency list of an undirected graph (symmetric: if `b` is in the list of `a`, then `a` is in the list of `b`).
- **Output:** An array of `[from, to]` pairs with `from < to`.
- **Constraints:** `0 <= adjacency.length <= 100`. No vertex lists itself or the same neighbour twice.
- **Example:**

  ```text
  Input:  adjacencyListToEdges([[1, 2], [0, 2], [0, 1, 3], [2], []])
  Output: [[0, 1], [0, 2], [1, 2], [2, 3]]
  Input:  adjacencyListToEdges([[], []])
  Output: []
  ```

- **Explanation:** The neighbour 1 in the list of 0 gives `[0, 1]`. The neighbour 0 in the list of 1 is smaller than 1, so it is the same edge seen from the other end and is skipped.
- **Hints:**
  - **Hint 1:** How many times does an undirected edge appear in the whole structure?
  - **Hint 2:** Choose a rule that accepts exactly one of the two sightings.
  - **Hint 3:** For every `from` and every `to` in `adjacency[from]`, push `[from, to]` only if `to > from`.
- **Starter code:**

  ```js
  function adjacencyListToEdges(adjacency) {
    // TODO: return each undirected edge once as [from, to] with from < to
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Adjacency List to Matrix

- **Difficulty:** Beginner
- **Concepts:** list to matrix conversion, works for directed and undirected
- **Problem description:** Convert an adjacency list into an adjacency matrix. For every vertex `from` and every neighbour `to` in its list, set `matrix[from][to]` to `1`. Because the list already contains both directions of an undirected edge, one rule serves both kinds of graph.
- **Input:** `adjacency`: an array of arrays of vertex numbers.
- **Output:** A square array of `0`s and `1`s with `adjacency.length` rows.
- **Constraints:** `0 <= adjacency.length <= 100`. Every neighbour is a valid vertex number; no list repeats a neighbour.
- **Example:**

  ```text
  Input:  adjacencyListToMatrix([[1, 2], [0], [0]])
  Output: [[0, 1, 1], [1, 0, 0], [1, 0, 0]]
  Input:  adjacencyListToMatrix([[1], [2], []])      (directed)
  Output: [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
  ```

- **Explanation:** Row 0 gets `1` in columns 1 and 2. In the directed example each list holds only the arrows that leave its vertex, so the matrix is not symmetric.
- **Hints:**
  - **Hint 1:** Start from a matrix of zeros with one separate row per vertex.
  - **Hint 2:** A list entry `to` inside `adjacency[from]` is one cell.
  - **Hint 3:** Build the zero matrix, then for every `from` and every `to` of `adjacency[from]` set `matrix[from][to] = 1`.
- **Starter code:**

  ```js
  function adjacencyListToMatrix(adjacency) {
    // TODO: return the adjacency matrix
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Matrix to Adjacency List

- **Difficulty:** Beginner
- **Concepts:** matrix to list conversion, scanning a row
- **Problem description:** Convert an adjacency matrix into an adjacency list. The neighbours of vertex `from` are the columns `to` where `matrix[from][to]` is `1`. List them in increasing order. The same code works for directed and undirected graphs, because each row only describes the edges that leave its vertex.
- **Input:** `matrix`: a square array of `0`s and `1`s.
- **Output:** An array with one array of neighbours per vertex.
- **Constraints:** `0 <= matrix.length <= 100`.
- **Example:**

  ```text
  Input:  matrixToAdjacencyList([[0, 1, 1], [1, 0, 0], [1, 0, 0]])
  Output: [[1, 2], [0], [0]]
  Input:  matrixToAdjacencyList([[0, 1], [0, 0]])      (directed)
  Output: [[1], []]
  ```

- **Explanation:** Row 0 has `1`s in columns 1 and 2, so its list is `[1, 2]`. In the directed example row 1 has no `1`s, so vertex 1 has no outgoing arrows.
- **Hints:**
  - **Hint 1:** One output list per row.
  - **Hint 2:** Scan the columns of the row in order; each `1` is a neighbour.
  - **Hint 3:** For each `from`, start an empty list, push every `to` whose cell is `1`, and add that list to the result.
- **Starter code:**

  ```js
  function matrixToAdjacencyList(matrix) {
    // TODO: return the adjacency list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Weighted Edge List to Matrix

- **Difficulty:** Beginner
- **Concepts:** weighted graph, weights in a matrix, zero means no edge
- **Problem description:** Each edge of a weighted, undirected graph is `[a, b, weight]`. Build the **weighted adjacency matrix**: `matrix[a][b]` and `matrix[b][a]` hold the weight, and `0` means "no edge". Weights are whole numbers of at least `1`, so `0` can never be a real weight. If a pair appears twice, the later weight replaces the earlier one.
- **Input:** `vertexCount` and `edges`: an array of `[a, b, weight]` triples.
- **Output:** A `vertexCount` by `vertexCount` matrix of whole numbers.
- **Constraints:** `0 <= vertexCount <= 100`. Labels are in range, `a !== b`, weights `>= 1`.
- **Example:**

  ```text
  Input:  weightedEdgesToMatrix(3, [[0, 1, 4], [1, 2, 7]])
  Output: [[0, 4, 0], [4, 0, 7], [0, 7, 0]]
  Input:  weightedEdgesToMatrix(3, [[0, 1, 4], [1, 0, 9]])
  Output: [[0, 9, 0], [9, 0, 0], [0, 0, 0]]
  ```

- **Explanation:** The first edge writes `4` into cells `[0][1]` and `[1][0]`. In the second example the later edge `[1, 0, 9]` overwrites both cells.
- **Hints:**
  - **Hint 1:** This is Problem 9 with a different value stored.
  - **Hint 2:** Unpack each triple as `const [from, to, weight] = edge`.
  - **Hint 3:** Build a zero matrix with separate rows, then write `weight` into `[from][to]` and `[to][from]` for every triple.
- **Starter code:**

  ```js
  function weightedEdgesToMatrix(vertexCount, edges) {
    // TODO: return the weighted adjacency matrix
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Find the Isolated Vertices

- **Difficulty:** Beginner
- **Concepts:** isolated vertex, degree 0, connectivity
- **Problem description:** An **isolated vertex** has degree 0: no edge touches it. In a graph with two or more vertices, an isolated vertex makes the whole graph **disconnected**, because no path can reach it. Return the isolated vertices of an undirected graph, in increasing order.
- **Input:** `adjacency`: the adjacency list of an undirected graph.
- **Output:** An array of vertex numbers (empty when there are none).
- **Constraints:** `0 <= adjacency.length <= 1000`.
- **Example:**

  ```text
  Input:  findIsolatedVertices([[1], [0], [], [4], [3], []])
  Output: [2, 5]
  Input:  findIsolatedVertices([[1], [0]])
  Output: []
  ```

- **Explanation:** Vertices 2 and 5 have empty neighbour lists. Vertices 0 and 1 are joined to each other, and 3 and 4 likewise, so none of those is isolated (the graph is still in three pieces).
- **Hints:**
  - **Hint 1:** What is the degree of an isolated vertex, and where do you read it?
  - **Hint 2:** An empty list means no neighbours.
  - **Hint 3:** Loop over the vertex numbers; whenever `adjacency[vertex].length === 0`, push `vertex` onto the result.
- **Starter code:**

  ```js
  function findIsolatedVertices(adjacency) {
    // TODO: return the vertices that have no neighbours, in increasing order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Busiest Vertex

- **Difficulty:** Beginner
- **Concepts:** maximum degree, tie rule, empty graph
- **Problem description:** The vertex with the highest degree is a **hub**: the busiest junction of a road map, the most connected person in a network. Return the vertex with the largest degree. If several vertices tie, return the smallest vertex number. For a graph with no vertices return `-1`.
- **Input:** `adjacency`: the adjacency list of an undirected graph.
- **Output:** A vertex number, or `-1` for an empty graph.
- **Constraints:** `0 <= adjacency.length <= 1000`.
- **Example:**

  ```text
  Input:  busiestVertex([[1, 2], [0, 2], [0, 1, 3], [2], []])
  Output: 2
  Input:  busiestVertex([[1], [0], [3], [2]])
  Output: 0
  ```

- **Explanation:** Vertex 2 has three neighbours, more than any other. In the second graph all four vertices have degree 1, and the tie goes to the smallest number, 0.
- **Hints:**
  - **Hint 1:** Keep the best vertex found so far and its degree.
  - **Hint 2:** What comparison decides whether a later vertex replaces the best? Think about ties.
  - **Hint 3:** Start with `bestVertex = -1` and `bestDegree = -1`. Replace them only when a list's length is **strictly greater** than `bestDegree`.
- **Starter code:**

  ```js
  function busiestVertex(adjacency) {
    // TODO: return the vertex with the largest degree (smallest number on ties), or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Valid Undirected Matrix

- **Difficulty:** Beginner
- **Concepts:** matrix properties, symmetry, no self-loops
- **Problem description:** Check that a grid of numbers really is the adjacency matrix of a simple **undirected** graph. All four rules must hold: (1) the grid is square (every row has as many cells as there are rows); (2) every cell is `0` or `1`; (3) the diagonal is all `0` (no self-loops); (4) the grid is symmetric (`matrix[a][b]` equals `matrix[b][a]` everywhere). An empty grid is a valid graph with no vertices.
- **Input:** `matrix`: an array of arrays of numbers.
- **Output:** `true` if all four rules hold, otherwise `false`.
- **Constraints:** `0 <= matrix.length <= 100`.
- **Example:**

  ```text
  Input:  isValidUndirectedMatrix([[0, 1], [1, 0]])    Output: true
  Input:  isValidUndirectedMatrix([[0, 1], [0, 0]])    Output: false
  Input:  isValidUndirectedMatrix([[1]])               Output: false
  ```

- **Explanation:** The second grid is not symmetric (a directed edge `0 -> 1` with no way back). The third has a `1` on the diagonal: a vertex joined to itself.
- **Hints:**
  - **Hint 1:** Check the shape first, so later reads cannot go outside a row.
  - **Hint 2:** One pair of loops can test the cell values, the diagonal and the mirror cell together.
  - **Hint 3:** Return `false` if any row length differs from `matrix.length`. Then for every `row` and `column` return `false` if the cell is not `0` or `1`, if `row === column` and the cell is not `0`, or if the cell differs from `matrix[column][row]`. Otherwise return `true`.
- **Starter code:**

  ```js
  function isValidUndirectedMatrix(matrix) {
    // TODO: return true only if the grid is square, 0/1, has a zero diagonal and is symmetric
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Is This a Path?

- **Difficulty:** Beginner
- **Concepts:** path definition, adjacency check, repeated vertices
- **Problem description:** A **path** is a route: a list of vertices in which every vertex is joined to the next one by an edge, and no vertex appears twice. A single vertex is a path of length 0. Decide whether `route` is a path in the graph. Every number in `route` must also be a real vertex. An empty route is not a path.
- **Input:** `adjacency`: the adjacency list of a graph (for a directed graph, the list holds arrows leaving each vertex). `route`: an array of vertex numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= adjacency.length <= 100`; `0 <= route.length <= 100`.
- **Example:**

  ```text
  adjacency = [[1, 2], [0, 2], [0, 1, 3], [2], []]
  Input:  isPath(adjacency, [0, 2, 3])       Output: true
  Input:  isPath(adjacency, [0, 3])          Output: false
  Input:  isPath(adjacency, [0, 1, 2, 0])    Output: false
  ```

- **Explanation:** 0-2 and 2-3 are edges, so `[0, 2, 3]` is a path. There is no edge 0-3. The third route returns to 0, and a path may not repeat a vertex (that shape is a cycle, Problem 21).
- **Hints:**
  - **Hint 1:** There are three separate things to check: valid numbers, no repeats and edges between neighbours in the route.
  - **Hint 2:** A `Set` remembers which vertices you have already used.
  - **Hint 3:** Return `false` for an empty route. For each position check that the vertex exists and is new; for every position after the first check that it is in the list of the previous vertex.
- **Starter code:**

  ```js
  function isPath(adjacency, route) {
    // TODO: return true if route is a path in the graph
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Cost of a Route

- **Difficulty:** Beginner
- **Concepts:** weighted graph, total weight of a route
- **Problem description:** A weighted graph is stored as a matrix where `matrix[a][b]` is the length of the road from `a` to `b`, and `0` means there is no road. Return the total length of a route that visits the given vertices in order. If any step uses a missing road, return `-1`. A route of zero or one vertex has length `0`.
- **Input:** `matrix`: a square array of non-negative whole numbers. `route`: an array of valid vertex numbers.
- **Output:** The total weight, or `-1` when some step has no road.
- **Constraints:** `0 <= matrix.length <= 100`; `0 <= route.length <= 100`.
- **Example:**

  ```text
  matrix = [[0, 4, 0],
            [4, 0, 7],
            [0, 7, 0]]
  Input:  routeCost(matrix, [0, 1, 2])    Output: 11
  Input:  routeCost(matrix, [0, 2])       Output: -1
  Input:  routeCost(matrix, [1])          Output: 0
  ```

- **Explanation:** `0 -> 1` costs 4 and `1 -> 2` costs 7, a total of 11. The step `0 -> 2` reads a `0`, so no road exists.
- **Hints:**
  - **Hint 1:** A route of `k` vertices has `k - 1` steps.
  - **Hint 2:** Look at each pair of neighbours in the route.
  - **Hint 3:** Loop over the positions `1 .. route.length - 1`; read `matrix[route[i - 1]][route[i]]`. If it is `0` return `-1`, otherwise add it to a running total.
- **Starter code:**

  ```js
  function routeCost(matrix, route) {
    // TODO: return the total weight of the route, or -1 if a step has no road
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Is This a Cycle?

- **Difficulty:** Basic
- **Concepts:** cycle definition, repeated start vertex, no other repeats
- **Problem description:** A **cycle** is a path that comes back to where it started. In an undirected graph write it as a route whose first and last vertices are the same, such as `[0, 1, 2, 0]`. A cycle needs at least three **different** vertices (going `0, 1, 0` only walks back along one edge), apart from the repeated start no vertex may appear twice, and every neighbouring pair in the route must be joined by an edge. Decide whether `route` is a cycle.
- **Input:** `adjacency`: the adjacency list of an undirected graph. `route`: an array of vertex numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= adjacency.length <= 100`; `0 <= route.length <= 100`.
- **Example:**

  ```text
  adjacency = [[1, 2], [0, 2], [0, 1, 3], [2], []]
  Input:  isCycle(adjacency, [0, 1, 2, 0])       Output: true
  Input:  isCycle(adjacency, [0, 1, 0])          Output: false
  Input:  isCycle(adjacency, [0, 2, 3, 2, 0])    Output: false
  ```

- **Explanation:** The triangle 0-1-2 is joined edge by edge and returns to 0. `[0, 1, 0]` has only two different vertices. In `[0, 2, 3, 2, 0]` the vertex 2 is visited twice before the end.
- **Hints:**
  - **Hint 1:** What is the shortest possible cycle route, counting the repeated start?
  - **Hint 2:** The last vertex is allowed to equal the first, but no other repeats are allowed.
  - **Hint 3:** Return `false` if the route has fewer than 4 entries or `route[0] !== route[route.length - 1]`. Then walk the route: each vertex must exist and be a neighbour of the previous one, and every vertex except the last must be new (use a `Set`).
- **Starter code:**

  ```js
  function isCycle(adjacency, route) {
    // TODO: return true if route is a cycle of the undirected graph
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Add Edges to a Graph

- **Difficulty:** Basic
- **Concepts:** `Graph` class, `addEdge`, undirected edges stored twice
- **Problem description:** The `Graph` class stores `adjacency`, a `Map` from each vertex to a `Map` of its neighbours and weights. Write the method `addEdge(from, to, weight = 1)`. It must (1) throw an `Error` when `from === to`, because self-loops are not allowed; (2) create either vertex when it is new; (3) store `from -> to` with its weight and, when the graph is **not** directed, also `to -> from`; (4) when the edge already exists, only replace its weight, never add a second neighbour.
- **Input:** `from`, `to`: vertices (any `Map` keys). `weight`: a number, `1` by default.
- **Output:** Nothing returned; the graph changes.
- **Constraints:** Use only the fields and methods shown. A `Graph` made with `new Graph(true)` is directed.
- **Example:**

  ```text
  const graph = new Graph();
  graph.addEdge('A', 'B', 4);
  graph.neighbors('A')      ->  ['B']
  graph.neighbors('B')      ->  ['A']
  graph.weight('B', 'A')    ->  4
  graph.addEdge('A', 'B', 9);
  graph.weight('A', 'B')    ->  9   and graph.neighbors('A') is still ['B']

  const directed = new Graph(true);
  directed.addEdge('A', 'B');
  directed.neighbors('B')   ->  []
  ```

- **Explanation:** The undirected edge is stored at both ends, so each end sees the other. The second call to `addEdge` finds the edge already present and just changes the number stored with it. In the directed graph only `A` lists `B`.
- **Hints:**
  - **Hint 1:** The method `addVertex` already exists and is safe to call twice.
  - **Hint 2:** `this.adjacency.get(from)` is a `Map`; `set(to, weight)` adds a neighbour or replaces its weight.
  - **Hint 3:** Throw if `from === to`; call `addVertex` for both ends; `set` the weight under `from`; if `!this.isDirected`, `set` it under `to` as well.
- **Starter code:**

  ```js
  class Graph {
    constructor(isDirected = false) {
      this.isDirected = isDirected;
      this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
    }

    addVertex(vertex) {
      if (!this.adjacency.has(vertex)) {
        this.adjacency.set(vertex, new Map());
      }
    }

    addEdge(from, to, weight = 1) {
      // TODO: store the edge in one or both directions; throw for a self-loop
    }

    hasVertex(vertex) {
      return this.adjacency.has(vertex);
    }

    hasEdge(from, to) {
      return this.hasVertex(from) && this.adjacency.get(from).has(to);
    }

    weight(from, to) {
      return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
    }

    neighbors(vertex) {
      return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
    }

    degree(vertex) {
      // for a directed graph this is the out-degree (arrows leaving the vertex)
      return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
    }

    inDegree(vertex) {
      let count = 0;
      for (const neighborMap of this.adjacency.values()) {
        if (neighborMap.has(vertex)) {
          count += 1;
        }
      }
      return count;
    }

    vertices() {
      return [...this.adjacency.keys()];
    }

    vertexCount() {
      return this.adjacency.size;
    }

    edgeCount() {
      let entries = 0;
      for (const neighborMap of this.adjacency.values()) {
        entries += neighborMap.size;
      }
      return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Fix the Doubled Edge Count

- **Difficulty:** Basic
- **Concepts:** `edgeCount`, undirected edges stored twice, debugging
- **Problem description:** A teammate wrote `edgeCount()` for the `Graph` class. For a triangle of three friends it reports `6`, not `3`. It adds up every stored neighbour entry, which is right for a **directed** graph (each arrow is one entry) but wrong for an **undirected** one, where each edge is stored once at each end. Fix the method so that both kinds of graph report the true number of edges.
- **Input:** The graph, through `this`.
- **Output:** The number of edges as a whole number.
- **Constraints:** Do not change `addEdge`. A graph with no vertices has `0` edges.
- **Example:**

  ```text
  Undirected triangle: addEdge(0, 1), addEdge(1, 2), addEdge(0, 2)
  Input:  graph.edgeCount()      Output: 3   (the buggy version says 6)
  Directed: addEdge(0, 1), addEdge(1, 0), addEdge(1, 2)
  Input:  graph.edgeCount()      Output: 3   (three separate arrows)
  ```

- **Explanation:** In the undirected triangle every vertex has two neighbour entries, so 6 entries describe 3 edges. In the directed graph `0 -> 1` and `1 -> 0` are different edges, and there are three arrows in all.
- **Hints:**
  - **Hint 1:** How many entries does one undirected edge create?
  - **Hint 2:** The class knows whether it is directed.
  - **Hint 3:** Keep the loop that adds up the sizes. At the end return the sum when `this.isDirected`, otherwise half of the sum.
- **Starter code:**

  ```js
  class Graph {
    constructor(isDirected = false) {
      this.isDirected = isDirected;
      this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
    }

    addVertex(vertex) {
      if (!this.adjacency.has(vertex)) {
        this.adjacency.set(vertex, new Map());
      }
    }

    addEdge(from, to, weight = 1) {
      if (from === to) {
        throw new Error('self-loops are not allowed: ' + from);
      }
      this.addVertex(from);
      this.addVertex(to);
      this.adjacency.get(from).set(to, weight);
      if (!this.isDirected) {
        this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
      }
    }

    hasVertex(vertex) {
      return this.adjacency.has(vertex);
    }

    hasEdge(from, to) {
      return this.hasVertex(from) && this.adjacency.get(from).has(to);
    }

    weight(from, to) {
      return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
    }

    neighbors(vertex) {
      return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
    }

    degree(vertex) {
      // for a directed graph this is the out-degree (arrows leaving the vertex)
      return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
    }

    inDegree(vertex) {
      let count = 0;
      for (const neighborMap of this.adjacency.values()) {
        if (neighborMap.has(vertex)) {
          count += 1;
        }
      }
      return count;
    }

    vertices() {
      return [...this.adjacency.keys()];
    }

    vertexCount() {
      return this.adjacency.size;
    }

    edgeCount() {
      // TODO: this is wrong for undirected graphs (each edge is counted twice); fix it
      let entries = 0;
      for (const neighborMap of this.adjacency.values()) {
        entries += neighborMap.size;
      }
      return entries;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Could It Be Connected?

- **Difficulty:** Basic
- **Concepts:** connected versus disconnected, necessary conditions
- **Problem description:** A graph is **connected** when a path joins every pair of vertices. Proving that needs a walk through the graph (a later topic), but two quick facts can already **rule it out**: a vertex with no neighbour can never be reached, and a connected graph with V vertices needs at least `V - 1` edges. Return `false` when one of these facts shows that the graph is **definitely disconnected**, and `true` otherwise. A `true` only means "cannot be ruled out". A graph with 0 or 1 vertices counts as connected.
- **Input:** `adjacency`: the adjacency list of an undirected graph.
- **Output:** `false` if the graph is certainly disconnected, otherwise `true`.
- **Constraints:** `0 <= adjacency.length <= 1000`.
- **Example:**

  ```text
  Input:  mightBeConnected([[1], [0], [3], [2]])
  Output: false     (2 edges, but 4 vertices need at least 3)
  Input:  mightBeConnected([[1], [0, 2], [1]])
  Output: true
  Input:  mightBeConnected([[1, 2], [0, 2], [0, 1], [4, 5], [3, 5], [3, 4]])
  Output: true      (cannot be ruled out here, yet it is really two separate triangles)
  ```

- **Explanation:** The first graph is two separate edges. The third graph has no isolated vertex and 6 edges, which is at least `6 - 1`, so neither quick fact applies, even though it is disconnected. Only a walk could tell.
- **Hints:**
  - **Hint 1:** How many edges does the adjacency list hold in total?
  - **Hint 2:** Undirected edges are stored twice.
  - **Hint 3:** If there is at most one vertex return `true`. Return `false` when any list is empty. Count `edges = (sum of list lengths) / 2` and return `edges >= vertexCount - 1`.
- **Starter code:**

  ```js
  function mightBeConnected(adjacency) {
    // TODO: return false when the graph is certainly disconnected, otherwise true
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Total Road Length

- **Difficulty:** Basic
- **Concepts:** weighted `Graph`, summing weights, each undirected edge once
- **Problem description:** Using the `Graph` class, return the total weight of all edges. In an undirected graph an edge is stored at both ends, so it must be counted once, not twice. In a directed graph every arrow counts. Weights are whole numbers.
- **Input:** `graph`: a `Graph` (directed or not).
- **Output:** The sum of the weights of all edges.
- **Constraints:** Weights are whole numbers from `1` to `1000`; at most 100 vertices. An empty graph has total `0`.
- **Example:**

  ```text
  Undirected: A-B(4), A-C(2), B-C(1), C-D(7)
  Input:  totalRoadLength(graph)     Output: 14
  Directed:   A->B(3), B->A(5)
  Input:  totalRoadLength(graph)     Output: 8
  ```

- **Explanation:** `4 + 2 + 1 + 7 = 14`. In the directed graph the two arrows are separate edges, so both weights count.
- **Hints:**
  - **Hint 1:** `graph.vertices()`, `graph.neighbors(v)` and `graph.weight(v, w)` give you everything.
  - **Hint 2:** Adding every stored entry counts an undirected edge twice.
  - **Hint 3:** Add up `graph.weight(vertex, neighbor)` for every vertex and neighbour. Return the total when `graph.isDirected`, otherwise half of it.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function totalRoadLength(graph) {
    // TODO: return the sum of all edge weights (each undirected edge once)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Remove an Edge

- **Difficulty:** Basic
- **Concepts:** `Graph` class, removing an edge, undirected mirror entry
- **Problem description:** Add the method `removeEdge(from, to)` to the `Graph` class. It deletes the edge from `from` to `to` and returns `true`. In an undirected graph the mirror entry `to -> from` must go as well; in a directed graph only the arrow `from -> to` is removed. The vertices stay in the graph. If there is no such edge, change nothing and return `false`.
- **Input:** `from`, `to`: vertices (they may not exist in the graph).
- **Output:** `true` if an edge was removed, otherwise `false`.
- **Constraints:** Use the fields shown in the class. Do not remove vertices.
- **Example:**

  ```text
  const graph = new Graph();            graph: A-B, B-C
  graph.removeEdge('B', 'A')    ->  true    (hasEdge('A', 'B') is now false too)
  graph.removeEdge('A', 'B')    ->  false   (already gone)
  graph.hasVertex('A')          ->  true    (the vertex stays)

  const directed = new Graph(true);     directed: A->B
  directed.removeEdge('B', 'A') ->  false   (that arrow never existed; A->B is untouched)
  ```

- **Explanation:** Removing `B-A` from an undirected graph deletes both stored entries, so `hasEdge('A', 'B')` becomes false as well. A second removal finds nothing. In the directed graph the arrow `B -> A` does not exist, so nothing happens.
- **Hints:**
  - **Hint 1:** `hasEdge` already tells you whether there is anything to remove.
  - **Hint 2:** `Map.delete(key)` removes one entry from the inner Map.
  - **Hint 3:** If `!this.hasEdge(from, to)` return `false`. Delete `to` from `adjacency.get(from)`; if the graph is undirected also delete `from` from `adjacency.get(to)`. Return `true`.
- **Starter code:**

  ```js
  class Graph {
    constructor(isDirected = false) {
      this.isDirected = isDirected;
      this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
    }

    addVertex(vertex) {
      if (!this.adjacency.has(vertex)) {
        this.adjacency.set(vertex, new Map());
      }
    }

    addEdge(from, to, weight = 1) {
      if (from === to) {
        throw new Error('self-loops are not allowed: ' + from);
      }
      this.addVertex(from);
      this.addVertex(to);
      this.adjacency.get(from).set(to, weight);
      if (!this.isDirected) {
        this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
      }
    }

    hasVertex(vertex) {
      return this.adjacency.has(vertex);
    }

    hasEdge(from, to) {
      return this.hasVertex(from) && this.adjacency.get(from).has(to);
    }

    weight(from, to) {
      return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
    }

    neighbors(vertex) {
      return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
    }

    degree(vertex) {
      // for a directed graph this is the out-degree (arrows leaving the vertex)
      return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
    }

    inDegree(vertex) {
      let count = 0;
      for (const neighborMap of this.adjacency.values()) {
        if (neighborMap.has(vertex)) {
          count += 1;
        }
      }
      return count;
    }

    vertices() {
      return [...this.adjacency.keys()];
    }

    vertexCount() {
      return this.adjacency.size;
    }

    edgeCount() {
      let entries = 0;
      for (const neighborMap of this.adjacency.values()) {
        entries += neighborMap.size;
      }
      return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
    }

    removeEdge(from, to) {
      // TODO: delete the edge (both entries when undirected); return true if it existed, otherwise false
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Remove a Vertex

- **Difficulty:** Basic
- **Concepts:** `Graph` class, removing a vertex, incoming arrows
- **Problem description:** Add the method `removeVertex(vertex)` to the `Graph` class. It deletes the vertex **and every edge that touches it** and returns `true`. In a directed graph the arrows that point **at** the vertex live in other vertices' maps, so they must be removed too, or they would point at a vertex that no longer exists. If the vertex is not in the graph, change nothing and return `false`.
- **Input:** `vertex`: any value.
- **Output:** `true` if the vertex was removed, otherwise `false`.
- **Constraints:** Use the fields shown in the class.
- **Example:**

  ```text
  Undirected triangle A-B, B-C, A-C:
  graph.removeVertex('A')     ->  true
  graph.vertices()            ->  ['B', 'C']
  graph.hasEdge('B', 'A')     ->  false
  graph.edgeCount()           ->  1

  Directed X->A, A->Y:
  directed.removeVertex('A')  ->  true
  directed.neighbors('X')     ->  []
  ```

- **Explanation:** Removing `A` from the triangle leaves only the edge `B-C`. In the directed graph `X` used to point at `A`; that arrow has to disappear as well.
- **Hints:**
  - **Hint 1:** Which maps mention the vertex? Its own, and the maps of vertices that list it as a neighbour.
  - **Hint 2:** Deleting the vertex's own entry is not enough.
  - **Hint 3:** If the vertex is missing return `false`. Delete `vertex` from `this.adjacency`; then loop over `this.adjacency.values()` and delete `vertex` from each inner Map. Return `true`.
- **Starter code:**

  ```js
  class Graph {
    constructor(isDirected = false) {
      this.isDirected = isDirected;
      this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
    }

    addVertex(vertex) {
      if (!this.adjacency.has(vertex)) {
        this.adjacency.set(vertex, new Map());
      }
    }

    addEdge(from, to, weight = 1) {
      if (from === to) {
        throw new Error('self-loops are not allowed: ' + from);
      }
      this.addVertex(from);
      this.addVertex(to);
      this.adjacency.get(from).set(to, weight);
      if (!this.isDirected) {
        this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
      }
    }

    hasVertex(vertex) {
      return this.adjacency.has(vertex);
    }

    hasEdge(from, to) {
      return this.hasVertex(from) && this.adjacency.get(from).has(to);
    }

    weight(from, to) {
      return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
    }

    neighbors(vertex) {
      return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
    }

    degree(vertex) {
      // for a directed graph this is the out-degree (arrows leaving the vertex)
      return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
    }

    inDegree(vertex) {
      let count = 0;
      for (const neighborMap of this.adjacency.values()) {
        if (neighborMap.has(vertex)) {
          count += 1;
        }
      }
      return count;
    }

    vertices() {
      return [...this.adjacency.keys()];
    }

    vertexCount() {
      return this.adjacency.size;
    }

    edgeCount() {
      let entries = 0;
      for (const neighborMap of this.adjacency.values()) {
        entries += neighborMap.size;
      }
      return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
    }

    removeVertex(vertex) {
      // TODO: delete the vertex and every edge touching it, including arrows that point at it; return true if it existed
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Parse a Road Map

- **Difficulty:** Basic
- **Concepts:** building a graph from text, `split`, `trim`
- **Problem description:** A road map is written as text. Items are separated by commas. An item `X-Y` is a road between the places `X` and `Y`, and a lone `Z` is a place with no road yet. Spaces around items and names are ignored, and empty items (such as after a trailing comma) are skipped. Build and return a `Graph` from the text. The second argument says whether the roads are one-way.
- **Input:** `text`: a string. `isDirected`: a boolean passed to `new Graph(...)`.
- **Output:** A `Graph` with every named place as a vertex and every `X-Y` item as an edge.
- **Constraints:** Every item is `name` or `name-name` (no extra dashes), and the two names of an item differ. Names have no commas or dashes.
- **Example:**

  ```text
  Input:  parseRoadMap('A-B, B-C, D', false)
  Output: vertices ['A', 'B', 'C', 'D'], 2 edges, degree of D is 0
  Input:  parseRoadMap(' ', false)
  Output: a graph with no vertices
  ```

- **Explanation:** The first two items are roads, which create A, B and C. The item `D` has no dash, so it only adds a vertex. A blank text has no items.
- **Hints:**
  - **Hint 1:** Split the text into items, then split each item at its dash.
  - **Hint 2:** `text.split(',')` and `item.trim()`; a lone name gives one part after `split('-')`, a road gives two.
  - **Hint 3:** For each trimmed, non-empty item: if its split has one part call `graph.addVertex(name)`, otherwise call `graph.addEdge(first, second)` with trimmed names.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function parseRoadMap(text, isDirected) {
    // TODO: build and return a Graph from the text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Density of a Graph

- **Difficulty:** Basic
- **Concepts:** density, most possible edges, small graphs
- **Problem description:** **Density** is the number of edges divided by the most edges the graph could have. With V vertices an undirected simple graph can have at most `V * (V - 1) / 2` edges and a directed one at most `V * (V - 1)`. Return the density as a number from 0 to 1. A graph with fewer than two vertices has no possible edges: return `0`.
- **Input:** `graph`: a `Graph`.
- **Output:** The density.
- **Constraints:** The graph is simple (no self-loops, no repeated edges).
- **Example:**

  ```text
  Triangle A-B, B-C, A-C                   Output: 1
  Path A-B, B-C (undirected)               Output: 0.6666666666666666  (2 of 3 possible edges)
  Directed A->B, B->A                      Output: 1
  A graph with one vertex                  Output: 0
  ```

- **Explanation:** Three vertices allow `3 * 2 / 2 = 3` undirected edges; the path has 2. Two vertices allow `2 * 1 = 2` arrows when directed, and both are present.
- **Hints:**
  - **Hint 1:** You need the number of edges and the number of vertices; the class has methods for both.
  - **Hint 2:** The maximum depends on whether the graph is directed.
  - **Hint 3:** If `vertexCount < 2` return `0`. Compute `maximum` as `V * (V - 1)` (directed) or `V * (V - 1) / 2` (undirected) and return `edgeCount / maximum`.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function graphDensity(graph) {
    // TODO: return edgeCount divided by the most edges possible
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Sources and Sinks

- **Difficulty:** Basic
- **Concepts:** directed graph, in-degree 0, out-degree 0
- **Problem description:** In a directed graph, a **source** is a vertex that no arrow points at (in-degree 0), and a **sink** is a vertex from which no arrow leaves (out-degree 0). Sources are where things start, such as the first course in a prerequisite chain; sinks are where they end. Return both lists, each in the order the vertices were added to the graph. A vertex with no edges at all is both a source and a sink.
- **Input:** `graph`: a directed `Graph`.
- **Output:** An object `{ sources, sinks }` of arrays of vertices.
- **Constraints:** At most 100 vertices.
- **Example:**

  ```text
  Arrows A->B, A->C, B->C, D->C, and a lone vertex E
  Input:  findSourcesAndSinks(graph)
  Output: { sources: ['A', 'D', 'E'], sinks: ['C', 'E'] }
  ```

- **Explanation:** Nobody points at `A`, `D` or `E`, so they are sources. Nothing leaves `C` or `E`, so they are sinks. `E` is both.
- **Hints:**
  - **Hint 1:** The class can report the out-degree (`degree`) and the in-degree (`inDegree`) of a vertex.
  - **Hint 2:** One pass over `graph.vertices()` can test both conditions.
  - **Hint 3:** For each vertex: if nothing points at it (in-degree 0) put it in `sources`; if nothing leaves it (out-degree 0) put it in `sinks`. Two separate `if` tests, not `else`.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function findSourcesAndSinks(graph) {
    // TODO: return { sources, sinks }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Transpose a Directed Graph

- **Difficulty:** Intermediate
- **Concepts:** graph transpose, reversing arrows, keeping isolated vertices and weights
- **Problem description:** The **transpose** of a directed graph has the same vertices but every arrow turned around: `a -> b` becomes `b -> a`. It answers questions such as "who follows me?" when the original graph only records "whom do I follow?". Return the transpose as a **new** directed `Graph`. Keep every vertex (including vertices with no arrows), keep each arrow's weight, and do not change the original graph.
- **Input:** `graph`: a directed `Graph`.
- **Output:** A new directed `Graph`.
- **Constraints:** At most 100 vertices. The input is directed and has no self-loops.
- **Example:**

  ```text
  Arrows A->B, A->C, B->C, D->C and a lone vertex E
  Input:  transposeGraph(graph)
  Output: a directed graph with C->A, C->B, C->D, B->A and E still present
          (the new neighbors('C') is ['A', 'B', 'D'], the new neighbors('A') is [])
  ```

- **Explanation:** In the original graph `C` has three arrows pointing at it (its in-degree is 3). In the transpose `C` has three arrows leaving it (its out-degree is 3). Vertex `E` has no arrows, and must survive.
- **Hints:**
  - **Hint 1:** A new graph should start with every vertex of the old one.
  - **Hint 2:** Visit every arrow `from -> to` of the old graph.
  - **Hint 3:** Create a new directed graph and add every old vertex to it. Then visit every arrow `from -> to` of the old graph and add the arrow `to -> from` to the new graph, with the same weight.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function transposeGraph(graph) {
    // TODO: return a new directed Graph with every arrow reversed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Graph to Matrix

- **Difficulty:** Intermediate
- **Concepts:** labels versus positions, adjacency matrix from a `Graph`
- **Problem description:** A matrix is addressed by row and column **numbers**, but a `Graph` may use any labels. Convert a `Graph` into an adjacency matrix. Number the vertices `0, 1, 2, ...` in the order of `graph.vertices()`; `labels[i]` is the vertex in row and column `i`, and `matrix[i][j]` is `1` when there is an edge from `labels[i]` to `labels[j]`, else `0`. Return both.
- **Input:** `graph`: a `Graph` (directed or undirected).
- **Output:** An object `{ labels, matrix }`.
- **Constraints:** At most 100 vertices. Weights are ignored.
- **Example:**

  ```text
  Undirected A-B, B-C, plus a lone vertex D
  Input:  graphToMatrix(graph)
  Output: { labels: ['A', 'B', 'C', 'D'],
            matrix: [[0, 1, 0, 0],
                     [1, 0, 1, 0],
                     [0, 1, 0, 0],
                     [0, 0, 0, 0]] }
  ```

- **Explanation:** `A` is position 0, `B` position 1, and so on. The edge `A-B` fills cells `[0][1]` and `[1][0]`. `D` is isolated, so its row and column are all zeros.
- **Hints:**
  - **Hint 1:** You need a way from a label to its position.
  - **Hint 2:** A `Map` from label to index does that in O(1) per lookup.
  - **Hint 3:** Take the labels from `graph.vertices()` and record each label's index in a `Map`. Build a zero matrix with separate rows. Then for every label and each of its neighbours, set the cell at (position of the label, position of the neighbour) to `1`.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function graphToMatrix(graph) {
    // TODO: return { labels, matrix }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Forget the Directions

- **Difficulty:** Intermediate
- **Concepts:** directed versus undirected, symmetrising a graph, choosing a weight rule
- **Problem description:** A directed graph (one-way roads, "follows") can be turned into an undirected one by **forgetting the directions**: two vertices are joined in the new graph whenever there is an arrow between them in **either** direction. If both `a -> b` and `b -> a` exist with different weights, keep the **smaller** weight. Return a new undirected `Graph` that keeps every vertex of the original (including vertices without arrows) and leaves the original unchanged.
- **Input:** `graph`: a directed `Graph`.
- **Output:** A new undirected `Graph`.
- **Constraints:** At most 100 vertices; no self-loops.
- **Example:**

  ```text
  Arrows A->B(3), B->A(5), B->C(2), and a lone vertex D
  Input:  forgetDirections(graph)
  Output: an undirected graph with edges A-B(3) and B-C(2) and the vertex D (2 edges);
          weight('B', 'A') is 3 and hasEdge('C', 'B') is true
  ```

- **Explanation:** The two arrows between `A` and `B` collapse into one edge, and the lighter weight 3 wins. The single arrow `B -> C` becomes an edge that works both ways. `D` has no arrows but must remain a vertex.
- **Hints:**
  - **Hint 1:** Every arrow becomes an undirected edge; some arrows turn out to be the same edge.
  - **Hint 2:** Because an undirected edge is stored both ways, you can ask the new graph whether it already has the edge, and what weight it holds.
  - **Hint 3:** Create `new Graph(false)` and add every old vertex. For each arrow `from -> to` with weight `w`: if the new graph already has the edge with a weight at most `w`, skip it; otherwise `addEdge(from, to, w)`.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function forgetDirections(graph) {
    // TODO: return a new undirected Graph (smaller weight wins when both arrows exist)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Grid to Graph

- **Difficulty:** Intermediate
- **Concepts:** grid as a graph, boundary checks, vertex labels
- **Problem description:** A maze is an array of equal-length strings, where `'.'` is an open cell and `'#'` is a wall. Build an undirected `Graph` in which every **open** cell is a vertex labelled `'row,column'` (for example `'1,2'`), and two open cells are joined when they touch **up, down, left or right**. Walls are not vertices. Cells outside the grid do not exist.
- **Input:** `rows`: an array of strings made of `.` and `#`, all the same length.
- **Output:** A `Graph`.
- **Constraints:** `0 <= rows.length <= 50` and each row has at most 50 characters.
- **Example:**

  ```text
  rows = ['..#',
          '.#.',
          '...']
  Input:  buildGridGraph(rows)
  Output: 7 vertices, 6 edges; hasEdge('0,0', '0,1') is true;
          hasVertex('0,2') is false (a wall); hasEdge('1,0', '1,2') is false
  ```

- **Explanation:** Seven cells are open. Cell `(0,0)` touches `(0,1)` on its right and `(1,0)` below. The cells `(1,0)` and `(1,2)` are in the same row, but the wall `(1,1)` sits between them.
- **Hints:**
  - **Hint 1:** Add all the open cells as vertices first.
  - **Hint 2:** To create each edge once, look only to the right and downwards from every open cell.
  - **Hint 3:** Pass 1: for every `'.'` call `graph.addVertex(row + ',' + column)`. Pass 2: for every `'.'`, if the cell to its right is inside the grid and `'.'`, add that edge; do the same for the cell below.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function buildGridGraph(rows) {
    // TODO: return an undirected Graph of the open cells
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Dead Ends in a Maze

- **Difficulty:** Intermediate
- **Concepts:** degree on a grid graph, leaves
- **Problem description:** A **dead end** is an open cell of a maze with exactly **one** open neighbour: once you walk in, the only way is back. Count the dead ends of a maze given as strings of `'.'` (open) and `'#'` (wall), where neighbours are the cells directly up, down, left and right. Build the grid graph (Problem 34) and look at the degrees. A lone open cell with no neighbours is not a dead end.
- **Input:** `rows`: an array of equal-length strings of `.` and `#`.
- **Output:** The number of dead ends.
- **Constraints:** `0 <= rows.length <= 50`; each row has at most 50 characters.
- **Example:**

  ```text
  Input:  countDeadEnds(['..#', '.#.', '...'])
  Output: 2     (the cells (0,1) and (1,2))
  Input:  countDeadEnds(['.'])
  Output: 0
  Input:  countDeadEnds(['...'])
  Output: 2
  ```

- **Explanation:** In the first maze the open cells form one long corridor, and its two ends `(0,1)` and `(1,2)` have degree 1. A single open cell has degree 0, and the three-cell row has two ends.
- **Hints:**
  - **Hint 1:** A dead end is a vertex of degree 1.
  - **Hint 2:** Reuse your `buildGridGraph`, or build the graph again inside this function.
  - **Hint 3:** Build the grid graph. Then count the vertices whose degree is exactly 1.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit. Use your buildGridGraph from Problem 34 here.
  function countDeadEnds(rows) {
    // TODO: return how many open cells have exactly one open neighbour
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Build a Complete Graph

- **Difficulty:** Intermediate
- **Concepts:** complete graph, nested loops over pairs, n(n-1)/2 edges
- **Problem description:** In a **complete graph** on `n` vertices every pair of different vertices is joined by an edge. Build one as an undirected `Graph` whose vertices are the numbers `0` to `n - 1`. A complete graph is the densest possible simple graph: it has `n * (n - 1) / 2` edges and every vertex has degree `n - 1`. Make sure all `n` vertices exist even when there are no edges (`n = 1`).
- **Input:** `n`: a whole number.
- **Output:** An undirected `Graph`.
- **Constraints:** `0 <= n <= 30`.
- **Example:**

  ```text
  Input:  buildCompleteGraph(4)
  Output: vertices 0, 1, 2, 3 and the 6 edges 0-1, 0-2, 0-3, 1-2, 1-3, 2-3
  Input:  buildCompleteGraph(1)
  Output: one vertex (0) and no edges
  ```

- **Explanation:** Four vertices have `4 * 3 / 2 = 6` pairs, and every pair becomes an edge. One vertex has no pair to join, but it must still exist.
- **Hints:**
  - **Hint 1:** Each pair `(first, second)` should be handled once, not twice.
  - **Hint 2:** Let `second` start just after `first`.
  - **Hint 3:** Add every vertex from 0 to `n - 1` first. Then, for each `first`, join it to every `second` that is larger than `first`.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function buildCompleteGraph(n) {
    // TODO: return the complete graph on the vertices 0 .. n - 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Build a Star Graph

- **Difficulty:** Intermediate
- **Concepts:** star graph, hub and leaves, a tree with V-1 edges
- **Problem description:** A **star** has one centre vertex, the **hub**, joined to a number of **leaves**; the leaves are joined only to the hub. Build the star as an undirected `Graph` from the hub's label and an array of leaf labels. A star is a tree: with the hub and `k` leaves it has `k + 1` vertices and `k` edges. The hub must exist even when there are no leaves.
- **Input:** `hub`: a label. `leaves`: an array of distinct labels, none equal to `hub`.
- **Output:** An undirected `Graph`.
- **Constraints:** `0 <= leaves.length <= 100`.
- **Example:**

  ```text
  Input:  buildStarGraph('Home', ['A', 'B', 'C'])
  Output: hub 'Home' with degree 3, each leaf with degree 1, 3 edges in total
  Input:  buildStarGraph('Solo', [])
  Output: one vertex, no edges
  ```

- **Explanation:** `Home-A`, `Home-B` and `Home-C` are the only edges. The leaves know nothing of each other, so each has degree 1.
- **Hints:**
  - **Hint 1:** Every edge has the hub at one end.
  - **Hint 2:** Add the hub as a vertex first, so that the empty star works.
  - **Hint 3:** Add the hub as a vertex. Then join the hub to each leaf in turn.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function buildStarGraph(hub, leaves) {
    // TODO: return the star graph
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Is It a Regular Graph?

- **Difficulty:** Intermediate
- **Concepts:** regular graph, comparing degrees
- **Problem description:** A graph is **regular** when every vertex has the same degree. If that shared degree is `k`, the graph is `k`-regular: a complete graph on `n` vertices is `(n - 1)`-regular, and a ring (a cycle through all vertices) is 2-regular. Return `k` when the graph is regular, and `-1` when two vertices have different degrees.
- **Input:** `graph`: an undirected `Graph` with at least one vertex.
- **Output:** The common degree `k` (possibly `0`), or `-1`.
- **Constraints:** At most 100 vertices.
- **Example:**

  ```text
  Triangle 0-1, 1-2, 0-2          Output: 2
  Path 0-1, 1-2                   Output: -1   (degrees 1, 2, 1)
  One vertex and no edges         Output: 0
  ```

- **Explanation:** In the triangle every vertex has two neighbours. In the path the middle vertex has two and the ends have one, so the degrees differ.
- **Hints:**
  - **Hint 1:** Compare every vertex with the first one.
  - **Hint 2:** You can stop as soon as one degree differs.
  - **Hint 3:** Let `expected = graph.degree(first vertex)`. For every vertex, return `-1` if its degree differs from `expected`. After the loop return `expected`.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function regularDegreeOf(graph) {
    // TODO: return the common degree, or -1 if the graph is not regular
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Check a Two-Colouring

- **Difficulty:** Intermediate
- **Concepts:** bipartite graph, verifying a colouring, edges inside a group
- **Problem description:** A graph is **bipartite** when its vertices can be split into two groups with every edge going **between** the groups. Give each vertex a colour, `0` or `1`; the colouring is **valid** when no edge joins two vertices of the same colour. (Students and the courses they take form a bipartite graph.) Finding a colouring for an unknown graph needs a walk through it, but **checking** a colouring you are given only needs one look at every edge. Return whether `colorOf` is a valid two-colouring of the graph.
- **Input:** `graph`: an undirected `Graph` with string vertices. `colorOf`: a plain object from each vertex name to `0` or `1`.
- **Output:** `true` for a valid colouring, otherwise `false` (also when some vertex has no colour, or a colour other than `0` and `1`).
- **Constraints:** At most 100 vertices.
- **Example:**

  ```text
  Edges S1-C1, S1-C2, S2-C2
  Input:  isValidTwoColoring(graph, { S1: 0, S2: 0, C1: 1, C2: 1 })    Output: true
  Input:  isValidTwoColoring(graph, { S1: 0, S2: 1, C1: 1, C2: 1 })    Output: false
  ```

- **Explanation:** In the first colouring every student has colour 0 and every course colour 1, so every edge joins different colours. In the second, `S2` and `C2` both have colour 1 yet share an edge.
- **Hints:**
  - **Hint 1:** What must be true of the two ends of every edge?
  - **Hint 2:** Look at every vertex and each of its neighbours; an edge is seen from both ends, which does no harm.
  - **Hint 3:** For each vertex, return `false` unless `colorOf[vertex]` is `0` or `1`. For each neighbour, return `false` if it has the same colour. After all vertices return `true`.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function isValidTwoColoring(graph, colorOf) {
    // TODO: return true if every vertex has colour 0 or 1 and no edge joins equal colours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Clean an Edge List

- **Difficulty:** Intermediate
- **Concepts:** duplicate edges, self-loops, normalising pairs, optimizing with a `Set`
- **Problem description:** Raw data often lists the same road twice, in both directions, or includes a road from a place to itself. Clean an **undirected** edge list: drop every self-loop `[a, a]`, and keep only the first copy of each edge, where `[a, b]` and `[b, a]` count as the same edge. Return each kept edge as `[smaller, larger]`, in the order of the first appearance. A first version may compare every edge with all the edges kept so far; aim for a version that makes only one `Set` lookup per edge.
- **Input:** `edges`: an array of `[a, b]` pairs of non-negative whole numbers.
- **Output:** A new array of cleaned `[smaller, larger]` pairs.
- **Constraints:** `0 <= edges.length <= 10000`. Do not change the input array.
- **Example:**

  ```text
  Input:  cleanEdgeList([[1, 0], [0, 1], [2, 2], [1, 2], [2, 1], [0, 1]])
  Output: [[0, 1], [1, 2]]
  Input:  cleanEdgeList([[3, 3]])
  Output: []
  ```

- **Explanation:** `[1, 0]` becomes `[0, 1]`. The later `[0, 1]` copies are duplicates. `[2, 2]` is a self-loop. `[1, 2]` is kept, and `[2, 1]` repeats it.
- **Hints:**
  - **Hint 1:** First give every edge one canonical form, so that `[2, 1]` and `[1, 2]` look identical.
  - **Hint 2:** Put the smaller label first. A `Set` can remember which edges you have already kept if you turn each one into a single value.
  - **Hint 3:** For each pair skip it if the labels are equal. Compute `smaller` and `larger`, build the key `smaller + ',' + larger`, and push `[smaller, larger]` only when the key is not yet in the Set (then add the key).
- **Starter code:**

  ```js
  function cleanEdgeList(edges) {
    // TODO: return the edges without self-loops and duplicates, as [smaller, larger] pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Count Walks of Length Two

- **Difficulty:** Medium
- **Concepts:** matrix multiplication, walks, adjacency matrix power
- **Problem description:** A **walk** of length 2 from `i` to `j` is a route `i -> k -> j` through some middle vertex `k` (the vertices may repeat). If `A` is an adjacency matrix, then `A[i][k] * A[k][j]` is `1` exactly when both steps exist, so the number of walks of length 2 from `i` to `j` is the sum of that product over every `k`. This is the matrix product `A * A`. Compute it. For an undirected graph the diagonal of the result equals the degrees (walk out and straight back).
- **Input:** `matrix`: a square array of `0`s and `1`s (directed or undirected).
- **Output:** A square array of the same size where cell `[i][j]` is the number of walks of length 2 from `i` to `j`.
- **Constraints:** `0 <= matrix.length <= 50`.
- **Example:**

  ```text
  Path 0-1-2:   matrix = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
  Input:  countWalksOfLengthTwo(matrix)
  Output: [[1, 0, 1], [0, 2, 0], [1, 0, 1]]
  Directed 0->1->2:  [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
  Output: [[0, 0, 1], [0, 0, 0], [0, 0, 0]]
  ```

- **Explanation:** In the path, the only walk from 0 to 2 goes through 1 (cell `[0][2]` is 1). Vertex 1 has two ways to go out and back (via 0 or via 2), so `[1][1]` is 2, its degree. In the directed graph the single walk of length 2 is `0 -> 1 -> 2`.
- **Hints:**
  - **Hint 1:** Cell `[row][column]` needs a sum over a middle vertex.
  - **Hint 2:** That means three nested loops: `row`, `column` and `middle`.
  - **Hint 3:** Start a zero matrix with separate rows. For every `row`, `column` and `middle` add `matrix[row][middle] * matrix[middle][column]` to `product[row][column]`.
- **Starter code:**

  ```js
  function countWalksOfLengthTwo(matrix) {
    // TODO: return the matrix product matrix * matrix
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Count the Triangles

- **Difficulty:** Medium
- **Concepts:** triangle, closed walks, common neighbours, matrix counting
- **Problem description:** A **triangle** is a set of three vertices that are all joined to each other (three edges). Count the triangles of an undirected graph given as an adjacency matrix. One way: `(A * A)[i][j]` counts the common neighbours of `i` and `j`, and when `i` and `j` are also joined, every such common neighbour closes a triangle. Adding `A[i][j] * (A * A)[i][j]` over **all ordered pairs** counts each triangle 6 times (3 edges, each read in 2 orders). Any correct method is accepted.
- **Input:** `matrix`: the adjacency matrix of a valid undirected graph (symmetric, zero diagonal).
- **Output:** The number of triangles.
- **Constraints:** `0 <= matrix.length <= 50`.
- **Example:**

  ```text
  Triangle 0-1-2 with a tail 2-3:
  matrix = [[0,1,1,0], [1,0,1,0], [1,1,0,1], [0,0,1,0]]
  Input:  countTriangles(matrix)     Output: 1
  Complete graph on 4 vertices       Output: 4
  Path 0-1-2                         Output: 0
  ```

- **Explanation:** In the first graph only `{0, 1, 2}` has all three edges; the tail edge 2-3 has no common neighbour. A complete graph on 4 vertices has `4` triples, and every triple is a triangle.
- **Hints:**
  - **Hint 1:** Three vertices form a triangle when all three pairs are edges.
  - **Hint 2:** The product `A * A` from Problem 41 already counts common neighbours.
  - **Hint 3:** Build `squared = A * A`. Add `matrix[i][j] * squared[i][j]` over every `i` and `j`, then divide the total by 6.
- **Starter code:**

  ```js
  function countTriangles(matrix) {
    // TODO: return the number of triangles in the undirected graph
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Friend Suggestions

- **Difficulty:** Medium
- **Concepts:** neighbours of neighbours, mutual friends, counting with a `Map`
- **Problem description:** A social site suggests **friends of friends**: people who are not yet your friend, are not you, but share at least one friend with you. Rank them by how many **mutual friends** they have with you (most first), and break ties by name in alphabetical order (compare with `<`). Return the names of the suggestions. If the person is not in the graph or has no friends, return an empty array.
- **Input:** `graph`: an undirected `Graph` whose vertices are names (strings). `person`: a name.
- **Output:** An array of suggested names.
- **Constraints:** At most 100 vertices.
- **Example:**

  ```text
  Friendships Ana-Ben, Ana-Cy, Ben-Dee, Cy-Dee, Cy-Eve
  Input:  suggestFriends(graph, 'Ana')
  Output: ['Dee', 'Eve']
  Input:  suggestFriends(graph, 'Zed')
  Output: []
  ```

- **Explanation:** Ana's friends are Ben and Cy. Ben knows Dee, and Cy knows Dee and Eve. Dee shares two friends with Ana (Ben and Cy), Eve shares one (Cy), so Dee comes first. Ben and Cy are already Ana's friends, and Ana is herself.
- **Hints:**
  - **Hint 1:** Look at each friend, and at each friend of that friend.
  - **Hint 2:** A `Map` from candidate to mutual-friend count collects the tallies; skip yourself and your own friends.
  - **Hint 3:** For each `friend` of `person`, for each `other` of `friend`: if `other !== person` and `!graph.hasEdge(person, other)`, add 1 to `counts.get(other)`. Sort the Map's keys by count descending, then by name.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function suggestFriends(graph, person) {
    // TODO: return the friends-of-friends, most mutual friends first, ties alphabetical
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Binary Tree to Graph

- **Difficulty:** Medium
- **Concepts:** a tree is a graph, recursion over a tree, V-1 edges
- **Problem description:** A binary tree is a graph in disguise: the nodes are the vertices and each parent-child link is an undirected edge. Convert a binary tree into an undirected `Graph` whose vertices are the node values (all values are different). The empty tree (`root` is `null`) gives an empty graph. In the result, the number of edges is always one less than the number of vertices.
- **Input:** `root`: a `TreeNode` (with `value`, `left`, `right`) or `null`.
- **Output:** An undirected `Graph`.
- **Constraints:** At most 100 nodes; node values are distinct.
- **Example:**

  ```text
  Tree:        1
              / \
             2   3
            / \
           4   5
  Input:  treeToGraph(root)
  Output: vertices 1..5, edges 1-2, 1-3, 2-4, 2-5 (4 edges); degree of 2 is 3, degree of 4 is 1
  Input:  treeToGraph(null)
  Output: an empty graph
  ```

- **Explanation:** Every node except the root has exactly one parent, so there is one edge per non-root node: `5 - 1 = 4`. The degree of a node is its number of children, plus one for the parent unless it is the root.
- **Hints:**
  - **Hint 1:** Every link from a node to a non-null child is one edge.
  - **Hint 2:** A recursive helper can visit each node and handle its two children.
  - **Hint 3:** If `root` is `null` return the empty graph. Otherwise add the node as a vertex; for each non-null child call `addEdge(node.value, child.value)` and recurse into the child.
- **Starter code:**

  ```js
  class TreeNode {
    constructor(value, left = null, right = null) {
      this.value = value;
      this.left = left;
      this.right = right;
    }
  }

  // Graph is the class from the helper kit at the top of this file.
  function treeToGraph(root) {
    // TODO: return an undirected Graph with one edge per parent-child link
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Array Heap as a Graph

- **Difficulty:** Medium
- **Concepts:** heap stored in an array, parent index formula, a heap is a tree
- **Problem description:** A binary heap lives in an array: the node at index `i` has its parent at index `Math.floor((i - 1) / 2)`, and the root is index `0`. Draw each node-to-parent link as an undirected edge. Given the array, return a `Graph` whose vertices are the **values** in the array (all different) with one edge from every non-root node's value to its parent's value. An empty array gives an empty graph.
- **Input:** `heap`: an array of distinct numbers.
- **Output:** An undirected `Graph`.
- **Constraints:** `0 <= heap.length <= 100`.
- **Example:**

  ```text
  Input:  heapToGraph([1, 3, 2, 7, 4])
  Output: edges 1-3, 1-2, 3-7, 3-4 (4 edges); the neighbours of 3 are [1, 7, 4]
  Input:  heapToGraph([])
  Output: an empty graph
  ```

- **Explanation:** Index 1 (value 3) and index 2 (value 2) have parent index 0 (value 1). Index 3 (value 7) and index 4 (value 4) have parent index 1 (value 3). Five vertices and four edges: a tree.
- **Hints:**
  - **Hint 1:** The root has no parent. Every other index has one.
  - **Hint 2:** Compute the parent's index with the formula, then read the parent's value from the array.
  - **Hint 3:** Walk the array. Add every value as a vertex. For every index except 0, join its value to the value found at its parent's index (from the formula in the problem).
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function heapToGraph(heap) {
    // TODO: return the undirected Graph of the heap's parent-child links
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Count the Probes

- **Difficulty:** Medium
- **Concepts:** comparing the three shapes, counting operations, early exit
- **Problem description:** The cost table in the lesson says that "is there an edge?" costs `O(E)` in an edge list, `O(degree)` in an adjacency list and `O(1)` in a matrix. Measure it. A **probe** is one stored item you look at: one pair of the edge list, one neighbour in a list, or one matrix cell. For an undirected graph, build all three shapes from the edge list, then answer "is there an edge between `from` and `to`?" **in each shape** while counting the probes: scan in the stored order and stop at the first match. Return the three counts. Building the shapes does not count.
- **Input:** `vertexCount`, `edges` (undirected pairs, vertices `0 .. vertexCount - 1`), and the two vertices `from` and `to`.
- **Output:** An object `{ edgeList, adjacencyList, matrix }` of probe counts.
- **Constraints:** `1 <= vertexCount <= 1000`; every label is in range; no self-loops or repeated pairs. In the adjacency list, neighbours are stored in the order the edges mention them.
- **Example:**

  ```text
  edges = [[0, 1], [0, 2], [1, 2], [2, 3]], vertexCount = 5
  Input:  countProbes(5, edges, 2, 3)
  Output: { edgeList: 4, adjacencyList: 3, matrix: 1 }
  Input:  countProbes(5, edges, 0, 3)      (there is no such edge)
  Output: { edgeList: 4, adjacencyList: 2, matrix: 1 }
  ```

- **Explanation:** For `2, 3` the edge list is scanned through all four pairs. Vertex 2 lists `[0, 1, 3]`, so three neighbours are examined. The matrix reads one cell. For the missing edge `0, 3` the edge list is scanned completely (4), vertex 0 lists `[1, 2]` (2 probes), and the matrix still needs 1.
- **Hints:**
  - **Hint 1:** Three separate scans, each with its own counter.
  - **Hint 2:** An edge-list pair matches in either order. Stop scanning at the first match.
  - **Hint 3:** Build `adjacency` and `matrix` from the edges. Edge list: add 1 per pair until a pair equals `{from, to}` in either order. List: add 1 per neighbour in `adjacency[from]` until it equals `to`. Matrix: always 1.
- **Starter code:**

  ```js
  function countProbes(vertexCount, edges, from, to) {
    // TODO: return { edgeList, adjacencyList, matrix } probe counts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Build a Circulant Graph

- **Difficulty:** Medium
- **Concepts:** regular graphs, wrap-around with `%`, ring as a special case
- **Problem description:** Put `n` vertices on a circle numbered `0` to `n - 1`. In the **circulant graph** `C(n, k)` (with `k` even) each vertex is joined to the `k / 2` vertices after it and the `k / 2` vertices before it, wrapping around the end of the circle. With `k = 2` this is the ring. Every vertex gets exactly `k` neighbours, so the graph is `k`-regular. Build it as an undirected `Graph`; all `n` vertices must exist.
- **Input:** `n`: number of vertices. `k`: an even number with `0 <= k < n`.
- **Output:** An undirected `Graph`.
- **Constraints:** `1 <= n <= 60`; `k` is even and `k < n`.
- **Example:**

  ```text
  Input:  buildCirculantGraph(6, 2)
  Output: the ring 0-1-2-3-4-5-0: 6 edges, every degree 2
  Input:  buildCirculantGraph(5, 4)
  Output: every vertex joined to all 4 others: the complete graph on 5 vertices (10 edges)
  Input:  buildCirculantGraph(7, 0)
  Output: 7 vertices and no edges
  ```

- **Explanation:** In `C(6, 2)` vertex 5 is joined to 0 because `(5 + 1) % 6` wraps to 0. In `C(5, 4)` each vertex reaches 2 steps in each direction, which covers every other vertex.
- **Hints:**
  - **Hint 1:** Joining each vertex to the next `k / 2` vertices after it is enough, because the others are covered when those vertices take their turn.
  - **Hint 2:** The operator `%` wraps a position back to the start of the circle.
  - **Hint 3:** Add every vertex first. Then for each vertex and for every `step` from 1 to `k / 2`, join the vertex to the one `step` places further round the circle, using `%` with `n` to wrap past the end.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function buildCirculantGraph(n, k) {
    // TODO: return the k-regular circulant graph on n vertices
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Can These Degrees Form a Graph?

- **Difficulty:** Medium
- **Concepts:** degree sequences, handshake rule is not enough, Havel-Hakimi
- **Problem description:** Given a list of degrees, decide whether some simple undirected graph (no self-loops, no repeated edges) has exactly those degrees. An even sum is necessary (Problem 8) but not enough: `[3, 3, 1, 1]` has an even sum, yet no graph exists. The **Havel-Hakimi** method decides it. Take the largest degree `d` out of the list, and join that vertex to the next `d` largest ones, which lowers each of them by 1. If this is ever impossible (fewer than `d` vertices left, or a degree would go below 0), the answer is `false`. Repeat until the list is empty or all zeros (`true`).
- **Input:** `degrees`: an array of non-negative whole numbers. Do not change it.
- **Output:** `true` if a simple graph with exactly these degrees exists, otherwise `false`.
- **Constraints:** `0 <= degrees.length <= 100`.
- **Example:**

  ```text
  Input:  isGraphicalSequence([3, 2, 2, 1])    Output: true    (a triangle with a tail)
  Input:  isGraphicalSequence([3, 3, 1, 1])    Output: false
  Input:  isGraphicalSequence([1, 1, 1])       Output: false   (odd sum)
  Input:  isGraphicalSequence([])              Output: true
  ```

- **Explanation:** For `[3, 2, 2, 1]` remove 3 and lower the next three: `[1, 1, 0]`; remove 1 and lower the next one: `[0, 0]`; all zeros, so `true`. For `[3, 3, 1, 1]` remove 3 and lower the next three: `[2, 0, 0]`; now the 2 needs two partners but both others are already 0, and lowering them would give `-1`.
- **Hints:**
  - **Hint 1:** Work on a copy of the array.
  - **Hint 2:** Each round starts by sorting from largest to smallest.
  - **Hint 3:** Repeat while items remain: sort descending, remove the first item `d`; if `d` is more than the number of items left return `false`; subtract 1 from the first `d` items, returning `false` if one becomes negative. When the list runs out, return `true`.
- **Starter code:**

  ```js
  function isGraphicalSequence(degrees) {
    // TODO: return true if a simple undirected graph has exactly these degrees
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Bipartite by Construction

- **Difficulty:** Medium
- **Concepts:** complete bipartite graph, two vertex groups, no edge inside a group
- **Problem description:** The **complete bipartite graph** `K(m, n)` has a left group of `m` vertices and a right group of `n` vertices. Every left vertex is joined to every right vertex, and there are **no** edges inside a group. Because the graph is built from two groups, it is bipartite by construction: colouring the left group `0` and the right group `1` is always a valid two-colouring (Problem 39). Build it as an undirected `Graph` with the vertices `'L0' ... 'L(m-1)'` on the left and `'R0' ... 'R(n-1)'` on the right. Both groups must exist even when the other is empty.
- **Input:** `leftCount` and `rightCount`: whole numbers.
- **Output:** An undirected `Graph`.
- **Constraints:** `0 <= leftCount, rightCount <= 30`.
- **Example:**

  ```text
  Input:  buildCompleteBipartite(2, 3)
  Output: 5 vertices and 2 * 3 = 6 edges; degree of every L vertex is 3, of every R vertex is 2;
          hasEdge('L0', 'L1') is false
  Input:  buildCompleteBipartite(0, 3)
  Output: 3 vertices (R0, R1, R2) and no edges
  ```

- **Explanation:** Each of the 2 left vertices has an edge to each of the 3 right vertices: 6 edges. No two `L` vertices are joined, and no two `R` vertices either.
- **Hints:**
  - **Hint 1:** What are the two kinds of vertex, and which pairs become edges?
  - **Hint 2:** Add the vertices of both groups first, so an empty group does not hide the other.
  - **Hint 3:** Add the left vertices and the right vertices first. Then join every left vertex to every right vertex with a nested loop.
- **Starter code:**

  ```js
  // Graph is the class from the helper kit at the top of this file.
  function buildCompleteBipartite(leftCount, rightCount) {
    // TODO: return the complete bipartite graph K(leftCount, rightCount)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a Graph Class

- **Difficulty:** Medium
- **Concepts:** class design, keeping a running edge count correct, converting to an edge list
- **Problem description:** Write a complete `Graph` class. The constructor and `addVertex` are given. Implement the rest so that `edgeCount()` is answered in O(1) by a **running counter** `edgeTotal` that every mutating method keeps correct: adding an edge that is already present must **not** raise it, and removing a missing edge must not lower it. The methods:

  | Method | Behaviour |
  |---|---|
  | `addEdge(from, to, weight = 1)` | throws for a self-loop; creates missing vertices; stores `from -> to` (and `to -> from` when undirected); re-adding an edge only updates its weight |
  | `hasEdge(from, to)` | `true` or `false`, also for unknown vertices |
  | `removeEdge(from, to)` | removes the edge, returns `true`; returns `false` if it did not exist |
  | `neighbors(vertex)` | array of neighbours, `[]` for an unknown vertex |
  | `degree(vertex)` | number of neighbours (out-degree if directed), `0` for an unknown vertex |
  | `edgeCount()` | the number of edges, from `edgeTotal` |
  | `toEdgeList()` | array of `[from, to]` pairs: every arrow if directed, every edge **once** if undirected |
  | `density()` | edges divided by the most edges possible; `0` for fewer than two vertices |

- **Input:** Method calls on a `Graph`.
- **Output:** As in the table.
- **Constraints:** At most 100 vertices. `toEdgeList` lists vertices in insertion order and neighbours in insertion order.
- **Example:**

  ```text
  const graph = new Graph();
  graph.addEdge('A', 'B');  graph.addEdge('B', 'C');  graph.addEdge('A', 'C');
  graph.edgeCount()            ->  3
  graph.addEdge('B', 'A');     (already there)       graph.edgeCount()  ->  3
  graph.removeEdge('A', 'B')   ->  true              graph.edgeCount()  ->  2
  graph.toEdgeList()           ->  [['A', 'C'], ['B', 'C']]
  graph.density()              ->  0.6666666666666666
  ```

- **Explanation:** Adding `B-A` again finds the edge present, so the counter stays 3. After removing `A-B`, two edges remain. `toEdgeList` visits `A` (neighbour `C`) and `B` (neighbour `C`; `A` is no longer a neighbour), listing each undirected edge once.
- **Hints:**
  - **Hint 1:** Ask `hasEdge` **before** you change anything, so you know whether the edge is new.
  - **Hint 2:** For an undirected edge, a vertex that has been fully processed in `toEdgeList` already reported all its edges.
  - **Hint 3:** `addEdge`: check the self-loop, remember `isNew = !this.hasEdge(from, to)`, store the entries, and add 1 to `edgeTotal` only if `isNew`. `toEdgeList`: keep a `Set` of finished vertices and skip a neighbour already in it (undirected only).
- **Starter code:**

  ```js
  class Graph {
    constructor(isDirected = false) {
      this.isDirected = isDirected;
      this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
      this.edgeTotal = 0; // must always equal the number of edges
    }

    addVertex(vertex) {
      if (!this.adjacency.has(vertex)) {
        this.adjacency.set(vertex, new Map());
      }
    }

    addEdge(from, to, weight = 1) {
      // TODO: reject self-loops, store the edge, raise edgeTotal only for a new edge
    }

    hasEdge(from, to) {
      // TODO: true if the edge exists (also false for unknown vertices)
    }

    removeEdge(from, to) {
      // TODO: remove the edge and lower edgeTotal; return false if there was none
    }

    neighbors(vertex) {
      // TODO: array of neighbours, [] for an unknown vertex
    }

    degree(vertex) {
      // TODO: number of neighbours, 0 for an unknown vertex
    }

    edgeCount() {
      // TODO: answer from edgeTotal
    }

    toEdgeList() {
      // TODO: every arrow if directed, every edge once if undirected
    }

    density() {
      // TODO: edges / most possible edges, 0 for fewer than two vertices
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can draw a graph from an edge list and give its vertex count, edge count and every degree. (Problems 1, 5, 6)
- [ ] I can explain out-degree and in-degree, and compute both from a matrix or a `Graph`. (Problems 7, 30)
- [ ] I can use the handshake rule to find the edge count from the degrees, and say why an edge list needs the vertex count. (Problems 6, 8, 16)
- [ ] I can convert between the edge list, the adjacency list and the adjacency matrix in every direction. (Problems 9-15)
- [ ] I can check whether an edge exists in each shape and say what it costs. (Problems 3, 4, 46)
- [ ] I can check that a list of vertices is a path or a cycle, and add up the weights along a route. (Problems 19-21)
- [ ] I can write `addEdge`, `removeEdge` and `removeVertex` for a `Graph` class, undirected and directed, and keep `edgeCount` correct. (Problems 22, 23, 26, 27, 50)
- [ ] I can compute density and the most edges possible, and recognise a graph that is certainly disconnected. (Problems 24, 29)
- [ ] I can transpose a directed graph, forget its directions, and find sources and sinks. (Problems 30, 31, 33)
- [ ] I can build a graph from text, from a grid, from a binary tree and from a heap array. (Problems 28, 34, 35, 44, 45)
- [ ] I can build complete, star, circulant and complete bipartite graphs, and check regularity and a two-colouring. (Problems 36-39, 47, 49)
- [ ] I can multiply an adjacency matrix to count walks and triangles, and say what each cell counts. (Problems 41, 42)
- [ ] I can clean raw edges, rank friend suggestions and decide whether degrees can form a graph. (Problems 40, 43, 48)

## Solutions and Explanations

### Solution 01: Count Vertices and Edges

```js
const assert = require('node:assert/strict');

function describeEdgeList(edges) {
  const seen = new Set();
  for (const [from, to] of edges) {
    seen.add(from);
    seen.add(to);
  }
  return { vertices: seen.size, edges: edges.length };
}

assert.deepEqual(describeEdgeList([[0, 1], [1, 2], [0, 2]]), { vertices: 3, edges: 3 });
assert.deepEqual(describeEdgeList([]), { vertices: 0, edges: 0 });
assert.deepEqual(describeEdgeList([['A', 'B'], ['B', 'C']]), { vertices: 3, edges: 2 });
assert.deepEqual(describeEdgeList([[7, 9]]), { vertices: 2, edges: 1 }); // additional test: labels need not start at 0
console.log('Solution 01: all tests passed');
```

**Approach:** A `Set` keeps each value once, so adding both ends of every pair leaves exactly the distinct vertices. The number of edges is the number of pairs. A vertex that appears in no pair never reaches the Set, which is the weakness of an edge list.

**Dry run:** `describeEdgeList([[0, 1], [1, 2], [0, 2]])`:

| Step | Pair | `seen` afterwards |
|---|---|---|
| start | | `{}` |
| 1 | `[0, 1]` | `{0, 1}` |
| 2 | `[1, 2]` | `{0, 1, 2}` |
| 3 | `[0, 2]` | `{0, 1, 2}` (nothing new) |
| return | | `{ vertices: 3, edges: 3 }` |

**Time complexity:** O(E), where E is the number of pairs: each pair is read once and Set insertion is O(1) on average.

**Space complexity:** O(V) auxiliary for the Set of distinct vertices.

**Edge cases:** The empty list gives `0` and `0`. Labels may be strings or any numbers, because a Set does not care.

**Additional test:** `[[7, 9]]` has 2 vertices and 1 edge (asserted above).

### Solution 02: Neighbours of a Vertex

```js
const assert = require('node:assert/strict');

function neighborsOf(adjacency, vertex) {
  if (vertex < 0 || vertex >= adjacency.length) {
    return []; // the vertex does not exist, so it has no neighbours
  }
  return [...adjacency[vertex]]; // a copy, so the caller cannot damage the graph
}

const adjacency = [[1, 2], [0], [0]];
assert.deepEqual(neighborsOf(adjacency, 0), [1, 2]);
assert.deepEqual(neighborsOf(adjacency, 3), []);
assert.deepEqual(neighborsOf(adjacency, -1), []);
const result = neighborsOf(adjacency, 0); // additional test: the result is a copy
result.push(99);
assert.deepEqual(adjacency[0], [1, 2]);
assert.deepEqual(neighborsOf([], 0), []);
console.log('Solution 02: all tests passed');
```

**Approach:** Guard first: a vertex number below `0` or at least `adjacency.length` is not in the graph. Otherwise read `adjacency[vertex]` and spread it into a fresh array. Returning the stored array itself would let a caller who pushes onto the result change the graph.

**Dry run:**

| Call | `vertex < 0` | `vertex >= adjacency.length` | Returned |
|---|---|---|---|
| `neighborsOf(adjacency, 0)` | false | false (`0 >= 3`) | copy of `[1, 2]` |
| `neighborsOf(adjacency, 3)` | false | true (`3 >= 3`) | `[]` |
| `neighborsOf(adjacency, -1)` | true | | `[]` |

**Time complexity:** O(d), where d is the number of neighbours copied (O(1) for the guard).

**Space complexity:** O(d) for the new array.

**Edge cases:** An empty graph has no valid vertex, so every call returns `[]`. A vertex with no neighbours returns an empty (but new) array.

**Additional test:** Pushing onto the result leaves `adjacency[0]` equal to `[1, 2]` (asserted above).

### Solution 03: Edge Check in a Matrix

```js
const assert = require('node:assert/strict');

function matrixHasEdge(matrix, from, to) {
  const size = matrix.length;
  if (from < 0 || from >= size || to < 0 || to >= size) {
    return false; // reading outside the matrix would give undefined or crash
  }
  return matrix[from][to] === 1;
}

const matrix = [
  [0, 1, 0],
  [0, 0, 1],
  [0, 0, 0],
];
assert.equal(matrixHasEdge(matrix, 0, 1), true);
assert.equal(matrixHasEdge(matrix, 1, 0), false); // an arrow only goes one way
assert.equal(matrixHasEdge(matrix, 2, 5), false);
assert.equal(matrixHasEdge(matrix, -1, 0), false); // additional test: negative vertex
assert.equal(matrixHasEdge([], 0, 0), false);
console.log('Solution 03: all tests passed');
```

**Approach:** The edge `from -> to` lives in exactly one cell, row `from` and column `to`, so one comparison answers the question. The guard keeps the read inside the grid. This single read is why the matrix is the fastest shape for "does this edge exist?".

**Dry run:**

| Call | Guard (both in `0..2`?) | Cell read | Returned |
|---|---|---|---|
| `(matrix, 0, 1)` | yes | `matrix[0][1] = 1` | `true` |
| `(matrix, 1, 0)` | yes | `matrix[1][0] = 0` | `false` |
| `(matrix, 2, 5)` | no (`5 >= 3`) | none | `false` |

**Time complexity:** O(1). Two comparisons and one read, whatever the size of the graph.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty matrix has no valid vertex. Negative numbers are rejected by the guard.

**Additional test:** `matrixHasEdge(matrix, -1, 0)` is `false` (asserted above).

### Solution 04: Edge Check in an Edge List

```js
const assert = require('node:assert/strict');

function edgeListHasEdge(edges, from, to, isDirected) {
  for (const [first, second] of edges) {
    if (first === from && second === to) {
      return true;
    }
    if (!isDirected && first === to && second === from) {
      return true; // an undirected pair also works backwards
    }
  }
  return false;
}

const edges = [[0, 1], [1, 2]];
assert.equal(edgeListHasEdge(edges, 2, 1, false), true);
assert.equal(edgeListHasEdge(edges, 2, 1, true), false);
assert.equal(edgeListHasEdge(edges, 0, 2, false), false);
assert.equal(edgeListHasEdge([], 0, 1, false), false);
assert.equal(edgeListHasEdge([['A', 'B']], 'A', 'B', true), true); // additional test: string labels
console.log('Solution 04: all tests passed');
```

**Approach:** There is no index to jump to, so scan. Each pair is compared in the order given, and for an undirected graph also in the reversed order. The first match ends the search with `true`; only after every pair has failed do we answer `false`.

**Dry run:** `edgeListHasEdge([[0, 1], [1, 2]], 2, 1, false)`:

| Pair | `first === 2 && second === 1` | `!isDirected && first === 1 && second === 2` | Result |
|---|---|---|---|
| `[0, 1]` | false | false (`first` is 0) | continue |
| `[1, 2]` | false | **true** | return `true` |

With `isDirected` set to `true` the second test is never allowed, both pairs fail and the answer is `false`.

**Time complexity:** O(E), where E is the number of pairs, in the worst case (no match or a match at the end).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives `false`. Strings work because `===` compares them by value.

**Additional test:** `edgeListHasEdge([['A', 'B']], 'A', 'B', true)` is `true` (asserted above).

### Solution 05: Degrees from an Adjacency List

```js
const assert = require('node:assert/strict');

function degreesFromList(adjacency) {
  const degrees = [];
  for (const neighbors of adjacency) {
    degrees.push(neighbors.length); // one stored neighbour per edge touching this vertex
  }
  return degrees;
}

assert.deepEqual(degreesFromList([[1, 2], [0, 2], [0, 1, 3], [2], []]), [2, 2, 3, 1, 0]);
assert.deepEqual(degreesFromList([[1, 2], [2], []]), [2, 1, 0]); // directed: out-degrees
assert.deepEqual(degreesFromList([]), []);
assert.deepEqual(degreesFromList([[]]), [0]); // additional test: one isolated vertex
console.log('Solution 05: all tests passed');
```

**Approach:** In an adjacency list every edge at a vertex is one entry in that vertex's list, so the degree is just the list's length. We walk over the lists in order and record each length. In a directed graph the list holds only the arrows that leave the vertex, so the same code gives out-degrees.

**Dry run:** `[[1, 2], [0, 2], [0, 1, 3], [2], []]`:

| List | `neighbors.length` | `degrees` afterwards |
|---|---|---|
| `[1, 2]` | 2 | `[2]` |
| `[0, 2]` | 2 | `[2, 2]` |
| `[0, 1, 3]` | 3 | `[2, 2, 3]` |
| `[2]` | 1 | `[2, 2, 3, 1]` |
| `[]` | 0 | `[2, 2, 3, 1, 0]` |

**Time complexity:** O(V), where V is the number of vertices: one length read per list.

**Space complexity:** O(V) for the result array (O(1) beyond the output).

**Edge cases:** No vertices gives `[]`. An isolated vertex has an empty list and degree `0`.

**Additional test:** `degreesFromList([[]])` is `[0]` (asserted above).

### Solution 06: Degrees from an Edge List

```js
const assert = require('node:assert/strict');

function degreesFromEdges(vertexCount, edges) {
  const degrees = new Array(vertexCount).fill(0);
  for (const [first, second] of edges) {
    degrees[first] += 1; // every edge touches two vertices
    degrees[second] += 1;
  }
  return degrees;
}

assert.deepEqual(degreesFromEdges(5, [[0, 1], [0, 2], [1, 2], [2, 3]]), [2, 2, 3, 1, 0]);
assert.deepEqual(degreesFromEdges(3, []), [0, 0, 0]);
assert.deepEqual(degreesFromEdges(0, []), []);
assert.deepEqual(degreesFromEdges(4, [[0, 1], [0, 2], [0, 3]]), [3, 1, 1, 1]); // additional test: a star
console.log('Solution 06: all tests passed');
```

**Approach:** Start with one counter per vertex, all `0`. Each undirected edge `[a, b]` is one end at `a` and one end at `b`, so it adds `1` to both counters. Vertices that appear in no pair keep `0`, which is correct and is the reason the vertex count is an input.

**Dry run:** `degreesFromEdges(5, [[0, 1], [0, 2], [1, 2], [2, 3]])`:

| Step | Pair | `degrees` afterwards |
|---|---|---|
| start | | `[0, 0, 0, 0, 0]` |
| 1 | `[0, 1]` | `[1, 1, 0, 0, 0]` |
| 2 | `[0, 2]` | `[2, 1, 1, 0, 0]` |
| 3 | `[1, 2]` | `[2, 2, 2, 0, 0]` |
| 4 | `[2, 3]` | `[2, 2, 3, 1, 0]` |

**Time complexity:** O(V + E): creating the array costs V, each edge costs O(1).

**Space complexity:** O(V) for the result.

**Edge cases:** No edges gives all zeros; no vertices gives `[]`.

**Additional test:** A star with hub 0 gives `[3, 1, 1, 1]` (asserted above).

### Solution 07: Out-Degree and In-Degree from a Matrix

```js
const assert = require('node:assert/strict');

function degreesFromMatrix(matrix) {
  const size = matrix.length;
  const outgoing = new Array(size).fill(0);
  const incoming = new Array(size).fill(0);
  for (let row = 0; row < size; row += 1) {
    for (let column = 0; column < size; column += 1) {
      outgoing[row] += matrix[row][column]; // the row lists the arrows leaving this vertex
      incoming[column] += matrix[row][column]; // the column lists the arrows arriving at it
    }
  }
  return { outgoing, incoming };
}

const matrix = [
  [0, 1, 1],
  [0, 0, 1],
  [0, 0, 0],
];
assert.deepEqual(degreesFromMatrix(matrix), { outgoing: [2, 1, 0], incoming: [0, 1, 2] });
assert.deepEqual(degreesFromMatrix([]), { outgoing: [], incoming: [] });
assert.deepEqual(degreesFromMatrix([[0, 1], [1, 0]]), { outgoing: [1, 1], incoming: [1, 1] }); // additional test: symmetric
console.log('Solution 07: all tests passed');
```

**Approach:** A cell `matrix[row][column]` being `1` is one arrow from `row` to `column`. It counts once as leaving `row` and once as arriving at `column`, so a single pass over every cell fills both arrays. For an undirected (symmetric) matrix the two arrays are equal, and each equals the ordinary degree.

**Dry run:** the 3 by 3 example, row by row:

| After row | `outgoing` | `incoming` |
|---|---|---|
| start | `[0, 0, 0]` | `[0, 0, 0]` |
| row 0 (`0 1 1`) | `[2, 0, 0]` | `[0, 1, 1]` |
| row 1 (`0 0 1`) | `[2, 1, 0]` | `[0, 1, 2]` |
| row 2 (`0 0 0`) | `[2, 1, 0]` | `[0, 1, 2]` |

**Time complexity:** O(V²): every cell of the V by V matrix is read once.

**Space complexity:** O(V) for the two result arrays.

**Edge cases:** An empty matrix returns two empty arrays. A symmetric matrix gives equal lists.

**Additional test:** `[[0, 1], [1, 0]]` gives `[1, 1]` for both lists (asserted above).

### Solution 08: Edges from Degrees

```js
const assert = require('node:assert/strict');

function edgesFromDegrees(degrees) {
  let total = 0;
  for (const degree of degrees) {
    total += degree;
  }
  if (total % 2 !== 0) {
    throw new RangeError('the degrees must add up to an even number, got ' + total);
  }
  return total / 2; // every edge was counted once at each of its two ends
}

assert.equal(edgesFromDegrees([2, 2, 3, 1, 0]), 4);
assert.equal(edgesFromDegrees([1, 1]), 1);
assert.throws(() => edgesFromDegrees([1, 1, 1]), RangeError);
assert.equal(edgesFromDegrees([]), 0); // additional test: no vertices, no edges
assert.equal(edgesFromDegrees([0, 0, 0]), 0);
console.log('Solution 08: all tests passed');
```

**Approach:** Each edge adds `1` to the degree of both its ends, so the degrees add up to `2 * edges`. Dividing the total by 2 recovers the edge count. If the total is odd, ends cannot be paired up into edges, so no such graph exists and we report that with a `RangeError` instead of returning a fraction.

**Dry run:** `edgesFromDegrees([2, 2, 3, 1, 0])`:

| After adding | `total` |
|---|---|
| 2 | 2 |
| 2 | 4 |
| 3 | 7 |
| 1 | 8 |
| 0 | 8 |

`8 % 2` is `0`, so the answer is `8 / 2 = 4`. For `[1, 1, 1]` the total is `3` and `3 % 2` is `1`, so the error is thrown.

**Time complexity:** O(V): one pass over the degrees.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No vertices or all-zero degrees give `0`. An even sum is necessary but not sufficient for a graph to exist (Problem 48 explores this).

**Additional test:** `edgesFromDegrees([])` is `0` (asserted above).

### Solution 09: Edge List to Matrix

```js
const assert = require('node:assert/strict');

function edgesToMatrix(vertexCount, edges, isDirected) {
  const matrix = [];
  for (let row = 0; row < vertexCount; row += 1) {
    matrix.push(new Array(vertexCount).fill(0)); // a new row every time, never a shared one
  }
  for (const [from, to] of edges) {
    matrix[from][to] = 1;
    if (!isDirected) {
      matrix[to][from] = 1; // the mirror cell of an undirected edge
    }
  }
  return matrix;
}

assert.deepEqual(edgesToMatrix(3, [[0, 1], [1, 2]], false), [[0, 1, 0], [1, 0, 1], [0, 1, 0]]);
assert.deepEqual(edgesToMatrix(3, [[0, 1], [1, 2]], true), [[0, 1, 0], [0, 0, 1], [0, 0, 0]]);
assert.deepEqual(edgesToMatrix(0, [], false), []);
const separate = edgesToMatrix(2, [], false); // additional test: the rows are independent
separate[0][0] = 7;
assert.equal(separate[1][0], 0);
console.log('Solution 09: all tests passed');
```

**Approach:** First build V rows of V zeros, each created by its own `new Array(...).fill(0)` so changing one cell cannot change another row. Then mark `matrix[from][to]` for each edge, and the mirror cell as well when the graph is undirected. Cells for vertices without edges simply stay `0`.

**Dry run:** `edgesToMatrix(3, [[0, 1], [1, 2]], false)`:

| Step | Cells set | Matrix afterwards |
|---|---|---|
| start | none | `[[0,0,0],[0,0,0],[0,0,0]]` |
| pair `[0, 1]` | `[0][1]`, `[1][0]` | `[[0,1,0],[1,0,0],[0,0,0]]` |
| pair `[1, 2]` | `[1][2]`, `[2][1]` | `[[0,1,0],[1,0,1],[0,1,0]]` |

**Time complexity:** O(V² + E): building the grid costs V², each edge O(1).

**Space complexity:** O(V²) for the matrix, whatever the number of edges.

**Edge cases:** No vertices gives `[]`. No edges gives an all-zero matrix.

**Additional test:** Writing to `separate[0][0]` leaves `separate[1][0]` at `0`, which proves the rows are separate arrays (asserted above).

### Solution 10: Matrix to Edge List

```js
const assert = require('node:assert/strict');

function matrixToEdges(matrix, isDirected) {
  const edges = [];
  for (let from = 0; from < matrix.length; from += 1) {
    const firstColumn = isDirected ? 0 : from + 1; // undirected: only cells above the diagonal
    for (let to = firstColumn; to < matrix.length; to += 1) {
      if (matrix[from][to] === 1) {
        edges.push([from, to]);
      }
    }
  }
  return edges;
}

assert.deepEqual(matrixToEdges([[0, 1, 1], [1, 0, 0], [1, 0, 0]], false), [[0, 1], [0, 2]]);
assert.deepEqual(matrixToEdges([[0, 1, 0], [0, 0, 1], [1, 0, 0]], true), [[0, 1], [1, 2], [2, 0]]);
assert.deepEqual(matrixToEdges([], false), []);
assert.deepEqual(matrixToEdges([[0, 1], [1, 0]], true), [[0, 1], [1, 0]]); // additional test: two arrows, not one edge
console.log('Solution 10: all tests passed');
```

**Approach:** A directed edge is one cell, so every `1` is listed; the inner loop starts at column `0`. An undirected edge occupies two mirror cells, so we read only those above the diagonal: the inner loop starts at `from + 1`, which also skips the diagonal. Scanning row by row gives a predictable order.

**Dry run:** `matrixToEdges([[0, 1, 1], [1, 0, 0], [1, 0, 0]], false)`:

| `from` | Columns read (`from + 1` onward) | Cells | Edges pushed |
|---|---|---|---|
| 0 | 1, 2 | `1`, `1` | `[0, 1]`, `[0, 2]` |
| 1 | 2 | `0` | none |
| 2 | (none) | | none |

**Time complexity:** O(V²): the scan reads every cell once (about half of them when undirected).

**Space complexity:** O(E) for the result.

**Edge cases:** An empty matrix gives `[]`. The same symmetric matrix read as directed gives both `[0, 1]` and `[1, 0]`: the flag decides what the matrix means.

**Additional test:** `[[0, 1], [1, 0]]` read as directed is two arrows (asserted above).

### Solution 11: Edge List to Adjacency List

```js
const assert = require('node:assert/strict');

function edgesToAdjacencyList(vertexCount, edges) {
  const adjacency = [];
  for (let vertex = 0; vertex < vertexCount; vertex += 1) {
    adjacency.push([]); // a separate empty list for every vertex
  }
  for (const [from, to] of edges) {
    adjacency[from].push(to);
    adjacency[to].push(from); // an undirected edge is written at both ends
  }
  return adjacency;
}

assert.deepEqual(edgesToAdjacencyList(4, [[0, 1], [0, 2], [2, 3]]), [[1, 2], [0], [0, 3], [2]]);
assert.deepEqual(edgesToAdjacencyList(3, []), [[], [], []]);
assert.deepEqual(edgesToAdjacencyList(0, []), []);
const lists = edgesToAdjacencyList(2, [[0, 1]]); // additional test: the lists are different arrays
assert.notEqual(lists[0], lists[1]);
console.log('Solution 11: all tests passed');
```

**Approach:** Create every list first, so vertices without edges still get an empty list. Then read each pair once and write it at **both** ends, because in an undirected graph each endpoint must find the other in its own list. The order inside a list follows the order of the edges.

**Dry run:** `edgesToAdjacencyList(3, [[0, 1], [1, 2]])`:

| Step | Pair | Action | `adjacency` afterwards |
|---|---|---|---|
| start | | three empty lists | `[[], [], []]` |
| 1 | `[0, 1]` | push 1 onto list 0, push 0 onto list 1 | `[[1], [0], []]` |
| 2 | `[1, 2]` | push 2 onto list 1, push 1 onto list 2 | `[[1], [0, 2], [1]]` |

**Time complexity:** O(V + E): V lists are created and each edge costs two pushes.

**Space complexity:** O(V + E) for the result (2E entries plus V lists).

**Edge cases:** No edges gives V empty lists. No vertices gives `[]`.

**Additional test:** `lists[0]` and `lists[1]` are different arrays (asserted above); `fill([])` would have made them the same.

### Solution 12: Adjacency List to Edge List

```js
const assert = require('node:assert/strict');

function adjacencyListToEdges(adjacency) {
  const edges = [];
  for (let from = 0; from < adjacency.length; from += 1) {
    for (const to of adjacency[from]) {
      if (to > from) {
        edges.push([from, to]); // the sighting from the smaller end counts; the other is skipped
      }
    }
  }
  return edges;
}

assert.deepEqual(adjacencyListToEdges([[1, 2], [0, 2], [0, 1, 3], [2], []]), [[0, 1], [0, 2], [1, 2], [2, 3]]);
assert.deepEqual(adjacencyListToEdges([[], []]), []);
assert.deepEqual(adjacencyListToEdges([]), []);
assert.deepEqual(adjacencyListToEdges([[2, 1], [0, 2], [1, 0]]), [[0, 2], [0, 1], [1, 2]]); // additional test: list order is kept
console.log('Solution 12: all tests passed');
```

**Approach:** Each undirected edge is stored twice, once in the list of each end. Of the two sightings, exactly one is seen from the smaller vertex, so accepting only `to > from` lists every edge exactly once. Walking vertices in order and lists in stored order makes the output order predictable.

**Dry run:** `[[1, 2], [0, 2], [0, 1, 3], [2], []]`:

| `from` | `to` | `to > from` | Pushed |
|---|---|---|---|
| 0 | 1 | yes | `[0, 1]` |
| 0 | 2 | yes | `[0, 2]` |
| 1 | 0 | no | |
| 1 | 2 | yes | `[1, 2]` |
| 2 | 0, 1 | no, no | |
| 2 | 3 | yes | `[2, 3]` |
| 3 | 2 | no | |

Vertex 4 has an empty list and adds nothing.

**Time complexity:** O(V + E): every list entry (2E of them) is looked at once.

**Space complexity:** O(E) for the result.

**Edge cases:** Isolated vertices contribute nothing. A directed graph would **lose** arrows that point to smaller vertices: this function is for undirected graphs only.

**Additional test:** For `[[2, 1], [0, 2], [1, 0]]` the order follows the stored lists, giving `[[0, 2], [0, 1], [1, 2]]` (asserted above).

### Solution 13: Adjacency List to Matrix

```js
const assert = require('node:assert/strict');

function adjacencyListToMatrix(adjacency) {
  const size = adjacency.length;
  const matrix = [];
  for (let row = 0; row < size; row += 1) {
    matrix.push(new Array(size).fill(0)); // one separate row per vertex
  }
  for (let from = 0; from < size; from += 1) {
    for (const to of adjacency[from]) {
      matrix[from][to] = 1;
    }
  }
  return matrix;
}

assert.deepEqual(adjacencyListToMatrix([[1, 2], [0], [0]]), [[0, 1, 1], [1, 0, 0], [1, 0, 0]]);
assert.deepEqual(adjacencyListToMatrix([[1], [2], []]), [[0, 1, 0], [0, 0, 1], [0, 0, 0]]);
assert.deepEqual(adjacencyListToMatrix([]), []);
assert.deepEqual(adjacencyListToMatrix([[], [], []]), [[0, 0, 0], [0, 0, 0], [0, 0, 0]]); // additional test: no edges
console.log('Solution 13: all tests passed');
```

**Approach:** Make a V by V matrix of zeros, then turn every listed neighbour into a `1`. Each list entry is one arrow `from -> to`, and an undirected graph's lists already contain both arrows of every edge, so no extra mirroring is needed. The loop is the same for both kinds of graph.

**Dry run:** `adjacencyListToMatrix([[1, 2], [0], [0]])`:

| `from` | Neighbours | Row afterwards |
|---|---|---|
| 0 | 1, 2 | `[0, 1, 1]` |
| 1 | 0 | `[1, 0, 0]` |
| 2 | 0 | `[1, 0, 0]` |

**Time complexity:** O(V² + E): the zero grid costs V², and each list entry is one write.

**Space complexity:** O(V²) for the matrix, however few edges there are.

**Edge cases:** No vertices gives `[]`; vertices without neighbours give all-zero rows.

**Additional test:** Three isolated vertices give a 3 by 3 zero matrix (asserted above).

### Solution 14: Matrix to Adjacency List

```js
const assert = require('node:assert/strict');

function matrixToAdjacencyList(matrix) {
  const adjacency = [];
  for (let from = 0; from < matrix.length; from += 1) {
    const neighbors = [];
    for (let to = 0; to < matrix.length; to += 1) {
      if (matrix[from][to] === 1) {
        neighbors.push(to);
      }
    }
    adjacency.push(neighbors);
  }
  return adjacency;
}

assert.deepEqual(matrixToAdjacencyList([[0, 1, 1], [1, 0, 0], [1, 0, 0]]), [[1, 2], [0], [0]]);
assert.deepEqual(matrixToAdjacencyList([[0, 1], [0, 0]]), [[1], []]);
assert.deepEqual(matrixToAdjacencyList([]), []);
const roundTrip = matrixToAdjacencyList([[0, 1, 0], [1, 0, 1], [0, 1, 0]]); // additional test: a path 0-1-2
assert.deepEqual(roundTrip, [[1], [0, 2], [1]]);
console.log('Solution 14: all tests passed');
```

**Approach:** Row `from` of the matrix is a yes/no answer for every possible neighbour. Scan the row from left to right and keep the column numbers that hold a `1`: that is the neighbour list, already in increasing order. Rows describe leaving arrows, so no special case is needed for directed graphs.

**Dry run:** `matrixToAdjacencyList([[0, 1, 1], [1, 0, 0], [1, 0, 0]])`:

| `from` | Row | Columns holding `1` | `adjacency` afterwards |
|---|---|---|---|
| 0 | `0 1 1` | 1, 2 | `[[1, 2]]` |
| 1 | `1 0 0` | 0 | `[[1, 2], [0]]` |
| 2 | `1 0 0` | 0 | `[[1, 2], [0], [0]]` |

**Time complexity:** O(V²): every cell is read, even when almost all are `0`.

**Space complexity:** O(V + E) for the result.

**Edge cases:** An empty matrix gives `[]`; an all-zero row gives an empty list.

**Additional test:** The path matrix gives `[[1], [0, 2], [1]]` (asserted above).

### Solution 15: Weighted Edge List to Matrix

```js
const assert = require('node:assert/strict');

function weightedEdgesToMatrix(vertexCount, edges) {
  const matrix = [];
  for (let row = 0; row < vertexCount; row += 1) {
    matrix.push(new Array(vertexCount).fill(0)); // 0 means "no edge"
  }
  for (const [from, to, weight] of edges) {
    matrix[from][to] = weight;
    matrix[to][from] = weight; // undirected: the same weight in both cells
  }
  return matrix;
}

assert.deepEqual(weightedEdgesToMatrix(3, [[0, 1, 4], [1, 2, 7]]), [[0, 4, 0], [4, 0, 7], [0, 7, 0]]);
assert.deepEqual(weightedEdgesToMatrix(3, [[0, 1, 4], [1, 0, 9]]), [[0, 9, 0], [9, 0, 0], [0, 0, 0]]);
assert.deepEqual(weightedEdgesToMatrix(0, []), []);
assert.deepEqual(weightedEdgesToMatrix(2, [[0, 1, 1]]), [[0, 1], [1, 0]]); // additional test: weight 1 looks like an unweighted edge
console.log('Solution 15: all tests passed');
```

**Approach:** The same fresh zero matrix as Problem 9, but each edge stores its weight instead of `1`. Since weights are at least `1`, a `0` cell can only mean "no edge". Writing the weight into both mirror cells keeps the matrix symmetric, and a repeated pair simply overwrites the earlier weight.

**Dry run:** `weightedEdgesToMatrix(3, [[0, 1, 4], [1, 0, 9]])`:

| Step | Cells written | Matrix afterwards |
|---|---|---|
| start | | `[[0,0,0],[0,0,0],[0,0,0]]` |
| `[0, 1, 4]` | `[0][1]` and `[1][0]` get 4 | `[[0,4,0],[4,0,0],[0,0,0]]` |
| `[1, 0, 9]` | `[1][0]` and `[0][1]` get 9 | `[[0,9,0],[9,0,0],[0,0,0]]` |

**Time complexity:** O(V² + E).

**Space complexity:** O(V²) for the matrix.

**Edge cases:** The value `0` is reserved for "no edge", which is why weights must be at least `1`. A graph whose weights may be `0` or negative needs another marker (for example `Infinity`).

**Additional test:** A weight of `1` looks exactly like an unweighted edge (asserted above).

### Solution 16: Find the Isolated Vertices

```js
const assert = require('node:assert/strict');

function findIsolatedVertices(adjacency) {
  const isolated = [];
  for (let vertex = 0; vertex < adjacency.length; vertex += 1) {
    if (adjacency[vertex].length === 0) {
      isolated.push(vertex); // degree 0: no edge touches this vertex
    }
  }
  return isolated;
}

assert.deepEqual(findIsolatedVertices([[1], [0], [], [4], [3], []]), [2, 5]);
assert.deepEqual(findIsolatedVertices([[1], [0]]), []);
assert.deepEqual(findIsolatedVertices([]), []);
assert.deepEqual(findIsolatedVertices([[], [], []]), [0, 1, 2]); // additional test: no edges at all
console.log('Solution 16: all tests passed');
```

**Approach:** A vertex is isolated exactly when its degree is 0, which in an adjacency list means its list is empty. Going through the vertices in increasing order produces the answer already sorted. Note what the answer does **not** say: a graph without isolated vertices can still be disconnected (vertices 0-1 and 3-4 above form separate pieces).

**Dry run:** `[[1], [0], [], [4], [3], []]`:

| `vertex` | `adjacency[vertex].length` | `isolated` afterwards |
|---|---|---|
| 0 | 1 | `[]` |
| 1 | 1 | `[]` |
| 2 | 0 | `[2]` |
| 3 | 1 | `[2]` |
| 4 | 1 | `[2]` |
| 5 | 0 | `[2, 5]` |

**Time complexity:** O(V): one length check per vertex.

**Space complexity:** O(V) in the worst case for the result (when nothing has an edge).

**Edge cases:** An empty graph gives `[]`. A graph with a single vertex and no edges has one isolated vertex, but is connected as a one-vertex graph.

**Additional test:** Three vertices without edges are all isolated (asserted above).

### Solution 17: Busiest Vertex

```js
const assert = require('node:assert/strict');

function busiestVertex(adjacency) {
  let bestVertex = -1;
  let bestDegree = -1;
  for (let vertex = 0; vertex < adjacency.length; vertex += 1) {
    if (adjacency[vertex].length > bestDegree) { // strictly greater: ties keep the smaller vertex
      bestVertex = vertex;
      bestDegree = adjacency[vertex].length;
    }
  }
  return bestVertex;
}

assert.equal(busiestVertex([[1, 2], [0, 2], [0, 1, 3], [2], []]), 2);
assert.equal(busiestVertex([[1], [0], [3], [2]]), 0);
assert.equal(busiestVertex([]), -1);
assert.equal(busiestVertex([[]]), 0); // additional test: a single vertex with degree 0 is still the busiest
console.log('Solution 17: all tests passed');
```

**Approach:** This is the "find the maximum" scan with a remembered best. Starting `bestDegree` at `-1` guarantees that the first vertex always becomes the best, even when its degree is 0. Using `>` instead of `>=` means a later vertex with an equal degree does not replace the earlier one, so the smallest number wins ties. If the loop never runs, `bestVertex` is still `-1`.

**Dry run:** `[[1], [0], [3], [2]]` (every degree is 1):

| `vertex` | degree | `degree > bestDegree` | `bestVertex`, `bestDegree` |
|---|---|---|---|
| start | | | -1, -1 |
| 0 | 1 | yes | 0, 1 |
| 1 | 1 | no (tie) | 0, 1 |
| 2 | 1 | no | 0, 1 |
| 3 | 1 | no | 0, 1 |

**Time complexity:** O(V).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No vertices returns `-1`; a single vertex returns `0`; a tie returns the smallest number.

**Additional test:** `busiestVertex([[]])` is `0` (asserted above).

### Solution 18: Valid Undirected Matrix

```js
const assert = require('node:assert/strict');

function isValidUndirectedMatrix(matrix) {
  const size = matrix.length;
  for (const row of matrix) {
    if (row.length !== size) {
      return false; // not square
    }
  }
  for (let row = 0; row < size; row += 1) {
    for (let column = 0; column < size; column += 1) {
      const cell = matrix[row][column];
      if (cell !== 0 && cell !== 1) {
        return false; // only "no edge" and "edge" are allowed
      }
      if (row === column && cell !== 0) {
        return false; // a vertex joined to itself
      }
      if (cell !== matrix[column][row]) {
        return false; // an undirected edge must show up in both mirror cells
      }
    }
  }
  return true;
}

assert.equal(isValidUndirectedMatrix([[0, 1], [1, 0]]), true);
assert.equal(isValidUndirectedMatrix([[0, 1], [0, 0]]), false);
assert.equal(isValidUndirectedMatrix([[1]]), false);
assert.equal(isValidUndirectedMatrix([]), true);
assert.equal(isValidUndirectedMatrix([[0, 1, 0], [1, 0]]), false); // additional test: not square
assert.equal(isValidUndirectedMatrix([[0, 2], [2, 0]]), false); // a weight is not allowed here
console.log('Solution 18: all tests passed');
```

**Approach:** Check the shape first, so that `matrix[column][row]` can never fall off the end of a row. Then one scan over every cell tests three rules at once: the value is `0` or `1`, the diagonal is `0`, and the cell equals its mirror cell. The first violation returns `false`; surviving all cells returns `true`.

**Dry run:** `[[0, 1], [0, 0]]`:

| `row`, `column` | `cell` | Value ok | Diagonal ok | Mirror `matrix[column][row]` | Result |
|---|---|---|---|---|---|
| 0, 0 | 0 | yes | yes | 0 | continue |
| 0, 1 | 1 | yes | (not diagonal) | `matrix[1][0] = 0` | `1 !== 0`: return `false` |

**Time complexity:** O(V²): every cell is read at most once (about twice with the mirror read).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty grid is valid. A weighted matrix fails rule 2 on purpose: this checks the unweighted form.

**Additional test:** A ragged grid and a grid with a `2` are both rejected (asserted above).

### Solution 19: Is This a Path?

```js
const assert = require('node:assert/strict');

function isPath(adjacency, route) {
  if (route.length === 0) {
    return false;
  }
  const used = new Set();
  for (let index = 0; index < route.length; index += 1) {
    const vertex = route[index];
    if (vertex < 0 || vertex >= adjacency.length) {
      return false; // not a vertex of this graph
    }
    if (used.has(vertex)) {
      return false; // a path never repeats a vertex
    }
    used.add(vertex);
    if (index > 0 && !adjacency[route[index - 1]].includes(vertex)) {
      return false; // no edge from the previous vertex to this one
    }
  }
  return true;
}

const adjacency = [[1, 2], [0, 2], [0, 1, 3], [2], []];
assert.equal(isPath(adjacency, [0, 2, 3]), true);
assert.equal(isPath(adjacency, [0, 3]), false);
assert.equal(isPath(adjacency, [0, 1, 2, 0]), false);
assert.equal(isPath(adjacency, []), false);
assert.equal(isPath(adjacency, [4]), true); // additional test: one vertex is a path of length 0
assert.equal(isPath(adjacency, [0, 9]), false);
console.log('Solution 19: all tests passed');
```

**Approach:** Walk along the route once. For each vertex check that it exists, that it has not been used before (a `Set` remembers), and, except for the first, that it is a neighbour of the vertex before it. The `includes` call scans that vertex's neighbour list, so a step costs O(degree). The first failure returns `false`.

**Dry run:** `isPath(adjacency, [0, 3])`:

| `index` | `vertex` | exists | new | neighbour of previous | Result |
|---|---|---|---|---|---|
| 0 | 0 | yes | yes | (first vertex) | continue |
| 1 | 3 | yes | yes | `adjacency[0]` is `[1, 2]`, no 3 | return `false` |

**Time complexity:** O(L * d), where L is the route length and d the largest neighbour list scanned by `includes`; at most O(L * V).

**Space complexity:** O(L) for the Set.

**Edge cases:** An empty route is rejected. A one-vertex route is valid if the vertex exists. For a directed graph the same code checks that the arrows point along the route.

**Additional test:** `[4]` is a path (4 is isolated but exists) and `[0, 9]` is not (asserted above).

### Solution 20: Cost of a Route

```js
const assert = require('node:assert/strict');

function routeCost(matrix, route) {
  let total = 0;
  for (let index = 1; index < route.length; index += 1) {
    const weight = matrix[route[index - 1]][route[index]];
    if (weight === 0) {
      return -1; // this step has no road
    }
    total += weight;
  }
  return total;
}

const matrix = [
  [0, 4, 0],
  [4, 0, 7],
  [0, 7, 0],
];
assert.equal(routeCost(matrix, [0, 1, 2]), 11);
assert.equal(routeCost(matrix, [0, 2]), -1);
assert.equal(routeCost(matrix, [1]), 0);
assert.equal(routeCost(matrix, []), 0);
assert.equal(routeCost(matrix, [2, 1, 0, 1]), 7 + 4 + 4); // additional test: a route may revisit a vertex
console.log('Solution 20: all tests passed');
```

**Approach:** A route of `k` vertices has `k - 1` steps, so the loop starts at position 1 and looks at the pair (previous vertex, this vertex). The cell for that pair is the road length, or `0` for no road. Adding as we go gives the total, and the first missing road ends the function with `-1`. A route of zero or one vertex never enters the loop, so the total stays `0`.

**Dry run:** `routeCost(matrix, [0, 1, 2])`:

| `index` | Pair | `weight` | `total` afterwards |
|---|---|---|---|
| start | | | 0 |
| 1 | `0 -> 1` | 4 | 4 |
| 2 | `1 -> 2` | 7 | 11 |

**Time complexity:** O(L), where L is the number of vertices in the route: one matrix read per step.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-vertex routes cost `0`. A route is allowed to repeat vertices here (it is a walk, not a path), and each use of an edge is paid again.

**Additional test:** The walk `2, 1, 0, 1` costs `7 + 4 + 4 = 15` (asserted above).

### Solution 21: Is This a Cycle?

```js
const assert = require('node:assert/strict');

function isCycle(adjacency, route) {
  if (route.length < 4 || route[0] !== route[route.length - 1]) {
    return false; // too short for 3 different vertices, or it does not return to the start
  }
  const used = new Set();
  for (let index = 0; index < route.length; index += 1) {
    const vertex = route[index];
    if (vertex < 0 || vertex >= adjacency.length) {
      return false;
    }
    if (index > 0 && !adjacency[route[index - 1]].includes(vertex)) {
      return false; // two neighbouring route entries are not joined by an edge
    }
    if (index < route.length - 1) {
      if (used.has(vertex)) {
        return false; // only the last entry may repeat the first
      }
      used.add(vertex);
    }
  }
  return true;
}

const adjacency = [[1, 2], [0, 2], [0, 1, 3], [2], []];
assert.equal(isCycle(adjacency, [0, 1, 2, 0]), true);
assert.equal(isCycle(adjacency, [0, 1, 0]), false);
assert.equal(isCycle(adjacency, [0, 2, 3, 2, 0]), false);
assert.equal(isCycle(adjacency, [0, 1, 2]), false);
const square = [[1, 3], [0, 2], [1, 3], [0, 2]]; // additional test: a 4-cycle
assert.equal(isCycle(square, [0, 1, 2, 3, 0]), true);
assert.equal(isCycle(square, [0, 2, 1, 3, 0]), false);
console.log('Solution 21: all tests passed');
```

**Approach:** A cycle is a path that closes. First two cheap rejections: fewer than 4 entries cannot hold 3 different vertices plus the repeated start, and the first and last entries must match. Then walk the route: every vertex must exist and be joined to the previous one (the last step is the edge back to the start), and every vertex except the final copy of the start must be new.

**Dry run:** `isCycle(adjacency, [0, 1, 2, 0])`:

| `index` | `vertex` | Edge from previous | New (checked if `index < 3`) | `used` afterwards |
|---|---|---|---|---|
| 0 | 0 | (first) | yes | `{0}` |
| 1 | 1 | `adjacency[0]` has 1 | yes | `{0, 1}` |
| 2 | 2 | `adjacency[1]` has 2 | yes | `{0, 1, 2}` |
| 3 | 0 | `adjacency[2]` has 0 | not checked (last entry) | `{0, 1, 2}` |

The loop ends without a rejection, so the answer is `true`.

**Time complexity:** O(L * d), where L is the route length and d the longest neighbour list scanned by `includes`.

**Space complexity:** O(L) for the Set.

**Edge cases:** An empty or short route is `false`; `[0, 1, 0]` is rejected by the length rule; a route that never returns is rejected by the first-equals-last rule.

**Additional test:** The square `0-1-2-3` is a cycle as `[0, 1, 2, 3, 0]` but `[0, 2, 1, 3, 0]` uses the missing edge 0-2 (asserted above).

### Solution 22: Add Edges to a Graph

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

const graph = new Graph();
graph.addEdge('A', 'B', 4);
assert.deepEqual(graph.neighbors('A'), ['B']);
assert.deepEqual(graph.neighbors('B'), ['A']);
assert.equal(graph.weight('B', 'A'), 4);
graph.addEdge('A', 'B', 9); // the same edge again: only the weight changes
assert.equal(graph.weight('A', 'B'), 9);
assert.equal(graph.weight('B', 'A'), 9);
assert.deepEqual(graph.neighbors('A'), ['B']);

const directed = new Graph(true);
directed.addEdge('A', 'B');
assert.deepEqual(directed.neighbors('B'), []);
assert.equal(directed.hasEdge('A', 'B'), true);
assert.throws(() => graph.addEdge('A', 'A'), Error); // additional test: no self-loops
console.log('Solution 22: all tests passed');
```

**Approach:** The class code above is the finished kit; the method to study is `addEdge`. It rejects `from === to`, makes sure both vertices exist (`addVertex` does nothing for an existing vertex), then writes `from -> to` with `Map.set`. Only when the graph is undirected does it write the mirror entry `to -> from`. `Map.set` on an existing key replaces the value, so repeating an edge updates its weight instead of duplicating it.

**Dry run:** `graph.addEdge('A', 'B', 4)` and then `graph.addEdge('A', 'B', 9)` on an undirected graph:

| Step | `adjacency` afterwards |
|---|---|
| new graph | `{}` |
| `addVertex('A')`, `addVertex('B')` | `A: {}`, `B: {}` |
| `set('B', 4)` under `A` | `A: {B: 4}`, `B: {}` |
| undirected: `set('A', 4)` under `B` | `A: {B: 4}`, `B: {A: 4}` |
| second call, weight 9 | `A: {B: 9}`, `B: {A: 9}` |

**Time complexity:** O(1) on average: a few Map operations.

**Space complexity:** O(1) auxiliary per call; the graph grows by one or two entries.

**Edge cases:** A self-loop throws before anything is stored; a repeated edge changes only the weight; a directed graph stores one entry.

**Additional test:** `graph.addEdge('A', 'A')` throws (asserted above).

### Solution 23: Fix the Doubled Edge Count

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

const triangle = new Graph();
triangle.addEdge(0, 1);
triangle.addEdge(1, 2);
triangle.addEdge(0, 2);
assert.equal(triangle.edgeCount(), 3); // the buggy version returned 6

const arrows = new Graph(true);
arrows.addEdge(0, 1);
arrows.addEdge(1, 0);
arrows.addEdge(1, 2);
assert.equal(arrows.edgeCount(), 3); // every arrow is its own edge

assert.equal(new Graph().edgeCount(), 0);
triangle.addEdge(2, 0); // additional test: adding an existing edge changes nothing
assert.equal(triangle.edgeCount(), 3);
console.log('Solution 23: all tests passed');
```

**Approach:** The loop that adds up the neighbour entries was already right: that sum counts each **stored** entry. What changes is the last line. A directed edge is one stored entry, so the sum is the edge count. An undirected edge creates two entries (one at each end), so the sum is twice the edge count and must be halved. The class stores `isDirected`, so the method can choose.

**Dry run:** the undirected triangle `0-1`, `1-2`, `0-2`:

| Vertex | Neighbours stored | `entries` afterwards |
|---|---|---|
| start | | 0 |
| 0 | 1, 2 | 2 |
| 1 | 0, 2 | 4 |
| 2 | 1, 0 | 6 |

`this.isDirected` is `false`, so `edgeCount()` returns `6 / 2 = 3`.

**Time complexity:** O(V): one `size` read per vertex.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty graph gives `0` (`0 / 2` is `0`). Self-loops are forbidden, so an undirected entry total is always even.

**Additional test:** Adding the triangle edge a second time (in the other order) leaves the count at `3` (asserted above).

### Solution 24: Could It Be Connected?

```js
const assert = require('node:assert/strict');

function mightBeConnected(adjacency) {
  const vertexCount = adjacency.length;
  if (vertexCount <= 1) {
    return true; // zero or one vertex is connected by definition
  }
  let entries = 0;
  for (const neighbors of adjacency) {
    if (neighbors.length === 0) {
      return false; // an isolated vertex can never be reached
    }
    entries += neighbors.length;
  }
  const edgeCount = entries / 2; // every undirected edge is stored twice
  return edgeCount >= vertexCount - 1; // a connected graph needs at least V - 1 edges
}

assert.equal(mightBeConnected([[1], [0], [3], [2]]), false);
assert.equal(mightBeConnected([[1], [0, 2], [1]]), true);
assert.equal(mightBeConnected([]), true);
assert.equal(mightBeConnected([[], []]), false);
// additional test: two separate triangles pass both quick checks, although the graph is disconnected
assert.equal(mightBeConnected([[1, 2], [0, 2], [0, 1], [4, 5], [3, 5], [3, 4]]), true);
console.log('Solution 24: all tests passed');
```

**Approach:** Two necessary conditions, each checked cheaply. If any vertex has no neighbour (and there are at least two vertices), nothing can reach it. If the edges number fewer than `V - 1`, there are not enough of them to join `V` vertices into one piece (a tree uses exactly `V - 1`). Passing both does **not** prove connection, which is why the function answers "might".

**Dry run:** `[[1], [0], [3], [2]]`:

| Step | Value |
|---|---|
| `vertexCount` | 4 (more than 1, so continue) |
| list lengths | 1, 1, 1, 1: none is empty |
| `entries` | 4 |
| `edgeCount` | 2 |
| `2 >= 4 - 1` | false: return `false` |

**Time complexity:** O(V): one pass over the lists.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero or one vertex returns `true`; two isolated vertices return `false`; a path returns `true`.

**Additional test:** Two triangles return `true` although the graph is in two pieces, a reminder that deciding connectivity for sure needs a walk (asserted above).

### Solution 25: Total Road Length

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function totalRoadLength(graph) {
  let total = 0;
  for (const vertex of graph.vertices()) {
    for (const neighbor of graph.neighbors(vertex)) {
      total += graph.weight(vertex, neighbor);
    }
  }
  return graph.isDirected ? total : total / 2; // an undirected edge was added at both ends
}

const roads = new Graph();
roads.addEdge('A', 'B', 4);
roads.addEdge('A', 'C', 2);
roads.addEdge('B', 'C', 1);
roads.addEdge('C', 'D', 7);
assert.equal(totalRoadLength(roads), 14);

const arrows = new Graph(true);
arrows.addEdge('A', 'B', 3);
arrows.addEdge('B', 'A', 5);
assert.equal(totalRoadLength(arrows), 8);

assert.equal(totalRoadLength(new Graph()), 0);
roads.addEdge('D', 'C', 10); // additional test: re-adding an edge replaces its weight
assert.equal(totalRoadLength(roads), 17);
console.log('Solution 25: all tests passed');
```

**Approach:** Visit every stored entry (each vertex and each of its neighbours) and add its weight. For a directed graph that visits each arrow once, so the total is the answer. For an undirected graph every edge is visited from both ends, so the total is twice the answer and is halved at the end, exactly like `edgeCount`.

**Dry run:** the road graph `A-B(4)`, `A-C(2)`, `B-C(1)`, `C-D(7)`:

| `vertex` | Neighbours and weights | `total` afterwards |
|---|---|---|
| A | B(4), C(2) | 6 |
| B | A(4), C(1) | 11 |
| C | A(2), B(1), D(7) | 21 |
| D | C(7) | 28 |

The graph is undirected, so the result is `28 / 2 = 14`.

**Time complexity:** O(V + E): every stored entry is visited once (`weight` is O(1) on average).

**Space complexity:** O(V) auxiliary for the arrays returned by `vertices()` and `neighbors()`.

**Edge cases:** An empty graph gives `0`. With whole-number weights the halved total is exact (it is always even for an undirected graph).

**Additional test:** Changing the weight of `C-D` from 7 to 10 raises the total from 14 to 17 (asserted above).

### Solution 26: Remove an Edge

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }

  removeEdge(from, to) {
    if (!this.hasEdge(from, to)) {
      return false; // nothing to remove
    }
    this.adjacency.get(from).delete(to);
    if (!this.isDirected) {
      this.adjacency.get(to).delete(from); // remove the mirror entry too
    }
    return true;
  }
}

const graph = new Graph();
graph.addEdge('A', 'B');
graph.addEdge('B', 'C');
assert.equal(graph.removeEdge('B', 'A'), true);
assert.equal(graph.hasEdge('A', 'B'), false);
assert.equal(graph.hasEdge('B', 'A'), false);
assert.equal(graph.hasVertex('A'), true); // the vertex stays
assert.equal(graph.removeEdge('A', 'B'), false);
assert.equal(graph.edgeCount(), 1);

const directed = new Graph(true); // additional test: arrows go one way
directed.addEdge('A', 'B');
assert.equal(directed.removeEdge('B', 'A'), false);
assert.equal(directed.hasEdge('A', 'B'), true);
assert.equal(directed.removeEdge('A', 'B'), true);
assert.equal(directed.edgeCount(), 0);
console.log('Solution 26: all tests passed');
```

**Approach:** First ask `hasEdge`; if the edge is not there, return `false` without touching anything (this also protects `adjacency.get(from)` from being `undefined`). Otherwise delete `to` from the inner Map of `from`. An undirected edge was stored at both ends, so its mirror entry is deleted as well. Vertices are untouched, so an isolated vertex may remain.

**Dry run:** `removeEdge('B', 'A')` on the undirected graph `A-B`, `B-C`:

| Step | `adjacency` |
|---|---|
| before | `A: {B}`, `B: {A, C}`, `C: {B}` |
| `hasEdge('B', 'A')` | true, so continue |
| delete `A` from the map of `B` | `A: {B}`, `B: {C}`, `C: {B}` |
| undirected: delete `B` from the map of `A` | `A: {}`, `B: {C}`, `C: {B}` |

The method returns `true`.

**Time complexity:** O(1) on average: a few Map operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing edge or vertex returns `false`. In a directed graph the reverse arrow is a different edge and is left alone.

**Additional test:** A directed `A->B` survives `removeEdge('B', 'A')`, which returns `false` (asserted above).

### Solution 27: Remove a Vertex

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }

  removeVertex(vertex) {
    if (!this.hasVertex(vertex)) {
      return false;
    }
    this.adjacency.delete(vertex); // the vertex and every entry that leaves it
    for (const neighborMap of this.adjacency.values()) {
      neighborMap.delete(vertex); // every entry that points at it
    }
    return true;
  }
}

const triangle = new Graph();
triangle.addEdge('A', 'B');
triangle.addEdge('B', 'C');
triangle.addEdge('A', 'C');
assert.equal(triangle.removeVertex('A'), true);
assert.deepEqual(triangle.vertices(), ['B', 'C']);
assert.equal(triangle.hasEdge('B', 'A'), false);
assert.equal(triangle.edgeCount(), 1);

const directed = new Graph(true);
directed.addEdge('X', 'A');
directed.addEdge('A', 'Y');
assert.equal(directed.removeVertex('A'), true);
assert.deepEqual(directed.neighbors('X'), []); // the arrow X->A is gone too
assert.equal(directed.removeVertex('A'), false); // additional test: removing it again
console.log('Solution 27: all tests passed');
```

**Approach:** A vertex appears in two places: as a key of `adjacency` (with its outgoing entries) and as a neighbour inside other vertices' maps. Deleting the key removes the outgoing entries. Then every remaining inner Map is told to delete the vertex, which removes the arrows pointing in. This scan is needed for directed graphs, because nothing records who points at a vertex.

**Dry run:** `removeVertex('A')` on the undirected triangle:

| Step | `adjacency` |
|---|---|
| before | `A: {B, C}`, `B: {A, C}`, `C: {B, A}` |
| `adjacency.delete('A')` | `B: {A, C}`, `C: {B, A}` |
| delete `A` from the map of `B` | `B: {C}`, `C: {B, A}` |
| delete `A` from the map of `C` | `B: {C}`, `C: {B}` |

**Time complexity:** O(V) for the straightforward version: one `delete` per remaining vertex (O(degree) for the improved undirected case).

**Space complexity:** O(1) auxiliary (the improved undirected version builds the neighbour array, O(degree)).

**Edge cases:** A missing vertex returns `false`. Edges between two *other* vertices are untouched. Removing the only vertex leaves an empty graph.

**Additional test:** Removing `A` a second time returns `false` (asserted above).

#### Improved approach: ask only the neighbours (undirected graphs)

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }

  removeVertex(vertex) {
    if (!this.hasVertex(vertex)) {
      return false;
    }
    if (this.isDirected) {
      for (const neighborMap of this.adjacency.values()) {
        neighborMap.delete(vertex); // arrows pointing in are not listed at the vertex: scan everyone
      }
    } else {
      for (const neighbor of this.neighbors(vertex)) {
        this.adjacency.get(neighbor).delete(vertex); // undirected: only the neighbours know about it
      }
    }
    this.adjacency.delete(vertex);
    return true;
  }
}

const triangle = new Graph();
triangle.addEdge('A', 'B');
triangle.addEdge('B', 'C');
triangle.addEdge('A', 'C');
assert.equal(triangle.removeVertex('A'), true);
assert.deepEqual(triangle.vertices(), ['B', 'C']);
assert.equal(triangle.edgeCount(), 1);

const directed = new Graph(true);
directed.addEdge('X', 'A');
directed.addEdge('A', 'Y');
assert.equal(directed.removeVertex('A'), true);
assert.deepEqual(directed.neighbors('X'), []);
assert.equal(directed.removeVertex('Q'), false);
console.log('Solution 27 (improved): all tests passed');
```

**Trade-offs:** In an undirected graph every edge is also stored at the other end, so only the vertex's own neighbours need updating: O(degree) instead of O(V). A directed graph has no list of "who points at me", so it must still scan every vertex, and the improved version keeps that fallback.

### Solution 28: Parse a Road Map

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function parseRoadMap(text, isDirected) {
  const graph = new Graph(isDirected);
  for (const rawItem of text.split(',')) {
    const item = rawItem.trim();
    if (item === '') {
      continue; // skip blanks, for example after a trailing comma
    }
    const names = item.split('-');
    if (names.length === 1) {
      graph.addVertex(names[0].trim()); // a place with no road yet
    } else {
      graph.addEdge(names[0].trim(), names[1].trim());
    }
  }
  return graph;
}

const map = parseRoadMap('A-B, B-C, D', false);
assert.deepEqual(map.vertices(), ['A', 'B', 'C', 'D']);
assert.equal(map.edgeCount(), 2);
assert.equal(map.degree('D'), 0);
assert.equal(parseRoadMap(' ', false).vertexCount(), 0);
const oneWay = parseRoadMap('A-B,', true); // additional test: directed, trailing comma
assert.equal(oneWay.hasEdge('A', 'B'), true);
assert.equal(oneWay.hasEdge('B', 'A'), false);
assert.deepEqual(parseRoadMap('A - B', false).vertices(), ['A', 'B']);
console.log('Solution 28: all tests passed');
```

**Approach:** Cut the text at commas, trim every piece, and skip empty ones. Cut each remaining item at the dash: one part means a lone place (`addVertex`), two parts mean a road (`addEdge`). Trimming the names again handles spaces around the dash. `addEdge` creates missing vertices, and `addVertex` does nothing for an existing one, so the order of items does not matter.

**Dry run:** `parseRoadMap('A-B, B-C, D', false)`:

| Raw item | `item` | `names` | Action | Vertices so far |
|---|---|---|---|---|
| `'A-B'` | `A-B` | `['A', 'B']` | `addEdge('A', 'B')` | A, B |
| `' B-C'` | `B-C` | `['B', 'C']` | `addEdge('B', 'C')` | A, B, C |
| `' D'` | `D` | `['D']` | `addVertex('D')` | A, B, C, D |

**Time complexity:** O(n), where n is the length of the text: each character is looked at a constant number of times by `split` and `trim`, and each item causes O(1) average Map work.

**Space complexity:** O(V + E) for the graph (plus the temporary arrays made by `split`).

**Edge cases:** A blank text gives an empty graph. An item such as `A-A` would reach `addEdge` and throw, which the constraints rule out.

**Additional test:** A directed map `'A-B,'` has `A -> B` but not `B -> A`, and `'A - B'` still produces the vertices `A` and `B` (asserted above).

### Solution 29: Density of a Graph

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function graphDensity(graph) {
  const vertexCount = graph.vertexCount();
  if (vertexCount < 2) {
    return 0; // no pair of vertices exists, so no edge is possible
  }
  const pairs = vertexCount * (vertexCount - 1);
  const maximum = graph.isDirected ? pairs : pairs / 2; // an undirected pair is one edge, not two
  return graph.edgeCount() / maximum;
}

const triangle = new Graph();
triangle.addEdge('A', 'B');
triangle.addEdge('B', 'C');
triangle.addEdge('A', 'C');
assert.equal(graphDensity(triangle), 1);

const path = new Graph();
path.addEdge('A', 'B');
path.addEdge('B', 'C');
assert.equal(graphDensity(path), 2 / 3);

const arrows = new Graph(true);
arrows.addEdge('A', 'B');
arrows.addEdge('B', 'A');
assert.equal(graphDensity(arrows), 1);

const lonely = new Graph();
lonely.addVertex('A');
assert.equal(graphDensity(lonely), 0);
assert.equal(graphDensity(new Graph()), 0); // additional test: no vertices at all
console.log('Solution 29: all tests passed');
```

**Approach:** Count how many different edges could exist, then compare with the edges that do. `V * (V - 1)` counts ordered pairs, which is the maximum for a directed graph. An undirected edge joins an unordered pair, so the maximum is half of that. With fewer than two vertices no pair exists and dividing by zero would produce `NaN`, so we return `0` first.

**Dry run:** the path `A-B`, `B-C` (undirected):

| Quantity | Value |
|---|---|
| `vertexCount` | 3 |
| `pairs` = `3 * 2` | 6 |
| `maximum` (undirected: `6 / 2`) | 3 |
| `edgeCount()` | 2 |
| result `2 / 3` | `0.6666666666666666` |

**Time complexity:** O(V): `edgeCount()` adds up the neighbour counts (everything else is O(1)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero or one vertex returns `0`. A complete graph, directed or not, gives exactly `1`.

**Additional test:** A graph with no vertices returns `0` (asserted above).

### Solution 30: Sources and Sinks

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function findSourcesAndSinks(graph) {
  const sources = [];
  const sinks = [];
  for (const vertex of graph.vertices()) {
    if (graph.inDegree(vertex) === 0) {
      sources.push(vertex); // nothing points at it
    }
    if (graph.degree(vertex) === 0) {
      sinks.push(vertex); // nothing leaves it
    }
  }
  return { sources, sinks };
}

const graph = new Graph(true);
graph.addEdge('A', 'B');
graph.addEdge('A', 'C');
graph.addEdge('B', 'C');
graph.addEdge('D', 'C');
graph.addVertex('E');
assert.deepEqual(findSourcesAndSinks(graph), { sources: ['A', 'D', 'E'], sinks: ['C', 'E'] });

const chain = new Graph(true); // additional test: a chain has one source and one sink
chain.addEdge(1, 2);
chain.addEdge(2, 3);
assert.deepEqual(findSourcesAndSinks(chain), { sources: [1], sinks: [3] });
assert.deepEqual(findSourcesAndSinks(new Graph(true)), { sources: [], sinks: [] });
console.log('Solution 30: all tests passed');
```

**Approach:** The class already answers both questions: `degree` is the out-degree (arrows leaving) and `inDegree` counts the arrows arriving. One pass over the vertices tests each condition separately, so a vertex with no edges naturally lands in both lists. The output order follows `vertices()`, the order of insertion.

**Dry run:** the example graph:

| `vertex` | `inDegree` | `degree` (out) | Added to |
|---|---|---|---|
| A | 0 | 2 | sources |
| B | 1 | 1 | none |
| C | 3 | 0 | sinks |
| D | 0 | 1 | sources |
| E | 0 | 0 | sources and sinks |

**Time complexity:** O(V²) with this class: `inDegree` asks all V vertices, and it is called once per vertex. (Counting all in-degrees in one pass over the edges would take O(V + E).)

**Space complexity:** O(V) for the two result arrays.

**Edge cases:** An empty graph gives two empty lists. In a graph that is a single cycle there are no sources and no sinks.

**Additional test:** The chain `1 -> 2 -> 3` has source `1` and sink `3` (asserted above).

### Solution 31: Transpose a Directed Graph

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function transposeGraph(graph) {
  const reversed = new Graph(true);
  for (const vertex of graph.vertices()) {
    reversed.addVertex(vertex); // keeps isolated vertices and the original order
  }
  for (const from of graph.vertices()) {
    for (const to of graph.neighbors(from)) {
      reversed.addEdge(to, from, graph.weight(from, to)); // the arrow from -> to is turned around
    }
  }
  return reversed;
}

const graph = new Graph(true);
graph.addEdge('A', 'B');
graph.addEdge('A', 'C');
graph.addEdge('B', 'C');
graph.addEdge('D', 'C');
graph.addVertex('E');
const flipped = transposeGraph(graph);
assert.deepEqual(flipped.neighbors('C'), ['A', 'B', 'D']);
assert.deepEqual(flipped.neighbors('A'), []);
assert.deepEqual(flipped.vertices(), ['A', 'B', 'C', 'D', 'E']);
assert.equal(flipped.edgeCount(), graph.edgeCount());
assert.deepEqual(graph.neighbors('A'), ['B', 'C']); // the original is unchanged

const weighted = new Graph(true); // additional test: weights travel with their arrows
weighted.addEdge('X', 'Y', 6);
assert.equal(transposeGraph(weighted).weight('Y', 'X'), 6);
assert.equal(transposeGraph(transposeGraph(weighted)).weight('X', 'Y'), 6); // turning twice restores it
console.log('Solution 31: all tests passed');
```

**Approach:** Start with a new directed graph that already contains every vertex, so vertices without arrows are not lost. Then visit every arrow `from -> to` of the old graph exactly once and add `to -> from` with the same weight. The old graph is only read. Because every arrow is reversed once, the edge count stays the same, and transposing twice gives back the original.

**Dry run:** the example graph (vertices A, B, C, D, E):

| Old arrow | New arrow added | `reversed.neighbors(...)` afterwards |
|---|---|---|
| `A -> B` | `B -> A` | B: `['A']` |
| `A -> C` | `C -> A` | C: `['A']` |
| `B -> C` | `C -> B` | C: `['A', 'B']` |
| `D -> C` | `C -> D` | C: `['A', 'B', 'D']` |

**Time complexity:** O(V + E) Map operations (`neighbors` and `weight` are O(degree) and O(1) on average).

**Space complexity:** O(V + E) for the new graph.

**Edge cases:** Isolated vertices are kept; an empty graph gives an empty graph. Applying this to an undirected graph would only produce a copy that is directed in both ways, which is why the input must be directed.

**Additional test:** The weight 6 on `X -> Y` becomes the weight of `Y -> X`, and transposing twice restores `X -> Y` (asserted above).

### Solution 32: Graph to Matrix

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function graphToMatrix(graph) {
  const labels = graph.vertices();
  const positionOf = new Map(); // label -> row/column number
  for (let index = 0; index < labels.length; index += 1) {
    positionOf.set(labels[index], index);
  }
  const matrix = [];
  for (let row = 0; row < labels.length; row += 1) {
    matrix.push(new Array(labels.length).fill(0)); // a separate row each time
  }
  for (const from of labels) {
    for (const to of graph.neighbors(from)) {
      matrix[positionOf.get(from)][positionOf.get(to)] = 1;
    }
  }
  return { labels, matrix };
}

const graph = new Graph();
graph.addEdge('A', 'B');
graph.addEdge('B', 'C');
graph.addVertex('D');
assert.deepEqual(graphToMatrix(graph), {
  labels: ['A', 'B', 'C', 'D'],
  matrix: [[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]],
});

const directed = new Graph(true);
directed.addEdge('X', 'Y');
assert.deepEqual(graphToMatrix(directed).matrix, [[0, 1], [0, 0]]);
assert.deepEqual(graphToMatrix(new Graph()), { labels: [], matrix: [] });
const numbers = new Graph(); // additional test: labels that are not 0, 1, 2 ...
numbers.addEdge(10, 20);
assert.deepEqual(graphToMatrix(numbers), { labels: [10, 20], matrix: [[0, 1], [1, 0]] });
console.log('Solution 32: all tests passed');
```

**Approach:** A matrix needs numbers, a `Graph` has labels, so we fix one numbering: the position of each label in `graph.vertices()`. A `Map` from label to position turns every later lookup into one step. Then each stored arrow `from -> to` becomes one `1` at `[position of from][position of to]`. An undirected graph stores both arrows, so the matrix comes out symmetric by itself.

**Dry run:** the example graph (`A-B`, `B-C`, lone `D`):

| Step | State |
|---|---|
| `labels` | `['A', 'B', 'C', 'D']` |
| `positionOf` | A:0, B:1, C:2, D:3 |
| zero matrix | four rows of `[0, 0, 0, 0]` |
| arrows `A->B`, `B->A` | `[0][1] = 1`, `[1][0] = 1` |
| arrows `B->C`, `C->B` | `[1][2] = 1`, `[2][1] = 1` |
| `D` has no arrows | row 3 and column 3 stay zero |

**Time complexity:** O(V² + E): the zero matrix costs V², each arrow one Map lookup pair.

**Space complexity:** O(V²) for the matrix.

**Edge cases:** No vertices gives `{ labels: [], matrix: [] }`; weights are ignored; labels may be numbers that are not `0..V-1`.

**Additional test:** A graph with the labels `10` and `20` still gets rows `0` and `1` (asserted above).

### Solution 33: Forget the Directions

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function forgetDirections(graph) {
  const undirected = new Graph(false);
  for (const vertex of graph.vertices()) {
    undirected.addVertex(vertex); // keep vertices that have no arrows
  }
  for (const from of graph.vertices()) {
    for (const to of graph.neighbors(from)) {
      const weight = graph.weight(from, to);
      if (undirected.hasEdge(from, to) && undirected.weight(from, to) <= weight) {
        continue; // the opposite arrow already stored an edge that is just as light
      }
      undirected.addEdge(from, to, weight); // stored in both directions, replacing a heavier weight
    }
  }
  return undirected;
}

const graph = new Graph(true);
graph.addEdge('A', 'B', 3);
graph.addEdge('B', 'A', 5);
graph.addEdge('B', 'C', 2);
graph.addVertex('D');
const result = forgetDirections(graph);
assert.equal(result.isDirected, false);
assert.equal(result.edgeCount(), 2);
assert.equal(result.weight('B', 'A'), 3);
assert.equal(result.weight('A', 'B'), 3);
assert.equal(result.hasEdge('C', 'B'), true);
assert.deepEqual(result.vertices(), ['A', 'B', 'C', 'D']);
assert.equal(graph.hasEdge('C', 'B'), false); // the original is unchanged

const swapped = new Graph(true); // additional test: the heavier arrow comes first
swapped.addEdge('X', 'Y', 9);
swapped.addEdge('Y', 'X', 4);
assert.equal(forgetDirections(swapped).weight('X', 'Y'), 4);
assert.equal(forgetDirections(new Graph(true)).vertexCount(), 0);
console.log('Solution 33: all tests passed');
```

**Approach:** An undirected edge is stored in both directions, so `addEdge(from, to, weight)` on the new graph already covers the reverse arrow. Visit every arrow of the old graph. If the new graph already holds that edge with an equal or smaller weight (stored when the opposite arrow was visited), skip it; otherwise store it, which overwrites a heavier weight. All vertices are added first so isolated ones survive.

**Dry run:** the example graph:

| Arrow | `undirected.hasEdge` and its weight | Action | Edge in the new graph |
|---|---|---|---|
| `A -> B (3)` | no | `addEdge('A', 'B', 3)` | A-B (3) |
| `B -> A (5)` | yes, weight 3 is at most 5 | skip | A-B (3) |
| `B -> C (2)` | no | `addEdge('B', 'C', 2)` | B-C (2) |

`D` was added as a vertex in the first loop and has no edges.

**Time complexity:** O(V + E) Map operations, with `neighbors` and `weight` costing O(degree) and O(1) on average.

**Space complexity:** O(V + E) for the new graph.

**Edge cases:** An empty graph gives an empty graph. A one-way arrow becomes a two-way edge. The result does not depend on which of two opposite arrows is visited first.

**Additional test:** With `X -> Y` of weight 9 added before `Y -> X` of weight 4, the final weight is still 4 (asserted above).

### Solution 34: Grid to Graph

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function buildGridGraph(rows) {
  const graph = new Graph();
  for (let row = 0; row < rows.length; row += 1) {
    for (let column = 0; column < rows[row].length; column += 1) {
      if (rows[row][column] === '.') {
        graph.addVertex(row + ',' + column);
      }
    }
  }
  for (let row = 0; row < rows.length; row += 1) {
    for (let column = 0; column < rows[row].length; column += 1) {
      if (rows[row][column] !== '.') {
        continue;
      }
      const here = row + ',' + column;
      // only look right and down: the left and up edges were added from the other cell
      if (column + 1 < rows[row].length && rows[row][column + 1] === '.') {
        graph.addEdge(here, row + ',' + (column + 1));
      }
      if (row + 1 < rows.length && rows[row + 1][column] === '.') {
        graph.addEdge(here, (row + 1) + ',' + column);
      }
    }
  }
  return graph;
}

const maze = buildGridGraph(['..#', '.#.', '...']);
assert.equal(maze.vertexCount(), 7);
assert.equal(maze.edgeCount(), 6);
assert.equal(maze.hasEdge('0,0', '0,1'), true);
assert.equal(maze.hasVertex('0,2'), false);
assert.equal(maze.hasEdge('1,0', '1,2'), false);
assert.equal(buildGridGraph([]).vertexCount(), 0);
const block = buildGridGraph(['..', '..']); // additional test: a 2 by 2 open square is a 4-cycle
assert.equal(block.edgeCount(), 4);
assert.deepEqual(block.neighbors('0,0'), ['0,1', '1,0']);
console.log('Solution 34: all tests passed');
```

**Approach:** Two passes. The first adds every open cell as a vertex, so open cells with no open neighbour still exist. The second pass looks at each open cell's **right** and **lower** neighbour only; the left and upper neighbours are covered when those cells take their own turn, so no edge is added twice. The bounds checks (`column + 1 < width`, `row + 1 < height`) keep reads inside the grid.

**Dry run:** `buildGridGraph(['..', '#.'])`:

| Cell | Open | Right neighbour | Lower neighbour | Edges added |
|---|---|---|---|---|
| `0,0` | yes | `0,1` open | `1,0` wall | `0,0 - 0,1` |
| `0,1` | yes | outside the grid | `1,1` open | `0,1 - 1,1` |
| `1,0` | no (wall) | skipped | skipped | |
| `1,1` | yes | outside | outside | |

The graph has vertices `0,0`, `0,1`, `1,1` and 2 edges.

**Time complexity:** O(R * C) for a grid with R rows and C columns: a constant amount of work per cell.

**Space complexity:** O(R * C) for the graph.

**Edge cases:** An empty grid gives an empty graph; an all-wall grid gives no vertices; a single open cell is a vertex with no edges.

**Additional test:** An open 2 by 2 square gives a 4-cycle with 4 edges (asserted above).

### Solution 35: Dead Ends in a Maze

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function buildGridGraph(rows) {
  const graph = new Graph();
  for (let row = 0; row < rows.length; row += 1) {
    for (let column = 0; column < rows[row].length; column += 1) {
      if (rows[row][column] === '.') {
        graph.addVertex(row + ',' + column);
      }
    }
  }
  for (let row = 0; row < rows.length; row += 1) {
    for (let column = 0; column < rows[row].length; column += 1) {
      if (rows[row][column] !== '.') {
        continue;
      }
      if (column + 1 < rows[row].length && rows[row][column + 1] === '.') {
        graph.addEdge(row + ',' + column, row + ',' + (column + 1));
      }
      if (row + 1 < rows.length && rows[row + 1][column] === '.') {
        graph.addEdge(row + ',' + column, (row + 1) + ',' + column);
      }
    }
  }
  return graph;
}

function countDeadEnds(rows) {
  const graph = buildGridGraph(rows);
  let deadEnds = 0;
  for (const cell of graph.vertices()) {
    if (graph.degree(cell) === 1) {
      deadEnds += 1; // exactly one way in or out
    }
  }
  return deadEnds;
}

assert.equal(countDeadEnds(['..#', '.#.', '...']), 2);
assert.equal(countDeadEnds(['.']), 0);
assert.equal(countDeadEnds(['...']), 2);
assert.equal(countDeadEnds([]), 0);
assert.equal(countDeadEnds(['.#.']), 0); // additional test: two separate single cells
assert.equal(countDeadEnds(['..', '..']), 0); // a loop has no dead ends
console.log('Solution 35: all tests passed');
```

**Approach:** Once the maze is a graph, "dead end" is just "degree 1". Build the grid graph (the same code as Problem 34) and count the vertices whose degree is exactly 1. A degree of 0 (a lone cell) is not a dead end because nothing leads in, and a degree of 2 or more is a corridor or a junction.

**Dry run:** `['..#', '.#.', '...']`:

| Cell | Open neighbours | `degree` | Dead end |
|---|---|---|---|
| `0,0` | `0,1`, `1,0` | 2 | no |
| `0,1` | `0,0` | 1 | **yes** |
| `1,0` | `0,0`, `2,0` | 2 | no |
| `1,2` | `2,2` | 1 | **yes** |
| `2,0` | `1,0`, `2,1` | 2 | no |
| `2,1` | `2,0`, `2,2` | 2 | no |
| `2,2` | `2,1`, `1,2` | 2 | no |

**Time complexity:** O(R * C) to build the graph plus O(R * C) to count: linear in the number of cells.

**Space complexity:** O(R * C) for the graph.

**Edge cases:** An empty maze gives `0`. A lone open cell (degree 0) is not counted. A closed loop has no dead ends.

**Additional test:** `['.#.']` (two lone cells) gives `0`, and an open 2 by 2 square gives `0` (asserted above).

### Solution 36: Build a Complete Graph

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function buildCompleteGraph(n) {
  const graph = new Graph();
  for (let first = 0; first < n; first += 1) {
    graph.addVertex(first); // every vertex exists, even when n is 1
  }
  for (let first = 0; first < n; first += 1) {
    for (let second = first + 1; second < n; second += 1) {
      graph.addEdge(first, second); // each pair once, so no edge is repeated
    }
  }
  return graph;
}

const four = buildCompleteGraph(4);
assert.equal(four.vertexCount(), 4);
assert.equal(four.edgeCount(), 6);
assert.equal(four.hasEdge(2, 3), true);
assert.equal(buildCompleteGraph(1).edgeCount(), 0);
assert.equal(buildCompleteGraph(1).vertexCount(), 1);
assert.equal(buildCompleteGraph(0).vertexCount(), 0);
for (let n = 1; n <= 8; n += 1) { // additional test: the formula n(n-1)/2, and degree n-1 everywhere
  const graph = buildCompleteGraph(n);
  assert.equal(graph.edgeCount(), (n * (n - 1)) / 2);
  for (const vertex of graph.vertices()) {
    assert.equal(graph.degree(vertex), n - 1);
  }
}
console.log('Solution 36: all tests passed');
```

**Approach:** An edge joins an unordered pair, and the nested loops with `second` starting at `first + 1` visit each unordered pair exactly once. Adding the vertices first guarantees that the graph has `n` vertices even if no pair exists. Each vertex ends up joined to the `n - 1` others, and the number of pairs is `n * (n - 1) / 2`.

**Dry run:** `buildCompleteGraph(4)`, after the vertices 0 to 3 exist:

| `first` | `second` values | Edges added |
|---|---|---|
| 0 | 1, 2, 3 | 0-1, 0-2, 0-3 |
| 1 | 2, 3 | 1-2, 1-3 |
| 2 | 3 | 2-3 |
| 3 | (none) | |

Six edges in all, which is `4 * 3 / 2`.

**Time complexity:** O(n²) for the n(n-1)/2 edges (each `addEdge` is O(1) on average).

**Space complexity:** O(n²) for the graph itself.

**Edge cases:** `n = 0` gives an empty graph; `n = 1` gives one vertex with no edge.

**Additional test:** For every `n` from 1 to 8 the edge count equals `n(n-1)/2` and every degree is `n - 1` (asserted above).

### Solution 37: Build a Star Graph

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function buildStarGraph(hub, leaves) {
  const graph = new Graph();
  graph.addVertex(hub); // the hub exists even when there are no leaves
  for (const leaf of leaves) {
    graph.addEdge(hub, leaf);
  }
  return graph;
}

const star = buildStarGraph('Home', ['A', 'B', 'C']);
assert.equal(star.degree('Home'), 3);
assert.equal(star.degree('A'), 1);
assert.equal(star.edgeCount(), 3);
assert.equal(star.hasEdge('A', 'B'), false); // leaves are not joined to each other
const solo = buildStarGraph('Solo', []);
assert.equal(solo.vertexCount(), 1);
assert.equal(solo.edgeCount(), 0);
const big = buildStarGraph(0, [1, 2, 3, 4, 5]); // additional test: a star is a tree, so edges = vertices - 1
assert.equal(big.edgeCount(), big.vertexCount() - 1);
console.log('Solution 37: all tests passed');
```

**Approach:** Every edge of a star has the hub at one end, so the construction is one loop: join the hub to each leaf. `addEdge` creates a leaf the first time it is mentioned. The hub is added explicitly first, because with no leaves there would be no edge to create it. The result is a tree: `k` leaves plus the hub give `k + 1` vertices and `k` edges.

**Dry run:** `buildStarGraph('Home', ['A', 'B', 'C'])`:

| Step | Vertices | Edges |
|---|---|---|
| `addVertex('Home')` | Home | none |
| leaf `'A'` | Home, A | Home-A |
| leaf `'B'` | Home, A, B | Home-A, Home-B |
| leaf `'C'` | Home, A, B, C | Home-A, Home-B, Home-C |

**Time complexity:** O(k) for k leaves.

**Space complexity:** O(k) for the graph.

**Edge cases:** No leaves gives a one-vertex graph. A leaf equal to the hub would throw (no self-loops), which the constraints exclude.

**Additional test:** The star with hub `0` and five leaves has 6 vertices and 5 edges (asserted above).

### Solution 38: Is It a Regular Graph?

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function regularDegreeOf(graph) {
  const vertices = graph.vertices();
  const expected = graph.degree(vertices[0]); // every other vertex must match the first
  for (const vertex of vertices) {
    if (graph.degree(vertex) !== expected) {
      return -1;
    }
  }
  return expected;
}

const triangle = new Graph();
triangle.addEdge(0, 1);
triangle.addEdge(1, 2);
triangle.addEdge(0, 2);
assert.equal(regularDegreeOf(triangle), 2);

const path = new Graph();
path.addEdge(0, 1);
path.addEdge(1, 2);
assert.equal(regularDegreeOf(path), -1);

const single = new Graph();
single.addVertex('only');
assert.equal(regularDegreeOf(single), 0);

const ring = new Graph(); // additional test: a ring of 5 is 2-regular
for (let vertex = 0; vertex < 5; vertex += 1) {
  ring.addEdge(vertex, (vertex + 1) % 5);
}
assert.equal(regularDegreeOf(ring), 2);
console.log('Solution 38: all tests passed');
```

**Approach:** A regular graph has one degree shared by every vertex, so take the first vertex's degree as the expected value and compare every vertex with it. The first difference proves the graph is not regular and returns `-1`. If the loop finishes, all degrees were equal and the expected value is the answer (including `0` for a graph with no edges).

**Dry run:** the path `0-1`, `1-2`:

| `vertex` | `graph.degree(vertex)` | `expected` | Result |
|---|---|---|---|
| (setup) | | 1 (degree of vertex 0) | |
| 0 | 1 | 1 | equal |
| 1 | 2 | 1 | differs: return `-1` |

**Time complexity:** O(V): one degree read per vertex.

**Space complexity:** O(V) for the array returned by `vertices()` (O(1) beyond that).

**Edge cases:** A single vertex is 0-regular. The problem promises at least one vertex, because `vertices[0]` would be `undefined` for an empty graph.

**Additional test:** A 5-vertex ring gives `2` (asserted above).

### Solution 39: Check a Two-Colouring

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function isValidTwoColoring(graph, colorOf) {
  for (const vertex of graph.vertices()) {
    const color = colorOf[vertex];
    if (color !== 0 && color !== 1) {
      return false; // a missing or unknown colour
    }
    for (const neighbor of graph.neighbors(vertex)) {
      if (colorOf[neighbor] === color) {
        return false; // an edge inside one colour group
      }
    }
  }
  return true;
}

const graph = new Graph();
graph.addEdge('S1', 'C1');
graph.addEdge('S1', 'C2');
graph.addEdge('S2', 'C2');
assert.equal(isValidTwoColoring(graph, { S1: 0, S2: 0, C1: 1, C2: 1 }), true);
assert.equal(isValidTwoColoring(graph, { S1: 0, S2: 1, C1: 1, C2: 1 }), false);
assert.equal(isValidTwoColoring(graph, { S1: 0, S2: 0, C1: 1 }), false); // C2 has no colour

const triangle = new Graph(); // additional test: a triangle can never be two-coloured
triangle.addEdge('X', 'Y');
triangle.addEdge('Y', 'Z');
triangle.addEdge('X', 'Z');
assert.equal(isValidTwoColoring(triangle, { X: 0, Y: 1, Z: 0 }), false);
assert.equal(isValidTwoColoring(new Graph(), {}), true);
console.log('Solution 39: all tests passed');
```

**Approach:** The colouring is valid exactly when no edge has both ends of the same colour. Since the graph stores every edge at both ends, looking at each vertex and all its neighbours examines every edge (twice, which is harmless). Each vertex must also have a real colour, otherwise `undefined === undefined` could hide a problem. This verifies a colouring; **finding** one for an unknown graph needs the walks of a later topic.

**Dry run:** the second colouring `{ S1: 0, S2: 1, C1: 1, C2: 1 }`:

| `vertex` | `color` | Neighbours | Same colour as a neighbour? |
|---|---|---|---|
| S1 | 0 | C1 (1), C2 (1) | no |
| S2 | 1 | C2 (1) | **yes: return `false`** |

**Time complexity:** O(V + E): every vertex and every stored neighbour entry is looked at once.

**Space complexity:** O(V) auxiliary for the vertex array.

**Edge cases:** A missing colour or a colour outside `0` and `1` returns `false`. An empty graph is validly coloured. A graph with an odd cycle (such as a triangle) has no valid colouring at all.

**Additional test:** Every assignment fails for the triangle; the one tested here already has `X` and `Z` equal (asserted above).

### Solution 40: Clean an Edge List

```js
const assert = require('node:assert/strict');

function cleanEdgeList(edges) {
  const kept = [];
  for (const [first, second] of edges) {
    if (first === second) {
      continue; // a self-loop
    }
    const smaller = first < second ? first : second;
    const larger = first < second ? second : first;
    let alreadyKept = false;
    for (const [keptSmaller, keptLarger] of kept) { // compare with every edge kept so far
      if (keptSmaller === smaller && keptLarger === larger) {
        alreadyKept = true;
        break;
      }
    }
    if (!alreadyKept) {
      kept.push([smaller, larger]);
    }
  }
  return kept;
}

assert.deepEqual(cleanEdgeList([[1, 0], [0, 1], [2, 2], [1, 2], [2, 1], [0, 1]]), [[0, 1], [1, 2]]);
assert.deepEqual(cleanEdgeList([[3, 3]]), []);
assert.deepEqual(cleanEdgeList([]), []);
const original = [[2, 1], [1, 2]]; // additional test: the input is not changed
assert.deepEqual(cleanEdgeList(original), [[1, 2]]);
assert.deepEqual(original, [[2, 1], [1, 2]]);
console.log('Solution 40: all tests passed');
```

**Approach:** Give each edge one canonical form, `[smaller, larger]`, so that `[2, 1]` and `[1, 2]` are recognised as the same. Skip self-loops. Keep the edge only if the same canonical pair is not already in the kept list; because we scan the input in order, the first appearance wins. This version re-reads the kept list for every edge, which is easy to write but slow for long lists.

**Dry run:** `[[1, 0], [0, 1], [2, 2], [1, 2], [2, 1], [0, 1]]`:

| Pair | Self-loop | Canonical | Already kept | `kept` afterwards |
|---|---|---|---|---|
| `[1, 0]` | no | `[0, 1]` | no | `[[0, 1]]` |
| `[0, 1]` | no | `[0, 1]` | yes | `[[0, 1]]` |
| `[2, 2]` | yes (skipped) | | | `[[0, 1]]` |
| `[1, 2]` | no | `[1, 2]` | no | `[[0, 1], [1, 2]]` |
| `[2, 1]` | no | `[1, 2]` | yes | unchanged |
| `[0, 1]` | no | `[0, 1]` | yes | unchanged |

**Time complexity:** O(E²) in the worst case, where E is the number of input pairs: each pair may be compared with every kept pair.

**Space complexity:** O(E) for the result.

**Edge cases:** Empty input gives `[]`; a list of only self-loops gives `[]`; the input array is never modified.

**Additional test:** `[[2, 1], [1, 2]]` becomes `[[1, 2]]` and the input stays as it was (asserted above).

#### Improved approach: one Set lookup per edge

```js
const assert = require('node:assert/strict');

function cleanEdgeListFast(edges) {
  const seenKeys = new Set();
  const kept = [];
  for (const [first, second] of edges) {
    if (first === second) {
      continue;
    }
    const smaller = first < second ? first : second;
    const larger = first < second ? second : first;
    const key = smaller + ',' + larger; // one value that stands for the pair
    if (!seenKeys.has(key)) {
      seenKeys.add(key);
      kept.push([smaller, larger]);
    }
  }
  return kept;
}

assert.deepEqual(cleanEdgeListFast([[1, 0], [0, 1], [2, 2], [1, 2], [2, 1], [0, 1]]), [[0, 1], [1, 2]]);
assert.deepEqual(cleanEdgeListFast([[3, 3]]), []);
assert.deepEqual(cleanEdgeListFast([]), []);
const many = [];
for (let index = 0; index < 20000; index += 1) {
  many.push([index % 100, (index + 1) % 100]); // 20000 pairs, only 100 distinct edges
}
assert.equal(cleanEdgeListFast(many).length, 100);
console.log('Solution 40 (improved): all tests passed');
```

**Trade-offs:** Turning each pair into the text key `'smaller,larger'` lets a `Set` answer "seen before?" in O(1) on average, so the whole job is O(E) time with O(E) extra space for the Set. The key is unambiguous because the labels are whole numbers (`'1,23'` and `'12,3'` differ); labels that may contain commas would need another separator. The nested-loop version needs no extra memory but grows quadratically.

### Solution 41: Count Walks of Length Two

```js
const assert = require('node:assert/strict');

function countWalksOfLengthTwo(matrix) {
  const size = matrix.length;
  const product = [];
  for (let row = 0; row < size; row += 1) {
    product.push(new Array(size).fill(0)); // a separate row each time
  }
  for (let row = 0; row < size; row += 1) {
    for (let column = 0; column < size; column += 1) {
      for (let middle = 0; middle < size; middle += 1) {
        // the walk row -> middle -> column exists when both steps exist
        product[row][column] += matrix[row][middle] * matrix[middle][column];
      }
    }
  }
  return product;
}

assert.deepEqual(countWalksOfLengthTwo([[0, 1, 0], [1, 0, 1], [0, 1, 0]]), [[1, 0, 1], [0, 2, 0], [1, 0, 1]]);
assert.deepEqual(countWalksOfLengthTwo([[0, 1, 0], [0, 0, 1], [0, 0, 0]]), [[0, 0, 1], [0, 0, 0], [0, 0, 0]]);
assert.deepEqual(countWalksOfLengthTwo([]), []);
const town = [ // additional test: the diagonal holds the degrees
  [0, 1, 1, 0, 0],
  [1, 0, 1, 0, 0],
  [1, 1, 0, 1, 0],
  [0, 0, 1, 0, 0],
  [0, 0, 0, 0, 0],
];
const squared = countWalksOfLengthTwo(town);
assert.deepEqual(squared.map((row, index) => row[index]), [2, 2, 3, 1, 0]);
assert.equal(squared[0][3], 1);
console.log('Solution 41: all tests passed');
```

**Approach:** Each cell of the product is a sum over a stop-over vertex: the product `matrix[row][middle] * matrix[middle][column]` is `1` only when both steps exist, so adding over every `middle` counts the walks `row -> middle -> column`. For an undirected graph the walk `row -> middle -> row` exists for every neighbour `middle`, which is why the diagonal equals the degree.

**Dry run:** cell `[0][2]` for the path `0-1-2`:

| `middle` | `matrix[0][middle]` | `matrix[middle][2]` | Product | Running total |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | **1** | 1 |
| 2 | 0 | 0 | 0 | 1 |

So `product[0][2]` is `1`: the single walk `0 -> 1 -> 2`.

**Time complexity:** O(V³), where V is the number of vertices: three nested loops of length V.

**Space complexity:** O(V²) for the result matrix.

**Edge cases:** An empty matrix gives `[]`. A graph with no edges gives an all-zero matrix. Walks may repeat vertices, which is why `[1][1]` counts going out and back.

**Additional test:** For the lesson's town matrix the diagonal is `2 2 3 1 0`, the degrees (asserted above).

### Solution 42: Count the Triangles

```js
const assert = require('node:assert/strict');

function multiply(left, right) {
  const size = left.length;
  const product = [];
  for (let row = 0; row < size; row += 1) {
    product.push(new Array(size).fill(0));
  }
  for (let row = 0; row < size; row += 1) {
    for (let column = 0; column < size; column += 1) {
      for (let middle = 0; middle < size; middle += 1) {
        product[row][column] += left[row][middle] * right[middle][column];
      }
    }
  }
  return product;
}

function countTriangles(matrix) {
  const squared = multiply(matrix, matrix); // squared[i][j] = common neighbours of i and j
  let total = 0;
  for (let first = 0; first < matrix.length; first += 1) {
    for (let second = 0; second < matrix.length; second += 1) {
      total += matrix[first][second] * squared[first][second]; // counts only when first-second is an edge
    }
  }
  return total / 6; // each triangle: 3 edges, each read in 2 orders
}

const tailed = [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]];
assert.equal(countTriangles(tailed), 1);
const complete4 = [[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]];
assert.equal(countTriangles(complete4), 4);
assert.equal(countTriangles([[0, 1, 0], [1, 0, 1], [0, 1, 0]]), 0);
assert.equal(countTriangles([]), 0);
const complete5 = []; // additional test: K5 has 10 triangles (5 choose 3)
for (let row = 0; row < 5; row += 1) {
  complete5.push([]);
  for (let column = 0; column < 5; column += 1) {
    complete5[row].push(row === column ? 0 : 1);
  }
}
assert.equal(countTriangles(complete5), 10);
console.log('Solution 42: all tests passed');
```

**Approach:** The cell `squared[i][j]` counts the middle vertices `k` joined to both `i` and `j`. If `i` and `j` are themselves joined, each such `k` makes the triple `{i, j, k}` a triangle. Summing `matrix[i][j] * squared[i][j]` over all ordered pairs therefore counts every triangle once for each of its 3 edges in both orders: 6 times. Dividing by 6 gives the answer (it is always a whole number).

**Dry run:** the tailed triangle. The ordered pairs that are edges and their common-neighbour counts:

| Ordered edge `(i, j)` | `squared[i][j]` | Reason |
|---|---|---|
| (0,1) and (1,0) | 1 each | common neighbour 2 |
| (0,2) and (2,0) | 1 each | common neighbour 1 |
| (1,2) and (2,1) | 1 each | common neighbour 0 |
| (2,3) and (3,2) | 0 each | 3 has no neighbour except 2 |

The sum is `6`, and `6 / 6 = 1` triangle.

**Time complexity:** O(V³) for the multiplication, where V is the number of vertices.

**Space complexity:** O(V²) for the product matrix.

**Edge cases:** An empty graph gives `0`; a path or any tree gives `0`; the formula needs a symmetric matrix with a zero diagonal.

**Additional test:** The complete graph on 5 vertices has `5 * 4 * 3 / 6 = 10` triangles (asserted above).

#### Improved approach: extend only real edges

```js
const assert = require('node:assert/strict');

function countTrianglesFast(matrix) {
  const size = matrix.length;
  let triangles = 0;
  for (let first = 0; first < size; first += 1) {
    for (let second = first + 1; second < size; second += 1) {
      if (matrix[first][second] === 0) {
        continue; // no triangle can use a pair that is not an edge
      }
      for (let third = second + 1; third < size; third += 1) {
        if (matrix[first][third] === 1 && matrix[second][third] === 1) {
          triangles += 1; // first < second < third, so each triangle is counted once
        }
      }
    }
  }
  return triangles;
}

assert.equal(countTrianglesFast([[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]), 1);
assert.equal(countTrianglesFast([[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]]), 4);
assert.equal(countTrianglesFast([[0, 1, 0], [1, 0, 1], [0, 1, 0]]), 0);
assert.equal(countTrianglesFast([]), 0);
console.log('Solution 42 (improved): all tests passed');
```

**Trade-offs:** This version never builds a product matrix: it takes each edge `first-second` with `first < second` and looks for a third vertex joined to both, so every triangle is found exactly once and no division is needed. For a sparse graph it does O(V² + E * V) work (E edges, each scanning V candidates) and O(1) extra space, against O(V³) time and O(V²) space for the matrix method. The matrix method is still worth knowing: the same idea with higher powers of `A` counts walks of any length.

### Solution 43: Friend Suggestions

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function suggestFriends(graph, person) {
  const mutualCount = new Map(); // candidate -> number of mutual friends
  for (const friend of graph.neighbors(person)) {
    for (const other of graph.neighbors(friend)) {
      if (other !== person && !graph.hasEdge(person, other)) {
        mutualCount.set(other, (mutualCount.get(other) || 0) + 1);
      }
    }
  }
  const candidates = [...mutualCount.keys()];
  candidates.sort((first, second) => {
    if (mutualCount.get(first) !== mutualCount.get(second)) {
      return mutualCount.get(second) - mutualCount.get(first); // more mutual friends first
    }
    return first < second ? -1 : 1; // then alphabetical
  });
  return candidates;
}

const graph = new Graph();
graph.addEdge('Ana', 'Ben');
graph.addEdge('Ana', 'Cy');
graph.addEdge('Ben', 'Dee');
graph.addEdge('Cy', 'Dee');
graph.addEdge('Cy', 'Eve');
assert.deepEqual(suggestFriends(graph, 'Ana'), ['Dee', 'Eve']);
assert.deepEqual(suggestFriends(graph, 'Zed'), []);
assert.deepEqual(suggestFriends(graph, 'Eve'), ['Ana', 'Dee']); // Eve's friend Cy knows Ana and Dee
graph.addVertex('Fay'); // additional test: someone without friends gets no suggestions
assert.deepEqual(suggestFriends(graph, 'Fay'), []);
console.log('Solution 43: all tests passed');
```

**Approach:** Every suggestion is a neighbour of a neighbour, so loop over your friends and then over their friends. Skip yourself and people who are already your friends (`hasEdge` is one step). Each time a candidate appears, add 1 to its tally in a `Map`: the final tally is the number of mutual friends, because the candidate was reached once through each of them. Finally sort the candidates by tally (descending) and by name for ties.

**Dry run:** `suggestFriends(graph, 'Ana')`:

| `friend` | `other` | Kept? | `mutualCount` afterwards |
|---|---|---|---|
| Ben | Ana | no (it is Ana) | `{}` |
| Ben | Dee | yes | `{Dee: 1}` |
| Cy | Ana | no | `{Dee: 1}` |
| Cy | Dee | yes | `{Dee: 2}` |
| Cy | Eve | yes | `{Dee: 2, Eve: 1}` |

Sorted by tally, then name: `['Dee', 'Eve']`.

**Time complexity:** O(sum of the friends' degrees + K log K) for K candidates: each friend's neighbour list is read once, then the candidates are sorted.

**Space complexity:** O(K) for the tallies and the result.

**Edge cases:** An unknown person or a person with no friends gives `[]` (`neighbors` returns an empty array). Existing friends never appear. Names are distinct, so the comparator never has to return `0`.

**Additional test:** `Eve` (one friend, `Cy`) is offered `Ana` and `Dee`, both with one mutual friend, in alphabetical order (asserted above).

### Solution 44: Binary Tree to Graph

```js
const assert = require('node:assert/strict');

class TreeNode {
  constructor(value, left = null, right = null) {
    this.value = value;
    this.left = left;
    this.right = right;
  }
}

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function treeToGraph(root) {
  const graph = new Graph();
  if (root === null) {
    return graph;
  }
  function visit(node) {
    graph.addVertex(node.value); // a single-node tree still needs its vertex
    for (const child of [node.left, node.right]) {
      if (child !== null) {
        graph.addEdge(node.value, child.value); // one edge per parent-child link
        visit(child);
      }
    }
  }
  visit(root);
  return graph;
}

const root = new TreeNode(1, new TreeNode(2, new TreeNode(4), new TreeNode(5)), new TreeNode(3));
const graph = treeToGraph(root);
assert.equal(graph.vertexCount(), 5);
assert.equal(graph.edgeCount(), 4); // a tree always has one edge fewer than vertices
assert.equal(graph.degree(2), 3); // a parent and two children
assert.equal(graph.degree(4), 1); // a leaf
assert.equal(graph.hasEdge(5, 2), true);
assert.equal(treeToGraph(null).vertexCount(), 0);
const single = treeToGraph(new TreeNode(9)); // additional test: one node, no edges
assert.equal(single.vertexCount(), 1);
assert.equal(single.edgeCount(), 0);
console.log('Solution 44: all tests passed');
```

**Approach:** A tree is a graph in which each non-root node is joined to its parent. A recursive helper adds the current node as a vertex, and for each existing child adds the edge to that child and recurses into it. Every node is visited once, and every non-root node adds exactly one edge, so the result has one edge fewer than vertices.

**Dry run:** the tree `1(2(4, 5), 3)`:

| Call | Action | Edges added so far |
|---|---|---|
| `visit(1)` | child 2: edge 1-2, recurse | 1-2 |
| `visit(2)` | child 4: edge 2-4, recurse | 1-2, 2-4 |
| `visit(4)` | no children | |
| `visit(2)` continues | child 5: edge 2-5, recurse | 1-2, 2-4, 2-5 |
| `visit(5)` | no children | |
| `visit(1)` continues | child 3: edge 1-3, recurse | 1-2, 2-4, 2-5, 1-3 |
| `visit(3)` | no children | 4 edges |

**Time complexity:** O(n) for n nodes: one visit and one `addEdge` per node.

**Space complexity:** O(n) for the graph, plus O(h) call stack for a tree of height h.

**Edge cases:** `null` gives an empty graph; a single node gives one vertex and no edge. Node values must be distinct, or two nodes would merge into one vertex.

**Additional test:** A lone node `9` gives 1 vertex and 0 edges (asserted above).

### Solution 45: Array Heap as a Graph

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function heapToGraph(heap) {
  const graph = new Graph();
  for (let index = 0; index < heap.length; index += 1) {
    graph.addVertex(heap[index]);
    if (index > 0) {
      const parentIndex = Math.floor((index - 1) / 2); // the heap's parent formula
      graph.addEdge(heap[parentIndex], heap[index]);
    }
  }
  return graph;
}

const graph = heapToGraph([1, 3, 2, 7, 4]);
assert.equal(graph.vertexCount(), 5);
assert.equal(graph.edgeCount(), 4);
assert.deepEqual(graph.neighbors(3), [1, 7, 4]);
assert.deepEqual(graph.neighbors(1), [3, 2]);
assert.equal(heapToGraph([]).vertexCount(), 0);
const single = heapToGraph([42]); // additional test: one item is a vertex with no edge
assert.equal(single.vertexCount(), 1);
assert.equal(single.edgeCount(), 0);
const seven = heapToGraph([1, 2, 3, 4, 5, 6, 7]);
assert.equal(seven.degree(1), 2); // the root has two children
assert.equal(seven.degree(2), 3); // an inner node: a parent and two children
console.log('Solution 45: all tests passed');
```

**Approach:** The heap array is a tree stored by position: the parent of index `i` is `Math.floor((i - 1) / 2)`. Walk the array, add each value as a vertex and, for every index except the root, join it to its parent's value. Because every non-root index gets exactly one parent edge, the graph has `n - 1` edges and no cycle: a tree.

**Dry run:** `heapToGraph([1, 3, 2, 7, 4])`:

| `index` | Value | `parentIndex` | Edge added |
|---|---|---|---|
| 0 | 1 | (root) | none |
| 1 | 3 | `floor(0 / 2) = 0` | 1-3 |
| 2 | 2 | `floor(1 / 2) = 0` | 1-2 |
| 3 | 7 | `floor(2 / 2) = 1` | 3-7 |
| 4 | 4 | `floor(3 / 2) = 1` | 3-4 |

**Time complexity:** O(n) for n array items.

**Space complexity:** O(n) for the graph.

**Edge cases:** An empty array gives an empty graph; one item gives a vertex without edges; values must be distinct, or two positions would merge into one vertex.

**Additional test:** In the full 7-item heap the root has degree 2 and an inner node has degree 3 (asserted above).

### Solution 46: Count the Probes

```js
const assert = require('node:assert/strict');

function countProbes(vertexCount, edges, from, to) {
  const adjacency = [];
  const matrix = [];
  for (let vertex = 0; vertex < vertexCount; vertex += 1) { // building does not count as probing
    adjacency.push([]);
    matrix.push(new Array(vertexCount).fill(0));
  }
  for (const [first, second] of edges) {
    adjacency[first].push(second);
    adjacency[second].push(first);
    matrix[first][second] = 1;
    matrix[second][first] = 1;
  }

  let edgeListProbes = 0;
  for (const [first, second] of edges) {
    edgeListProbes += 1; // one pair looked at
    if ((first === from && second === to) || (first === to && second === from)) {
      break;
    }
  }

  let adjacencyListProbes = 0;
  for (const neighbor of adjacency[from]) {
    adjacencyListProbes += 1; // one neighbour looked at
    if (neighbor === to) {
      break;
    }
  }

  const matrixProbes = 1; // matrix[from][to] is read exactly once
  return { edgeList: edgeListProbes, adjacencyList: adjacencyListProbes, matrix: matrixProbes };
}

const edges = [[0, 1], [0, 2], [1, 2], [2, 3]];
assert.deepEqual(countProbes(5, edges, 2, 3), { edgeList: 4, adjacencyList: 3, matrix: 1 });
assert.deepEqual(countProbes(5, edges, 0, 3), { edgeList: 4, adjacencyList: 2, matrix: 1 });
assert.deepEqual(countProbes(5, edges, 4, 0), { edgeList: 4, adjacencyList: 0, matrix: 1 }); // isolated vertex
const pathEdges = []; // additional test: on a long path, asking about the last edge exposes the costs
for (let vertex = 0; vertex < 999; vertex += 1) {
  pathEdges.push([vertex, vertex + 1]);
}
assert.deepEqual(countProbes(1000, pathEdges, 998, 999), { edgeList: 999, adjacencyList: 2, matrix: 1 });
console.log('Solution 46: all tests passed');
```

**Approach:** Build the adjacency list and the matrix from the edges (not counted), then run each shape's own search with a counter that goes up once per stored item looked at. The edge list has no index, so it checks pairs in order, in either orientation, until one matches. The adjacency list only looks inside the list of `from`, in order, until it finds `to`. The matrix needs a single cell read, whatever the graph. A missing edge makes the first two scans run to the end of their data.

**Dry run:** `countProbes(5, edges, 2, 3)`:

| Shape | What is examined | Probes |
|---|---|---|
| edge list | `[0,1]`, `[0,2]`, `[1,2]`, then `[2,3]` matches | 4 |
| adjacency list | `adjacency[2]` is `[0, 1, 3]`: 0, 1, then 3 matches | 3 |
| matrix | cell `[2][3]` | 1 |

**Time complexity:** O(V² + E) to build everything (dominated by the matrix); the three counted searches take O(E), O(degree) and O(1).

**Space complexity:** O(V²) for the matrix plus O(V + E) for the list.

**Edge cases:** An isolated `from` has an empty list, so the list needs 0 probes. A missing edge makes the edge list scan all E pairs.

**Additional test:** On a 1000-vertex path the last edge costs the edge list 999 probes, the list 2 and the matrix 1 (asserted above), the cost table in action.

### Solution 47: Build a Circulant Graph

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function buildCirculantGraph(n, k) {
  const graph = new Graph();
  for (let vertex = 0; vertex < n; vertex += 1) {
    graph.addVertex(vertex);
  }
  for (let vertex = 0; vertex < n; vertex += 1) {
    for (let step = 1; step <= k / 2; step += 1) {
      graph.addEdge(vertex, (vertex + step) % n); // % wraps around the circle
    }
  }
  return graph;
}

const ring = buildCirculantGraph(6, 2);
assert.equal(ring.edgeCount(), 6);
assert.equal(ring.hasEdge(5, 0), true); // the wrap-around edge
for (const vertex of ring.vertices()) {
  assert.equal(ring.degree(vertex), 2);
}
assert.equal(buildCirculantGraph(5, 4).edgeCount(), 10); // the complete graph on 5 vertices
assert.equal(buildCirculantGraph(7, 0).edgeCount(), 0);
assert.equal(buildCirculantGraph(7, 0).vertexCount(), 7);
const eight = buildCirculantGraph(8, 4); // additional test: 4-regular with 8 * 4 / 2 = 16 edges
assert.equal(eight.edgeCount(), 16);
assert.deepEqual([...eight.neighbors(0)].sort((a, b) => a - b), [1, 2, 6, 7]);
for (const vertex of eight.vertices()) {
  assert.equal(eight.degree(vertex), 4);
}
console.log('Solution 47: all tests passed');
```

**Approach:** Joining every vertex to the `k / 2` vertices **after** it is enough: the edge to a vertex *before* it is created by that earlier vertex's turn. `(vertex + step) % n` wraps positions past `n - 1` back to the start. Because `k < n`, the steps `1 .. k / 2` forward and the steps `1 .. k / 2` backward never land on the same vertex or on the vertex itself, so every vertex ends with exactly `k` neighbours and the graph has `n * k / 2` edges. With `k = 2` this is the ring.

**Dry run:** `buildCirculantGraph(6, 2)` (so `k / 2` is 1 step):

| `vertex` | `(vertex + 1) % 6` | Edge added |
|---|---|---|
| 0 | 1 | 0-1 |
| 1 | 2 | 1-2 |
| 2 | 3 | 2-3 |
| 3 | 4 | 3-4 |
| 4 | 5 | 4-5 |
| 5 | 0 | 5-0 (wrap-around) |

**Time complexity:** O(n * k) edge insertions.

**Space complexity:** O(n * k) for the graph.

**Edge cases:** `k = 0` gives isolated vertices. `k = n - 1` (with `n` odd) gives the complete graph. The condition `k < n` is what stops a vertex from being joined to itself or twice to the same vertex.

**Additional test:** `C(8, 4)` is 4-regular with 16 edges, and vertex 0 is joined to 1, 2, 6 and 7 (asserted above).

### Solution 48: Can These Degrees Form a Graph?

```js
const assert = require('node:assert/strict');

function isGraphicalSequence(degrees) {
  const remaining = [...degrees]; // work on a copy: the caller's array must not change
  while (remaining.length > 0) {
    remaining.sort((first, second) => second - first); // largest first
    const largest = remaining.shift(); // take the largest degree off the list
    if (largest === 0) {
      return true; // the list is sorted, so everything left is 0 too: no more edges needed
    }
    if (largest > remaining.length) {
      return false; // not enough other vertices to be joined to
    }
    for (let index = 0; index < largest; index += 1) {
      remaining[index] -= 1; // join the largest vertex to the next `largest` vertices
      if (remaining[index] < 0) {
        return false; // that vertex has no free degree left
      }
    }
  }
  return true;
}

assert.equal(isGraphicalSequence([3, 2, 2, 1]), true);
assert.equal(isGraphicalSequence([3, 3, 1, 1]), false);
assert.equal(isGraphicalSequence([1, 1, 1]), false);
assert.equal(isGraphicalSequence([]), true);
assert.equal(isGraphicalSequence([0, 0, 0]), true);
assert.equal(isGraphicalSequence([5, 1, 1, 1, 1, 1]), true); // additional test: a star
const kept = [1, 3, 2, 2];
isGraphicalSequence(kept);
assert.deepEqual(kept, [1, 3, 2, 2]); // the input is not changed
console.log('Solution 48: all tests passed');
```

**Approach:** The Havel-Hakimi rule: if any graph has these degrees, then one exists in which the vertex with the largest degree `d` is joined to the `d` next-largest vertices. Make that choice, which uses up one degree of each of those vertices, remove the finished vertex and ask the same question about the smaller list. If a vertex needs more partners than remain, or a degree would drop below zero, no graph exists. When the largest remaining degree is 0 (or nothing is left), the degrees have all been satisfied.

**Dry run:** `isGraphicalSequence([3, 2, 2, 1])`:

| Round | List after sorting | `largest` | List after removing and subtracting |
|---|---|---|---|
| 1 | `[3, 2, 2, 1]` | 3 | `[1, 1, 0]` (3 is at most 3 items; lower all three) |
| 2 | `[1, 1, 0]` | 1 | `[0, 0]` (lower the first of the two) |
| 3 | `[0, 0]` | 0 | return `true` |

**Time complexity:** O(n² log n) for n degrees: up to n rounds, each sorting the list and lowering up to n items.

**Space complexity:** O(n) for the copy.

**Edge cases:** An empty list is `true`; an odd sum always ends in `false`; a degree of at least `n` needs more partners than exist and returns `false`.

**Additional test:** A star (one 5 and five 1s) is `true`, and the input array stays unchanged (asserted above).

### Solution 49: Bipartite by Construction

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight); // an undirected edge is stored in both places
    }
  }

  hasVertex(vertex) {
    return this.adjacency.has(vertex);
  }

  hasEdge(from, to) {
    return this.hasVertex(from) && this.adjacency.get(from).has(to);
  }

  weight(from, to) {
    return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined;
  }

  neighbors(vertex) {
    return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    // for a directed graph this is the out-degree (arrows leaving the vertex)
    return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  inDegree(vertex) {
    let count = 0;
    for (const neighborMap of this.adjacency.values()) {
      if (neighborMap.has(vertex)) {
        count += 1;
      }
    }
    return count;
  }

  vertices() {
    return [...this.adjacency.keys()];
  }

  vertexCount() {
    return this.adjacency.size;
  }

  edgeCount() {
    let entries = 0;
    for (const neighborMap of this.adjacency.values()) {
      entries += neighborMap.size;
    }
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

function buildCompleteBipartite(leftCount, rightCount) {
  const graph = new Graph();
  for (let left = 0; left < leftCount; left += 1) {
    graph.addVertex('L' + left); // both groups exist even if the other is empty
  }
  for (let right = 0; right < rightCount; right += 1) {
    graph.addVertex('R' + right);
  }
  for (let left = 0; left < leftCount; left += 1) {
    for (let right = 0; right < rightCount; right += 1) {
      graph.addEdge('L' + left, 'R' + right); // only across the groups, never inside one
    }
  }
  return graph;
}

const graph = buildCompleteBipartite(2, 3);
assert.equal(graph.vertexCount(), 5);
assert.equal(graph.edgeCount(), 6);
assert.equal(graph.degree('L0'), 3);
assert.equal(graph.degree('R2'), 2);
assert.equal(graph.hasEdge('L0', 'L1'), false);
for (const vertex of graph.vertices()) { // the colouring "L = 0, R = 1" is valid by construction
  for (const neighbor of graph.neighbors(vertex)) {
    assert.notEqual(vertex[0], neighbor[0]);
  }
}
const onlyRight = buildCompleteBipartite(0, 3);
assert.equal(onlyRight.vertexCount(), 3);
assert.equal(onlyRight.edgeCount(), 0);
const star = buildCompleteBipartite(1, 4); // additional test: K(1, 4) is a star with hub L0
assert.equal(star.degree('L0'), 4);
assert.equal(star.edgeCount(), 4);
console.log('Solution 49: all tests passed');
```

**Approach:** The two groups get different labels (`L...` and `R...`), and edges are created only between a left vertex and a right vertex, by a nested loop over the two groups. No edge can join two left vertices or two right vertices, so every edge crosses between the groups: the graph is bipartite because of the way it was built, and the labels themselves give a valid two-colouring. There are `leftCount * rightCount` edges. Adding all vertices first keeps an empty group from hiding the other.

**Dry run:** `buildCompleteBipartite(2, 3)`, edges in creation order:

| `left` | `right` values | Edges added |
|---|---|---|
| 0 | 0, 1, 2 | L0-R0, L0-R1, L0-R2 |
| 1 | 0, 1, 2 | L1-R0, L1-R1, L1-R2 |

Six edges, so each `L` vertex has degree 3 and each `R` vertex has degree 2.

**Time complexity:** O(m * n) for m left and n right vertices.

**Space complexity:** O(m * n) for the graph.

**Edge cases:** One empty group gives isolated vertices of the other group and no edges. `K(1, n)` is a star.

**Additional test:** `K(1, 4)` has a hub of degree 4 and 4 edges, the star from Problem 37 (asserted above).

### Solution 50: Design a Graph Class

```js
const assert = require('node:assert/strict');

class Graph {
  constructor(isDirected = false) {
    this.isDirected = isDirected;
    this.adjacency = new Map(); // vertex -> Map(neighbour -> weight)
    this.edgeTotal = 0; // must always equal the number of edges
  }

  addVertex(vertex) {
    if (!this.adjacency.has(vertex)) {
      this.adjacency.set(vertex, new Map());
    }
  }

  addEdge(from, to, weight = 1) {
    if (from === to) {
      throw new Error('self-loops are not allowed: ' + from);
    }
    this.addVertex(from);
    this.addVertex(to);
    const isNew = !this.hasEdge(from, to); // ask BEFORE changing anything
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) {
      this.adjacency.get(to).set(from, weight);
    }
    if (isNew) {
      this.edgeTotal += 1;
    }
  }

  hasEdge(from, to) {
    return this.adjacency.has(from) && this.adjacency.get(from).has(to);
  }

  removeEdge(from, to) {
    if (!this.hasEdge(from, to)) {
      return false;
    }
    this.adjacency.get(from).delete(to);
    if (!this.isDirected) {
      this.adjacency.get(to).delete(from);
    }
    this.edgeTotal -= 1;
    return true;
  }

  neighbors(vertex) {
    return this.adjacency.has(vertex) ? [...this.adjacency.get(vertex).keys()] : [];
  }

  degree(vertex) {
    return this.adjacency.has(vertex) ? this.adjacency.get(vertex).size : 0;
  }

  edgeCount() {
    return this.edgeTotal;
  }

  toEdgeList() {
    const edges = [];
    const finished = new Set(); // undirected: vertices whose edges were all reported already
    for (const [from, neighborMap] of this.adjacency) {
      for (const to of neighborMap.keys()) {
        if (this.isDirected || !finished.has(to)) {
          edges.push([from, to]);
        }
      }
      finished.add(from);
    }
    return edges;
  }

  density() {
    const vertexCount = this.adjacency.size;
    if (vertexCount < 2) {
      return 0;
    }
    const pairs = vertexCount * (vertexCount - 1);
    return this.edgeTotal / (this.isDirected ? pairs : pairs / 2);
  }
}

const graph = new Graph();
graph.addEdge('A', 'B');
graph.addEdge('B', 'C');
graph.addEdge('A', 'C');
assert.equal(graph.edgeCount(), 3);
graph.addEdge('B', 'A'); // already present: only the weight could change
assert.equal(graph.edgeCount(), 3);
assert.equal(graph.removeEdge('A', 'B'), true);
assert.equal(graph.removeEdge('A', 'B'), false);
assert.equal(graph.edgeCount(), 2);
assert.deepEqual(graph.toEdgeList(), [['A', 'C'], ['B', 'C']]);
assert.equal(graph.density(), 2 / 3);
assert.deepEqual(graph.neighbors('Q'), []);
assert.equal(graph.degree('Q'), 0);
assert.throws(() => graph.addEdge('A', 'A'), Error);

const directed = new Graph(true); // additional test: arrows in both directions are two edges
directed.addEdge(1, 2);
directed.addEdge(2, 1);
assert.equal(directed.edgeCount(), 2);
assert.deepEqual(directed.toEdgeList(), [[1, 2], [2, 1]]);
assert.equal(directed.density(), 1);
assert.equal(new Graph().density(), 0);
console.log('Solution 50: all tests passed');
```

**Approach:** The class keeps one fact in two places: the stored neighbour entries, and the counter `edgeTotal`. Every method that changes entries must change the counter with it, or `edgeCount()` lies. `addEdge` therefore asks `hasEdge` **before** it stores anything: only a new edge raises the counter, so re-adding an edge changes just its weight. `removeEdge` lowers the counter only when it really removed something. `toEdgeList` lists every arrow of a directed graph, and for an undirected graph skips a neighbour that has already been fully processed (it reported the shared edge earlier), so each edge appears once.

**Dry run:** `edgeTotal` through the example:

| Call | Effect | `edgeTotal` |
|---|---|---|
| `addEdge('A', 'B')` | new edge | 1 |
| `addEdge('B', 'C')` | new edge | 2 |
| `addEdge('A', 'C')` | new edge | 3 |
| `addEdge('B', 'A')` | `hasEdge` is true: weight update only | 3 |
| `removeEdge('A', 'B')` | edge existed, both entries deleted | 2 |
| `removeEdge('A', 'B')` | no edge: returns `false` | 2 |

Then `toEdgeList()` visits `A` (neighbour `C`, so `['A', 'C']`), `B` (neighbour `C`, so `['B', 'C']`) and `C` (its neighbours `A` and `B` are finished), giving `[['A', 'C'], ['B', 'C']]`.

**Time complexity:** `addEdge`, `hasEdge`, `removeEdge`, `degree`, `edgeCount` and `density` are O(1) on average; `neighbors` is O(degree); `toEdgeList` is O(V + E).

**Space complexity:** O(V + E) for the stored graph (each undirected edge is stored twice); `toEdgeList` uses O(V + E) for its result and the `finished` Set.

**Edge cases:** Self-loops throw before anything changes. Unknown vertices give `[]`, `0` or `false`. Fewer than two vertices give density `0`. In a directed graph `1 -> 2` and `2 -> 1` are two separate edges.

**Additional test:** The directed graph with both arrows has `edgeCount()` 2, lists both arrows and has density 1 (asserted above).
