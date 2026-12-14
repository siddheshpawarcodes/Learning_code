# Graph Fundamentals

> **Phase 5 · Topic 10 of 11 · Level 3 · Estimated time: 12 hours**
> **Prerequisites:** [Heaps and Priority Queues](../09-heaps-and-priority-queues/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A tree has a strict shape: every item hangs below exactly one parent. Real connections are messier. A road map has loops and several routes between two towns, friendships run in every direction, and web pages link to each other in circles. A **graph** is the general shape behind all of these: some **things** and the **connections** between them.

You will meet graphs in:

- **Maps and navigation.** Places and roads; a route planner asks questions about this graph.
- **Social networks.** People and friendships (two-way), or accounts and follows (one-way).
- **Dependencies.** "Build package A before package B": each rule is a one-way connection.
- **Games, mazes and the web.** Board squares and the moves between them; pages and their links.

Nearly every famous graph algorithm (breadth-first search, depth-first search, shortest paths, topological sorting) starts with one question: how do I store this graph so that I can ask it questions quickly? Interview problems such as "Number of Islands" and "Course Schedule" begin by turning pairs or a grid into a graph. This topic is that first step: the vocabulary, three storage shapes, conversions, and the questions you can answer directly. **Walking** a graph belongs to the breadth-first and depth-first topics in Phase 7 and is only described informally here.

## B. Prerequisites

- Arrays, nested loops and two-dimensional arrays: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md), [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md), [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md). The adjacency matrix **is** a matrix, and the "shared rows" trap returns here.
- `Map`, `Set`, spread and array destructuring: [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- Classes: the primer in [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md).
- Trees, because a tree is a special graph: [Trees and Binary Trees](../07-trees-and-binary-trees/lesson.md); and the array-as-tree idea in [Heaps and Priority Queues](../09-heaps-and-priority-queues/lesson.md).
- Big O and dry runs: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md), [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### Things and the connections between them

Picture a subway map: dots (stations) joined by lines. Nobody cares how the lines curve; the map only answers "does Central touch Harbour?" and "which stations touch Central?". That is a graph.

A **graph** is a collection of **vertices** (the things; one is a **vertex**, and many books say "nodes") and **edges** (the connections, each joining two vertices). A linked list is a graph shaped like a chain and a tree is a graph shaped like a family tree. A general graph lets any vertex join any other, so loops and several routes are normal.

We reuse one tiny town all lesson: five places numbered 0 to 4 and four roads.

```text
      0 ------- 1
       \       /
        \     /
         \   /
           2 ------- 3            4
```

Place 4 has no road. The roads are the pairs (0, 1), (0, 2), (1, 2) and (2, 3), so the town has **V = 5** vertices and **E = 4** edges. Only who is joined to whom matters: redraw the town with 3 above 2 and it is the same graph.

### Directions and weights

- **Undirected**: a two-way street. The edge 0-1 is the same edge as 1-0.
- **Directed**: a one-way street, drawn as an arrow. "Ana follows Ben" does not mean "Ben follows Ana", so (Ana, Ben) and (Ben, Ana) are different edges. A graph of directed edges is a **directed graph** (**digraph**).
- **Weighted**: each edge carries a number such as a distance, a price or a time. Either kind can be weighted.

```text
 follows (directed)               roads (weighted, undirected)

   Ana -----> Ben                          4
    |          |                     A ------- B
    |          v                      \       /
    +-------> Cy <----- Dee         2  \     /  1
                                         \   /
                                           C ------- D
                                                7
```

Our graphs are **simple**: no **self-loop** (an edge from a vertex to itself) and no **parallel edges** (two edges joining the same pair). The `Graph` class refuses self-loops, and adding an edge twice updates it instead of duplicating it.

### The vocabulary

| Word | Plain meaning | In the town |
|---|---|---|
| **Neighbours** (adjacent) | joined by an edge | the neighbours of 2 are 0, 1, 3 |
| **Degree** | edges touching a vertex. In a digraph: **out-degree** (arrows leaving) and **in-degree** (arrows arriving) | degree of 2 is 3; of 4 is 0 |
| **Path** | vertices in order, each joined to the next, none repeated. Its **length** counts edges | 0, 2, 3 has length 2 |
| **Walk** | like a path, but vertices may repeat | 0, 1, 0, 2 |
| **Cycle** | a path that returns to its start. Undirected cycles need 3 or more vertices; 0, 1, 0 only walks back along one road | 0, 1, 2, 0 |
| **Isolated vertex** | degree 0 | place 4 |
| **Connected** | some path joins every pair of vertices. The connected pieces are **components**; more than one makes the graph **disconnected** | not connected: {0, 1, 2, 3} and {4} |
| **Tree** | connected, with no cycle | not the town |

Two counting facts you will use constantly:

1. **Most edges possible.** An undirected simple graph has at most V(V-1)/2 edges (each pair once); a directed one has at most V(V-1). **Density** is E divided by that maximum, from 0 to 1. Few edges means **sparse**, many means **dense**.
2. **The handshake rule.** In an undirected graph the degrees add up to exactly 2E, because every edge has two ends. The town: 2 + 2 + 3 + 1 + 0 = 8 = 2 × 4. So the degree sum is always even.

### Walking a graph (a first, informal look)

Questions such as "can I get from 0 to 3?" need **walking**: stand on a vertex, step to a neighbour, and remember where you have been so that you never circle forever around a cycle. **Breadth-first** exploration goes outwards in rings, nearest places first; **depth-first** follows one route as far as it goes, then backs up. Each gets its own topic, and both need one thing from the stored graph: list a vertex's neighbours quickly. Deciding connectivity for a big graph takes a walk, so here we recognise it by looking.

### Three ways to store a graph

Imagine tracking friendships at a party. You could keep a **clipboard** with one line per friendship, draw an **attendance grid** with every guest on both the rows and the columns and tick friends, or give each guest a **contact book** of their own friends. Those are the three standard shapes. We number the vertices 0 to V-1 so they can be array positions.

1. **Edge list.** An array of pairs. A vertex with no edges appears in no pair, so you must also keep the vertex count.
2. **Adjacency matrix.** A V × V grid where `matrix[a][b]` is `1` when there is an edge from `a` to `b` and `0` otherwise. For a weighted graph store the weight instead of `1`.
3. **Adjacency list.** One entry per vertex: the list of that vertex's neighbours.

```text
edge list              adjacency list           adjacency matrix
(vertex count 5)                                    0 1 2 3 4
                       0: [1, 2]               0 [ 0 1 1 0 0 ]
[0, 1]                 1: [0, 2]               1 [ 1 0 1 0 0 ]
[0, 2]                 2: [0, 1, 3]            2 [ 1 1 0 1 0 ]
[1, 2]                 3: [2]                  3 [ 0 0 1 0 0 ]
[2, 3]                 4: []                   4 [ 0 0 0 0 0 ]
```

In an undirected graph the matrix is a mirror image across its diagonal (**symmetric**) with zeros on the diagonal, and every edge appears in both end vertices' lists. In a directed graph an arrow from 1 to 2 sets only `matrix[1][2]`. Vertices that are words ("Ana") cannot be array positions, so the list becomes a **Map** from each name to its neighbours: the `Graph` class in section D. Converting between the shapes takes a short loop each time (Example 1).

### The honest cost table

V is the number of vertices, E the number of edges and deg(a) the degree of `a`.

| Question | Edge list | Adjacency matrix | Adjacency list |
|---|---|---|---|
| Memory | O(E) | O(V²) | O(V + E) |
| Is there an edge from `a` to `b`? | O(E) scan | **O(1)** | O(deg(a)) scan |
| List the neighbours of `a` | O(E) scan | O(V) scan of a row | **O(deg(a))** |
| Add an edge | O(1) | O(1) | O(1) |
| Remove an edge | O(E) | **O(1)** | O(deg(a)) |
| Add a vertex | O(1) | O(V²) (rebuild the grid) | O(1) |
| List every edge | O(E) | O(V²) | O(V + E) |

- The **matrix** answers "is there an edge?" at once but always spends V² cells: 100 million for 10,000 vertices, even if only 20,000 roads exist.
- The **adjacency list** spends memory only on edges that exist. Most real graphs are sparse (E close to V), so it is the usual default.
- The **edge list** is the plainest input format, but any question about one vertex scans the whole list.
- Our `Graph` class is an adjacency list with a `Map` of neighbours, so `hasEdge` costs O(1) on average.

### Special shapes

- **Tree:** connected with no cycle: V vertices, exactly V-1 edges, one path between any two vertices. A binary tree joins each parent to its children, and a heap's array is a tree in disguise.
- **Complete graph** K<sub>n</sub>: every pair is joined, so n(n-1)/2 edges and density 1.
- **Star:** one hub joined to n leaves: n edges, and a tree.
- **Regular graph:** every vertex has the same degree. K<sub>n</sub> is (n-1)-regular; a ring (a cycle through all vertices) is 2-regular.
- **Bipartite graph:** the vertices split into two groups so that every edge joins the groups and none stays inside one (students and the courses they take). **By construction** means we build it that way on purpose, like the complete bipartite graph K<sub>m,n</sub> joining each of m left vertices to each of n right vertices. Deciding whether an *unknown* graph is bipartite needs a walk, but **checking a given two-colouring** needs one look at every edge.

```text
   complete graph K4         star (hub 0)

   0 ----- 1                  1     2
   | \   / |                   \   /
   |   X   |                     0
   | /   \ |                   /   \
   3 ----- 2                  4     3
```

```text
   complete bipartite K2,3: every left vertex is joined to every right vertex
   (each line is one edge: 2 x 3 = 6 edges, none inside a group)

   left group    right group
       A ---------- X
       A ---------- Y
       A ---------- Z
       B ---------- X
       B ---------- Y
       B ---------- Z
```

### Grids are graphs

A maze or board is a graph in disguise. Every open cell is a vertex, and two open cells are joined when they touch up, down, left or right. The pair `(row, column)` becomes one vertex number: `row * columnCount + column`.

```text
 row 0:  .  .  #          cells numbered           open cells joined
 row 1:  .  #  .            0  1  2                0 - 1
 row 2:  .  .  .            3  4  5                |
                            6  7  8                3       5
                                                   |       |
                                                   6 - 7 - 8
```

### Matrices can calculate

Let `A` be an adjacency matrix. Cell `[i][j]` of `A * A` (matrix multiplication) adds `A[i][k] * A[k][j]` over every middle vertex `k`, and each term is `1` exactly when both steps `i -> k` and `k -> j` exist. So **`(A * A)[i][j]` counts the walks of length 2 from `i` to `j`**, and its diagonal equals the degrees (out and straight back). One more multiplication counts walks of length 3; a closed walk of length 3 is a **triangle**, so the diagonal of `A * A * A` adds up to six times the number of triangles (three starting corners, two directions). The **transpose** of a directed graph's matrix (swap rows and columns) is the matrix of the graph with every arrow reversed.

## D. Syntax and rules

> **Class recap.** `class Graph { ... }` is a blueprint. Its `constructor(...)` runs once per `new Graph(...)`, `this` is the object being built, and functions inside the class are **methods**. A parameter such as `isDirected = false` has a **default** that is used when the caller leaves it out.

Here is the class used in the lesson and the problems. We spell the code `neighbors`; in the prose it is "neighbours".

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
}
```

Piece by piece:

- `this.adjacency` maps each vertex to a **second** Map from each neighbour to the edge's weight. The inner Map gives O(1) average `has`, a home for the weight, no duplicate neighbours, and `keys()` in the order added.
- `addVertex` checks first, so calling it twice never wipes a vertex's neighbours.
- `addEdge` creates both ends if they are new, stores `from -> to`, and for an undirected graph also `to -> from`. `set` overwrites, so an existing edge is updated, never duplicated.
- `hasEdge` tests `hasVertex(from)` first, because `undefined.has` would crash.
- `degree` is the size of the inner Map: the **out-degree** in a directed graph. Nothing stores "who points at me", so `inDegree` asks every vertex.
- `edgeCount` adds up every stored entry and halves it for an undirected graph.

The plain shapes need only a few spellings:

```text
for (const [a, b] of edges) { ... }   unpack each pair of an edge list
adjacency[a]                          the array of a's neighbours
matrix[a][b]                          1 (or the weight) if there is an edge a -> b, else 0
new Array(n).fill(0)                  a row of n zeros: build a NEW one for every row
```

Rules, each with its reason:

1. **Choose the vertex labels first.** Arrays and matrices need 0 to V-1. A `Map` accepts any label, but `1` and `'1'` are different keys.
2. **An undirected edge is two stored entries.** Write both or neither, or `hasEdge(a, b)` and `hasEdge(b, a)` disagree.
3. **An edge list needs the vertex count**, because vertices with no edges appear in no pair.
4. **Every matrix row is its own array.** Rows made by `fill` with one shared array change together.
5. **Check that a vertex exists before reading its entry.** A missing vertex gives `undefined`, and `undefined.length` throws.
6. **Count edges once:** for an undirected graph the edge count is half the sum of the degrees. In a directed graph ask "out or in?"
7. **Pick the shape by the questions you will ask:** many edge checks on a small dense graph, matrix; large and sparse, adjacency list; passing pairs around, edge list.

## E. Code examples

### Example 1: One graph, three shapes, and the conversions

**Problem.** Store the town as an edge list, an adjacency list and an adjacency matrix, and convert between them without losing anything. Place 4 has no road, so the vertex count travels with the edge list.

**Plan.** Edge list to list: one empty list per vertex, then push both ends of every pair. List to matrix: a grid of zeros, then a `1` for every listed neighbour. Matrix to edge list: scan only above the diagonal so each road appears once.

**Code and verified output.**

```js
// The town: 5 places numbered 0 to 4. Roads: 0-1, 0-2, 1-2, 2-3. Place 4 has no road.
const vertexCount = 5;
const edgeList = [[0, 1], [0, 2], [1, 2], [2, 3]];

