'use strict';

// Graph Fundamentals: runnable examples for lesson.md. Run with:  node examples.js
// Every claim is checked with an assertion; a false claim stops the program with an AssertionError.
// (One-line methods keep this file short. The lesson shows the Graph class in full.)

const assert = require('node:assert/strict');

const lengths = (lists) => lists.map((list) => list.length);
const sum = (numbers) => numbers.reduce((total, number) => total + number, 0);

// 1. One graph, three storage shapes. Places 0 to 4; roads 0-1, 0-2, 1-2, 2-3; place 4 has no road.
console.log('1. Edge list, adjacency list, adjacency matrix');
const vertexCount = 5;
const edgeList = [[0, 1], [0, 2], [1, 2], [2, 3]];

function edgeListToAdjacencyList(count, edges) {
  const adjacency = [];
  for (let vertex = 0; vertex < count; vertex += 1) adjacency.push([]);
  for (const [from, to] of edges) {
    adjacency[from].push(to);
    adjacency[to].push(from); // undirected: write the road in both places
  }
  return adjacency;
}

function adjacencyListToMatrix(adjacency) {
  const matrix = adjacency.map(() => new Array(adjacency.length).fill(0)); // one new row per vertex
  for (let from = 0; from < adjacency.length; from += 1) {
    for (const to of adjacency[from]) matrix[from][to] = 1;
  }
  return matrix;
}

function matrixToEdgeList(matrix) {
  const edges = [];
  for (let from = 0; from < matrix.length; from += 1) {
    for (let to = from + 1; to < matrix.length; to += 1) { // upper triangle: each road once
      if (matrix[from][to] === 1) edges.push([from, to]);
    }
  }
  return edges;
}

const adjacency = edgeListToAdjacencyList(vertexCount, edgeList);
const matrix = adjacencyListToMatrix(adjacency);
assert.deepEqual(adjacency, [[1, 2], [0, 2], [0, 1, 3], [2], []]);
assert.deepEqual(matrixToEdgeList(matrix), edgeList); // the round trip loses nothing
assert.equal(matrix[1][2], matrix[2][1]); // an undirected matrix is symmetric
assert.equal(new Set(edgeList.flat()).size, 4); // the edge list never mentions vertex 4
console.log(JSON.stringify(adjacency));

// 2. A Graph class: an adjacency list with labels, a direction flag and weights.
console.log('2. The Graph class');
class Graph {
  constructor(isDirected = false) { this.isDirected = isDirected; this.adjacency = new Map(); }
  addVertex(vertex) { if (!this.adjacency.has(vertex)) this.adjacency.set(vertex, new Map()); }
  addEdge(from, to, weight = 1) {
    if (from === to) throw new Error('self-loops are not allowed: ' + from);
    this.addVertex(from);
    this.addVertex(to);
    this.adjacency.get(from).set(to, weight);
    if (!this.isDirected) this.adjacency.get(to).set(from, weight); // stored in both places
  }
  hasVertex(vertex) { return this.adjacency.has(vertex); }
  hasEdge(from, to) { return this.hasVertex(from) && this.adjacency.get(from).has(to); }
  weight(from, to) { return this.hasEdge(from, to) ? this.adjacency.get(from).get(to) : undefined; }
  neighbors(vertex) { return this.hasVertex(vertex) ? [...this.adjacency.get(vertex).keys()] : []; }
  degree(vertex) { return this.hasVertex(vertex) ? this.adjacency.get(vertex).size : 0; } // out-degree if directed
  inDegree(vertex) { return [...this.adjacency.values()].filter((map) => map.has(vertex)).length; }
  vertices() { return [...this.adjacency.keys()]; }
  vertexCount() { return this.adjacency.size; }
  edgeCount() {
    const entries = sum(this.vertices().map((vertex) => this.degree(vertex)));
    return this.isDirected ? entries : entries / 2; // an undirected edge was stored twice
  }
}

