#!/usr/bin/env node
'use strict';

// Creates a practice file for one problem, pre-filled with its title and starter code.
//
//   node scripts/new-practice.js <topic> <problem number>
//   node scripts/new-practice.js values-and-variables 3
//
// The file is written to my-practice/<topic folder>/problem-NN.js (ignored by git).
// An existing file is never overwritten, so your work is safe.

const fs = require('node:fs');
const path = require('node:path');
const { loadCurriculum } = require('./lib/curriculum');
const md = require('./lib/markdown');

const root = path.resolve(__dirname, '..');
const [topicName, numberText] = process.argv.slice(2);

function usage(message) {
  if (message) {
    console.error(message);
  }
  console.error('Usage: node scripts/new-practice.js <topic> <problem number 1-50>');
  console.error('Example: node scripts/new-practice.js values-and-variables 3');
  console.error('Run "node scripts/topic-info.js --list" to see every topic name.');
  process.exit(2);
}

if (!topicName || !numberText) {
  usage();
}
const number = Number(numberText);
if (!Number.isInteger(number) || number < 1 || number > 50) {
  usage('The problem number must be a whole number from 1 to 50.');
}

const { topics } = loadCurriculum(root);
const topic = topics.find((candidate) => candidate.key === topicName || candidate.dir === topicName || candidate.dir.endsWith('/' + topicName));
if (!topic) {
  usage('No topic matches "' + topicName + '".');
}

const problemsFile = path.join(root, topic.dir, 'problems.md');
if (!fs.existsSync(problemsFile)) {
  usage('This topic has no problems file yet: ' + topic.dir);
}

const text = fs.readFileSync(problemsFile, 'utf8');
const lines = md.splitLines(text);
const headings = md.parseHeadings(text);
const label = 'Problem ' + String(number).padStart(2, '0') + ':';
const index = headings.findIndex((heading) => heading.level === 3 && heading.text.startsWith(label));
if (index === -1) {
  usage('Could not find "' + label + '" in ' + topic.dir + '/problems.md');
}

const range = md.sectionRange(headings, index, lines.length, 3);
const block = lines.slice(range.start - 1, range.end).join('\n');
const starterAt = block.indexOf('**Starter code:**');
const starter = md.parseFences(starterAt === -1 ? block : block.slice(starterAt)).find((fence) => fence.lang === 'js');
if (!starter) {
  usage('Could not find the starter code for ' + label);
}

const outputDir = path.join(root, 'my-practice', topic.dir);
const outputFile = path.join(outputDir, 'problem-' + String(number).padStart(2, '0') + '.js');
if (fs.existsSync(outputFile)) {
  console.log('Already exists, left untouched: ' + path.relative(root, outputFile));
  process.exit(0);
}

const contents = [
  '// ' + headings[index].text,
  '// Read the full problem in: ' + topic.dir + '/problems.md',
  '// Run this file with:       node ' + path.relative(root, outputFile).split(path.sep).join('/'),
  '',
  "const assert = require('node:assert/strict');",
  '',
  starter.code.trimEnd(),
  '',
  '// Write your own tests below. Start with the examples from the problem.',
  '// assert.equal(yourFunction(input), expectedOutput);',
  "console.log('Your tests finished without a failed assert.');",
  '',
].join('\n');

fs.mkdirSync(outputDir, { recursive: true });
fs.writeFileSync(outputFile, contents);
console.log('Created ' + path.relative(root, outputFile));
console.log('Open it, write your solution, then run it with node.');