function edgeListToAdjacencyList(count, edges) {
  const adjacency = [];
  for (let vertex = 0; vertex < count; vertex += 1) {
    adjacency.push([]); // one separate empty list per vertex
  }
  for (const [from, to] of edges) {
    adjacency[from].push(to);
    adjacency[to].push(from); // undirected: write the road in both places
  }
  return adjacency;
}

function adjacencyListToMatrix(adjacency) {
  const count = adjacency.length;
  const matrix = [];
  for (let row = 0; row < count; row += 1) {
    matrix.push(new Array(count).fill(0)); // every row is its own array
  }
  for (let from = 0; from < count; from += 1) {
    for (const to of adjacency[from]) {
      matrix[from][to] = 1;
    }
  }
  return matrix;
}

function matrixToEdgeList(matrix) {
  const edges = [];
  for (let from = 0; from < matrix.length; from += 1) {
    for (let to = from + 1; to < matrix.length; to += 1) {
      if (matrix[from][to] === 1) {
        edges.push([from, to]); // upper triangle only, so each road is listed once
      }
    }
  }
  return edges;
}

const adjacency = edgeListToAdjacencyList(vertexCount, edgeList);
const matrix = adjacencyListToMatrix(adjacency);
console.log(JSON.stringify(adjacency));
for (const row of matrix) {
  console.log(row.join(' '));
}
console.log(JSON.stringify(matrixToEdgeList(matrix)));
```

```output
[[1,2],[0,2],[0,1,3],[2],[]]
0 1 1 0 0
1 0 1 0 0
1 1 0 1 0
0 0 1 0 0
0 0 0 0 0
[[0,1],[0,2],[1,2],[2,3]]
```

**Line-by-line explanation.**

1. `vertexCount` is kept separately because the four pairs never mention place 4.
2. `adjacency.push([])` creates a new empty array per vertex, so the lists are independent. Each pair is written at both ends; place 4 keeps its empty list.
3. `new Array(count).fill(0)` inside the loop gives every row its own array. The matrix is symmetric, with a zero diagonal and a zero row for place 4.
4. `matrixToEdgeList` starts its inner loop at `from + 1`, so only cells above the diagonal are read, and the result equals the original `edgeList`.

### Example 2: A `Graph` class: undirected, directed and weighted

**Problem.** Use the class from section D to build a friendship graph (undirected), a follower graph (directed) and a road graph (weighted), and ask neighbour, degree, edge and count questions.

**Plan.** `new Graph()` (or `new Graph(true)` for directed), add edges (which creates the vertices), add one lonely vertex with `addVertex`, then call the query methods.

**Code and verified output.**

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
}

const friends = new Graph(); // undirected
friends.addEdge('Ana', 'Ben');
friends.addEdge('Ana', 'Cy');
friends.addEdge('Ben', 'Cy');
friends.addVertex('Dee'); // a vertex with no edges yet

console.log(friends.vertices());
console.log(friends.neighbors('Ana'));
console.log(friends.degree('Ana'), friends.degree('Dee'));
console.log(friends.hasEdge('Ben', 'Ana'), friends.hasEdge('Ben', 'Dee'));
console.log(friends.vertexCount(), friends.edgeCount());

const follows = new Graph(true); // directed
follows.addEdge('Ana', 'Ben');
follows.addEdge('Ana', 'Cy');
follows.addEdge('Ben', 'Cy');
follows.addEdge('Dee', 'Cy');
console.log(follows.hasEdge('Ana', 'Ben'), follows.hasEdge('Ben', 'Ana'));
console.log(follows.degree('Cy'), follows.inDegree('Cy'));
console.log(follows.edgeCount());

const roads = new Graph(); // weighted: the weight is the distance
roads.addEdge('A', 'B', 4);
roads.addEdge('A', 'C', 2);
roads.addEdge('B', 'C', 1);
roads.addEdge('C', 'D', 7);
console.log(roads.weight('B', 'C'), roads.weight('C', 'B'), roads.weight('A', 'D'));
```