const friends = new Graph();
friends.addEdge('Ana', 'Ben');
friends.addEdge('Ana', 'Cy');
friends.addEdge('Ben', 'Cy');
friends.addVertex('Dee'); // a vertex with no edges yet
assert.deepEqual(friends.neighbors('Ana'), ['Ben', 'Cy']);
assert.equal(friends.degree('Dee'), 0);
assert.equal(friends.hasEdge('Ben', 'Ana'), true); // undirected: both orders work
assert.equal(friends.edgeCount(), 3);
const follows = new Graph(true);
follows.addEdge('Ana', 'Ben');
follows.addEdge('Dee', 'Cy');
follows.addEdge('Ben', 'Cy');
assert.equal(follows.hasEdge('Ben', 'Ana'), false); // directed: one way only
assert.equal(follows.degree('Cy'), 0);
assert.equal(follows.inDegree('Cy'), 2);
const roads = new Graph();
roads.addEdge('A', 'B', 4);
assert.equal(roads.weight('B', 'A'), 4);
console.log(friends.vertices(), friends.edgeCount(), follows.inDegree('Cy'), roads.weight('A', 'B'));

// 3. Degrees, the handshake rule, transpose and density.
console.log('3. Degrees, transpose, density');
assert.equal(sum(lengths(adjacency)), 2 * edgeList.length); // handshake rule: every edge has two ends

function transpose(lists) {
  const reversed = lists.map(() => []);
  for (let from = 0; from < lists.length; from += 1) {
    for (const to of lists[from]) reversed[to].push(from); // from -> to becomes to -> from
  }
  return reversed;
}

const followLists = [[1, 2], [2], [], [2]]; // 0 = Ana, 1 = Ben, 2 = Cy, 3 = Dee
assert.deepEqual(transpose(followLists), [[], [0], [0, 1, 3], []]);
assert.deepEqual(transpose(transpose(followLists)), followLists); // reversing twice restores it
const density = (vertices, edges) => edges / ((vertices * (vertices - 1)) / 2);
assert.equal(density(5, 4), 0.4);
console.log(lengths(adjacency).join(' '), '| density', density(5, 4));

// 4. A grid is a graph: open cells are vertices, side-by-side open cells are joined.
console.log('4. Grid to graph');
function gridToAdjacencyList(rows) {
  const columnCount = rows[0].length;
  const lists = [];
  for (let cell = 0; cell < rows.length * columnCount; cell += 1) lists.push([]);
  const steps = [[-1, 0], [0, -1], [0, 1], [1, 0]]; // up, left, right, down
  for (let row = 0; row < rows.length; row += 1) {
    for (let column = 0; column < columnCount; column += 1) {
      if (rows[row][column] === '#') continue;
      for (const [rowStep, columnStep] of steps) {
        const nextRow = row + rowStep;
        const nextColumn = column + columnStep;
        const isInside = nextRow >= 0 && nextRow < rows.length && nextColumn >= 0 && nextColumn < columnCount;
        if (isInside && rows[nextRow][nextColumn] === '.') {
          lists[row * columnCount + column].push(nextRow * columnCount + nextColumn);
        }
      }
    }
  }
  return lists;
}

const mazeLists = gridToAdjacencyList(['..#', '.#.', '...']);
assert.deepEqual(mazeLists[3], [0, 6]); // cell (1,0) touches (0,0) above and (2,0) below
assert.deepEqual(mazeLists[4], []); // the wall in the middle has no neighbours
assert.equal(sum(lengths(mazeLists)) / 2, 6);
console.log(mazeLists.map((list, cell) => cell + ': ' + list.join(' ')).join(' | '));

// 5. Matrix multiplication counts walks: (A * A)[i][j] is the number of 2-step walks from i to j.
console.log('5. Counting walks with the adjacency matrix');
function multiply(left, right) {
  const product = left.map(() => new Array(left.length).fill(0));
  for (let row = 0; row < left.length; row += 1) {
    for (let column = 0; column < left.length; column += 1) {
      for (let middle = 0; middle < left.length; middle += 1) {
        product[row][column] += left[row][middle] * right[middle][column];
      }
    }
  }
  return product;
}

const squared = multiply(matrix, matrix);
assert.equal(squared[0][3], 1); // the only 2-step walk from 0 to 3 is 0-2-3
assert.deepEqual(squared.map((row, index) => row[index]), lengths(adjacency)); // the diagonal holds the degrees
console.log('walks 0 -> 3 of length 2:', squared[0][3]);

console.log('All graph examples passed.');
