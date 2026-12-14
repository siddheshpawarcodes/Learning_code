#!/usr/bin/env node
'use strict';

// Prints what a topic author needs to know about one topic.
//
//   node scripts/topic-info.js <topic key or folder>
//   node scripts/topic-info.js --list         every topic in learning order

const path = require('node:path');
const { loadCurriculum } = require('./lib/curriculum');

const root = path.resolve(__dirname, '..');
const { manifest, topics } = loadCurriculum(root);
const argument = process.argv[2];

function find(name) {
  const wanted = String(name || '').replace(/\/+$/, '');
  return topics.find((topic) => topic.key === wanted || topic.dir === wanted || topic.dir.endsWith('/' + wanted));
}

if (!argument) {
  console.error('Usage: node scripts/topic-info.js <topic key or folder> | --list');
  process.exit(2);
}

if (argument === '--list') {
  for (const topic of topics) {
    console.log(String(topic.globalIndex + 1).padStart(2, '0') + '  ' + topic.dir + '  (' + topic.title + ')');
  }
  process.exit(0);
}

const topic = find(argument);
if (!topic) {
  console.error('No topic matches "' + argument + '". Use --list to see them all.');
  process.exit(2);
}

const keyIndex = (key) => topics.find((candidate) => candidate.key === key).globalIndex;
const previous = topics[topic.globalIndex - 1];
const next = topics[topic.globalIndex + 1];

// Links are written from <topic folder>/lesson.md, which is two folders below the project root.
function linkTo(target) {
  return '../../' + target.dir + '/lesson.md';
}
function sameFolderLink(target) {
  return target.phaseId === topic.phaseId ? '../' + path.basename(target.dir) + '/lesson.md' : linkTo(target);
}

let previousLink;
if (!previous) {
  previousLink = '../../00-getting-started/03-debugging-and-problem-solving-habits.md';
} else {
  previousLink = sameFolderLink(previous);
}
let nextLink;
if (!next || next.phaseId !== topic.phaseId) {
  nextLink = '../../assessments/phase-' + topic.phaseId + '-checkpoint.md';
} else {
  nextLink = sameFolderLink(next);
}

const arraysAllowed = topic.globalIndex >= keyIndex('arrays-basics');
const classesAllowed = topic.globalIndex >= keyIndex('arrays-and-dynamic-arrays');
const sortingPhase = topic.phaseId === 6 && topic.key !== 'sorting-based-problem-solving';

console.log('TOPIC       ' + topic.key + ': ' + topic.title);
console.log('FOLDER      ' + topic.dir + '   (files: lesson.md, examples.js, problems.md)');
console.log('POSITION    Phase ' + topic.phaseId + ' (' + topic.phaseTitle + '), topic ' + topic.number + ' of ' + topic.countInPhase + ', level ' + topic.level + ', about ' + topic.hours + ' hours, overall #' + (topic.globalIndex + 1) + ' of ' + topics.length);
console.log('PREREQUISITES  ' + ((topic.prerequisites || []).map((key) => key + ' (' + '../../' + topics[keyIndex(key)].dir + '/lesson.md)').join(', ') || 'none'));
console.log('LESSON FOOTER  **Previous:** [' + (previous ? previous.title : 'Debugging and Problem-Solving Habits') + '](' + previousLink + ') · **Next:** [' + (next && next.phaseId === topic.phaseId ? next.title : 'Phase ' + topic.phaseId + ' checkpoint') + '](' + nextLink + ')');
console.log('');
console.log('SCOPE (what to teach and practise)');
console.log('  ' + topic.scope);
console.log('NOT HERE (taught elsewhere or later)');
console.log('  ' + (topic.avoid || '(nothing specific)'));
console.log('');
console.log('LANGUAGE RULES FOR THIS TOPIC');
console.log('  arrays and objects in problems: ' + (arraysAllowed ? 'allowed (taught in arrays-basics / objects-basics)' : 'NOT allowed yet (arrays-basics comes later); use numbers, strings and booleans only'));
console.log('  class syntax: ' + (classesAllowed ? 'allowed' : 'NOT allowed yet (taught with arrays-and-dynamic-arrays)'));
console.log('  Array.prototype.sort in solutions: ' + (sortingPhase ? 'FORBIDDEN (this topic teaches sorting/searching algorithms by hand)' : 'allowed when it is the sensible tool'));
console.log('');
console.log('ALREADY TAUGHT (you may rely on these, nothing else)');
for (const earlier of topics.slice(0, topic.globalIndex)) {
  console.log('  ' + String(earlier.globalIndex + 1).padStart(2, '0') + ' ' + earlier.key + ': ' + earlier.title);
}
if (topic.globalIndex === 0) {
  console.log('  (nothing yet; Phase 0 only taught how to run a file with node and use console.log)');
}
console.log('');
console.log('NEARBY TOPICS (avoid duplicating their problems)');
const nearby = topics.filter((candidate) => Math.abs(candidate.globalIndex - topic.globalIndex) <= 3 && candidate !== topic);
for (const neighbour of nearby) {
  console.log('  ' + (neighbour.globalIndex < topic.globalIndex ? 'before' : 'after ') + ' ' + neighbour.key + ': ' + neighbour.scope.slice(0, 230) + (neighbour.scope.length > 230 ? '...' : ''));
}
console.log('');
console.log('PHASE PURPOSE  ' + manifest.phases[topic.phaseId].why);