```output
[ 'Ana', 'Ben', 'Cy', 'Dee' ]
[ 'Ben', 'Cy' ]
2 0
true false
4 3
true false
0 3
4
1 1 undefined
```

**Line-by-line explanation.**

1. `friends.addEdge('Ana', 'Ben')` creates both vertices and stores the edge both ways. `addVertex('Dee')` adds a vertex with no edges, which an edge list cannot express.
2. `vertices()` keeps insertion order. `neighbors('Ana')` is `['Ben', 'Cy']`, `degree('Ana')` is `2`, `degree('Dee')` is `0`.
3. `hasEdge('Ben', 'Ana')` is `true` although we added `('Ana', 'Ben')`. `edgeCount()` is `3`, not `6`, because the stored entries are halved.
4. In `follows`, `Ana -> Ben` does not give `Ben -> Ana`. `Cy` has `degree` 0 (nothing leaves it) and `inDegree` 3.
5. In `roads` the weight is the same both ways, and `weight('A', 'D')` is `undefined`: no such road.

### Example 3: Degrees, the handshake rule, transpose and density

**Problem.** For the follower graph compute every out-degree and in-degree and reverse every arrow (the **transpose**). For the town, check the handshake rule and compute the density.

**Plan.** Out-degree is a list's length. In-degree: add one to the target of every arrow. Transpose: for every arrow `from -> to`, push `from` onto `reversed[to]`. Density: edges divided by the most edges possible.

