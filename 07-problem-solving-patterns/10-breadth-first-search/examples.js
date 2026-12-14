'use strict';

// Runnable examples for the Breadth-First Search lesson.
// Run with:  node examples.js
// Each claim the lesson makes is checked with an assertion.

const assert = require('node:assert/strict');

function printSection(title) {
  console.log('');
  console.log('=== ' + title + ' ===');
}

// Example 1: distances and a route in a graph (adjacency list: graph[v] lists v's neighbours)

function bfsDistances(graph, start) {
  const distance = new Array(graph.length).fill(-1); // -1 means "not visited yet"
  const parent = new Array(graph.length).fill(-1); // who discovered each vertex
  const queue = [start];
  let head = 0; // index of the front of the queue, so nothing slides
  distance[start] = 0;
  while (head < queue.length) {
    const vertex = queue[head];
    head += 1;
    for (const next of graph[vertex]) {
      if (distance[next] === -1) {
        distance[next] = distance[vertex] + 1; // mark when joining the queue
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
  return route[0] === start ? route : null; // null: the target was never reached
}

const network = [[1, 2], [0, 3], [0, 3, 4], [1, 2, 5], [2, 5], [3, 4], [7], [6]];
printSection('Distances and a route');
const found = bfsDistances(network, 0);
console.log('distances from 0:', found.distance.join(' '));
console.log('route 0 to 5:', routeTo(found.parent, 0, 5).join(' -> '));
assert.deepEqual(found.distance, [0, 1, 1, 2, 2, 3, -1, -1]);
assert.deepEqual(routeTo(found.parent, 0, 5), [0, 1, 3, 5]);
assert.equal(routeTo(found.parent, 0, 7), null);

// Example 2: fewest steps through a grid maze ('S' start, 'T' target, '#' wall)

const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]]; // up, right, down, left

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
      return steps[row][col]; // the first time we pop T is the shortest way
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

printSection('Maze steps');
const maze = ['S.#....', '.##.##.', '...#...', '.#...#T'];
console.log('steps from S to T:', mazeSteps(maze));
assert.equal(mazeSteps(maze), 11);
assert.equal(mazeSteps(['S#T']), -1);

// Example 3: several sources at once, one level per minute ('F' fire, '.' open, '#' wall)

function minutesToBurn(yard) {
  const burnt = yard.map((line) => line.split('').map((cell) => cell === 'F'));
  let current = [];
  let openCells = 0;
  yard.forEach((line, row) => {
    line.split('').forEach((cell, col) => {
      if (cell === 'F') current.push([row, col]);
      if (cell === '.') openCells += 1;
    });
  });
  let minutes = 0;
  while (current.length > 0 && openCells > 0) {
    const nextLevel = []; // one minute: everything the current level ignites
    for (const [row, col] of current) {
      for (const [dRow, dCol] of DIRECTIONS) {
        const r = row + dRow;
        const c = col + dCol;
        if (r >= 0 && r < yard.length && c >= 0 && c < yard[0].length && yard[r][c] === '.' && !burnt[r][c]) {
          burnt[r][c] = true;
          openCells -= 1;
          nextLevel.push([r, c]);
        }
      }
    }
    current = nextLevel;
    minutes += 1;
  }
  return openCells === 0 ? minutes : -1;
}

printSection('Several sources');
console.log('minutes:', minutesToBurn(['F..#', '.#..', '...F']));
assert.equal(minutesToBurn(['F..#', '.#..', '...F']), 2);
assert.equal(minutesToBurn(['F#.']), -1);
assert.equal(minutesToBurn(['FF']), 0);

// Example 4: states that are not places (a two-wheel lock, each wheel shows 0-9)

function lockTurns(target, blocked) {
  const wheelNeighbours = (state) => {
    const result = [];
    for (let wheel = 0; wheel < 2; wheel += 1) {
      for (const change of [1, 9]) { // +1, or -1 written as +9 to stay in 0-9
        const digits = state.split('');
        digits[wheel] = String((Number(digits[wheel]) + change) % 10);
        result.push(digits.join(''));
      }
    }
    return result;
  };
  if (blocked.includes('00')) return -1;
  const turns = new Map([['00', 0]]); // the Map is both "visited" and "distance"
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

printSection('State space');
console.log('turns to 23:', lockTurns('23', []), ' with 01 and 10 blocked, to 11:', lockTurns('11', ['01', '10']));
assert.equal(lockTurns('23', []), 5);
assert.equal(lockTurns('11', ['01', '10']), 6);
assert.equal(lockTurns('11', ['01', '10', '09', '90']), -1);

// Bipartite check: colour by level parity; an edge inside one colour means an odd cycle

function isTwoColourable(graph) {
  const colour = new Array(graph.length).fill(-1);
  for (let source = 0; source < graph.length; source += 1) {
    if (colour[source] !== -1) continue; // already coloured by an earlier component
    colour[source] = 0;
    const queue = [source];
    for (let head = 0; head < queue.length; head += 1) {
      for (const next of graph[queue[head]]) {
        if (colour[next] === -1) {
          colour[next] = 1 - colour[queue[head]];
          queue.push(next);
        } else if (colour[next] === colour[queue[head]]) {
          return false;
        }
      }
    }
  }
  return true;
}

printSection('Two colours');
assert.equal(isTwoColourable([[1, 3], [0, 2], [1, 3], [2, 0]]), true); // a square
assert.equal(isTwoColourable([[1, 2], [0, 2], [0, 1]]), false); // a triangle
console.log('square: true, triangle: false');

// Kahn's algorithm: a queue of tasks with no unfinished prerequisites

function kahnOrder(taskCount, rules) {
  const waitingOn = new Array(taskCount).fill(0);
  const unlocks = Array.from({ length: taskCount }, () => []);
  for (const [before, after] of rules) {
    unlocks[before].push(after);
    waitingOn[after] += 1;
  }
  const queue = [];
  waitingOn.forEach((count, task) => {
    if (count === 0) queue.push(task);
  });
  for (let head = 0; head < queue.length; head += 1) {
    for (const next of unlocks[queue[head]]) {
      waitingOn[next] -= 1;
      if (waitingOn[next] === 0) queue.push(next);
    }
  }
  return queue.length === taskCount ? queue : null; // null: a cycle blocks some tasks
}

printSection("Kahn's algorithm");
assert.deepEqual(kahnOrder(4, [[0, 1], [0, 2], [1, 3], [2, 3]]), [0, 1, 2, 3]);
assert.equal(kahnOrder(2, [[0, 1], [1, 0]]), null);
console.log('order:', kahnOrder(4, [[0, 1], [0, 2], [1, 3], [2, 3]]).join(' '));

console.log('');
console.log('All breadth-first-search examples passed.');
