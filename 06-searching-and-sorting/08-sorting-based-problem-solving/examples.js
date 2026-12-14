// Sorting as a Problem-Solving Tool: runnable examples
//
// Run this file with:   node examples.js
//
// Each section matches an example from lesson.md. Every assert line is a claim the lesson makes:
// silent when true, a stop with an error when false.
// Complexity reminder: n = number of items. Sorting costs O(n log n) time, so it sets the total.

const assert = require('node:assert/strict');

// ---------- Example 1: closest pair, one sort and one neighbour scan ----------
function closestPair(numbers) {
  if (numbers.length < 2) {
    return null;
  }
  const sorted = numbers.slice().sort((a, b) => a - b); // copy first: the caller's order stays
  let bestGap = Infinity;
  let bestPair = null;
  for (let index = 1; index < sorted.length; index += 1) {
    const gap = sorted[index] - sorted[index - 1];
    if (gap < bestGap) {
      bestGap = gap;
      bestPair = [sorted[index - 1], sorted[index]];
    }
  }
  return bestPair;
}

const readings = [8, 1, 15, 4, 12];
console.log('closest pair:', closestPair(readings), '| input still:', readings.join(' '));
assert.deepEqual(closestPair(readings), [1, 4]);
assert.deepEqual(closestPair([5, 5, 9]), [5, 5]);
assert.equal(closestPair([7]), null);

// ---------- Example 2: meeting rooms, sort by start then compare with the previous meeting ----------
function firstClash(meetings) {
  const ordered = meetings.slice().sort((a, b) => a.start - b.start);
  for (let index = 1; index < ordered.length; index += 1) {
    // A meeting that starts exactly when the previous one ends does not clash.
    if (ordered[index].start < ordered[index - 1].end) {
      return [ordered[index - 1].name, ordered[index].name];
    }
  }
  return null;
}

const day = [
  { name: 'Review', start: 13, end: 15 },
  { name: 'Standup', start: 9, end: 10 },
  { name: 'Planning', start: 10, end: 12 },
  { name: 'Demo', start: 14, end: 16 },
];
console.log('first clash:', firstClash(day));
console.log('without Demo:', firstClash(day.filter((meeting) => meeting.name !== 'Demo')));
assert.deepEqual(firstClash(day), ['Review', 'Demo']);
assert.equal(firstClash([]), null);

// ---------- Example 3: a sorted key groups anagrams ----------
function groupAnagrams(words) {
  const groups = new Map();
  for (const word of words) {
    const key = word.split('').sort().join(''); // 'listen' and 'silent' both become 'eilnst'
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(word);
  }
  return [...groups.values()];
}

const groups = groupAnagrams(['listen', 'cat', 'silent', 'act', 'dog', 'enlist', 'tac']);
for (const group of groups) {
  console.log(group.join(' '));
}
assert.deepEqual(groups, [['listen', 'silent', 'enlist'], ['cat', 'act', 'tac'], ['dog']]);

// ---------- Example 4: ranks with ties, and sorting positions instead of values ----------
function competitionRanks(scores) {
  const sortedHighFirst = scores.slice().sort((a, b) => b - a);
  const firstPlace = new Map(); // score -> rank of its first appearance (1, 2, 2, 4 style)
  sortedHighFirst.forEach((score, index) => {
    if (!firstPlace.has(score)) {
      firstPlace.set(score, index + 1);
    }
  });
  return scores.map((score) => firstPlace.get(score));
}

function positionsBestFirst(scores) {
  const positions = scores.map((score, index) => index);
  // Sort the POSITIONS by the score stored there. A tie keeps the earlier position first.
  positions.sort((a, b) => scores[b] - scores[a] || a - b);
  return positions;
}

const exam = [70, 90, 70, 85];
console.log('ranks:', competitionRanks(exam).join(' '));
console.log('best first (positions):', positionsBestFirst(exam).join(' '));
assert.deepEqual(competitionRanks(exam), [3, 1, 3, 2]);
assert.deepEqual(positionsBestFirst(exam), [1, 3, 0, 2]);
assert.deepEqual(competitionRanks([]), []);

// ---------- Example 5: three ways to ask "is there a duplicate?", with their step counts ----------
function duplicateByPairs(items) {
  let steps = 0;
  for (let first = 0; first < items.length; first += 1) {
    for (let second = first + 1; second < items.length; second += 1) {
      steps += 1;
      if (items[first] === items[second]) {
        return { found: true, steps };
      }
    }
  }
  return { found: false, steps };
}

function duplicateBySorting(items) {
  const sorted = items.slice().sort((a, b) => a - b);
  let steps = 0; // neighbour checks only: the sort itself is extra, about n * log2(n) steps
  for (let index = 1; index < sorted.length; index += 1) {
    steps += 1;
    if (sorted[index] === sorted[index - 1]) {
      return { found: true, steps };
    }
  }
  return { found: false, steps };
}

function duplicateBySet(items) {
  const seen = new Set();
  let steps = 0; // one set lookup per item
  for (const item of items) {
    steps += 1;
    if (seen.has(item)) {
      return { found: true, steps };
    }
    seen.add(item);
  }
  return { found: false, steps };
}

const distinct = [];
for (let value = 1000; value >= 1; value -= 1) {
  distinct.push(value * 3);
}
console.log('pairs :', duplicateByPairs(distinct).steps, 'pair checks');
console.log('sorted:', duplicateBySorting(distinct).steps, 'neighbour checks, plus the sort of about', Math.round(distinct.length * Math.log2(distinct.length)), 'steps');
console.log('set   :', duplicateBySet(distinct).steps, 'lookups, plus a Set holding', distinct.length, 'values');
assert.equal(duplicateByPairs(distinct).steps, 499500);
assert.equal(duplicateBySorting(distinct).steps, 999);
assert.equal(duplicateBySet(distinct).steps, 1000);
assert.equal(duplicateBySorting([4, 9, 4]).found, true);
assert.equal(duplicateBySet([4, 9, 4]).found, true);
assert.equal(duplicateByPairs([]).found, false);

console.log('All examples passed');