**Code and verified output.**

```js
// Who follows whom: 0 = Ana, 1 = Ben, 2 = Cy, 3 = Dee. Ana->Ben, Ana->Cy, Ben->Cy, Dee->Cy.
const follows = [[1, 2], [2], [], [2]];

function outDegrees(adjacency) {
  const degrees = [];
  for (const neighbors of adjacency) {
    degrees.push(neighbors.length); // the length of a vertex's list is its out-degree
  }
  return degrees;
}

function inDegrees(adjacency) {
  const degrees = new Array(adjacency.length).fill(0);
  for (const neighbors of adjacency) {
    for (const to of neighbors) {
      degrees[to] += 1; // every arrow adds one to the vertex it points at
    }
  }
  return degrees;
}

function transpose(adjacency) {
  const reversed = [];
  for (let vertex = 0; vertex < adjacency.length; vertex += 1) {
    reversed.push([]);
  }
  for (let from = 0; from < adjacency.length; from += 1) {
    for (const to of adjacency[from]) {
      reversed[to].push(from); // the arrow from -> to becomes to -> from
    }
  }
  return reversed;
}

function density(vertexCount, edgeCount, isDirected) {
  const possible = isDirected ? vertexCount * (vertexCount - 1) : (vertexCount * (vertexCount - 1)) / 2;
  return edgeCount / possible;
}

console.log(outDegrees(follows).join(' '));
console.log(inDegrees(follows).join(' '));
console.log(JSON.stringify(transpose(follows)));
console.log(density(4, 4, true).toFixed(2));

// An undirected graph: the sum of all degrees is always twice the number of edges.
const town = [[1, 2], [0, 2], [0, 1, 3], [2], []];
const townDegrees = outDegrees(town);
const degreeSum = townDegrees.reduce((sum, degree) => sum + degree, 0);
console.log(townDegrees.join(' '), '| sum', degreeSum, '| edges', degreeSum / 2);
console.log(density(5, degreeSum / 2, false));
```

