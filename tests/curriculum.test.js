'use strict';

// Checks the real curriculum.json: counts, ordering and prerequisites.

const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const { loadCurriculum, checkManifest } = require('../scripts/lib/curriculum');

const ROOT = path.resolve(__dirname, '..');
const { manifest, topics } = loadCurriculum(ROOT);

test('the manifest has no structural problems', () => {
  assert.deepEqual(checkManifest(manifest, topics), []);
});

test('every topic has a unique folder and a unique key', () => {
  assert.equal(new Set(topics.map((topic) => topic.dir)).size, topics.length);
  assert.equal(new Set(topics.map((topic) => topic.key)).size, topics.length);
});

test('every prerequisite comes earlier in the learning order', () => {
  const position = new Map(topics.map((topic) => [topic.key, topic.globalIndex]));
  for (const topic of topics) {
    for (const prerequisite of topic.prerequisites) {
      assert.ok(position.get(prerequisite) < topic.globalIndex, topic.key + ' needs ' + prerequisite + ' first');
    }
  }
});

test('the required number of problems per topic is 50 and the bands cover 1-50', () => {
  assert.equal(manifest.problemsPerTopic, 50);
  const covered = new Set();
  for (const band of manifest.difficultyBands) {
    for (let n = band.from; n <= band.to; n += 1) covered.add(n);
  }
  assert.equal(covered.size, 50);
});

test('arrays come before the topics that rely on them, and classes come with dynamic arrays', () => {
  const index = (key) => topics.find((topic) => topic.key === key).globalIndex;
  assert.ok(index('arrays-basics') < index('input-and-output'));
  assert.ok(index('arrays-basics') < index('array-traversal-and-mutation'));
  assert.ok(index('arrays-and-dynamic-arrays') < index('linked-lists'));
  assert.ok(index('binary-search') < index('binary-search-on-answer-space'));
  assert.ok(index('trees-and-binary-trees') < index('breadth-first-search'));
  assert.ok(index('graph-fundamentals') < index('depth-first-search'));
  assert.ok(index('big-o-notation') < index('brute-force-vs-optimized'));
});

// ---- Python tracks (the optional "tracks" list that puts the Python lessons on the site)

const { checkTracks } = require('../scripts/lib/curriculum');
const fs = require('node:fs');

test('every Python track listed in curriculum.json points at real files', () => {
  assert.ok((manifest.tracks || []).length > 0, 'curriculum.json should list the Python tracks');
  assert.deepEqual(checkTracks(manifest), []);
  for (const track of manifest.tracks) {
    assert.ok(fs.existsSync(path.join(ROOT, track.dir, 'README.md')), track.dir + '/README.md is missing');
    for (const item of track.items) {
      assert.ok(fs.existsSync(path.join(ROOT, track.dir, item.file)), track.dir + '/' + item.file + ' is missing');
    }
  }
});

test('checkTracks reports bad ids, bad items and local lessons without a reason', () => {
  const bad = {
    tracks: [
      { id: 'a', dir: 'x', title: 'A', items: [{ file: 'one.py' }, { file: 'one.py' }, { file: 'notes.txt' }, { file: 'two.py', run: 'maybe' }, { file: 'three.py', run: 'local' }] },
      { id: 'a', dir: 'y', title: 'B', items: [] },
    ],
  };
  const text = checkTracks(bad).join('\n');
  assert.match(text, /needs a unique id/);
  assert.match(text, /lists "one.py" twice/);
  assert.match(text, /not a \.py or \.md file/);
  assert.match(text, /has run "maybe"/);
  assert.match(text, /needs a "why"/);
  assert.match(text, /needs at least one item/);
  // JavaScript tracks take .js files, Python tracks take .py files, and an unknown language is reported
  const js = checkTracks({ tracks: [{ id: 'j', lang: 'js', dir: 'javascript/x', title: 'J', items: ['a.js', 'b.md', 'c.py'] }] });
  assert.equal(js.length, 1, js.join('\n'));
  assert.match(js[0], /"c\.py"/);
  assert.match(checkTracks({ tracks: [{ id: 'k', lang: 'ruby', dir: 'k', title: 'K', items: ['a.py'] }] }).join('\n'), /lang "ruby"/);
});
