'use strict';

// Runnable examples for the Depth-First Search lesson.
// Run with:  node examples.js
// Every claim in the lesson is checked with an assertion.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// ---------------------------------------------------------------------------
// Example 1: recursive DFS on a graph (visit order and route check)
// ---------------------------------------------------------------------------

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

printSection('Recursive DFS on a graph');
const graph = [[1, 2], [0, 3], [0, 3, 4], [1, 2], [2], [6], [5]];
console.log('order from 0:', dfsOrder(graph, 0).join(' '));
console.log('route 0 to 4:', hasRoute(graph, 0, 4));
console.log('route 0 to 6:', hasRoute(graph, 0, 6));
assert.deepEqual(dfsOrder(graph, 0), [0, 1, 3, 2, 4]);
assert.equal(hasRoute(graph, 0, 4), true);
assert.equal(hasRoute(graph, 0, 6), false);

// ---------------------------------------------------------------------------
// Example 2: counting islands on a grid (flood fill)
// ---------------------------------------------------------------------------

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

printSection('Counting islands');
const sea = ['##..#', '#...#', '..#..', '...##'];
console.log('islands:', countIslands(sea));
console.log('empty map:', countIslands([]));
assert.equal(countIslands(sea), 4);
assert.equal(countIslands([]), 0);
assert.equal(countIslands(['...']), 0);

// ---------------------------------------------------------------------------
// Example 3: colours detect a cycle; finishing order gives a topological order
// ---------------------------------------------------------------------------

function analyseDirected(graphOfTasks) {
  const WHITE = 0; // not seen yet
  const GRAY = 1; // on the current path
  const BLACK = 2; // finished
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

printSection('Cycle and topological order');
const tasks = [[1, 2], [3], [3], []];
const loop = [[1], [2], [0]];
console.log('tasks:', JSON.stringify(analyseDirected(tasks)));
console.log('loop:', JSON.stringify(analyseDirected(loop)));
assert.deepEqual(analyseDirected(tasks), { hasCycle: false, order: [0, 2, 1, 3] });
assert.deepEqual(analyseDirected(loop), { hasCycle: true, order: null });

// ---------------------------------------------------------------------------
// Example 4: explicit stack, entry and exit times, and the depth limit
// ---------------------------------------------------------------------------

function timesWithStack(adjacency, start) {
  const entry = adjacency.map(() => -1);
  const exit = adjacency.map(() => -1);
  const nextSlot = adjacency.map(() => 0); // which neighbour each vertex tries next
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

printSection('Explicit stack and times');
const smallTimes = timesWithStack(graph, 0);
console.log('entry:', smallTimes.entry.join(' '));
console.log('exit: ', smallTimes.exit.join(' '));
assert.deepEqual(smallTimes.entry, [0, 1, 3, 2, 4, -1, -1]);
assert.deepEqual(smallTimes.exit, [9, 8, 6, 7, 5, -1, -1]);

const chainLength = 200000;
const chain = [];
for (let vertex = 0; vertex < chainLength; vertex += 1) {
  chain.push(vertex + 1 < chainLength ? [vertex + 1] : []);
}

let recursiveResult = 'finished';
try {
  dfsOrder(chain, 0);
} catch (error) {
  recursiveResult = error.name;
}
console.log('recursive on a 200000 chain:', recursiveResult);
const deepTimes = timesWithStack(chain, 0);
console.log('stack version, last exit time:', deepTimes.exit[0]);
assert.equal(recursiveResult, 'RangeError');
assert.equal(deepTimes.exit[0], 2 * chainLength - 1);

console.log('');
console.log('All depth-first search examples passed.');