```output
2 1 0 1
0 1 3 0
[[],[0],[0,1,3],[]]
0.33
2 2 3 1 0 | sum 8 | edges 4
0.4
```

**Line-by-line explanation.**

1. `outDegrees` reads each list's length: Ana follows 2 people, Ben 1, Cy 0, Dee 1. On `town` it gives the ordinary degrees.
2. `inDegrees` adds one to every arrow's target: Cy gets 3, Ben 1, Ana and Dee 0.
3. `transpose` turns every arrow around, so Cy's new list is `[0, 1, 3]`: each vertex's new out-degree is its old in-degree.
4. `density` uses the right maximum: 4 of 12 possible arrows is `0.33`. For `town` the degrees add to 8, so there are 4 edges: 4 of 10 possible pairs is `0.4`.

### Example 4: A grid becomes a graph

**Problem.** Turn a 3 × 3 maze (`.` open, `#` wall) into an adjacency list in which open cells that touch up, down, left or right are neighbours, and count the edges.

**Plan.** Number the cells `row * columnCount + column`. For every open cell try the four steps; a step counts only if the new position is inside the grid and holds `.`. Walls keep an empty list.

**Code and verified output.**

```js
// A maze: '.' is an open cell, '#' is a wall. Cell (row, column) gets the vertex number row * columns + column.
const maze = ['..#', '.#.', '...'];

function gridToAdjacencyList(rows) {
  const rowCount = rows.length;
  const columnCount = rows[0].length;
  const adjacency = [];
  for (let cell = 0; cell < rowCount * columnCount; cell += 1) {
    adjacency.push([]);
  }
  const steps = [[-1, 0], [0, -1], [0, 1], [1, 0]]; // up, left, right, down
  for (let row = 0; row < rowCount; row += 1) {
    for (let column = 0; column < columnCount; column += 1) {
      if (rows[row][column] === '#') {
        continue; // a wall is not a place we can stand on
      }
      for (const [rowStep, columnStep] of steps) {
        const nextRow = row + rowStep;
        const nextColumn = column + columnStep;
        const isInside = nextRow >= 0 && nextRow < rowCount && nextColumn >= 0 && nextColumn < columnCount;
        if (isInside && rows[nextRow][nextColumn] === '.') {
          adjacency[row * columnCount + column].push(nextRow * columnCount + nextColumn);
        }
      }
    }
  }
  return adjacency;
}

const adjacency = gridToAdjacencyList(maze);
for (let cell = 0; cell < adjacency.length; cell += 1) {
  console.log(cell + ' -> [' + adjacency[cell].join(', ') + ']');
}
let entries = 0;
for (const neighbors of adjacency) {
  entries += neighbors.length;
}
console.log('edges:', entries / 2);
```

