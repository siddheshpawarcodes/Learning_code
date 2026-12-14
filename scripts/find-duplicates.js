#!/usr/bin/env node
'use strict';

// Lists problems that look duplicated across topics: the same title, or the same starter function name.
// Repeats inside one topic are already errors/warnings in validate-project.js; this checks across topics.
//
//   node scripts/find-duplicates.js              report titles and function names used in more than one topic
//   node scripts/find-duplicates.js --titles     titles only

const fs = require('node:fs');
const path = require('node:path');
const { loadCurriculum } = require('./lib/curriculum');
const md = require('./lib/markdown');

const root = path.resolve(__dirname, '..');
const titlesOnly = process.argv.includes('--titles');
const { topics } = loadCurriculum(root);

const byTitle = new Map();
const byName = new Map();

function add(map, key, entry) {
  if (!map.has(key)) {
    map.set(key, []);
  }
  map.get(key).push(entry);
}

for (const topic of topics) {
  const file = path.join(root, topic.dir, 'problems.md');
  if (!fs.existsSync(file)) {
    continue;
  }
  const text = fs.readFileSync(file, 'utf8');
  const lines = md.splitLines(text);
  const headings = md.parseHeadings(text);
  headings.forEach((heading, index) => {
    const match = /^Problem (\d\d):\s*(.+)$/.exec(heading.text);
    if (!match || heading.level !== 3) {
      return;
    }
    const entry = { topic: topic.key, number: match[1] };
    add(byTitle, match[2].trim().toLowerCase(), entry);
    const range = md.sectionRange(headings, index, lines.length, 3);
    const block = lines.slice(range.start - 1, range.end).join('\n');
    const starter = md.parseFences(block.slice(Math.max(0, block.indexOf('**Starter code:**')))).find((fence) => fence.lang === 'js');
    if (starter) {
      const code = starter.code.replace(/\/\/.*$/gm, '');
      for (const name of new Set(Array.from(code.matchAll(/function\s+([A-Za-z_$][\w$]*)/g), (m) => m[1]))) {
        add(byName, name, entry);
      }
    }
  });
}

function repeatedAcrossTopics(map) {
  return [...map.entries()]
    .filter(([, entries]) => new Set(entries.map((entry) => entry.topic)).size > 1)
    .sort((a, b) => a[0].localeCompare(b[0]));
}

function print(title, repeated) {
  console.log(title + ': ' + repeated.length);
  for (const [key, entries] of repeated) {
    console.log('  ' + key + '  ->  ' + entries.map((entry) => entry.topic + ' #' + entry.number).join(', '));
  }
}

const repeatedTitles = repeatedAcrossTopics(byTitle);
print('Problem titles used in more than one topic', repeatedTitles);
if (!titlesOnly) {
  console.log('');
  print('Starter function names used in more than one topic', repeatedAcrossTopics(byName));
}
const total = [...byTitle.values()].reduce((sum, entries) => sum + entries.length, 0);
console.log('');
console.log('Problems scanned: ' + total + ', distinct titles: ' + byTitle.size);