```output
0 -> [1, 3]
1 -> [0]
2 -> []
3 -> [0, 6]
4 -> []
5 -> [8]
6 -> [3, 7]
7 -> [6, 8]
8 -> [5, 7]
edges: 6
```

**Line-by-line explanation.**

1. Nine cells make nine lists; cell `(1, 2)` becomes `1 * 3 + 2 = 5`. This order of `steps` makes every neighbour list ascending.
2. `continue` skips walls, so cells 2 and 4 keep empty lists.
3. `isInside` is the boundary check from the matrices topic: without it `rows[-1]` is `undefined` and `undefined[column]` crashes. The `=== '.'` test keeps edges away from walls.
4. Every edge is stored twice, so `entries / 2` is `6`. Seven open cells and six edges, all reachable, make this maze a tree (here a single path).

### Example 5: Counting walks with the adjacency matrix

**Problem.** How many walks of length 2 lead from place 0 to place 3 in the town, and how many triangles does the town contain? Let the matrix do the counting.

**Plan.** `multiply(left, right)` adds `left[row][middle] * right[middle][column]` over every middle vertex. Multiply `A` by itself for 2-step walks, once more for 3-step walks, and divide the diagonal sum of `A * A * A` by 6.

**Code and verified output.**

```js
// The town again: edges 0-1, 0-2, 1-2, 2-3 and a lonely vertex 4.
const matrix = [
  [0, 1, 1, 0, 0],
  [1, 0, 1, 0, 0],
  [1, 1, 0, 1, 0],
  [0, 0, 1, 0, 0],
  [0, 0, 0, 0, 0],
];

function multiply(left, right) {
  const size = left.length;
  const product = [];
  for (let row = 0; row < size; row += 1) {
    product.push(new Array(size).fill(0));
    for (let column = 0; column < size; column += 1) {
      for (let middle = 0; middle < size; middle += 1) {
        // one walk row -> middle -> column exists when both steps exist
        product[row][column] += left[row][middle] * right[middle][column];
      }
    }
  }
  return product;
}

const squared = multiply(matrix, matrix);
for (const row of squared) {
  console.log(row.join(' '));
}
console.log('walks 0 -> 3 of length 2:', squared[0][3]);
console.log('diagonal (the degrees):', squared.map((row, index) => row[index]).join(' '));

// A triangle is a closed walk of length 3. Each triangle is counted 6 times in the trace of A * A * A.
const cubed = multiply(squared, matrix);
let trace = 0;
for (let vertex = 0; vertex < cubed.length; vertex += 1) {
  trace += cubed[vertex][vertex];
}
console.log('triangles:', trace / 6);
```

```output
2 1 1 1 0
1 2 1 1 0
1 1 3 0 0
1 1 0 1 0
0 0 0 0 0
walks 0 -> 3 of length 2: 1
diagonal (the degrees): 2 2 3 1 0
triangles: 1
```

**Line-by-line explanation.**

1. The three loops compute one cell: `row` and `column` choose it and `middle` tries every stop-over vertex. The product is `1` only when both steps exist.
2. `squared[0][3]` is `1`: the only 2-step walk is `0 -> 2 -> 3`. `squared[0][0]` is `2` (out to 1 and back, or out to 2 and back), and the diagonal `2 2 3 1 0` repeats the degrees.
3. The only triangle, (0, 1, 2), gives 6 closed 3-step walks (3 starting corners times 2 directions), so `trace / 6` is `1`.

## F. Manual dry runs

### Dry run 1: Building an adjacency list from edges

Run `edgeListToAdjacencyList(4, [[0, 1], [0, 2], [2, 3]])` from Example 1.

| Step | Pair `[from, to]` | Action | `adjacency` afterwards |
|---|---|---|---|
| setup | | four empty lists | `[[], [], [], []]` |
| 1a | `[0, 1]` | `adjacency[0].push(1)` | `[[1], [], [], []]` |
| 1b | `[0, 1]` | `adjacency[1].push(0)` | `[[1], [0], [], []]` |
| 2a | `[0, 2]` | `adjacency[0].push(2)` | `[[1, 2], [0], [], []]` |
| 2b | `[0, 2]` | `adjacency[2].push(0)` | `[[1, 2], [0], [0], []]` |
| 3a | `[2, 3]` | `adjacency[2].push(3)` | `[[1, 2], [0], [0, 3], []]` |
| 3b | `[2, 3]` | `adjacency[3].push(2)` | `[[1, 2], [0], [0, 3], [2]]` |

Every pair makes two pushes, so 3 edges give 6 entries; half of 6 is the edge count.

### Dry run 2: One cell of A times A

Count the 2-step walks from 0 to 3 in the town (`squared[0][3]` in Example 5). Row 0 of `A` is `0 1 1 0 0`; column 3 of `A` is `0 0 1 0 0`.

| `middle` | `A[0][middle]` | `A[middle][3]` | Product | Running total |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 2 | 1 | 1 | **1** | 1 |
| 3 | 0 | 0 | 0 | 1 |
| 4 | 0 | 0 | 0 | 1 |

Only the stop-over `2` has a road from 0 **and** a road to 3, so the answer is `1`: the walk `0 -> 2 -> 3`.

## G. Common mistakes

### Mistake 1: Storing an undirected edge in one direction only

**What you will see.** `hasEdge('Ben', 'Ana')` is `false` although you added `('Ana', 'Ben')`, and some vertices have too few neighbours.

```js
// WRONG for an undirected graph: only one of the two entries is written
function addEdgeOneWay(adjacency, from, to) {
  adjacency[from].push(to);
}
```

**Why.** An undirected edge is two stored entries, one at each end. Writing one turns the road into a one-way street.

**Fix.** Write both, `adjacency[from].push(to); adjacency[to].push(from);`, or let `Graph.addEdge` do it.

### Mistake 2: Counting every undirected edge twice

**What you will see.** The edge count is double the truth (8 for the town instead of 4), or the density is above 1.

**Why.** Adding up list lengths counts each undirected edge once per end, and so does copying every `1` of a symmetric matrix.

**Fix.** Halve the total, or read only the cells above the diagonal (`to > from`).

### Mistake 3: Matrix rows that are one shared array

**What you will see.** You set one cell and a whole column changes.

```js
// WRONG: all three rows are the same array
const matrix = new Array(3).fill(new Array(3).fill(0));
matrix[0][1] = 1;
// matrix[1][1] and matrix[2][1] are now 1 as well
```

**Why.** `fill` copies the **reference** to one inner array into every slot, so there is one row seen three times.

**Fix.** Create each row inside a loop: `matrix.push(new Array(count).fill(0))`.

### Mistake 4: Off-by-one labels, and `1` versus `'1'`

**What you will see.** `adjacency[5]` is `undefined` in a graph labelled 1 to 5, or a `Graph` says it has no vertex `1` after you added `'1'`.

**Why.** Arrays count from 0, and a `Map` treats the number `1` and the text `'1'` as different keys.

**Fix.** Decide the labelling in one place and convert text with `Number(...)` on the way in.

### Mistake 5: Forgetting the vertices that appear in no edge

**What you will see.** A graph with 5 places seems to have 4, or a matrix is too small and `matrix[4]` is `undefined`.

**Why.** Counting the distinct labels in an edge list only finds vertices that have an edge.

**Fix.** Carry the vertex count next to the edge list and size every list and matrix from it.

### Mistake 6: Mixing up out-degree and in-degree

**What you will see.** In a directed graph a vertex that everyone points at reports degree 0.

**Why.** A vertex's list counts the arrows that **leave** it; the arrows that **arrive** live in other vertices' lists.

**Fix.** Say "out" or "in" every time. In-degree needs a pass over all lists (Example 3).

## H. Guided exercises

### Guided exercise 1: Draw the three shapes

The edge list `[[0, 2], [2, 1], [1, 3]]` describes an undirected graph with 4 vertices. Write its adjacency list, its matrix and the degrees, and say what kind of graph it is.

<details><summary>Check your answer</summary>

Adjacency list: `0: [2]`, `1: [2, 3]`, `2: [0, 1]`, `3: [1]`.

```text
    0 1 2 3
0 [ 0 0 1 0 ]
1 [ 0 0 1 1 ]
2 [ 1 1 0 0 ]
3 [ 0 1 0 0 ]
```

Degrees `1 2 2 1` add to 6 = 2 × 3 edges. The graph is the single chain 0 - 2 - 1 - 3: connected, no cycle, V - 1 = 3 edges, so it is a tree (a path).

</details>

### Guided exercise 2: Count the edges of an adjacency list

Write `countEdges(adjacency, isDirected)`. Why must the undirected case differ?

<details><summary>Check your answer</summary>

```js
function countEdges(adjacency, isDirected) {
  let entries = 0;
  for (const neighbors of adjacency) {
    entries += neighbors.length;
  }
  return isDirected ? entries : entries / 2;
}
```

In a directed graph every stored entry is one arrow. In an undirected graph each edge is stored twice, so the total is halved. For the town's lists the answer is `4`.

</details>

### Guided exercise 3: Choose the shape

Pick an edge list, matrix or adjacency list for each, and say why. (1) A road map with 100,000 junctions and 150,000 roads, often asked for "all roads at one junction". (2) 200 airports, asked "is there a direct flight from X to Y?" a million times. (3) A file of friendship pairs read once and passed to another function.

<details><summary>Check your answer</summary>

1. **Adjacency list.** A matrix needs 100,000² = 10 billion cells; the list needs about 400,000 entries.
2. **Adjacency matrix** (or the Map-based `Graph`). 200² = 40,000 cells is small, and each question is one read.
3. **Edge list.** It is the file's natural shape and you loop over it once.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They begin with reading and measuring the three shapes, move on to converting between them and checking paths and cycles, then build and extend a `Graph` class, and finish with grids, special graphs, matrix counting, trees seen as graphs and a full class of your own.

Suggested pacing: **problems 1-10** after sections C to E (draw every graph on paper first); **11-20**, then re-read section G; **21-30** after redoing the dry runs by hand; **31-40** slowly, testing the empty graph and an isolated vertex every time; then one of **41-50** per sitting.

## J. Mastery checklist

- [ ] I can draw a graph from an edge list and give its vertex count, edge count and every degree.
- [ ] I can explain directed versus undirected, and out-degree versus in-degree.
- [ ] I can write one graph as an edge list, an adjacency list and an adjacency matrix, and convert between any two in code.
- [ ] I can use the handshake rule to find the edge count from the degrees, and compute the density.
- [ ] I can pick a storage shape for a set of questions and justify it with the cost table.
- [ ] I can write and use a `Graph` class for undirected, directed and weighted graphs.
- [ ] I can turn a grid, a binary tree or a heap array into a graph.
- [ ] I can check that a list of vertices is a path or a cycle, and that a colouring is a valid two-colouring.
- [ ] I can multiply an adjacency matrix by itself and say what each cell counts.

## K. Revision

### Recap

A graph is vertices joined by edges, which may be undirected, directed or weighted. Three shapes store it: an edge list (simple, needs the vertex count), an adjacency matrix (O(1) edge checks, V² cells) and an adjacency list (about V + E entries, fast neighbour lists). A `Graph` class built from a `Map` of `Map`s adds labels, directions and weights. Undirected degrees add up to 2E, grids and trees are graphs, and a matrix product counts walks.

### Rules to remember

- Degree counts the edges at a vertex; in a digraph ask "out or in?". Undirected degrees sum to `2E`, so halve entry totals.
- Most edges: V(V-1)/2 undirected, V(V-1) directed. Density = E divided by that.
- Edge list: keep the vertex count. Matrix: one new array per row. List: the default for sparse graphs.
- Check that a vertex exists before reading its entry; settle labels (`1` versus `'1'`) in one place.
- A tree has V-1 edges; a complete graph n(n-1)/2; a star is a tree.
- `(A * A)[i][j]` counts the 2-step walks from `i` to `j`; transposing a digraph reverses every arrow.

### Self-test

1. What does the degree of a vertex count?

<details><summary>Answer</summary>

The edges touching it. In a digraph the out-degree counts arrows leaving and the in-degree arrows arriving.

</details>

2. A graph has 6 vertices with degrees 2, 3, 3, 1, 2, 3. How many edges does it have?

<details><summary>Answer</summary>

The degrees add up to 2E: 2 + 3 + 3 + 1 + 2 + 3 = 14, so E = 7.

</details>

3. Why can an edge list not describe a vertex with no edges, and how do you fix that?

<details><summary>Answer</summary>

It only holds pairs, so a vertex in no pair is never mentioned. Store the vertex count (or the vertex list) next to the edge list.

</details>

4. Which shape suits a sparse graph with a million vertices, and why not the matrix?

<details><summary>Answer</summary>

An adjacency list, with about V + E entries. A matrix needs V² = a trillion cells, almost all zero.

</details>

5. For an adjacency matrix `A`, what does `(A * A)[i][j]` count, and what is `(A * A)[i][i]` in an undirected graph?

<details><summary>Answer</summary>

The number of walks of length 2 from `i` to `j`: the middle vertices `k` with edges `i -> k` and `k -> j`. On the diagonal it is the degree of `i`.

</details>

**Previous:** [Heaps and Priority Queues](../09-heaps-and-priority-queues/lesson.md) · **Next:** [Choosing the Right Data Structure](../11-choosing-data-structures/lesson.md)
